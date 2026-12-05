# VA528 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (217. tur); matris v464

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-26 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA527-kanonik-v452.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 69-kaynak katmanındaydı. K13: scratch/k13-va528.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37965761 (2024, J Neurochem)** | T2D + 1H-MRS | Beyin metabolitleri arttı. |
| **39012255 (2024, Radiology)** | Alzheimer DMI | Glx/Glc oranı azaldı. |
| **41371621 (2026, NMR Biomed)** | Rat DMI | 13C ile uyumlu akış. |

Sonuç: farklı kaynak **69 → 72**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd70cf58fffeWA692W2fYvkcly) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**PET_beyin_metabolizma** köprüsü yalnızca 39012255'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
DMI ve MRS deneyseldir, öneri değil; glukoz sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA527 | VA528 |
|---|---|---|
| Kenar | 4765 | **4776** (+11) |
| Düğüm | 1563 | **1566** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
361 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama fruktoz iddiasını genişletmiyor: T2D metabolit artışı, Alzheimer düşük oksidasyon ve rat validasyonu aynı boşluğu gösteriyor.

## 9. VA44 → VA528 zinciri
VA44–VA527 → **VA528: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 69-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va528.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
