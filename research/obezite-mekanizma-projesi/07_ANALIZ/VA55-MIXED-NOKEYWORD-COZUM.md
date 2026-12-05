# VA55 — 3 NO_KEYWORD ve 233 MIXED kenarın çözümü

**Tarih:** 2026-11-22
**Soru:** VA54'te 3 NO_KEYWORD çözülmemiş, 233 MIXED kenarın "kelime mi kanıt mı" durumu belirsiz kalmıştı.
**Kural:** Ledger'a yazmaz; VA54 CSV'lerinden okur.

**Çıktılar:** `VA55-nokeyword-cozum.csv`, `VA55-mixed-denetim.csv`, `VA55-yapi.csv`; jenerator `betik/va55_mixed_cozum.py` (3 çıktı bit-for-bit deterministik).

## 1. 3 NO_KEYWORD — hepsi kesin artefakt

| Kenar | Karar | Kanıt |
|---|---|---|
| `mek:POMC-AgRP → iddia:2249` | **KEYWORD_ABSENT** | tam metinde POMC/AgRP/nöropeptit geçmiyor (TGR5/gut-brain komşu iddiası) |
| `mek:POMC-AgRP → iddia:2250` | **KEYWORD_ABSENT** | geçmiyor (aldolaz/G3BP1 β-hücre komşusu) |
| `mek:inflamasyon → iddia:2173` | **KEYWORD_ABSENT** | geçmiyor (GLUT5/klozapin intestinal mekanizma) |

Üçü de kaldırıldı. Yani VA45'in bu kenarları kurarken kullandığı eşleşme, mevcut metinde doğrulanamıyor.

## 2. 233 MIXED kenarın cümle-düzeyi denetimi

Yöntem: her mekanizma geçişi için backtick arama dizesi dışındaki ("prose") geçişin içinde bulunduğu **cümleye** bakıldı; cümlede `yok / ölçülmedi / 0 hit / değil / aktarım yok / test edilmedi` varsa olumsuz sayıldı.

| Karar | Kenar | İşlem |
|---|---|---|
| **OZSEL_PROSE** (en az bir olumlu prose cümlesi) | **133** | korundu |
| **NEGATED_PROSE_ARTIFACT** (tüm prose geçişleri olumsuz) | **100** | **kaldırıldı** |
| BELIRSIZ | 0 | — |

**Doğrulama örnekleri:**
- `NEGATED_PROSE`: iddia 2288 — *"FRUKTOZ+HİPOTALAMİK BHB NEDESEL KANIT YOK"*, 2262 — *"CNS/BOS FRUKTOZ + LEPTIN AYNI İNSAN ÇALIŞMASINDA YOK"* → gerçekten boşluk kaydı.
- `OZSEL_PROSE`: iddia 2308, 2217, 2106 — olumlu prose geçişleri var (aynı iddiada başka yerde olumsuzlama olsa bile).

## 3. Son graf

| Ölçü | VA54 | VA55 |
|---|---|---|
| Kaldırılan ek kenar | — | **103** (3 NO_KEYWORD + 100 MIXED) |
| Bileşen | 6 | **8** |
| En büyük bileşen | 1.810 | **1.808** |
| Yalıtık boşluk düğümü | 5 | **7** |

Yeni yalıtıklar, yalnızca olumsuz-prose kenarlarıyla tutulan ek boşluk kayıtları. Ana omurga korundu.

Filtre sonrası ilk 6 betweenness:

| Sıra | Düğüm | Betweenness |
|---|---|---|
| 1 | mek:leptin | 752.672 |
| 2 | mek:fruktoz | 553.554 |
| 3 | mek:POMC-AgRP | 517.757 |
| 4 | mek:hipotalamus | 359.956 |
| 5 | mek:inflamasyon | 67.061 |
| 6 | **iddia:2258** | 37.666 |

**iddia 2258 (insan amniyotik fruktoz/sorbitol ölçümü) 6. sırada dayanıklı köprü** — dört temizlik turuna rağmen düştüğü yer yok.

İnsan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık**; temizlik sahte kenarları yok etti, gerçek eksikliği değiştirmedi.

## 4. Dürüst kısıtlar

- Cümle bölme `\n`/`**`/`. ` ayırıcılarına dayalı; uzun bileşik cümlelerde kaçırma olabilir.
- 133 OZSEL_PROSE kararının tamamı elle okunmadı; 3 örnek doğrulandı.
- 7 yalıtık boşluk düğümü karakterize edildi ama grafa geri bağlanmadı (doğru olan bu).
- K12e/K12g: topolojik bağlantı mekanizma kanıtı değildir. §A.4 korundu.

## 5. VA44 → VA55 zinciri

VA44 iplikler → VA45 ağ → VA46 birleşik graf → VA47 yapı → VA48 adalar → VA49 metrikler → VA50 yol gücü → VA51 leptin artefaktları → VA52 ada+denetim → VA53 281 artefakt → VA54 kalan belirsizlikler → **VA55 3 NO_KEYWORD + 100 MIXED artefaktı çözüldü; 103 kenar kaldırıldı; iddia 2258 hâlâ dayanıklı köprü**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va55_mixed_cozum.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
