# VA535 — FGF21 kaynakça çeşitlendi (224. tur); matris v471

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-27 alt-ajan raporu yeniden doğrulandı; glukagon null'u ve zayıflama karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA534-kanonik-v459.csv'den sıfırdan hesaplandı. FGF21 71-kaynak katmanındaydı. K13: scratch/k13-va535.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **36045720 (2022, Open Life Sci)** | β-OHB + FGF21 | HDAC baskısıyla arttı. |
| **38631460 (2024, Metabolism)** | Glukagon | Doğrudan etki **yok**. |
| **38959886 (2024, Cell Rep Med)** | Kilo koruma | FGF21 düştü, leptin değişti. |

Sonuç: farklı kaynak **71 → 74**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6f02a94ffe9ogdq3Tu9ruxKa) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**leptin** köprüsü yalnızca 38959886'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/fare/hücre).

## 6. Dürüst kısıt
Keton ve diyet deneyseldir, öneri değil; dolaşımdaki FGF21 merkezi iştah kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA534 | VA535 |
|---|---|---|
| Kenar | 4857 | **4865** (+8) |
| Düğüm | 1584 | **1587** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
368 uygulamanın ardından rule 7, FGF21'i 'glukagonla artan koruyucu hormon' anlatısından çıkarıyor: keton HDAC üzerinden üretimi açıyor, glukagon insülin sabitken etkisiz ve kilo korumasında hormone düşüyor.

## 9. VA44 → VA535 zinciri
VA44–VA534 → **VA535: FGF21 kaynağa çıkarıldı; 71-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va535.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
