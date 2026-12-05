# VA604 — fMRI_food_cue kaynakça çeşitlendi (291. tur); matris v540

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-38 alt-ajan raporu yeniden doğrulandı; üç karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA603-kanonik-v528.csv'den sıfırdan hesaplandı. fMRI_food_cue 83-kaynak katmanındaydı. K13: scratch/k13-va604.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **23307469 (2014, Hum Brain Mapp)** | Glukoz yükleme | Obezde yanıt **azaldı**. |
| **26385462 (2015, Diabetologia)** | GLP-1 antagonist | Yemek sonrası baskı **engellendi**. |
| **23867619 (2013, JCI)** | FTO risk aleli | Yanıt zayıfladı, iştah **baskılanmadı**. |

Sonuç: farklı kaynak **83 → 86**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd67d18dfffe05CMs9ursf31fm) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel/genetik ilişkiler nedensellik kurmaz; fruktoz ve leptin ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA603 | VA604 |
|---|---|---|
| Kenar | 5687 | **5697** (+10) |
| Düğüm | 1791 | **1794** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
438 uygulamanın ardından rule 7, gıda-cue fMRI'i 'obezitede hipotalamus susar' anlatısından çıkarıyor: hipotalamik sinyal glukozu izliyor, GLP-1 yemek sonrası baskıyı kuruyor ve FTO riski iştah düşüşünü zayıflatıyor.

## 9. VA44 → VA604 zinciri
VA44–VA603 → **VA604: fMRI_food_cue kaynağa çıkarıldı; 83-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va604.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
