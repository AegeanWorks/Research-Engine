# VA524 — fNIRS kaynakça çeşitlendi (213. tur); matris v460

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-25 alt-ajan raporu yeniden doğrulandı; görevlere göre zıt yönler ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA523-kanonik-v448.csv'den sıfırdan hesaplandı. fNIRS 68-kaynak katmanındaydı. K13: scratch/k13-va524.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **39095724 (2024, BMC Public Health)** | Uzun oturma | Oksijenasyon düştü, mola korudu. |
| **39378277 (2024, Brain Behav)** | T2DM + depresyon | Aktivasyon azaldı. |
| **40639729 (2025, Brain Res)** | BDNF | Göreve göre zıt yön. |

Sonuç: farklı kaynak **68 → 71**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7194713ffeVheOnWVxYdT9y4) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**CBF** kısmi köprüsü yalnızca 39095724'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan PFC).

## 6. Dürüst kısıt
Egzersiz molaları deneyseldir, öneri değil; Oxy-Hb doğrudan akım ölçümü değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA523 | VA524 |
|---|---|---|
| Kenar | 4726 | **4734** (+8) |
| Düğüm | 1551 | **1554** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
357 uygulamanın ardından rule 7, fNIRS'i 'yüksek aktivasyon iyi' anlatısından çıkarıyor: oturma sinyali düşürüyor, metabolik-depresif komorbidite düşük aktivasyonla geliyor ve BDNF aynı sinyali görev tipine göre zıt yönde izliyor.

## 9. VA44 → VA524 zinciri
VA44–VA523 → **VA524: fNIRS kaynağa çıkarıldı; 68-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va524.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
