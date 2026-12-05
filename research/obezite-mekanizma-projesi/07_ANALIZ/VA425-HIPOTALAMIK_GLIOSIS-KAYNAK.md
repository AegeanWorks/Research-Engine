# VA425 — hipotalamik_gliosis kaynakça çeşitlendi (114. tur); matris v361

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-9 alt-ajan raporu yeniden doğrulandı; gliosis null'u ve mikroglia karşı-yönü ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA424-kanonik-v349.csv'den sıfırdan hesaplandı. 49-kaynak katmanında **hipotalamik_gliosis** kaldı (son doğrudan VA409, 46→49). K13: scratch/k13-va425.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **24742194 (2014, Endocrinology)** | HFD fare + ob/ob, ghrelin | Gliosis vardı AMA ghrelin direncinin sebebi değildi. |
| **32560726 (2020, J Neuroinflam)** | Astrosit MyD88 KO | Gliosis/iltihap azaldı, obezite direnci arttı. |
| **37572666 (2023, Cell Metab)** | Mikroglia NF-κB manipülasyonu | İltihabı azaltmak glukozu **kötüleştirdi**. |

Sonuç: farklı kaynak **49 → 52**; 19 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd805a4e3ffe1n9iwACThjz3kY) EPMC core taraması; üç PMID yeniden doğrulandı. Korelasyonel imaging/derleme/önbaskı/zaten grafikteki adaylar elendi.

## 4. Kopru ve sınırlar
**hipotalamus**, **astrosit**, **leptin**, **iltihap** ve **mikroglia** köprüleri; merkezi fruktoz ölçümü yok.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (gliosis null'u, mikroglia karşı-yönü), Ö3 TUTTU, Ö4 TUTTU (fare hipotalamus).

## 6. Dürüst kısıt
Genetik KO/kemogenetik deneyseldir, öneri değil; gliosis varlığı tek başına nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA424 | VA425 |
|---|---|---|
| Kenar | 3342 | **3361** (+19) |
| Düğüm | 1254 | **1257** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
258 uygulamanın ardından rule 7, hipotalamik gliosis'i 'obezitede zararlı iltihap' anlatısından çıkarıyor: gliosis ghrelin direnciyle birlikte ama nedensiz görülüyor, astrosit MyD88它 yönlendiriyor ve mikroglia iltihabı beklenmedik şekilde glukozu koruyor.

## 9. VA44 → VA425 zinciri
VA44–VA424 → **VA425: hipotalamik_gliosis 49→52 kaynağa çıkarıldı; 49-kaynak katmanında yalnızca ürik_asit kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va425_hipotalamik_gliosis_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
