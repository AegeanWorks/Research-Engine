# VA473 — fMRI_food_cue kaynakça çeşitlendi (162. tur); matris v409

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-17 alt-ajan raporu yeniden doğrulandı; ters-yön ve yeme null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA472-kanonik-v397.csv'den sıfırdan hesaplandı. fMRI_food_cue katmanındaydı (son doğrudan VA447). K13: scratch/k13-va473.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28017966 (2017, Int J Obes)** | Obezite + prediyabet | Ödül yanıtı **azaldı**. |
| **35475232 (2021, J Obes Chronic Dis)** | RYGB vs diyet | Öngörü işareti tedaviye göre ters. |
| **28655900 (2017, Sci Rep)** | İntranasal oksitosin | Hipotalamik BOLD düştü, yeme aynı. |

Sonuç: farklı kaynak **58 → 61**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd78947d8ffe65MxeH2R2JcPLg) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (ters-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Korelasyonel FC ve kesitsel tasarım nedensellik kurmaz; oksitosin deneyseldir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA472 | VA473 |
|---|---|---|
| Kenar | 4012 | **4023** (+11) |
| Düğüm | 1398 | **1401** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
306 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede yüksek ödül yanıtı' anlatısından çıkarıyor: prediyabet yanıtı baskılıyor, aynı sinyal farklı müdahalelerde zıt sonuç öngörüyor ve oksitosin hipotalamusu yeme değiştirmeden baskılıyor.

## 9. VA44 → VA473 zinciri
VA44–VA472 → **VA473: fMRI_food_cue kaynağa çıkarıldı; 58-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va473.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
