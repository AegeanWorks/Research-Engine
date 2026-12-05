# VA100 — 100. tur: üçlü kanıt artık grafin tam metin düğümü; matris v36

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Kilometre taşı

VA69'da bulunan tek üçlü kanıt (PMID 25941364) grafe **yalnızca iddia 2091 üzerinden** bağlıydı; kaynağın kendisi bir düğüm değildi. Bu tur tam metin (PMC4443321) yeniden okundu ve kaynak **5 kenarla** grafa eklendi.

## 2. Tam metin doğrulaması ve kritik nuans

- 24 sağlıklı gönüllü, 75 g fruktoz/glukoz, çift-kör random crossover.
- **Aynı protokolde**: fMRI yem-ipucu görevi + istah VAS + yem-karar (WTP) görevi + **plazma leptin Luminex** (0/30/60 dk, AUC) + insulin, PYY, GLP-1, ghrelin, glukoz, fruktoz, laktat.
- Sonuç: **leptin AUC farkı yok**; fruktozda görsel korteks ve sol OFC yanıtı, istah ve yem tercihi yüksek.
- ⚠ **Nuans:** bu çalışmada **hipotalamik ROI'de anlamlı yem-vs-nonyem reaktivitesi bulunmadı**; yazarlar küçük bölge ve BOLD sinyal kaybını neden olarak tartışıyor. Yani "CNS" kolu **kortikal**, hipotalamik değil.

Bu, üçlü hücresinin hâlâ DOLU olduğu ama **"beyin" bileşeninin hipotalamus kadar geniş okunmaması gerektiği** anlamına gelir. Matris v36 bu nuansı taşıyor.

## 3. Graf ve matris v36

| Ölçü | VA99 | VA100 |
|---|---|---|
| Kenar | 235 | **240** (+5) |
| Düğüm | 180 | **181** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364, kortikal nuans) |

Yeni düğüm **mek:fMRI_food_cue**. Betweenness: fruktoz 4506.9 > leptin 3880.8 > POMC-AgRP 3669.7 > iddia 2263 2645.3 > hipotalamus 2559.6.

## 4. Dürüst kısıt

- ORIGINAL çalışma 2015; tam metin yeniden okundu, yeni veri üretilmedi.
- Leptin AUC null — pozitif nedensel bulgu değil.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA100 zinciri

VA44–VA99 → **VA100: üçlü kanıt kaynağı ilk kez tam metin düğüm olarak grafikte; 240 kenar/181 düğüm; matris v36 üçlü hücresi DOLU (kortikal fMRI, hipotalamik ROI null nuansıyla)**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va100_ucu_dugum.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
