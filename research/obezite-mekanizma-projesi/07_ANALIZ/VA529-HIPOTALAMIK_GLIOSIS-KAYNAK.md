# VA529 — hipotalamik_gliosis kaynakça çeşitlendi (218. tur); matris v465

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-26 alt-ajan raporu yeniden doğrulandı; zayıflama karşı-yönü ve insan kolyesi eklendi.

## 1. Denetim ve hedef seçimi
Denetim VA528-kanonik-v453.csv'den sıfırdan hesaplandı. hipotalamik_gliosis 69-kaynak katmanındaydı. K13: scratch/k13-va529.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **30979678 (2019, Mol Metab)** | Zayıflama | Gliosis **arttı**, obezite değil. |
| **26765996 (2016, Brain Behav Immun)** | Fruktoz FKN | Mikroglia iltihabı arttı. |
| **26530930 (2015, Obesity)** | İnsan MRI | Gliosis insülin direnciyle ilişkili. |

Sonuç: farklı kaynak **69 → 72**; 18 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd70cbc96ffet0ZDZjXgeCTyFk) EPMC core taraması; üç PMID yeniden doğrulandı.

## 4. Kopru ve sınırlar
**fruktoz/mikroglia/iltihap** ve **hipotalamus/astrosit** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (karşı-yön), Ö3 TUTTU, Ö4 TUTTU (fare/insan).

## 6. Dürüst kısıt
Kurkumin ve diyet müdahaleleri deneyseldir, öneri değil; MRI gliosis vekil ölçümdür. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA528 | VA529 |
|---|---|---|
| Kenar | 4776 | **4794** (+18) |
| Düğüm | 1566 | **1569** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
362 uygulamanın ardından rule 7, hipotalamik gliosis'i 'obezitede artan hasar' anlatısından çıkarıyor: kilo kaybı astrositozu artırıyor, fruktoz mikroglia yoluyla iltihap yaratıyor ve insan MRI gliosisi insülin direncini izliyor.

## 9. VA44 → VA529 zinciri
VA44–VA528 → **VA529: hipotalamik_gliosis kaynağa çıkarıldı; 69-kaynak katmanı boşaldı.**

## 10. Tekrar üretim
Komut: python scratch/va_generic_gen.py scratch/va529.json

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
