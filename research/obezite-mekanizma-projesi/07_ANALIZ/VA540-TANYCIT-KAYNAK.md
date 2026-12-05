# VA540 — tanycit kaynakça çeşitlendi (229. tur); matris v476

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-28 alt-ajan raporu yeniden doğrulandı; MCT4 karşı-yönü ve salınım çıkarımı ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA539-kanonik-v464.csv'den sıfırdan hesaplandı. tanycit 71-kaynak katmanındaydı. K13: scratch/k13-va540.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31620093 (2019, Front Endocrinol)** | DAGLα | Glukoz arttı, ARC pepitidi değişti. |
| **31578706 (2020, Mol Neurobiol)** | MCT4 KD | Yeme **azaldı**, ikili KD artırdı. |
| **38538787 (2024, Nature)** | Isı + VEGFA | Agrp eşiği yükseldi. |

Sonuç: farklı kaynak **71 → 74**; 21 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6e27416ffenOLLc6PgSwYdT8) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **POMC-AgRP**, iki **iştah**, bir **BBB** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare).

## 6. Dürüst kısıt
shRNA ve genetik KD deneyseldir, öneri değil; 2-AG ve VEGFA salınımı doğrudan ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA539 | VA540 |
|---|---|---|
| Kenar | 4913 | **4934** (+21) |
| Düğüm | 1599 | **1602** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
373 uygulamanın ardından rule 7, tanycit'i 'kan-beyin bariyeri taşıyıcısı' anlatısından çıkarıyor: glukoz endokannabinoid sentezini sürüyor, MCT4 kaybı yemeyi MCT1'in tersine azaltıyor ve ısı devresi tanycit VEGFA'sıyla Agrp nöronlarını baskılıyor.

## 9. VA44 → VA540 zinciri
VA44–VA539 → **VA540: tanycit kaynağa çıkarıldı; 71-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va540.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
