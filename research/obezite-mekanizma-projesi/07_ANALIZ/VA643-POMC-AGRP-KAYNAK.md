# VA643 — POMC-AgRP kaynakça çeşitlendi (334. tur); matris v579

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-45 alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA642-kanonik-v567.csv'den sıfırdan hesaplandı. POMC-AgRP 90-kaynak katmanındaydı. K13: scratch/k13-va643.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39180950 (2024, Neuropeptides)** | AgRP Xbp1s | Obezite geri döndü, leptin düzeldi. |
| **40296822 (2025, Endocrinology)** | POMC NPAS4 KO | Yeme azaldı, kilo düştü. |
| **41850420 (2026, Metabolism)** | AgRP lezyon | Obezitede **etkisiz**, ısı kritik. |

Sonuç: farklı kaynak **90 → 93**; 15 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd54606f7ffe6cMrS0JIdja8VG) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus**, bir **leptin**, iki **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Genetik ve lezyon deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA642 | VA643 |
|---|---|---|
| Kenar | 6146 | **6161** (+15) |
| Düğüm | 1908 | **1911** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
477 uygulamanın ardından rule 7, POMC-AgRP'yi 'daha fazla POMC daha zayıf' anlatısından çıkarıyor: AgRP'de stres transkripsiyon faktörü koruyor, POMC'nin kaybı yemeyi azaltıyor ve AgRP yokluğu obeziteyi değiştirmiyor.

## 9. VA44 → VA643 zinciri
VA44–VA642 → **VA643: POMC-AgRP kaynağa çıkarıldı; 90-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va643.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
