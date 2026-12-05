# VA559 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (247. tur); matris v495

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-31 alt-ajan raporu yeniden doğrulandı; üç birincil null korundu, fruktoz iddiası genişletilmedi.

## 1. Denetim ve hedef seçimi
Denetim VA558-kanonik-v483.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 75-kaynak katmanındaydı. K13: scratch/k13-va559.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28911152 (2017, JCEM)** | Hipotalamik MRS | Taşıma **değişmedi**. |
| **31468650 (2019, NMR Biomed)** | Laktat | Etki yalnız öglisemide. |
| **21464446 (2011, Diabetes)** | 13C-MRS | Akış **değişmedi**. |

Sonuç: farklı kaynak **75 → 78**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6c2d393ffeM0tyL1fGQOwTYo) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** köprüsü yalnızca 28911152'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (üç null), Ö3 TUTTU, Ö4 TUTTU (insan; bir kayıt hipotalamus+MRS).

## 6. Dürüst kısıt
Fruktoz özgül beyin MRS birinciliği bulunamadı; bu üç kayıt glukoz/laktat ölçer. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA558 | VA559 |
|---|---|---|
| Kenar | 5146 | **5154** (+8) |
| Düğüm | 1656 | **1659** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
393 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'da en yakın yaklaşımı gösteriyor: insan+hipotalamus+MRS üçlüsü 28911152'de bir araya geliyor ama sonuç null ve fruktoz hiç ölçülmüyor — beşli açık korunuyor.

## 9. VA44 → VA559 zinciri
VA44–VA558 → **VA559: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 75-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va559.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
