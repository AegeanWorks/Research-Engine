# VA534 — CB1 kaynakça çeşitlendi (223. tur); matris v470

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-27 alt-ajan raporu yeniden doğrulandı; reseptör null'u ve tokluk karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA533-kanonik-v458.csv'den sıfırdan hesaplandı. CB1 71-kaynak katmanındaydı. K13: scratch/k13-va534.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31281260 (2019, Front Physiol)** | Bağırsak CB1 | CCK tokluğunu baskıladı. |
| **29035280 (2017, JCI)** | Adiposit CB1 KO | Obezite direnci arttı. |
| **33763720 (2021, Eur J Nutr)** | Akdeniz diyeti | AEA azaldı, reseptör **ölçülmedi**. |

Sonuç: farklı kaynak **71 → 74**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6f07d04ffety00UkOGpekCr5) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **bagirsak_beyin_ekseni**, bir **iştah** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Antagonist ve diyet deneyseldir, öneri değil; dolaşımdaki endokannabinoid reseptör kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA533 | VA534 |
|---|---|---|
| Kenar | 4844 | **4857** (+13) |
| Düğüm | 1581 | **1584** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
367 uygulamanın ardından rule 7, CB1'i 'merkezi iştah reseptörü' anlatısından çıkarıyor: bağırsakta tokluk sinyalini baskılıyor, yağ hücresinde obeziteyi yönetiyor ve insan diyetinde reseptör hiç ölçülmeden endokannabinoid tonu değişiyor.

## 9. VA44 → VA534 zinciri
VA44–VA533 → **VA534: CB1 kaynağa çıkarıldı; 71-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va534.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
