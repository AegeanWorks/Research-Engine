# VA467 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (156. tur); matris v403

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-16 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA466-kanonik-v391.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ katmanındaydı (son doğrudan VA451). K13: scratch/k13-va467.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35995971 (2023, Neuropsychopharmacology)** | Keton + 7T MRS | GABA/glutamat düştü; glukoz kolu null. |
| **34484102 (2021, Front Neurol)** | T1D klamp + hipotalamus MRS | Beyin glukozu düştü, fruktoz yok. |
| **37727922 (2023, Yonsei Med J)** | T2DM fare + hiperpolarize MRS | Agmatin laktatı artırdı. |

Sonuç: farklı kaynak **57 → 60**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd798d417ffeG6tIozU6uDo6XJ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **PET_beyin_metabolizma**, bir **hipotalamus**, bir **CBF** köprüsü; fruktoz ölçülmedi.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU, Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Keton/agmatin deneyseldir, öneri değil; glutamat/laktat fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA466 | VA467 |
|---|---|---|
| Kenar | 3928 | **3943** (+15) |
| Düğüm | 1380 | **1383** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
300 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama fruktoz iddiasını genişletmiyor.

## 9. VA44 → VA467 zinciri
VA44–VA466 → **VA467: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 57-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va467.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
