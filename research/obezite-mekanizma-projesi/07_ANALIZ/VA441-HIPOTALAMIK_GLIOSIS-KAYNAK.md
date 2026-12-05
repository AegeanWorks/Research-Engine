# VA441 — hipotalamik_gliosis kaynakça çeşitlendi (130. tur); matris v377

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-11 alt-ajan raporu yeniden doğrulandı; zamanlama/GFAP-kilo ayrışması ve doymuş yağ null'u ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA440-kanonik-v365.csv'den sıfırdan hesaplandı. 52-kaynak katmanında **hipotalamik_gliosis** vardı (son doğrudan VA425, 49→52). K13: scratch/k13-va441.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **28377875 (2017, Mol Metab)** | Astrosit IKKβ KO, zamanlama | Diyet sonrası KO korudu; öncesi **etkisiz**. |
| **29742238 (2018, Arq Neuropsiquiatr)** | Propentofillin sıçan | GFAP azaldı AMA kilo **değişmedi**. |
| **35125071 (2023, Nutr Neurosci)** | Doymuş/doymamış yağ fare | Sadece doymuş yağ gliosis + leptin direnci. |

Sonuç: farklı kaynak **52 → 55**; 20 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd7e9ac1bffeHXjUxntGMI36BO) EPMC core taraması; üç PMID yeniden doğrulandı. HDL/apoA-I/insan MRI/derleme adaylar elendi.

## 4. Kopru ve sınırlar
**astrosit/hipotalamus/iltihap**, **mikroglia** ve **leptin** köprüleri.

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (zamanlama/kilo ayrışması), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan).

## 6. Dürüst kısıt
Genetik KO ve ilaç deneyseldir, öneri değil; gliosis varlığı nedensellik kurmaz. Ledger'a yazılmadı.

## 7. Graf ve matris
| Ölçü | VA440 | VA441 |
|---|---|---|
| Kenar | 3559 | **3579** (+20) |
| Düğüm | 1302 | **1305** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
274 uygulamanın ardından rule 7, hipotalamik gliosis'i 'sabit zarar göstergesi' anlatısından çıkarıyor: aynı müdahale zamana bağlı ters sonuç veriyor, GFAP düşerken kilo değişmiyor ve yağ türü gliosisi belirliyor.

## 9. VA44 → VA441 zinciri
VA44–VA440 → **VA441: hipotalamik_gliosis 52→55 kaynağa çıkarıldı; 52-kaynak katmanında 2 düğüm kaldı.**

## 10. Tekrar üretim
Komut: python 07_ANALIZ/betik/va441_hipotalamik_gliosis_kaynak.py

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
