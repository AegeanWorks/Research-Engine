# VA336 — ChREBP kaynakça çeşitlendi (25. tur); matris v272

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; DKD nedensel çıkarım, KO kötüleşmesi ve embriyonik lipid damlası ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi

Denetim VA335-kanonik-v260.csv dosyasından sıfırdan hesaplandı. 34-kaynak katmanında **ChREBP** (60 kenar) vardı; hedef ChREBP seçildi (alfabetik ilk; son doğrudan hedef VA318'de 31→34 olmuştu). K13 ön-kaydı arama ÖNCESİ yazıldı: scratch/k13-va336.md.

## 2. Doğrulanan kaynaklar

| PMID | Tür | Bulgular |
|---|---|---|
| **42064763** (2026, Front Endocrinol) | MR + böbrek transkriptomik + deney | MLXIPL T2D/UACR'yi artirdi; **düşük** MLXIPL altgrubunda profibrotik imza zengin; db/db ve yüksek glukoz PTEC'te lipojenik hedefler arttı. |
| **41373820** (2025, IJMS) | Chrebp KO + STZ | İnsülin eksikliğinde kas/kemik kaybı KO'da **daha şiddetli**; IGF-1 düştü, atrogin arttı. |
| **42111269** (2026, Front Cell Dev Biol) | Fare embriyosu, delipidasyon | ChREBP lipid damlası yenilenmesini sürdürdü; inhibisyonu gelişimi **durdurdu**. |

Sonuç: farklı kaynak **34 → 37**; 11 kenar eklendi.

## 3. K5 — aleyhte arama

Yedi ayrı sorgu: `ChREBP+KO+fructose+liver+mice`, `ChREBP+not+DNL+obesity`, `MLXIPL+human+variants+metabolic`, ChREBP beta-cell/intestine/adipose KO ve ChREBP mutation aramaları.
- **42064763** düşük MLXIPL altgrubunda profibrotik zenginleşme verdi → karşı-yön.
- **41373820** KO'nun insülin eksikliğinde durumu kötüleştirdiğini kaydetti → karşı-yön.
- **42111269** ChREBP inhibisyonunun gelişimi durdurduğunu gösterdi → karşı manipülasyon.
- 42356398, 41973151, 41408829, 43024666, 42653001, 40311678, 40725179 zaten grafikte; derlemeler elendi.

## 4. Kopru ve sınırlar

- **DKD:** 42064763 ChREBP'i lipojenik programlar ve böbrek hasarıyla ilişkilendirdi → `mek:DNL` köprüsü; MR gözlemsel nedensellik, deneysel validasyon fare/hücrede.
- **KO kötüleşmesi:** 41373820 ChREBP kaybının insülin eksikliğinde kas/kemik kaybını artırdığını gösterdi → `PARTIAL_MEASUREMENT`.
- **Embriyo:** 42111269 ChREBP'i lipid damlası yenilenmesinin merkezi sensörü olarak verdi → `mek:DNL` köprüsü; gelişim bağlamı, obezite iddiası değil.
- **Beşli açık:** MR/böbrek, fare kas/kemik ve embriyo; hipotalamus + fruktoz + iştah/leptin bir arada yok (K12e).

## 5. K13 sonucu

| Öngörü | Sonuç |
|---|---|
| Ö1 — 3 yeni birincil | **Tuttu** (3'ü de EPMC core abstract ile doğrulandı ve grafikte yoktu) |
| Ö2 — null/karşı-yön | **Tuttu** (düşük MLXIPL'de fibroz; KO kötüleşmesi; inhibisyon durdurdu) |
| Ö3 — beşli açık | **Tuttu** (merkezi/fruktoz ölçümü yok) |
| Ö4 — karaciğer/adipoz/böbrek | **Kısmen tuttu** (böbrek/kas/embriyo; karaciğer bu turda yok) |
| En çok yanlış çıkmasını beklediğim Ö1 | Tuttu (EPMC erişimi curl ile sağlandı) |
| Taban-oran (%30) | adayların çoğu EPMC'de doğrulandı; 7'si zaten grafikte, derlemeler elendi |

## 6. Dürüst kısıt

İnsan MR/transkriptomik ve fare kas/embriyo modelleri; §A.4 korundu. STZ, ChREBP inhibisyonu ve delipidasyon deneysel uygulamalardır, öneri değil; 41373820 obezite değil tip-1 diyabet modelidir. Ledger'a yazılmadı.

## 7. Graf ve matris v272

| Ölçü | VA335 | VA336 |
|---|---|---|
| Kenar | 2215 | **2226** (+11) |
| Düğüm | 987 | **990** |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 182254.3 > iştah 115320.7 > hipotalamus 87545.2 > leptin 48197.0 > inflamasyon 39916.0 > POMC-AgRP 30449.7.

## 8. AIKit iç-işleyiş bulgusu

169 uygulamanın ardından rule 7, ChREBP'i tek bir 'fruktoz-lipogenez düğmesi' anlatısından çıkarıyor: düşük ifadede fibrotik imza beliriyor, KO insülin eksikliğinde kötüleştiriyor ve embriyoda lipid damlası yenilenmesini taşıyor. Aynı düğüm bu katmanları ayrı kenar tipleriyle taşıyor.

## 9. VA44 → VA336 zinciri

VA44–VA335 → **VA336: ChREBP 34→37 kaynağa çıkarıldı (DKD nedensel çıkarım, KO kötüleşmesi, embriyonik lipid damlası; DNL köprüsü); 2226 kenar/990 düğüm; matris v272**.

## 10. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va336_chrebp_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
