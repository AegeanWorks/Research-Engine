# VA536 — GLUT5 kaynakça çeşitlendi (225. tur); matris v472

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-27 alt-ajan raporu yeniden doğrulandı; demir taşıma karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA535-kanonik-v460.csv'den sıfırdan hesaplandı. GLUT5 71-kaynak katmanındaydı. K13: scratch/k13-va536.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40935617 (2025, Gut)** | CAF GLUT5 | Fruktoz metastazı artırdı. |
| **38019251 (2023, APJCP)** | MCF-7 | GLUT5 arttı, büyüme azaldı. |
| **39628646 (2024, Anim Nutr)** | Domuz bağırsak | GLUT5 demir taşıdı. |

Sonuç: farklı kaynak **71 → 74**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6efdf6bffe59UKYSZDyA1i3b) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (insan/hücre/domuz).

## 6. Dürüst kısıt
Tümör ve hayvan modelleri deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA535 | VA536 |
|---|---|---|
| Kenar | 4865 | **4875** (+10) |
| Düğüm | 1587 | **1590** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
369 uygulamanın ardından rule 7, GLUT5'i 'fruktoz emilimini belirleyen taşıyıcı' anlatısından çıkarıyor: tümör stromasında metastazı yönetiyor, hücrede büyümeyle ters yönlü ve bağırsakta fruktozdan bağımsız demir taşıyor.

## 9. VA44 → VA536 zinciri
VA44–VA535 → **VA536: GLUT5 kaynağa çıkarıldı; 71-kaynak katmanında 1 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va536.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
