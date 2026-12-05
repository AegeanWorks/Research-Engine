# VA553 — KHK kaynakça çeşitlendi (241. tur); matris v489

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-30 alt-ajan raporu yeniden doğrulandı; izoform ve KO karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA552-kanonik-v477.csv'den sıfırdan hesaplandı. KHK 74-kaynak katmanındaydı. K13: scratch/k13-va553.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **37559908 (2023, iScience)** | KHK-C KO | Pankreas kanseri gecikti, diyet şart değil. |
| **39027256 (2024, Acta Pharm Sin B)** | KHK-A | PKM2'yi fosforiladi, KHK-C değil. |
| **31276916 (2019, J Nutr Biochem)** | Böbrek KHK KO | Tuz ve fruktoz etkisi **yok**. |

Sonuç: farklı kaynak **74 → 77**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6cd1de8ffeuSF0q1vXG7jrn3) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan/hücre).

## 6. Dürüst kısıt
KO ve tümör modelleri deneyseldir, öneri değil; kanser dokusu merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA552 | VA553 |
|---|---|---|
| Kenar | 5074 | **5084** (+10) |
| Düğüm | 1638 | **1641** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
387 uygulamanın ardından rule 7, KHK'i 'fruktozun zorunlu ilk adımı' anlatısından çıkarıyor: pankreas KHK-C kaybı diyet fruktozu olmadan da koruyor, kolorektal metastazda KHK-A devreye giriyor ve böbrekte KO fruktozun sodyum etkisini siliyor.

## 9. VA44 → VA553 zinciri
VA44–VA552 → **VA553: KHK kaynağa çıkarıldı; 74-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va553.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
