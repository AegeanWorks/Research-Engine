# VA642 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (333. tur); matris v578

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-45 alt-ajan raporu yeniden doğrulandı; fruktoz özgül beyin MRS bulunmadığı açıkça kaydedildi.

## 1. Denetim ve hedef seçimi
Denetim VA641-kanonik-v566.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 90-kaynak katmanındaydı. K13: scratch/k13-va642.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36359767 (2022, Cells)** | Empagliflozin | Ketozis, glutamat **azaldı**. |
| **23298837 (2013, JCI)** | T1D hipoglisemi | TCA akışı **arttı**. |
| **42749864 (2026, Mol Neurobiol)** | Anne fruktozu | Hipotalamik mitokondri bozuldu, MRS **yok**. |

Sonuç: farklı kaynak **90 → 93**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd5462eaeffe4bv7jOg15bUvAN) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz** köprüsü yalnızca 42749864'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Hiçbir kayıt fruktozu beyin MRS ile ölçmedi; 42749864 MRS içermez. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA641 | VA642 |
|---|---|---|
| Kenar | 6136 | **6146** (+10) |
| Düğüm | 1905 | **1908** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
476 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'ın yanıltıcı adını bir kez daha gösteriyor: keton ve glukoz akışı ölçülüyor, fruktozlu kayıtta ise MRS hiç yapılmıyor.

## 9. VA44 → VA642 zinciri
VA44–VA641 → **VA642: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 90-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va642.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
