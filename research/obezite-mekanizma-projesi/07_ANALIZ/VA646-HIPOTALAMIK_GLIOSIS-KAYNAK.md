# VA646 — hipotalamik_gliosis kaynakça çeşitlendi (337. tur); matris v582

**Tarih:** 2026-11-30
**Kural:** Ledger'a yazmaz; dalga-45 alt-ajan raporu yeniden doğrulandı; üç karşı-yön/null ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA645-kanonik-v570.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 90-kaynak katmanındaydı. K13: scratch/k13-va646.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **34038733 (2021, Cell Rep)** | Mikrobiyota | GLP1R KO korumayı **sildi**. |
| **42776316 (2026, Metab Brain Dis)** | Kafeterya | GFAP arttı, hacim **null**. |
| **36198294 (2022, Cell Metab)** | Astrosit Ca | Metabolizmayı iki yönlü yönetti. |

Sonuç: farklı kaynak **90 → 93**; 16 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd5458509ffeGcRpnQVI4r2nK3) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit**, iki **iltihap**, bir **leptin** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Hayvan modelleri deneyseldir, öneri değil; fruktoz ölçülmedi. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA645 | VA646 |
|---|---|---|
| Kenar | 6182 | **6198** (+16) |
| Düğüm | 1917 | **1920** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
480 uygulamanın ardından rule 7, hipotalamik gliosis'i 'pasif hasar' anlatısından çıkarıyor: mikrobiyota astrosit reseptörüyle koruyor, obezite GFAP'ı artırırken hacmi değiştirmiyor ve astrosit kalsiyumu metabolizmayı iki yönlü yönetiyor.

## 9. VA44 → VA646 zinciri
VA44–VA645 → **VA646: hipotalamik_gliosis kaynağa çıkarıldı; 90-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va646.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
