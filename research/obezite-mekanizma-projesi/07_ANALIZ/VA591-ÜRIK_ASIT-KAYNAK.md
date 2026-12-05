# VA591 — ürik_asit kaynakça çeşitlendi (279. tur); matris v527

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-36 alt-ajan raporu yeniden doğrulandı; üç insan kohortundaki null/karşı-yönler ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA590-kanonik-v515.csv'den sıfırdan hesaplandı. ürik_asit 80-kaynak katmanındaydı. K13: scratch/k13-va591.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42894107 (2026, Clin Rheumatol)** | Gut + karaciğer | Ürat ilişkisi **null**. |
| **42888618 (2026, Medicine)** | MASLD + FIB4 | Aracılık sadece yüzde 7. |
| **42989191 (2026, BMC Endocr)** | Ürat/HDL | Prediyabet, ayrım **zayıf**. |

Sonuç: farklı kaynak **80 → 83**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd690f778ffesExPwEw2A0kuFo) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Desteklenen fruktoz/DNL/KHK/iltihap köprüsü **yok**.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (üç null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Kesitsel tasarım ve kompozit oran nedensellik kurmaz; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA590 | VA591 |
|---|---|---|
| Kenar | 5532 | **5540** (+8) |
| Düğüm | 1752 | **1755** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
425 uygulamanın ardından rule 7, ürik_asit'i 'metabolik hasarın bağımsız belirleyicisi' anlatısından çıkarıyor: gut karaciğer bulgusu BMI'yle açıklanıyor, ürat renal fibrozun küçük bir aracısı ve oran ölçümü yalnızca mütevazı ayrım sağlıyor.

## 9. VA44 → VA591 zinciri
VA44–VA590 → **VA591: ürik_asit kaynağa çıkarıldı; 80-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va591.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
