# VA640 — ürik_asit kaynakça çeşitlendi (331. tur); matris v576

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-44 alt-ajan raporu yeniden doğrulandı; steatoz/fibroz karşı-yönü ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA639-kanonik-v564.csv'den sıfırdan hesaplandı. ürik_asit 89-kaynak katmanındaydı. K13: scratch/k13-va640.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42944606 (2026, Food Funct)** | Fermente pirinç | Ürat düştü, XO baskılandı. |
| **42941763 (2026, IJMS)** | SGLT2 + metformin | Ürat metabolizması değişti. |
| **42478475 (2026, Metab Syndr Relat Disord)** | UHR | Yağ var, fibroz **null**. |

Sonuç: farklı kaynak **89 → 92**; 10 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd635440fffekSdYG24tEkony9) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **fruktoz**, bir **iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Bitki ekstresi ve ilaçlar deneyseldir, öneri değil; oran ölçümü tek başına mekanizma değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA639 | VA640 |
|---|---|---|
| Kenar | 6117 | **6127** (+10) |
| Düğüm | 1899 | **1902** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
474 uygulamanın ardından rule 7, ürik_asit'i 'tek bir fruktoz belirteci' anlatısından çıkarıyor: fermantasyon ürünü üretimi kesiyor, iki ilaç kombinasyonu ürat metabolizmasına dokunuyor ve insan kohortunda yağ ile fibroz ayrışıyor.

## 9. VA44 → VA640 zinciri
VA44–VA639 → **VA640: ürik_asit kaynağa çıkarıldı; 89-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va640.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
