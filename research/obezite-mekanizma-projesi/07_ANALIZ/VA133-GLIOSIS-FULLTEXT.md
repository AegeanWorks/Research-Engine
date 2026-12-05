# VA133 — Gliosis kayıtları tam metin; leptin-direnci zinciri; matris v69

**Tarih:** 2026-11-23
**Kural:** Ledger'a yazmaz; tam metindeki "rodent studies" ifadesi insan kanıtı sanılmaz.

## 1. Üç insan kaydı tam metin

| PMID | Tam metin alıntısı |
|---|---|
| 40240914 | "`The T2 signal has been previously validated as a marker of gliosis in rodent and human hypothalamus.`" — Framingham, N=867, kesitsel |
| 42258747 | "`obesity is associated with increased gliosis and neuroinflammation in the hypothalamus… altered functional insulin responsiveness in the posterior hypothalamus may represent an early neuropathological feature of diabetes`" |
| 42626467 | "`HI induced by a high-fat diet has been shown to lead to reactive astrocytosis and astrogliosis… These changes lead to **insulin and leptin resistance** with subsequent impairment in **satiety feeling**, regulation of energy homeostasis, and food-related reward networks contributing to hypothalamic obesity.`" |

## 2. Yeni zincir

42626467'nin tam metni, VA128–VA132'de kurulan gliosis düğümünü doğrudan merkezî mekanizmaya bağlıyor:

```
hipotalamik iltihap → gliosis → insulin + LEPTIN direnci → bozulmuş tokluk → hipotalamik obezite
```

`mek:hipotalamik_gliosis → mek:leptin` ve `→ mek:istah_davranis` kenarları eklendi. Böylece "BBB → tanycit/glia → gliosis → leptin direnci → iştah" zinciri tamamlandı.

⚠ **Kritik dürüstlük notu:** 42626467 bir insan kraniyofaringioma görüntüleme çalışması olsa da, bu mekanik zinciri **fare yüksek-yağ diyeti literatüründen** aktaran bir giriş paragrafından alıyor. Yani insan verisi gliosis ile BMI ilişkisini gösteriyor; **leptin direnci bağlantısı kemirgen kaynaklı**. Kenar tipi `EVIDENCE_LINK` olarak tutuldu, `FULLTEXT_VERIFIED`'a yükseltilmedi — tam metinde olması, insan kanıtı olduğu anlamına gelmiyor. Bu ayrım VA127/VA128'deki aynı kuralın uygulaması.

## 3. Graf ve matris v69

| Ölçü | VA132 | VA133 |
|---|---|---|
| Kenar | 625 | **634** (+9) |
| Düğüm | 337 | 337 |
| Bileşen | 1 | 1 (korundu) |

Betweenness: fruktoz 28964.3 > hipotalamus 11680.9 > leptin 11211.6 > POMC-AgRP 8822.0 > iştah 6871.0 > iddia2263 5963.7.

## 4. Dürüst kısıt

- 3 tam metin, hepsi gözlemsel/kesitsel insan çalışması; nedensellik yok.
- Leptin-direnci zincirinin insan kanıtı yok, kemirgen literatüründen aktarılmış ifade.
- §A.4 korundu; ledger'a yazılmadı.

## 5. AIKit iç-işleyiş bulgusu

VA103'te "tam metin erişimi bir çalışmayı öne çıkarabilir" demiştik; VA133 bunun tersini gösteriyor: **tam metin erişimi, kanıtın türünü de açığa çıkarabilir**. Özet düzeyinde "insan gliosis çalışması" görünen kayıt, tam metinde mekanik iddiasını fare literatürüne dayandırıyor. Tam metin yükseltmesi, kanıtı güçlendirmek kadar **onun sınırını daraltmak** için de gerekli.

## 6. VA44 → VA133 zinciri

VA44–VA132 → **VA133: 3 insan gliosis kaydı tam metin doğrulandı; gliosis→leptin direnci→zayıf tokluk zinciri eklendi (kemirgen kaynaklı mekanizma olarak etiketli); 634 kenar/337 düğüm; matris v69**.

## 7. Tekrar üretim

```powershell
python 07_ANALIZ/betik/va133_gliosis_fulltext.py
```

Ledger'a yazmaz; 4 çıktıyı deterministik olarak yeniden üretir.
