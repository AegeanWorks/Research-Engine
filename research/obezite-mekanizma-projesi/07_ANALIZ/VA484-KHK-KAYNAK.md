# VA484 — KHK kaynakça çeşitlendi (173. tur); matris v420

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-18 alt-ajan raporu yeniden doğrulandı; KHK ölçülmemiş karşı-yön ayrı tipte tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA483-kanonik-v408.csv'den sıfırdan hesaplandı. KHK 61-kaynak katmanındaydı. K13: scratch/k13-va484.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **33667726 (2021, Mol Metab)** | KHK inhibitörü | Steatoz düzeldi, DNL azaldı. |
| **24336030 (2014, Kidney Int)** | Dehidrasyon + KHK KO | Böbrek hasarı önlendi. |
| **32214246 (2020, Nature)** | Mikrobiyal asetat | KHK ölçülmeden DNL ilerledi. |

Sonuç: farklı kaynak **61 → 64**; 17 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7723845ffe5t7n1M4FmLH60V) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz/DNL/ChREBP** ve **endojen_fruktoz_yolu/poliyol_yolu** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/insan).

## 6. Dürüst kısıt
KHK inhibitörü deneyseldir, öneri değil; KHK ölçülmeyen kayıtta nedensellik kurulmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA483 | VA484 |
|---|---|---|
| Kenar | 4169 | **4186** (+17) |
| Düğüm | 1431 | **1434** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
317 uygulamanın ardından rule 7, KHK'i 'zorunlu fruktoz kapısı' anlatısından çıkarıyor: inhibitör ChREBP'i baskılıyor, dehidrasyon endojen fruktoz üretiyor ve mikrobiyal asetat KHK'ye gerek duymadan yağ sentezini besliyor.

## 9. VA44 → VA484 zinciri
VA44–VA483 → **VA484: KHK kaynağa çıkarıldı; 61-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va484.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
