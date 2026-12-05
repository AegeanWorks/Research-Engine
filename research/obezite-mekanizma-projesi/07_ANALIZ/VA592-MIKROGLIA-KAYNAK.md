# VA592 — mikroglia kaynakça çeşitlendi (280. tur); matris v528

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-36 alt-ajan raporu yeniden doğrulandı; tokluk sinyali kaybı ve cinsiyet null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA591-kanonik-v516.csv'den sıfırdan hesaplandı. mikroglia 81-kaynak katmanındaydı (ilk doğrudan tur). K13: scratch/k13-va592.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **43085352 (2026, Cell Rep)** | CD47 | Kurtarma, yeme baskısı altında çalıştı. |
| **43009129 (2026, Metabolism)** | Migrazom | Hasar dislipidemiden **önce**. |
| **42884680 (2026, Nutrients)** | Ergen HFD | Dişi etki, erkek **null**. |

Sonuç: farklı kaynak **82 → 85**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd690ddccffe9o4LxH1obDpu51) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **iltihap**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/cinsiyet null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
KO ve genetik müdahale deneyseldir, öneri değil; dolaşımdaki leptin merkezi kanıt değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA591 | VA592 |
|---|---|---|
| Kenar | 5540 | **5552** (+12) |
| Düğüm | 1755 | **1758** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
426 uygulamanın ardından rule 7, mikroglia'yı 'iltihap sonucu' anlatısından çıkarıyor: nöronal CD47 kaybı yeme baskısını tetikliyor, migrazomlar dislipidemiden önce hasar veriyor ve ergenlikte dişi mikroglia androjene erkekten farklı yanıt veriyor.

## 9. VA44 → VA592 zinciri
VA44–VA591 → **VA592: mikroglia kaynağa çıkarıldı; 81-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va592.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
