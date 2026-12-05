# VA635 — FGF21 kaynakça çeşitlendi (326. tur); matris v571

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-44 alt-ajan raporu yeniden doğrulandı; üç null/karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA634-kanonik-v559.csv'den sıfırdan hesaplandı. FGF21 89-kaynak katmanındaydı. K13: scratch/k13-va635.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **31687174 (2019, Obes Sci Pract)** | İnsan fruktoz | FGF21 **azaldı**, kilo aynı. |
| **37022664 (2023, FASEB J)** | Zaman kısıtlı besleme | KO korumayı **sildi**. |
| **34141985 (2021, Hepatol Commun)** | Fruktoz + APAP | ChREBP/FGF21 şart. |

Sonuç: farklı kaynak **89 → 92**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6362865ffeSN0E7zrFL0WQyI) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz**, iki **DNL** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/fare).

## 6. Dürüst kısıt
İnsan müdahalesi kısa sürelidir, öneri değil; metabolik sonuç null'u korundu. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA634 | VA635 |
|---|---|---|
| Kenar | 6045 | **6058** (+13) |
| Düğüm | 1884 | **1887** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
469 uygulamanın ardından rule 7, FGF21'i 'fruktozla artan koruyucu hormon' anlatısından çıkarıyor: kronik yükleme bazal seviyeyi düşürüyor, karaciğer kaynaklı hormon olmadan diyet faydası kayboluyor ve ilaç toksisitesinde ChREBP/FGF21 belirleyici oluyor.

## 9. VA44 → VA635 zinciri
VA44–VA634 → **VA635: FGF21 kaynağa çıkarıldı; 89-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va635.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
