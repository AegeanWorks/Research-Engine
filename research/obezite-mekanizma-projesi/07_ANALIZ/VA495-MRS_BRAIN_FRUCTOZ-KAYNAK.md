# VA495 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (184. tur); matris v431

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-20 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA494-kanonik-v419.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 63-kaynak katmanındaydı. K13: scratch/k13-va495.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **35075185 (2022, Sci Rep)** | MAFLD + talamus MRS | Metabolit arttı, hacim azaldı. |
| **39995103 (2025, BJPsych Open)** | Ketojenik diyet | Glutamat-glutamin düştü. |
| **42270051 (2026, J Nutr Biochem)** | T2DM + probiyotik | Hipokampal metabolit düzeldi. |

Sonuç: farklı kaynak **63 → 66**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd76272f4ffeJFeYMugtWXs3GI) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen PET/CBF/fruktoz köprüsü **yok**; bu kayıtlar yalnızca fruktoz boşluğunu gösteriyor.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan/sıçan).

## 6. Dürüst kısıt
Ketojenik diyet ve probiyotik deneyseldir, öneri değil; metabolit sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA494 | VA495 |
|---|---|---|
| Kenar | 4337 | **4348** (+11) |
| Düğüm | 1464 | **1467** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
328 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama fruktoz iddiasını genişletmiyor: metabolit yükselmesi hacim kaybıyla, keton amino asit düşüşüyle ve probiyotik hipokampal düzeltmeyle birlikte görülüyor.

## 9. VA44 → VA495 zinciri
VA44–VA494 → **VA495: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 63-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va495.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
