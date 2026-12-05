# VA576 — fMRI_food_cue kaynakça çeşitlendi (264. tur); matris v512

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-34 alt-ajan raporu yeniden doğrulandı; ilaç ve cerrahi karşı-yönleri ile toplu null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA575-kanonik-v500.csv'den sıfırdan hesaplandı. fMRI_food_cue 77-kaynak katmanındaydı. K13: scratch/k13-va576.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40555748 (2025, Nat Med)** | Tirzepatide | İştah azaldı, toplu BOLD **null**. |
| **35134184 (2022, JCEM)** | Dapagliflozin/Exenatide | Putamen zıt yönlerde. |
| **34158363 (2021, Diabetes Care)** | Diyet vs RYGB | Ödül yanıtı ayrıştı. |

Sonuç: farklı kaynak **77 → 80**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6a4fe7fffeBYdSTBnY8Tc1Ry) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus/RS_fMRI** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
İlaç ve cerrahi deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA575 | VA576 |
|---|---|---|
| Kenar | 5366 | **5377** (+11) |
| Düğüm | 1707 | **1710** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
411 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede yüksek ödül yanıtı' anlatısından çıkarıyor: iştah düşerken toplu sinyal değişmiyor, iki ilaç putameni zıt sürüyor ve diyetle cerrahi aynı kilo kaybına rağmen farklı devreler bırakıyor.

## 9. VA44 → VA576 zinciri
VA44–VA575 → **VA576: fMRI_food_cue kaynağa çıkarıldı; 77-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va576.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
