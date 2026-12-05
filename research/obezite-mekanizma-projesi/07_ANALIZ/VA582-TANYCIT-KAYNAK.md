# VA582 — tanycit kaynakça çeşitlendi (270. tur); matris v518

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-35 alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu, glukoz köprüsü eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA581-kanonik-v506.csv'den sıfırdan hesaplandı. tanycit 79-kaynak katmanındaydı. K13: scratch/k13-va582.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **24739934 (2014, PLoS ONE)** | GK/GKRP | Yüksek glukoz yanıtı **durdurdu**. |
| **32071335 (2020, Sci Rep)** | CVO ependim | Nöron değil **glia** üretti. |
| **32388344 (2020, Dom Anim Endocrinol)** | Aşırı besleme | Tanycit değişti, bariyer **null**. |

Sonuç: farklı kaynak **79 → 82**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd69b0adeffeCnfkUmhmANUZLD) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**hipotalamus**, **CVO/astrosit**, **BBB** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/koyun).

## 6. Dürüst kısıt
Beslenme ve büyüme faktörü deneyseldir, öneri değil; mek:glukoz grafiğe eklenmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA581 | VA582 |
|---|---|---|
| Kenar | 5431 | **5448** (+17) |
| Düğüm | 1725 | **1728** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
416 uygulamanın ardından rule 7, tanycit'i 'glukoz sensörü' anlatısından çıkarıyor: yüksek glukoz hücre yanıtını durduruyor, CVO ependim hücreleri nöron yerine glia üretiyor ve aşırı besleme yapıyı değiştirirken bariyeri değiştirmiyor.

## 9. VA44 → VA582 zinciri
VA44–VA581 → **VA582: tanycit kaynağa çıkarıldı; 79-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va582.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
