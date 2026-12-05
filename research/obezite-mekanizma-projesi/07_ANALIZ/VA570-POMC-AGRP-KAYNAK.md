# VA570 — POMC-AgRP kaynakça çeşitlendi (258. tur); matris v506

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-33 alt-ajan raporu yeniden doğrulandı; uzun-dönem null ve obezite-içi ilişki null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA569-kanonik-v494.csv'den sıfırdan hesaplandı. POMC-AgRP 78-kaynak katmanındaydı. K13: scratch/k13-va570.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **38378998 (2024, Nat Metab)** | Karşılıklı devre | Yeme arttı, metabolizma **ayrıştı**. |
| **40071489 (2025, Acta Physiol)** | Fam163a | Kısa yeme arttı, uzun **null**. |
| **41791764 (2026, J Neuroendocrinol)** | İnsan CSF | POMC BMI ile **obezite dışında** ilişkili. |

Sonuç: farklı kaynak **78 → 81**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b0e72cffeer97gn3poOw0Ot) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/iştah**, iki **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Chemogenetik ve kesitsel CSF deneyseldir/gözlemseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA569 | VA570 |
|---|---|---|
| Kenar | 5277 | **5294** (+17) |
| Düğüm | 1689 | **1692** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
404 uygulamanın ardından rule 7, POMC-AgRP'yi 'iki nöronun toplamı iştahı belirler' anlatısından çıkarıyor: karşılıklı aktivite yemeyi toplayarak artırırken metabolizmayı farklı yönetiyor, Fam163a kaybı etkisi uzun vadede sönümleniyor ve insan CSF POMC'si obezite içinde BMI'yi izlemiyor.

## 9. VA44 → VA570 zinciri
VA44–VA569 → **VA570: POMC-AgRP kaynağa çıkarıldı; 78-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va570.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
