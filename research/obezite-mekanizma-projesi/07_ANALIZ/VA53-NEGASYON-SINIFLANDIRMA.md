# VA53 — 904 olumsuzlamalı mekanizma kenarının konumsal denetimi

**Tarih:** 2026-11-22
**Soru:** VA52, 2.001 non-leptin mekanizma kenarından 904'ünün olumsuzlama belirteci taşıdığını bulmuştu ama bunları tek tek çözmemişti. Bu rapor onları **konumsal olarak** sınıflandırır: mekanizma kelimesi her geçtiği yerde olumsuzlama penceresindeyse kesin artefakt, aksi halde özsel.
**Kural:** Ledger'a yazmaz; VA46 + VA48 + VA52 CSV'lerinden okur.

**Çıktılar:**
- [`cikti/VA53-siniflandirma.csv`](cikti/VA53-siniflandirma.csv) — 904 kenarın kararı + bağlam kanıtı
- [`cikti/VA53-kalici-artefakt.csv`](cikti/VA53-kalici-artefakt.csv) — çıkarılan 281 kenar
- [`cikti/VA53-yapi-sonrasi.csv`](cikti/VA53-yapi-sonrasi.csv) — yeniden ölçüm
- [`betik/va53_negasyon_siniflandir.py`](betik/va53_negasyon_siniflandir.py) — deterministik jenerator (3 çıktı bit-for-bit)

## 1. Sınıflandırma sonucu

| Karar | Kenar | Oran |
|---|---|---|
| **SUBSTANTIVE** | **610** | %67 |
| **CONFIRMED_ARTIFACT** | **281** | %31 |
| NO_KEYWORD (eşleşme yok) | 13 | %2 |

**Yöntem:** her mekanizma kelimesi geçişi için ±80/120 karakterlik pencerede `ölçülmedi / test edilmedi / 0 hit / kanalı boş / sonlanımı yok / değil (K12...)` belirteçleri arandı. Bir kenar yalnızca **hiçbir** özsel geçişi yoksa artefakt sayıldı.

**Doğrulama örnekleri (hepsi gerçekten boşluk kaydı):**
- iddia 2709 (fruktoz): *"LAT1/FRUKTOZ/HİPOTALAMUS/LEPTİN ÖLÇÜLMEDİ"*
- iddia 2670 (fruktoz): *"SIRT6 geçmiyor, fruktoz/leptin/iştah ölçülmedi"*
- iddia 2697 (hipotalamus): *"fruktoz+hipotalamus+seipin ölçümü yok ... 0 hit"*

Oysa 610 özsel kenarda olumsuzlama **başka bir sonlanıma** aitti (ör. iddia 2758: ferroptozis ölçülmüş → NASH'ta↓, ama "hipotalamus/leptin/iştah yok") — bunlar doğru olarak korundu.

## 2. Yeniden ölçüm

| Ölçü | Önce | Sonra |
|---|---|---|
| Kenar | 4.086 | **3.805** (−281) |
| Bileşen | 1 | **6** |
| En büyük bileşen | 1.815 | **1.810** |
| Yeni yalıtık | — | **5 tek düğüm** |

Kopan 5 düğüm: **iddia 2151, 2214, 2265, 2268, 2336** — hepsi **yalnızca artefakt mekanizma kenarlarıyla** tutulan saf boşluk-kayıt iddiaları. Yani graf artık "ölçülmedi" cümleleriyle yapay olarak bağlı değil.

Filtre sonrası ilk 10 betweenness:

| Sıra | Düğüm | Betweenness |
|---|---|---|
| 1 | mek:leptin | 649.836 |
| 2 | mek:fruktoz | 586.442 |
| 3 | mek:POMC-AgRP | 511.417 |
| 4 | mek:hipotalamus | 407.311 |
| 5 | mek:inflamasyon | 65.299 |
| 6 | **iddia:2258** | 38.938 |
| 7 | iddia:929 | 36.909 |
| 8 | iddia:1046 | 34.794 |
| 9 | iddia:2718 | 32.426 |
| 10 | iddia:961 | 29.494 |

Mekanizma omurgası hâlâ ilk 5'te; **iddia 2258 (insan amniyotik fruktoz/sorbitol ölçümü) 6. sırada dayanıklı köprü olarak duruyor**. iddia 2718'in leptin kenarı VA51'de gitmiş olmasına rağmen hâlâ 9. sırada — yani fruktoz/hipotalamus kenarları özsel.

## 3. VA44 → VA53 zinciri

| | katkı |
|---|---|
| VA44–VA52 | iplikler, ağ, birleşik graf, adaların bağlanması, 3 leptin artefaktının kaldırılması |
| **VA53** | **904 olumsuzlamalı kenarın 281'i kesin artefakt olarak çıkarıldı; 5 saf boşluk iddiası ortaya çıktı; dayanıklı köprü iddia 2258 korundu** |

Graf artık üç aşamalı temizlikten geçti: VA51 (3 leptin artefaktı), VA52 (ada substantive bağlandı), VA53 (281 mekanizma artefaktı). Kalan yapı: 3.805 kenar, 1.810 düğümlük ana bileşen + 5 boşluk iddiası.

## 4. Kısıtlar

- Konumsal sınıflandırma otomatik; ±80/120 pencere sınır dışı olumsuzlamaları kaçırabilir (13 NO_KEYWORD bunun göstergesi).
- 610 "özsel" kararı manuel okunmadı; yalnızca örnekler doğrulandı.
- K12e/K12g: topolojik bağlantı mekanizma aktarımı değildir. §A.4 korundu.
- İnsan CNS+leptin+iştah köprüsü (T578/T588) **hâlâ açık** — temizlik bunu değiştirmedi, sadece sahte bağlantıları yok etti.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va53_negasyon_siniflandir.py
```

Ledger'a yazmaz; 3 çıktıyı deterministik olarak yeniden üretir.
