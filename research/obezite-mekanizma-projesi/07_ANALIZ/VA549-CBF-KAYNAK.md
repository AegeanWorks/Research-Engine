# VA549 — CBF kaynakça çeşitlendi (238. tur); matris v485

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-29 alt-ajan raporu yeniden doğrulandı; bölgesel/global ayrımı ve cinsiyet karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA548-kanonik-v473.csv'den sıfırdan hesaplandı. CBF 74-kaynak katmanındaydı. K13: scratch/k13-va549.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40438392 (2025, Front Endocrinol)** | T2DM + ASL | Bölgesel akış düştü, WMH **null**. |
| **41243261 (2025, J Alzheimers Dis)** | PREVENTION | Bölgesel arttı, global **null**. |
| **40844193 (2025, Hum Brain Mapp)** | Yaş + cinsiyet | Kadında **negatif** eşleşme. |

Sonuç: farklı kaynak **74 → 77**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6d6669affeG5xeNMdE7hlJFc) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**PET_beyin_metabolizma** köprüsü yalnızca 40844193'te.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (insan).

## 6. Dürüst kısıt
Pilot ve kesitsel tasarım, nedensellik kurmaz; glukoz sinyali fruktoz kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA548 | VA549 |
|---|---|---|
| Kenar | 5034 | **5042** (+8) |
| Düğüm | 1626 | **1629** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
383 uygulamanın ardından rule 7, CBF'i 'beyin sağlığının sabit göstergesi' anlatısından çıkarıyor: düşüş bölgesel ve WMH'sız, müdahale global akışı değiştirmeden bölgesel akışı artırıyor ve yaşlı kadınlarda akış ile glukoz eşleşmesi tersine dönüyor.

## 9. VA44 → VA549 zinciri
VA44–VA548 → **VA549: CBF kaynağa çıkarıldı; 74-kaynak katmanında 8 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va549.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
