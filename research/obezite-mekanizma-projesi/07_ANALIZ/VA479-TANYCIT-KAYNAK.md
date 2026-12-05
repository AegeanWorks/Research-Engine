# VA479 — tanycit kaynakça çeşitlendi (168. tur); matris v415

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-18 alt-ajan raporu yeniden doğrulandı; fruktoz/leptin ve BAT null'ları ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA478-kanonik-v403.csv'den sıfırdan hesaplandı. tanycit en düşük katmandaydı (59 kaynak). K13: scratch/k13-va479.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28205335 (2017, Glia)** | Tat reseptörü + glukoz | Tas1r2 KO'da kısmi yanıt kaldı. |
| **36417883 (2022, Cell Rep)** | GLP-1 girişi + glisemi | Yüksek kalori engel oldu. |
| **39174821 (2024, Sci Rep)** | β-tanycit DCL KO | Obezite azaldı, BAT termogenezi **yok**. |

Sonuç: farklı kaynak **59 → 62**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7735ed6ffey6Xfaf366r8j66) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, bir **BBB**, bir **CVO** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null'lar), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/insan).

## 6. Dürüst kısıt
Tat ligandları ve genetik KO deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA478 | VA479 |
|---|---|---|
| Kenar | 4089 | **4106** (+17) |
| Düğüm | 1416 | **1419** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
312 uygulamanın ardından rule 7, tanycit'i 'leptin taşıyıcısı' anlatısından çıkarıyor: glukoz algısı kısmen tat reseptörüne bağlı, glisemi ilaç girişini yönetiyor ve DCL kaybı kiloyu BAT olmadan etkiliyor.

## 9. VA44 → VA479 zinciri
VA44–VA478 → **VA479: tanycit kaynağa çıkarıldı; 59-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va479.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
