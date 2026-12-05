# VA627 — MRS_BRAIN_FRUCTOZ kaynakça çeşitlendi (318. tur); matris v563

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-42 alt-ajan raporu yeniden doğrulandı; hipotalamuslu kayıt bile fruktoz ölçmediği için null korundu.

## 1. Denetim ve hedef seçimi
Denetim VA626-kanonik-v551.csv'den sıfırdan hesaplandı. MRS_BRAIN_FRUCTOZ 87-kaynak katmanındaydı. K13: scratch/k13-va627.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42163351 (2026, J Transl Med)** | AD + hipotalamus | Makromolekül düştü, dişi **null**. |
| **41219687 (2026, Magn Reson Med)** | Piruvat | Uzun infüzyon pseudo-denge. |
| **41575281 (2026, FASEB J)** | Egzersiz | Kreatin azaldı, Glx arttı. |

Sonuç: farklı kaynak **87 → 90**; 12 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd64aa0aaffenMu5WdqElH98Nr) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus** köprüsü yalnızca 42163351'de.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Hiçbir kayıt fruktoz ölçmedi; hipotalamuslu kayıt bile glukoz/glutamat sinyalidir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA626 | VA627 |
|---|---|---|
| Kenar | 5951 | **5963** (+12) |
| Düğüm | 1860 | **1863** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
461 uygulamanın ardından rule 7, MRS_BRAIN_FRUCTOZ'da en yakın yaklaşım sürüyor: bir kayıt hipotalamusu kapsıyor ama sinyal yine glukoz/glutamat, fruktoz yine yok — beşli açık korunuyor.

## 9. VA44 → VA627 zinciri
VA44–VA626 → **VA627: MRS_BRAIN_FRUCTOZ kaynağa çıkarıldı; 87-kaynak katmanında 4 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va627.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
