# VA508 — tanycit kaynakça çeşitlendi (197. tur); matris v444

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-22 alt-ajan raporu yeniden doğrulandı; TRH null'u ve koruyucu karşı-yönler ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA507-kanonik-v432.csv'den sıfırdan hesaplandı. tanycit 65-kaynak katmanındaydı. K13: scratch/k13-va508.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34970803 (2022, J Neuroendocrinol)** | DAGLα KO | TSH arttı, TRH **aynı**. |
| **31469345 (2020, Autophagy)** | TSPO baskı | Lipofaji ve enerji dengesi. |
| **35879461 (2022, Nat Metab)** | Uzun emzirme | FGF21 ile obezite direnci. |

Sonuç: farklı kaynak **65 → 68**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd740116affeB9ipELLL5yPdeN) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, bir **CVO**, bir **BBB** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Genetik KO, ilaç ve emzirme süresi deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA507 | VA508 |
|---|---|---|
| Kenar | 4510 | **4527** (+17) |
| Düğüm | 1503 | **1506** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
341 uygulamanın ardından rule 7, tanycit'i 'leptin geçidi' anlatısından çıkarıyor: tiroid ekseninde fren kaldırıyor, TSPO'yu baskılayınca lipofaji yapıyor ve anne sütü etkisini FGF21 ile hipotalamusa geçişe bağlıyor.

## 9. VA44 → VA508 zinciri
VA44–VA507 → **VA508: tanycit kaynağa çıkarıldı; 65-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va508.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
