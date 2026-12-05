# VA571 — hipotalamik_gliosis kaynakça çeşitlendi (259. tur); matris v507

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-33 alt-ajan raporu yeniden doğrulandı; laktasyon null'u ve cinsiyet karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA570-kanonik-v495.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 78-kaynak katmanındaydı. K13: scratch/k13-va571.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37084897 (2023, Chemosphere)** | Prenatal benzen | Mikrogliosis, laktasyon **null**. |
| **37759441 (2023, Cells)** | CAR KO | Dişi koruma **kalktı**, astrositoz arttı. |
| **40708775 (2025, Food Sci Nutr)** | Formononetin | Iba1 ve GFAP azaldı. |

Sonuç: farklı kaynak **78 → 81**; 21 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b0ce65ffeMYNHr60l4jBUBC) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **mikroglia/iltihap**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Benzene ve bitki bileşiği deneyseldir, öneri değil; karaciğer iltihabı hipotalamus kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA570 | VA571 |
|---|---|---|
| Kenar | 5294 | **5315** (+21) |
| Düğüm | 1692 | **1695** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
405 uygulamanın ardından rule 7, hipotalamik gliosis'i 'obeziteye özgü hasar' anlatısından çıkarıyor: prenatal toksik maruziyet programlıyor, CAR geni cinsiyete göre koruyor ve bitki bileşiği glial işaretleri düşürüyor.

## 9. VA44 → VA571 zinciri
VA44–VA570 → **VA571: hipotalamik_gliosis kaynağa çıkarıldı; 78-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va571.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
