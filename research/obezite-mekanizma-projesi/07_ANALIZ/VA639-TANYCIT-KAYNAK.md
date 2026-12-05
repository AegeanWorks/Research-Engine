# VA639 — tanycit kaynakça çeşitlendi (330. tur); matris v575

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-44 alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu, glukoz köprüsü eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA638-kanonik-v563.csv'den sıfırdan hesaplandı. tanycit 89-kaynak katmanındaydı. K13: scratch/k13-va639.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **32446877 (2020, Mol Metab)** | NFkB | Anoreksi kurtarıldı, ateş **aynı**. |
| **29024103 (2017, J Neuroendocrinol)** | IL6R | Merkezi yol etkili, çevresel **null**. |
| **27677351 (2016, Sci Rep)** | MCT1 KD | Yeme ve kilo **arttı**. |

Sonuç: farklı kaynak **89 → 92**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6356e39ffeYqwG994MxKbs5p) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, bir **BBB/astrosit**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Genetik ve viral müdahale deneyseldir, öneri değil; mek:glukoz grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA638 | VA639 |
|---|---|---|
| Kenar | 6099 | **6117** (+18) |
| Düğüm | 1896 | **1899** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
473 uygulamanın ardından rule 7, tanycit'i 'sadece leptin geçidi' anlatısından çıkarıyor: iltihap iştahı bariyer üzerinden kapatıyor, IL6 ve leptin üçüncü ventrikülde aynı noktada sinyal veriyor ve laktat taşıyıcısı kaybı yemeyi artırıyor.

## 9. VA44 → VA639 zinciri
VA44–VA638 → **VA639: tanycit kaynağa çıkarıldı; 89-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va639.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
