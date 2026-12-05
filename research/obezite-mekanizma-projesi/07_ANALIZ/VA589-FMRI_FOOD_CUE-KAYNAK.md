# VA589 — fMRI_food_cue kaynakça çeşitlendi (275. tur); matris v525

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-36 alt-ajan raporu yeniden doğrulandı; glukoz, leptin ve cerrahi karşı-yönleri ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA588-kanonik-v513.csv'den sıfırdan hesaplandı. fMRI_food_cue 80-kaynak katmanındaydı. K13: scratch/k13-va589.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **21926468 (2011, JCI)** | Glukoz klamp | Obezitede mPFC yanıtı **yok**. |
| **18568078 (2008, JCI)** | Leptin | Kilo kaybı değişimi tersledi. |
| **21169809 (2011, Ann Surg)** | RYGB | Ödül yanıtı azaldı. |

Sonuç: farklı kaynak **80 → 83**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69135d0ffeXYXjJhbvJyWpLw) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **iştah**, bir **leptin/hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Klamp ve cerrahi deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA588 | VA589 |
|---|---|---|
| Kenar | 5513 | **5524** (+11) |
| Düğüm | 1746 | **1749** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
423 uygulamanın ardından rule 7, gıda-cue fMRI'i 'tek yönlü iştah sinyali' anlatısından çıkarıyor: glukozun baskılayıcı etkisi obezitede kayboluyor, leptin zayıflama sonrası devreyi geri çeviriyor ve cerrahi ödül yanıtını azaltıyor.

## 9. VA44 → VA589 zinciri
VA44–VA588 → **VA589: fMRI_food_cue kaynağa çıkarıldı; 80-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va589.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
