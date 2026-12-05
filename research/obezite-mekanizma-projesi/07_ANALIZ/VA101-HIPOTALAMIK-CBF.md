# VA101 — İnsan hipotalamik CBF tam metin; matris v37

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; ölçüm uydurulmaz.

## 1. Tam metin: PMID 23280226 (PMC4076145)

20 sağlıklı yetişkin, 75 g fruktoz/glukoz, kör random crossover, pulsed-ASL regional serebral kan akımı:

- **Birincil sonuç**: hipotalamik CBF glukozda **−5.45**, fruktozda **+2.84 mL/g/dk**; fark **8.3** (95% CI 1.87–14.70), **p=0.01**. Yani fruktoz hipotalamusu "satiety" yönünde baskılamıyor.
- Glukoz hipotalamus→talamus/striatum bağlantılılığını artırdı; fruktoz yalnızca talamusu.
- **Leptin ölçüldü, fark yok** — yazarlar leptin'in glukozdan 4–6 saat sonra değiştiğini, 60 dakikalık gözlemin kısa olduğunu belirtiyor.
- İştah: glukoz dolgunluk/tokluk artırdı, fruktoz anlamlı etki göstermedi.
- **Hayvan tamamlayıcısı**: periferik fruktoz infüzyonu ventromedial hipotalamus mikrodializat fruktozunu artırdı; hipotalamus **GLUT5 ve KHK mRNA** eksprese ediyor.

## 2. VA100 ile bağlantı

Aynı laboratuvarın iki çalışması birbirini tamamlıyor:

| Çalışma | Beyin ölçümü | Sonuç |
|---|---|---|
| 25941364 (VA100) | fMRI yem-ipucu | **kortikal** (görsel korteks/sol OFC) yanıt; hipotalamik ROI anlamsız |
| 23280226 (VA101) | pulsed-ASL CBF | **hipotalamik** CBF farkı (glukoz↓, fruktoz↓ değil) |

Yani "CNS kolu" tek bir yöntemle tanımlanamıyor; yöntem değişince hipotalamik sinyal görünüyor. Aynı iki çalışmada **leptin ölçülmesine rağmen fark yok** — bu, üçlü hücresinin neden hâlâ tek çalışmaya dayandığının bir başka somut açıklaması.

## 3. Graf ve matris v37

| Ölçü | VA100 | VA101 |
|---|---|---|
| Kenar | 240 | **244** (+4) |
| Düğüm | 181 | **182** |
| Üçlü hücre | DOLU | DOLU (PMID 25941364) |

Betweenness: fruktoz **4561.5** > leptin 3934.7 > POMC-AgRP 3695.2 > iddia 2263 2659.2 > hipotalamus 2605.8. Sıralama korundu.

## 4. Dürüst kısıt

- Çalışma 2013; tam metin yeniden okundu, yeni veri üretilmedi.
- Leptin null sonucu kısa örnekleme penceresiyle sınırlı; "leptin etkisiz" anlamına gelmez.
- §A.4 korundu; ledger'a yazılmadı.

## 5. VA44 → VA101 zinciri

VA44–VA100 → **VA101: insan hipotalamik CBF kanıtı tam metinle eklendi; 244 kenar/182 düğüm; matris v37 üçlü hücresi DOLU, CNS ölçümünün yönteme bağlı olduğu not edildi**.

## 6. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va101_hipotalamik_cbf.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
