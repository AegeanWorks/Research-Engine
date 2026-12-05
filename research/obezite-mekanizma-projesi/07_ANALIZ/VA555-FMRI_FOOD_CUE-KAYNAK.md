# VA555 — fMRI_food_cue kaynakça çeşitlendi (242. tur); matris v491

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-30 alt-ajan raporu yeniden doğrulandı; tokluk baskısının kaybı ve biyomarker null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA554-kanonik-v479.csv'den sıfırdan hesaplandı. fMRI_food_cue 74-kaynak katmanındaydı. K13: scratch/k13-va555.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26613332 (2015, Horm Mol Biol Clin Investig)** | PCOS IR | Glukoz baskısı **kalktı**. |
| **22647305 (2012, Obes Facts)** | Kraniyofaringeoma | Yemek sonrası aktivite arttı. |
| **41344620 (2026, Neuroscience)** | Yeme bağımlılığı | Non-core gıdada etki, kan **null**. |

Sonuç: farklı kaynak **74 → 77**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6ccf4abffex89wGbMLfK7R1a) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus**, bir **leptin** kısmi köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Küçük kohortlar ve kesitsel tasarım nedensellik kurmaz; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA554 | VA555 |
|---|---|---|
| Kenar | 5099 | **5112** (+13) |
| Düğüm | 1644 | **1647** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
389 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede artan ödül yanıtı' anlatısından çıkarıyor: insülin direnci glukozun baskılayıcı etkisini siliyor, hipotalamik hasarda tokken yanıt artıyor ve yeme bağımlılığında etki yüksek kalorili değil çekirdek dışı gıdalarda görülüyor.

## 9. VA44 → VA555 zinciri
VA44–VA554 → **VA555: fMRI_food_cue kaynağa çıkarıldı; 74-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va555.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
