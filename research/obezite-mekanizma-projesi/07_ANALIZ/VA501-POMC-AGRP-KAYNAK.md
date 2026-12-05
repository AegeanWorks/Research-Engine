# VA501 — POMC-AgRP kaynakça çeşitlendi (190. tur); matris v437

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-21 alt-ajan raporu yeniden doğrulandı; safra asidi karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA500-kanonik-v425.csv'den sıfırdan hesaplandı. POMC-AgRP 64-kaynak katmanındaydı. K13: scratch/k13-va501.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41702397 (2026, Neuron)** | Otp gelişimsel program | POMC/AgRP kaderi değişti. |
| **41912889 (2026, CMLS)** | TonEBP | Leptin duyarlılığı arttı. |
| **41265140 (2026, Poult Sci)** | Safra asitleri | Yeme zıt yönde değişti. |

Sonuç: farklı kaynak **64 → 67**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd74f647cffe3ZDxGza2EuUUEx) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/iştah**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/civciv).

## 6. Dürüst kısıt
Gelişimsel KO ve safra asitleri deneyseldir, öneri değil; mRNA merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA500 | VA501 |
|---|---|---|
| Kenar | 4417 | **4434** (+17) |
| Düğüm | 1482 | **1485** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
334 uygulamanın ardından rule 7, POMC-AgRP'yi 'sabit yetişkin devresi' anlatısından çıkarıyor: gelişimsel kader obeziteyi programlıyor, TonEBP leptini baskılıyor ve safra asitleri aynı devrede zıt yeme yanıtları veriyor.

## 9. VA44 → VA501 zinciri
VA44–VA500 → **VA501: POMC-AgRP kaynağa çıkarıldı; 64-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va501.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
