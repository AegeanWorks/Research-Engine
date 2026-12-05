# VA566 — AMPK kaynakça çeşitlendi (253. tur); matris v502

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-32 alt-ajan raporu yeniden doğrulandı; AMPK ölçülmeyen kayıt açıkça MEASUREMENT_ABSENT olarak tutuldu, uydurma köprü eklenmedi.

## 1. Denetim ve hedef seçimi
Denetim VA565-kanonik-v490.csv'den sıfırdan hesaplandı. AMPK 77-kaynak katmanındaydı. K13: scratch/k13-va566.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **42653729 (2026, Pharmaceuticals)** | AMPKα1 KO | Müdahalenin tüm etkisi **sönümlendi**. |
| **42575329 (2027, J Ethnopharmacol)** | Kök ekstresi | AMPK/SREBP1c ile DNL baskılandı. |
| **42902820 (2026, Aging Cell)** | Hipotalamik NAD+ | AMPK **ölçülmedi**, null. |

Sonuç: farklı kaynak **77 → 80**; 8 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd6b88208ffe4MkfrkbLRDPVAZ) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Bir **DNL**, bir **hipotalamus** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (KO karşı-yönü/AMPK null), Ö3 TUTTU, Ö4 TUTTU (fare).

## 6. Dürüst kısıt
Bitki ekstreleri deneyseldir, öneri değil; 42902820 AMPK kanıtı değil, yalnızca boşluk kaydıdır. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA565 | VA566 |
|---|---|---|
| Kenar | 5238 | **5246** (+8) |
| Düğüm | 1677 | **1680** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
401 uygulamanın ardından rule 7, AMPK'i 'her metabolik faydanın ortak yolu' anlatısından çıkarıyor: yağ dokusunda genetik olarak gerekli, karaciğerde DNL'yi baskılıyor ve hipotalamik yaşlanma kaydında hiç ölçülmüyor.

## 9. VA44 → VA566 zinciri
VA44–VA565 → **VA566: AMPK kaynağa çıkarıldı; 77-kaynak katmanında 10 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va566.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
