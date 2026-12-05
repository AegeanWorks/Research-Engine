# VA512 — mikroglia kaynakça çeşitlendi (201. tur); matris v448

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-23 alt-ajan raporu yeniden doğrulandı; koruyucu karşı-yön ve glukoz null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA511-kanonik-v436.csv'den sıfırdan hesaplandı. mikroglia 66-kaynak katmanındaydı. K13: scratch/k13-va512.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36318114 (2023, Diabetes)** | Mikroglia EP4 KO | Kilo azaldı, glukoz **aynı**. |
| **38250049 (2024, Theranostics)** | PKCδ hedefi | Karaciğer yağı düzeldi. |
| **37582706 (2023, Mol Med)** | Mikroglia Sirt6 | Leptin direnci arttı. |

Sonuç: farklı kaynak **67 → 70**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd734aa35ffeshuxD4t4zVhETm) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/iltihap**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Koşullu KO ve ilaç deneyseldir, öneri değil; insan scRNA korelasyonu nedensel değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA511 | VA512 |
|---|---|---|
| Kenar | 4568 | **4585** (+17) |
| Düğüm | 1515 | **1518** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
345 uygulamanın ardından rule 7, mikroglia'yı 'obezitede zararlı iltihap hücresi' anlatısından çıkarıyor: fagositozu kaybetmek koruyor, hipotalamik hedef karaciğer yağını iyileştiriyor ve Sirt6 leptini koruyor.

## 9. VA44 → VA512 zinciri
VA44–VA511 → **VA512: mikroglia kaynağa çıkarıldı; 66-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va512.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
