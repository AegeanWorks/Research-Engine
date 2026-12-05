# VA638 — fMRI_food_cue kaynakça çeşitlendi (329. tur); matris v574

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-44 alt-ajan raporu yeniden doğrulandı; kısa/uzun dönem ve glukoz null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA637-kanonik-v562.csv'den sıfırdan hesaplandı. fMRI_food_cue 89-kaynak katmanındaydı. K13: scratch/k13-va638.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **25279500 (2014, JCEM)** | Metreleptin | İştah ve hipotalamus değişti. |
| **33084195 (2021, Addict Biol)** | İstirahat aktivitesi | İpucu yanıtını öngördü. |
| **30983543 (2021, Nutr Neurosci)** | Glukoz yükü | İştah **null**. |

Sonuç: farklı kaynak **89 → 92**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd635a1ceffec7aLVJxf3jsAcl) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **leptin/hipotalamus**, bir **RS_fMRI** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Küçük kohortlar ve kısa süreli ilaç deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA637 | VA638 |
|---|---|---|
| Kenar | 6085 | **6099** (+14) |
| Düğüm | 1893 | **1896** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
472 uygulamanın ardından rule 7, gıda-cue fMRI'i 'tek yönlü leptinden doygunluk' anlatısından çıkarıyor: leptin kısa ve uzun vadede zıt etki yapıyor, istirahat sinyali sonraki ipucu yanıtını taşıyor ve bağırsak glukozu iştahı değiştirmiyor.

## 9. VA44 → VA638 zinciri
VA44–VA637 → **VA638: fMRI_food_cue kaynağa çıkarıldı; 89-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va638.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
