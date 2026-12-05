# VA447 — fMRI_food_cue kaynakça çeşitlendi (136. tur); matris v383

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-12 alt-ajan raporu yeniden doğrulandı; tek değişken null'ları ve GLP-1/insülin ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA446-kanonik-v371.csv'den sıfırdan hesaplandı. 53-kaynak katmanında **fMRI_food_cue** vardı (son doğrudan VA423, 49→53). K13: scratch/k13-va447.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31668385 (2019, Mol Metab)** | GLP-1 x DLPFC etkileşimi | Yalnızca ikisi birlikte kilo kaybını öngördü. |
| **26909313 (2015, Mol Metab)** | GLP-1/insülin ayrışması | GLP-1 duyarlılığı korundu, insulin dirençli. |
| **36056618 (2023, Hum Brain Mapp)** | Aç/tok hipotalamik FC | BMI'ye göre zıt PFC yanıtı. |

Sonuç: farklı kaynak **53 → 56**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7de231cffeZ20CNbkaFktIOE) EPMC core taraması; üç PMID yeniden doğrulandı. Derleme/protokol/EEG/yedek adaylar elendi.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (tek-değişken null'ları), Ö3 TUTTU, Ö4 TUTTU (insan CNS).

## 6. Dürüst kısıt
Korelasyonel FC nedensellik kurmaz; GLP-1 ölçümü deneysel bağlamdadır, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA446 | VA447 |
|---|---|---|
| Kenar | 3644 | **3655** (+11) |
| Düğüm | 1320 | **1323** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
280 uygulamanın ardından rule 7, gıda-cue fMRI'i 'tek bölge sinyali' anlatısından çıkarıyor: inkretin ve frontal kontrol ancak birlikte anlamlı, obezitede GLP-1 duyarlılığı korunurken insulin sinyali kayboluyor ve açlık durumu bağlantıyı BMI'ye göre ters çeviriyor.

## 9. VA44 → VA447 zinciri
VA44–VA446 → **VA447: fMRI_food_cue 53→56 kaynağa çıkarıldı; 53-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va447_fmri_food_cue_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
