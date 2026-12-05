# VA93 — İnsan fruktoz+leptin çalışması tam metinle doğrulandı; matris v29

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin yükseltmesi: PMID 23746558 (PMC3680788)

VA90'da yalnızca core abstract ile eklenmişti. Tam metin doğruladı:

- 12 sağlıklı erkek, çift-kör crossover, öğün kalorisinin %30'u fruktoz veya glukoz, **7 saat**, kan 0/1/4/7. saatte.
- **Serum leptin RIA** ile ölçüldü (Millipore, duyarlılık 0.5 ng/mL; açlık 2.9 ± 0.3 ng/mL).
- Sonuç: postprandiyal leptin fruktoz vs glukoz **farklı değil** (null, ölçülmüş sonuç).
- Yazarlar bu null'u Teff 2004 ile karşılaştırıp şu farklara bağlıyor: **7 h vs 12 h örnekleme**, tek öğün vs çoklu öğün, cinsiyet, karışık öğün. "Daha uzun izlemde ayrışma görebilirdik" diyorlar.
- CNS/iştah ölçümü yok → üçlü değil.

Bu, VA92'deki zaman-bağımlı leptin düzeltmesiyle aynı noktaya işaret ediyor: **leptin sonucu örnekleme penceresine ve kompartmana bağlı**; tek bir "leptin null/positive" etiketi veri kaybı.

## 2. Graf ve matris v29

3 `FULLTEXT_VERIFIED` kenarı eklendi (fruktoz, leptin, iddia 2263). ⚠ **Betweenness değişmedi** (fruktoz 3613.2, iddia 2263 3388.7, POMC-AgRP 3205.2, leptin 3060.5): bu PMID zaten aynı üç düğüme abstract kenarıyla bağlıydı; yeni kenarlar kanıt **düzeyini** yükseltti, graf yapısını değil. Bunu "yeni merkezîlik bulgusu" olarak sunmuyoruz.

| Ölçü | VA92 | VA93 |
|---|---|---|
| Kenar | 195 | **198** (+3) |
| Düğüm | 165 | **165** (yeni düğüm yok) |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

## 3. Dürüst kısıt

- Tam metin okundu; ancak yazarların açıklaması spekülatif ("could have seen divergence") — kanıt olarak kaydedilmedi, not olarak kaldı.
- K12e/K12g ve §A.4 korundu; ledger'a yazılmadı.

## 4. VA44 → VA93 zinciri

VA44–VA92 → **VA93: insan fruktoz+leptin çalışması tam metinle doğrulandı, 7h null ve örnekleme-penceresi nuansı kaydedildi; 198 kenar/165 düğüm (yapı değişmedi); matris v29 üçlü hücresi DOLU**.

## 5. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va93_insan_leptin_tammetin.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
