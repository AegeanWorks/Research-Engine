# VA496 — RS_fMRI kaynakça çeşitlendi (185. tur); matris v432

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-20 alt-ajan raporu yeniden doğrulandı; hareket artefaktı karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA495-kanonik-v420.csv'den sıfırdan hesaplandı. RS_fMRI 63-kaynak katmanındaydı. K13: scratch/k13-va496.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41786020 (2026, Neuroscience)** | Binge eating + HRV | Hipotalamik FC zayıf öngörü. |
| **40630882 (2025, Alpha Psychiatry)** | Aralıklı açlık | BMI/glukoz ve amigdala FC değişti. |
| **39225333 (2024, Hum Brain Mapp)** | BMI + solunum | FC sinyali **artefakt**. |

Sonuç: farklı kaynak **63 → 66**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd762331cffed5qbZwimWxk7rW) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Yalnızca 41786020 için **hipotalamus/iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel ve artefakt analizleri nedensellik kurmaz; BMI hareket etkisi nöral kanıt değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA495 | VA496 |
|---|---|---|
| Kenar | 4348 | **4359** (+11) |
| Düğüm | 1467 | **1470** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
329 uygulamanın ardından rule 7, RS_fMRI'i 'nöral bağlantı imzası' anlatısından çıkarıyor: yeme bozukluğu sinyali otonom tonla zayıf bağlanıyor, açlık metabolik iyileşmeyle birlikte amigdala FC'sini değiştiriyor ve BMI'nin görünür etkisi solunum kaynaklı hareket artefaktı olabilir.

## 9. VA44 → VA496 zinciri
VA44–VA495 → **VA496: RS_fMRI kaynağa çıkarıldı; 63-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va496.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
