# VA612 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (300. tur); matris v548

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-40 alt-ajan raporu yeniden doğrulandı; fruktoz ölçülmediği açıkça kaydedildi.

## 1. Denetim ve hedef seçimi
Denetim VA611-kanonik-v536.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 84-kaynak katmanındaydı. K13: scratch/k13-va612.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42929357 (2026, JMRI)** | 7T 1H/13C | Glukoz akışı ölçüldü. |
| **40619573 (2025, NMR Biomed)** | Hiperpolarize | İskemide yakıt sinyali **azaldı**. |
| **42218273 (2026, Neuropsychopharmacol)** | Asetat | Ayıklıkta düştü, ağır içmede arttı. |

Sonuç: farklı kaynak **84 → 87**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd663ce14ffe7zs1Qe5dfaTH2B) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**PET_beyin_metabolizma** köprüsü yalnızca 42929357'de, modalite analojisi olarak.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
Hiçbir kayıt fruktoz ölçmedi; alternatif yakıt sinyalleri fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA611 | VA612 |
|---|---|---|
| Kenar | 5776 | **5787** (+11) |
| Düğüm | 1815 | **1818** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
446 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'un adını bir kez daha sorgulatıyor: glukoz, piruvat/laktat ve asetat izleniyor, fruktoz hiç görünmüyor ve PET köprüsü bile yalnızca yöntem benzerliği.

## 9. VA44 → VA612 zinciri
VA44–VA611 → **VA612: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 84-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va612.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
