# VA572 — FGF21 kaynakça çeşitlendi (261. tur); matris v508

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-33 alt-ajan raporu yeniden doğrulandı; cinsiyet karşı-yönü ve merkezi etki null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA571-kanonik-v496.csv'den sıfırdan hesaplandı. FGF21 77-kaynak katmanındaydı. K13: scratch/k13-va572.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42771915 (2026, Mol Genet Metab)** | Sitrin eksikliği | FGF21 arttı, nedensellik **null**. |
| **39823439 (2025, Endocrinology)** | IUGR + HFhf | Erkek DNL, dişi FGF21. |
| **42886740 (2026, FASEB J)** | Betain | Dişiye iyi, erkeğe **kötü**. |

Sonuç: farklı kaynak **77 → 80**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b0b859ffe41Ut67a0Vz6VLJ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz/DNL** ve **hipotalamus/leptin** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/sıçan).

## 6. Dürüst kısıt
Kohort ilişkisi ve diyet deneyseldir, öneri değil; DNL yalnızca 39823439'da ölçüldü. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA571 | VA572 |
|---|---|---|
| Kenar | 5315 | **5328** (+13) |
| Düğüm | 1695 | **1698** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
406 uygulamanın ardından rule 7, FGF21'i 'yükselince koruyan hormon' anlatısından çıkarıyor: çocuklarda bozulmayla birlikte artıyor, erken beslenme uyuşmazlığında cinsiyetlere farklı yanıt veriyor ve aynı betain dişide iyi erkekte kötü oluyor.

## 9. VA44 → VA572 zinciri
VA44–VA571 → **VA572: FGF21 kaynağa çıkarıldı; 77-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va572.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
