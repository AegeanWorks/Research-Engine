# VA412 — FGF21 kaynakça çeşitlendi (101. tur); matris v348

**Tarih:** 2026-11-29
**Kural:** Ledger'a yazmaz; dalga-6 alt-ajan raporu yeniden doğrulandı; KO null'u ve CNS/hepatosit ayrışması ayrı tiplerle tutuldu.

## 1. Denetim ve hedef seçimi
Denetim VA411-kanonik-v336.csv'den sıfırdan hesaplandı. 47-kaynak katmanında **FGF21** vardı (son doğrudan VA396, 44→47). K13: scratch/k13-va412.md.

## 2. Doğrulanan kaynaklar
| PMID | Tür | Bulgular |
|---|---|---|
| **40440069** (2025, PNAS) | Etanol + G3P/ChREBP | Histon asetilasyonuyla Fgf21 indüksiyonu, beyin sinyali. |
| **40604130** (2025, npj Metab Health Dis) | FGF21 KO sıçan, GAN | Transaminaz/TG arttı **AMA** çoğu MASH sonucu değişmedi. |
| **40367940** (2025, Cell Metab) | CNS + hepatosit FGF21 | CNS sempatik DNL'yi baskılayıp MASH'i geri çevirdi. |

Sonuç: farklı kaynak **47 → 50**; 13 kenar eklendi.

## 3. K5 — aleyhte arama
Alt-ajan (ses_dd82e1881ffeDBDwz9LzWTX90i) EPMC core taraması; üç PMID yeniden doğrulandı. Grafikteki/derleme/MR adaylar elendi.

## 4. Kopru ve sınırlar
40440069 **ChREBP/DNL**; diğer ikisi **DNL** köprüsü; CNS yolu hipotalamik-özgül değil (K12e).

## 5. K13 sonucu
Ö1 TUTTU, Ö2 TUTTU (KO histoloji/glisemi null'u), Ö3 TUTTU, Ö4 TUTTU (fare/sıçan karaciğer-CNS).

## 6. Dürüst kısıt
Etanol ve FGF21 analogları deneyseldir, öneri değil. Ledger'a yazılmadı.

## 7. Graf ve matris v348
| Ölçü | VA411 | VA412 |
|---|---|---|
| Kenar | 3175 | **3188** (+13) |
| Düğüm | 1215 | **1218** |
| Bileşen | 1 | 1 (korundu) |

## 8. AIKit iç-işleyiş bulgusu
245 uygulamanın ardından rule 7, FGF21'i 'koruyucu hepatokin' anlatısından çıkarıyor: etanol ChREBP üzerinden üretimi açıyor, KO yalnızca transaminaz/TG'yi kötüleştirip çoğu sonucu değiştirmiyor ve MASH geri dönüşü CNS-sempatik ile hepatosit yollarına ayrışıyor.

## 9. VA44 → VA412 zinciri
VA44–VA411 → **VA412: FGF21 47→50 kaynağa çıkarıldı; 3188 kenar/1218 düğüm; matris v348**; 47-kaynak katmanında 4 düğüm kaldı.

## 10. Tekrar üretim
```powershell
python 07_ANALIZ/betik/va412_fgf21_kaynak.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir (iki çalıştırmada bayt bayt aynı).
