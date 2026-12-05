# VA505 — FGF21 kaynakça çeşitlendi (194. tur); matris v441

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-22 alt-ajan raporu yeniden doğrulandı;风险 belirtisi ve oreksijenik karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA504-kanonik-v429.csv'den sıfırdan hesaplandı. FGF21 65-kaynak katmanındaydı. K13: scratch/k13-va505.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42292855 (2026, MedComm)** | PKU + FGF21 | AMPK baskı, BAT ısı arttı. |
| **40507869 (2025, IJMS)** | PREVEND kohort | Risk belirtisi, ayarlamada zayıfladı. |
| **37469453 (2023, Vavilov)** | Tatlı-yağlı fare | Oreksijenik yol aktı, fayda erkekte. |

Sonuç: farklı kaynak **65 → 68**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd741073affeEaewHO3q7C04ZS) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **hipotalamus**, bir **AMPK**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/kemirgen).

## 6. Dürüst kısıt
PKU modeli ve FGF21 uygulaması deneyseldir, öneri değil; kohort ilişkisi nedensel değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA504 | VA505 |
|---|---|---|
| Kenar | 4470 | **4483** (+13) |
| Düğüm | 1494 | **1497** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
338 uygulamanın ardından rule 7, FGF21'i 'koruyucu hepatokin' anlatısından çıkarıyor: merkezi etki AMPK'yı baskılayıp ısı üretiyor, kohortta risk belirtisi olabiliyor ve tatlı-yağlı diyette oreksijenik devreleri açıyor.

## 9. VA44 → VA505 zinciri
VA44–VA504 → **VA505: FGF21 kaynağa çıkarıldı; 65-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va505.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
