# VA481 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (170. tur); matris v417

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-18 alt-ajan raporu yeniden doğrulandı; fruktoz-özgülük sınırı korundu.

## 1. Denetim ve hedef seçimi
Denetim VA480-kanonik-v405.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 60-kaynak katmanındaydı. K13: scratch/k13-va481.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23423963 (2014, Magn Reson Med)** | 7T hipotalamik GABA | GABA glukozla birlikte azaldı. |
| **30301962 (2019, Int J Obes)** | HFD fare hipotalamus | MRS glukozu artırdı. |
| **37869511 (2023, Front Neurosci)** | T1D + albüminüri | Laktat yanıtı azaldı. |

Sonuç: farklı kaynak **60 → 63**; 14 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd772e54cffe4Ougi70h7xA7Kx) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **hipotalamus**, bir **CBF**, bir **PET_beyin_metabolizma** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
MRS sinyali fruktoz kanıtı değildir; deneysel klamp/diyet öneri değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA480 | VA481 |
|---|---|---|
| Kenar | 4121 | **4135** (+14) |
| Düğüm | 1422 | **1425** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
314 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'u büyütmeye devam ediyor ama fruktoz iddiasını genişletmiyor: GABA, hipotalamik glukoz ve laktat ölçülüyor.

## 9. VA44 → VA481 zinciri
VA44–VA480 → **VA481: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 60-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va481.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
