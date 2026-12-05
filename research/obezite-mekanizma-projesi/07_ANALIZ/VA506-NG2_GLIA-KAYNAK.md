# VA506 — NG2_glia kaynakça çeşitlendi (195. tur); matris v442

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-22 alt-ajan raporu yeniden doğrulandı; doz çift-yönü ve bioenerjetik karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA505-kanonik-v430.csv'den sıfırdan hesaplandı. NG2_glia 65-kaynak katmanındaydı. K13: scratch/k13-va506.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40834529 (2025, Int Immunopharmacol)** | PPP1R3G KO | AMPK baskı, miyelin bozuldu. |
| **41661646 (2026, J Cell Physiol)** | Palmitik asit | Düşük koruyucu, yüksek toksik. |
| **37904733 (2023, Front Cell Neurosci)** | Metformin | OPC/OL enerjisi zıt değişti. |

Sonuç: farklı kaynak **65 → 68**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd740c5d2ffem58hZ5Gnd7r3be) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
İki **AMPK**, bir **DNL/iltihap** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/hücre).

## 6. Dürüst kısıt
Genetik KO ve palmitat uygulamaları deneyseldir, öneri değil; AMPK ölçümü müdahale kanıtı değildir. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA505 | VA506 |
|---|---|---|
| Kenar | 4483 | **4499** (+16) |
| Düğüm | 1497 | **1500** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
339 uygulamanın ardından rule 7, NG2_glia'yı 'miyelin onarımı' anlatısından çıkarıyor: glikojen regulatörü AMPK ile yaşlanmayı bağlıyor, palmitat doza göre hücre kaderini değiştiriyor ve metformin OPC ile olgun hücrede zıt enerji kullanımı yaratıyor.

## 9. VA44 → VA506 zinciri
VA44–VA505 → **VA506: NG2_glia kaynağa çıkarıldı; 65-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va506.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
