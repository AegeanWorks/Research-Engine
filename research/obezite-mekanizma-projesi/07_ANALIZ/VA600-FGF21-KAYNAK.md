# VA600 — FGF21 kaynakça çeşitlendi (288. tur); matris v536

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-38 alt-ajan raporu yeniden doğrulandı; paradoksik diyet ve randomize null ayrı tiplerle tutuldu, keton köprüsü grafiğe eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA599-kanonik-v524.csv'den sıfırdan hesaplandı. FGF21 83-kaynak katmanındaydı. K13: scratch/k13-va600.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **41862050 (2026, Life Sci)** | Ketojenik diyet | db/db'de **kötüleşti**, FGF21 kurtardı. |
| **42887446 (2026, Clin Nutr)** | İnsan RCT | Diyetler arası FGF21 **null**. |
| **42097975 (2026, J Physiol)** | Leptin antagonizmi | FGF21 bozuklukla arttı. |

Sonuç: farklı kaynak **83 → 86**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd67dba73ffez1LdpQ0ypOWhuJ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**leptin** köprüsü yalnızca 42097975'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan/sıçan).

## 6. Dürüst kısıt
Diyet ve merkezi antagonist deneyseldir, öneri değil; keton düğümü grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA599 | VA600 |
|---|---|---|
| Kenar | 5635 | **5644** (+9) |
| Düğüm | 1779 | **1782** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
434 uygulamanın ardından rule 7, FGF21'i 'ketozisin koruyucu aracısı' anlatısından çıkarıyor: karaciğer sinyali bozuksa aynı diyet zarar veriyor, insan RCT'sinde diyetler arası fark yok ve merkezi leptin baskısı FGF21'i yükseltiyor.

## 9. VA44 → VA600 zinciri
VA44–VA599 → **VA600: FGF21 kaynağa çıkarıldı; 83-kaynak katmanında 7 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va600.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
