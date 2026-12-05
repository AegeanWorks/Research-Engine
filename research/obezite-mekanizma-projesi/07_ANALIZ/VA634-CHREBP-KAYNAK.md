# VA634 — ChREBP kaynakça çeşitlendi (325. tur); matris v570

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-43 alt-ajan raporu yeniden doğrulandı; steatozla ChREBP'nin **azalması** karşı-yön olarak tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA633-kanonik-v558.csv'den sıfırdan hesaplandı. ChREBP 88-kaynak katmanındaydı. K13: scratch/k13-va634.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42051137 (2026, FASEB J)** | RNF8 | ChREBPα bozuldu, KO korudu. |
| **42196216 (2026, IJMS)** | Kolin eksikliği | Yağ arttı, ChREBP **azaldı**. |
| **42476283 (2026, Prog Neuropsychopharmacol)** | PHF2 | Olanzapin lipogenezi açtı. |

Sonuç: farklı kaynak **88 → 91**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd63eb083ffeaE684731JwFpSg) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **DNL**, bir **fruktoz** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan/hücre).

## 6. Dürüst kısıt
Hayvan ve hücre modelleri deneyseldir, öneri değil; ilaç yan etkisi öneri değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA633 | VA634 |
|---|---|---|
| Kenar | 6032 | **6045** (+13) |
| Düğüm | 1881 | **1884** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
468 uygulamanın ardından rule 7, ChREBP'i 'yağ birikiminin her zaman ortağı' anlatısından çıkarıyor: stres onu yıkmaya çalışıyor, fruktozlu diyet yağ biriktirirken genini baskılıyor ve olanzapin epigenetik olarak lipogenezi açıyor.

## 9. VA44 → VA634 zinciri
VA44–VA633 → **VA634: ChREBP kaynağa çıkarıldı; 88-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va634.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
