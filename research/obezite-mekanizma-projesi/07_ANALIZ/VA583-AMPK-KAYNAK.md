# VA583 — AMPK kaynakça çeşitlendi (271. tur); matris v519

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-35 alt-ajan raporu yeniden doğrulandı; farmakolojik geri-dönüşler ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA582-kanonik-v507.csv'den sıfırdan hesaplandı. AMPK 80-kaynak katmanındaydı. K13: scratch/k13-va583.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42886405 (2026, Mol Biol Rep)** | Sirt3 KO | AICAR **işe yaramadı**. |
| **42271571 (2026, Diabetes Obes Metab)** | LGALS4 | AMPK baskısı etkiyi **sildi**. |
| **39888429 (2025, CMLS)** | Ebastin | MKRN1 destabilize, AMPK arttı. |

Sonuç: farklı kaynak **80 → 83**; 11 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69af12effecbI6IyHZ2CPQt8) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **DNL**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (hücre/fare/insan).

## 6. Dürüst kısıt
İlaçlar ve KO deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA582 | VA583 |
|---|---|---|
| Kenar | 5448 | **5459** (+11) |
| Düğüm | 1728 | **1731** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
417 uygulamanın ardından rule 7, AMPK'i 'yeterli ve her yerde aynı' anlatısından çıkarıyor: dişi adipositte Sirt3 olmadan AICAR çalışmıyor, karaciğerde LGALS4 etkisi AMPK baskısıyla siliniyor ve ebastin AMPK'i fruktozlu MASH'e karşı stabilize ediyor.

## 9. VA44 → VA583 zinciri
VA44–VA582 → **VA583: AMPK kaynağa çıkarıldı; 80-kaynak katmanında 8 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va583.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
