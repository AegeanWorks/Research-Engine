# VA586 — FGF21 kaynakça çeşitlendi (274. tur); matris v522

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-35 alt-ajan raporu yeniden doğrulandı; insan null'u ve renal karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA585-kanonik-v510.csv'den sıfırdan hesaplandı. FGF21 80-kaynak katmanındaydı. K13: scratch/k13-va586.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42299884 (2026, Obesity)** | Protein azaltma | FGF21 arttı, reseptör **null**. |
| **41010281 (2025, Life)** | Sütçü inek | MAPK1/FGF21 lipid kontrolü. |
| **43011241 (2027, Diabetol Int)** | Pemafibrat | FGF21 yüksek, renal sonuç **kötü**. |

Sonuç: farklı kaynak **80 → 83**; 7 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69aa510ffepml58MXCvG6nyT) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen DNL/fruktoz/AMPK/hipotalamus/leptin köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan/inek).

## 6. Dürüst kısıt
Klinik kohorta kontrol grubu yok; ilişki nedensellik değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA585 | VA586 |
|---|---|---|
| Kenar | 5485 | **5492** (+7) |
| Düğüm | 1737 | **1740** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
420 uygulamanın ardından rule 7, FGF21'i 'yükselmesi iyi haber' anlatısından çıkarıyor: izokalorik diyette kilo kaybıyla artıyor ama reseptör yolu çalışmıyor, inek ketozunda lipid kontrolünü üstleniyor ve insan kohortunda yüksekliği kötü renal değişimi izliyor.

## 9. VA44 → VA586 zinciri
VA44–VA585 → **VA586: FGF21 kaynağa çıkarıldı; 80-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va586.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
