# VA483 — hipotalamik_gliosis kaynakça çeşitlendi (172. tur); matris v419

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-18 alt-ajan raporu yeniden doğrulandı; GFAP null'u ve glial karşı-yön ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA482-kanonik-v407.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 60-kaynak katmanındaydı. K13: scratch/k13-va483.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **26179594 (2015, Sci Rep)** | Ürik asit + NF-kB | Gliosis arttı, inhibitör geri döndürdü. |
| **35103058 (2022, Neural Plast)** | T2DM VMH | Iba1 arttı AMA GFAP **aynı**. |
| **35628338 (2022, IJMS)** | CB2 agonisti | Astrositoz arttı, mikrogliosis azaldı. |

Sonuç: farklı kaynak **60 → 63**; 24 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd77272d4ffezMuCmaOo17YEuE) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
Üç **hipotalamus/astrosit/mikroglia/iltihap**, bir **ürik_asit** köprüsü.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön/null), Ö3 TUTTU, Ö4 TUTTU (sıçan/fare/insan).

## 6. Dürüst kısıt
NF-kB inhibitörü ve CB2 agonisti deneyseldir, öneri değil; gliosis tek başına nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA482 | VA483 |
|---|---|---|
| Kenar | 4145 | **4169** (+24) |
| Düğüm | 1428 | **1431** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
316 uygulamanın ardından rule 7, hipotalamik gliosis'i 'tek hasar göstergesi' anlatısından çıkarıyor: ürat NF-kB ile gliosis yaratıyor, diyabette GFAP değişmiyor ve CB2 iki glial yanıtı zıt yönde değiştiriyor.

## 9. VA44 → VA483 zinciri
VA44–VA482 → **VA483: hipotalamik_gliosis kaynağa çıkarıldı; 60-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va483.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
