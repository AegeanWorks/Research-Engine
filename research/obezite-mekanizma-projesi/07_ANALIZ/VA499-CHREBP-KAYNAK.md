# VA499 — ChREBP kaynakça çeşitlendi (188. tur); matris v435

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-21 alt-ajan raporu yeniden doğrulandı; insülin baskısı ve eklemeli etki null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA498-kanonik-v423.csv'den sıfırdan hesaplandı. ChREBP 64-kaynak katmanındaydı. K13: scratch/k13-va499.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41161405 (2025, Life Sci)** | İnsülin/IRβ | ChREBP baskılandı. |
| **40024748 (2025, J Nutr Sci Vitaminol)** | Chrebp KO | Eklemeli etki **yok**. |
| **40079381 (2025, Food Funct)** | Buz şarabı asitleri | ChREBP-β ve KHK-C düştü. |

Sonuç: farklı kaynak **64 → 67**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd74fe816ffe4RzIE9xOW1ANVN) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **DNL**, bir **fruktoz/KHK** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (hücre/fare).

## 6. Dürüst kısıt
Hücre ve fare müdahaleleri deneyseldir, öneri değil; mRNA ifadesi nükleer aktivite değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA498 | VA499 |
|---|---|---|
| Kenar | 4390 | **4403** (+13) |
| Düğüm | 1476 | **1479** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
332 uygulamanın ardından rule 7, ChREBP'i 'insülinle artan lipogenez faktörü' anlatısından çıkarıyor: insülin onu baskılıyor, kaybı ek etki yapmıyor ve fruktoz altında organik asitler onu KHK ile birlikte düşürüyor.

## 9. VA44 → VA499 zinciri
VA44–VA498 → **VA499: ChREBP kaynağa çıkarıldı; 64-kaynak katmanında 3 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va499.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
