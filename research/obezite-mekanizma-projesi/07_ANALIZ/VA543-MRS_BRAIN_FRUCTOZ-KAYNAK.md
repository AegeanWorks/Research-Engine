# VA543 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (232. tur); matris v479

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-28 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA542-kanonik-v467.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 72-kaynak katmanındaydı. K13: scratch/k13-va543.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38983812 (2024, World J Diabetes)** | T2DM + 1H-MRS | Nörotransmitter HbA1c'yi izledi. |
| **42042926 (2026, Metabolites)** | Wolfram | Glu/Glx/TNAA azaldı. |
| **41957664 (2026, J Neuroinflammation)** | MIND diyeti | İltihap DLPFC'ye bağlandı. |

Sonuç: farklı kaynak **72 → 75**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6e1a8c7ffeKLwA5S8HzzSGB9) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen PET/CBF/fruktoz köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (fruktoz null'u), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Hiçbir kayıt fruktoz ölçmedi; MRS sinyali glukoz/glutamat yansımasıdır, fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA542 | VA543 |
|---|---|---|
| Kenar | 4964 | **4973** (+9) |
| Düğüm | 1608 | **1611** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
376 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama adı yanıltıcı kalıyor: üç insan kohortunda da sinyal HbA1c, nörodejenerasyon ve diyet-iltihap eksenini izliyor, fruktoz hiç ölçülmüyor.

## 9. VA44 → VA543 zinciri
VA44–VA542 → **VA543: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 72-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va543.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
