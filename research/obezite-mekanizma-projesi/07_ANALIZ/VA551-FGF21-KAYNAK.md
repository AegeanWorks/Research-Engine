# VA551 — FGF21 kaynakça çeşitlendi (245. tur); matris v487

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-30 alt-ajan raporu yeniden doğrulandı; adiponektin null'u ve FGF19 karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA550-kanonik-v475.csv'den sıfırdan hesaplandı. FGF21 74-kaynak katmanındaydı. K13: scratch/k13-va551.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40246973 (2025, Nat Commun)** | Activin B | FGF21 indüklendi, FSTL3 baskıladı. |
| **40590617 (2025, J Anim Sci)** | Aç koyun | Adiponektin **artmadı**. |
| **40943431 (2025, Int J Mol Sci)** | 923 obez | FGF21 arttı, FGF19 azaldı. |

Sonuç: farklı kaynak **74 → 77**; 9 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6cd4951ffeueWA8WUuQar2oQ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**leptin** köprüsü yalnızca 40943431'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (null/karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/koyun/insan).

## 6. Dürüst kısıt
Hormon uygulaması deneyseldir, öneri değil; kohort ilişkisi nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA550 | VA551 |
|---|---|---|
| Kenar | 5055 | **5064** (+9) |
| Düğüm | 1632 | **1635** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
385 uygulamanın ardından rule 7, FGF21'i 'koruyucu metabolik hormon' anlatısından çıkarıyor: aktivin B hipoglukagon direnciyle üretimi açıyor, yetersiz beslenen koyunda adiponektin olmadan çalışıyor ve ağır obezitede FGF21 yükselirken FGF19 düşüyor.

## 9. VA44 → VA551 zinciri
VA44–VA550 → **VA551: FGF21 kaynağa çıkarıldı; 74-kaynak katmanında 5 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va551.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
