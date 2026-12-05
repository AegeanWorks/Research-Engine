# TUR 10 — VAZOPRESSİN · KOPEPTİN · FRUKTOZ · SODYUM · SWELL1 · OKSİDATİF/REDÜKTİF STRES

**Başlangıç:** 2026-09-21 · **Durum:** açık · **Tetikleyen:** öznenin okuma isteği
**Neden tek tur:** Bu yedi başlık ayrı konular değil; bir **ağ**. Öngörü: hepsi fruktokinaz–vazopressin–hücre hacmi ekseninde kesişiyor.

---

## 1. ÖNGÖRÜLER (K13) — *arama öncesi, hafızadan, kaynaksız*

| # | Doğrulanacak hafıza | Sonuç |
|---|---|---|
| Ö1 | **SWELL1 (LRRC8A):** Hacim-regüle anyon kanalı. Adipositlerde **hücre şişmesini algılar** ve **insülin–PI3K–AKT2 sinyalini güçlendirir** (Sah grubu, Nat Cell Biol 2017). Obezitede büyüyen adiposit → SWELL1 aktivasyonu → lipogenez/glukoz alımı. **Tur 08 VA-08'i kapatır**: hücre şişmesi → anabolik sinyal, adipositte de var | |
| Ö2 | **Yüksek tuz → endojen fruktoz:** Yüksek tuz → hiperozmolalite → **aldoz redüktaz (polyol yolu)** → sorbitol → **fruktoz** → fruktokinaz → leptin direnci, obezite (Lanaspa 2018 PNAS, fare). Yani **sodyum ve fruktoz aynı yolda birleşiyor** — fruktoz dışarıdan gelmese bile tuz onu içeride üretiyor | |
| Ö3 | **Vazopressin V1b:** Fruktoz kaynaklı metabolik sendrom, V1b reseptörü üzerinden aracılanıyor (JCI Insight 2021); V1b antagonisti fare modelinde koruyucu. V1a karaciğerde glikojenoliz; V2 böbrekte su tutulması | |
| Ö4 | **Kopeptin prospektif:** Yüksek kopeptin, **obezite ve diyabet gelişimini öngörüyor** (Malmö kohortu, Enhörning). Yani vazopressin ekseni sadece sonuç değil, **öncül** olabilir (K7 için önemli) | |
| Ö5 | **Redüktif stres:** NADH/NAD⁺ oranının yükselmesi. Fruktoz metabolizması (gliseraldehit → NADH) ve aşırı substrat yükü **redüktif** stres üretir; mitokondriyal elektron fazlası → paradoksal ROS. **Antioksidan takviyesi redüktif stresi kötüleştirebilir** — [G10](../04_GOZLEMLER/G10-antioksidan-denemesi.md)'un "kötüleştirmiş olabilir" sezgisiyle uyumlu | |
| Ö6 | **Fruktoz → ürik asit → mitokondriyal oksidatif stres:** Fruktokinaz-C, ATP'yi hızla tüketir → AMP → ürik asit; ürik asit **mitokondriyal oksidatif stres** üretir, akonitaz inhibisyonu → sitrat birikimi → lipogenez (Lanaspa 2012). "Hayatta kalma anahtarı" modeli (Johnson) | |
| Ö7 | **Oksidatif stres ve obezite yönü:** Adipoz doku ROS obezitede artmış (Furukawa 2004) — ama bu **sonuç mu neden mi** belirsiz. Antioksidan RCT'leri kilo üzerinde etkisiz | |

**En çok yanlış çıkmasını beklediğim:** Ö4 (kopeptin öncül mü) ve Ö5'in "antioksidan redüktif stresi kötüleştirir" kısmı — mekanistik olarak mantıklı ama doğrudan insan verisi hatırlamıyorum.

## 2. ARAMA KAYDI

| # | Tarih | Konu | Sorgu | Sonuç |
|---|---|---|---|---|
| A1 | 2026-09-21 | SWELL1 | `SWELL1 LRRC8A adipocyte size insulin signalling Sah Nature Cell Biology 2017` | Bulundu + 2017 takip çalışması |
| A2 | 2026-09-21 | Sodyum→fruktoz | `Lanaspa 2018 PNAS high salt leptin resistance endogenous fructose aldose reductase` | Bulundu |
| A3 | 2026-09-21 | Kopeptin | `copeptin predicts obesity diabetes prospective Malmö Enhörning` | Bulundu, IJO 2012 |
| A4 | 2026-09-21 | Redüktif stres | `reductive stress NADH/NAD+ fructose antioxidant paradox obesity` | Derlemeler + Nature 2020 |
| **A5 (aleyhte)** | 2026-09-21 | Fruktoz | `Sievenpiper meta-analysis isocaloric fructose exchange body weight` | **Ann Intern Med 2012** |
| A6 | 2026-09-21 | Redüktif stres | `Hepatic NADH reductive stress GCKR Nature 2020 Goodman Mootha` | Bulundu + Cell Metab 2023 ChREBP |

## 3. BULGULAR

### SWELL1 — VA-08 KAPANDI: hücre şişmesi → anabolik sinyal, adipositte var ve mekanizması tanımlı

**Zhang Y ve ark. (Sah lab), Nat Cell Biol 2017;19:504–17. D5–D7/E1** (fare + **insan adipositi**; abstract düzeyi)

| Bulgu |
|---|
| SWELL1/LRRC8a, adipositlerde hacim-duyarlı anyon kanalının (VRAC) temel bileşeni |
| **Obezitede hipertrofik fare VE insan adipositlerinde SWELL1-aracılı VRAC artmış** |
| SWELL1, **insülin–PI3K–AKT2–GLUT4** sinyalini, glukoz alımını ve **lipid içeriğini** regüle ediyor — C-terminal LRR domain'i **GRB2/Cav1** ile etkileşerek |
| In vivo: adipoz-hedefli SWELL1 knockout → obez farede **adipozite ve adiposit boyutu azalıyor**, **ama** sistemik glisemi ve insülin duyarlılığı **bozuluyor** |
| Takip (Cell Rep 2017, PubMed 28873008): Obezitede adipoz ve hepatik SWELL1 indüksiyonu, **sistemik insülin duyarlılığını korumak için gerekli** |

> **Ö1 doğrulandı; [Tur 08 VA-08](tur-08-glikojen-sivi-lipogenez.md) kapandı.** Häussinger'in hepatosit bulgusu (hücre şişmesi → anabolik) adipositte de var, ve **moleküler mekanizması tanımlı**: SWELL1 hacmi algılıyor → GRB2/Cav1 → PI3K–AKT2. İnsan adipositlerinde gösterilmiş.
>
> **Kritik nüans:** SWELL1 "kötü" değil. Knockout adipoziteyi azaltıyor **ama insülin direnci yapıyor**. SWELL1, büyüyen adipositin **insüline duyarlı kalmasını** sağlıyor — yani "adipoz genişleyebilirlik"in bir bileşeni. Adiposit şişip büyüdükçe SWELL1 devreye giriyor ve daha fazla lipid depolamasına izin veriyor. **Bu bir pozitif geri besleme**: hipertrofi → SWELL1 ↑ → insülin sinyali ↑ → daha fazla depolama → daha fazla hipertrofi.
>
> **Öznenin sorusuna ([Tur 08 S08.2](tur-08-glikojen-sivi-lipogenez.md)) kesinleşmiş cevap:** Hücre içi sıvı/hacim artışı, adipositte **lipogenez ve glukoz alımını doğrudan artıran bir sinyaldir** — insülinin yan ürünü değil, sinyal yolunun bir halkası.

### Sodyum → endojen fruktoz — Ö2 doğrulandı: tuz ve fruktoz aynı yolda birleşiyor

**Lanaspa MA ve ark., PNAS 2018;115:3138–43. D5/E2** (fare; yüksek tuz diyeti; abstract düzeyi)

| Bulgu |
|---|
| Yüksek tuz → karaciğerde **aldoz redüktaz (polyol yolu)** aktive → **endojen fruktoz üretimi** |
| Endojen fruktoz → fruktokinaz → **leptin direnci**, metabolik sendrom, yağlı karaciğer |
| **Fruktoz metabolizması bloke edilince tuz etkisi kayboluyor** (fruktokinaz KO) |
| Yazar: *"Tuz, kalori vermemesine rağmen, endojen şeker üretimi ve metabolizması yoluyla iştahı uyarabilir"* |
| İnsan verisi (D3): yüksek tuz alımı obezite, insülin direnci ve metabolik sendromla ilişkili ve **öngörüyor** |

> **[H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md) için yapısal sonuç:** Fruktoz yolunun tetikleyicisi yalnızca **diyet fruktozu** değil. **Hiperozmolalite** (tuz, dehidrasyon, hiperglisemi) polyol yolu üzerinden fruktozu **içeride üretiyor**. Bu, H03'ün Z5 negatifliğini ("fruktoz tüketimi düştü, obezite artmaya devam etti") **kısmen açıklayabilir**: dış fruktoz düşse bile iç üretim sürüyor olabilir. → H03 Kol C olarak eklendi.
> **[Titze](tur-08-glikojen-sivi-lipogenez.md) ile döngü:** İnsülin → renal Na tutulması → doku Na ↑ → lokal hiperozmolalite → polyol → fruktoz → fruktokinaz → vazopressin + insülin direnci → daha fazla Na tutulması. **Kendi kendini besleyen bir döngü** — hipotez düzeyinde, halkaların her biri ayrı ayrı gösterilmiş, döngü olarak gösterilmemiş.

### Kopeptin — Ö4 doğrulandı: vazopressin ekseni **öncül**, sadece sonuç değil

**Enhörning S ve ark., Int J Obes 2012 (Malmö Diet and Cancer). D3/E1** (prospektif kohort; **n=2 064**, **15.8 yıl** takip; abstract düzeyi)

| Bulgu |
|---|
| Bazal kopeptin (1991–94), 15.8 yıl sonra **diyabet ve abdominal obezite gelişimini bağımsız olarak öngörüyor** |
| Ayrıca mikroalbüminüri — diyabet ve hipertansiyondan **bağımsız** |
| Ek: V1b reseptör genetik varyantı, fazla kilo ve diyabetle ilişkili (D4, PMC4653349) |

> **K7 (ters nedensellik) için belirleyici:** Yüksek kopeptin obeziteden **önce** geliyor. Vazopressin ekseni, obezitenin yalnızca sonucu değil — **öncülü**. Nedensellik etiketi: KORELE → **olası KATKILI** (prospektif + genetik destek).
> **[G09](../04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md) ve [H03 Kol B](../03_HIPOTEZLER/kartlar/H03-fruktoz.md) için:** Kopeptin ölçümü artık yalnızca "şişkinliğin objektif karşılığı" değil; **öznenin gelecek risk belirteci** olarak da anlamlı.

### Redüktif stres — Ö5 doğrulandı, ve antioksidan paradoksu literatürde tanımlı

**Derlemeler (D0) + Goodman RP ve ark., Nature 2020;583:122–6 (D4/D5) + Cell Metab 2023 (ChREBP). Abstract/derleme düzeyi.**

| Bulgu | Düzey |
|---|---|
| Redüktif stres = NADH/NAD⁺, NADPH/NADP⁺, GSH/GSSG oranlarının **indirgeyici** yöne kayması | tanım |
| Obezitede karaciğerde **NADH/NAD⁺ yükselmiş** (substrat aşırı yüklenmesi) → insülin direnci, glukoneogenez | D3–D5 |
| **Fruktoz doğrudan katkıda bulunuyor**: glikolizin düzenleyici adımlarını atlıyor, gliseraldehit → NADH | mekanizma |
| **Antioksidan paradoksu:** Redüktif stres, **bol antioksidan varlığında bile** paradoksal ROS üretir. Oksitlenmiş redüktanların (GSSG, Trx) eksikliği, enzimatik antioksidanların optimal fonksiyonunu **bozar** | derleme |
| **Nature 2020:** Bakteriyel NADH oksidaz (LbNOX) ile hepatik NADH/NAD⁺ doğrudan düşürüldü (fare). Dolaşımdaki **α-hidroksibütirat**, hepatik redüktif stresin sağlam belirteci. **GCKR yaygın varyantı → NADH redüktif stres → trigliserit, glukoz toleransı, FGF21** — insan genetiği + fare mekanizması | **D4 + D5** |
| **Cell Metab 2023:** **ChREBP, redüktif stresle aktive oluyor** ve GCKR etkilerini aracılıyor | D5 |

> **[G10](../04_GOZLEMLER/G10-antioksidan-denemesi.md) için mekanistik zemin:** "Antioksidanlar işe yaramadı, belki kötüleştirdi" sezgisi, **redüktif stres paradoksu** ile uyumlu: sorun ROS fazlası değil, **elektron fazlası**; antioksidan eklemek indirgeyici yükü artırır. Ristow (mitohormesis) ile birlikte iki bağımsız mekanizma aynı yönde.
> **[Tur 08](tur-08-glikojen-sivi-lipogenez.md) ile bağlantı:** ChREBP lipogenezin ana düzenleyicisiydi. Şimdi: **fruktoz → NADH ↑ → redüktif stres → ChREBP → lipogenez.** Fruktoz–lipogenez zincirine yeni bir halka.
> **Ölçülebilir:** **α-hidroksibütirat** — kopeptinle birlikte ikinci objektif belirteç adayı. Öznenin "şişkinlik/hafiflik" ekseni bu ikisiyle korele mi? → n-of-1 tasarımına eklendi.

### ⚠ ALEYHTE — Sievenpiper meta-analizi: izokalorik fruktozun **kiloya özgül etkisi YOK**

**Sievenpiper JL ve ark., Ann Intern Med 2012;156:291–304. D1/E3** (meta-analiz; **31 izokalorik çalışma, n=635**; 10 hiperkalorik çalışma; abstract düzeyi)

| Bulgu |
|---|
| **İzokalorik değişimde** (fruktoz ↔ eşit miktar başka karbonhidrat): **kilo üzerinde etki yok** |
| Hiperkalorik koşulda: fruktoz kiloyu artırıyor — **ama hiperkalorik glukoz da artırırdı**; fruktoza özgül olduğu gösterilmiyor |
| Fruktoz, sükroz ve HFCS'den **farklı davranmıyor** |
| Fazla kilolu/obez alt grubunda izokalorik fruktoz kiloyu **hafif azaltmış** bile |
| İzokalorik değişimde lipidler, kan basıncı, **ürik asit**, insülin de artmıyor; glisemik kontrol iyileşiyor |
| **Sınırlama:** Dozlar popülasyon alımının çok üstünde (çoğunda ABD 95. persentilin üstü) → **E3** |

> **Bu, H03 için ciddi aleyhte veri ve dürüstçe işlenmeli:** Kalori sabitlendiğinde fruktoz, glukozdan **daha fazla şişmanlatmıyor**. Yukarıdaki tüm mekanizmalar (vazopressin, ürik asit, redüktif stres, ChREBP) — **kısa dönemde ve izokalorik koşulda kilo sonlanımına dönüşmüyor.**
>
> **Ne kalıyor:** Mekanizmaların kiloya dönüşebileceği tek yol **alım artışı** — yani fruktoz → tokluk bozulması → hiperkalorik alım → kilo. İzokalorik çalışma **tam olarak bu yolu göremez** (alım sabitlenmiş). Ve bu yol, öznenin [G03](../04_GOZLEMLER/G03-tirzepatide-fruktoz-istah.md) gözlemiyle (iştah geri açılıyor) **birebir aynı**. H03'ün zinciri şu şekle indirgeniyor: **fruktoz → iştah/tokluk ekseni → alım ↑ → kilo ↑.** Fruktozun kiloya doğrudan metabolik yolu (izokalorik) **çürütüldü**; davranışsal yolu (alım) **ayakta ve test edilmemiş**.
> **Ayrıca:** Sievenpiper'ın kendisi **ürik asitin de** izokalorik değişimde artmadığını buluyor — Ö6'nın (fruktoz → ürik asit) **insan, izokalorik** koşuldaki karşılığı zayıf. Ürik asit yolu hayvan modellerinde (E3 dozlarda) güçlü, insanda popülasyon dozunda belirsiz.

## 4. SENTEZ — AĞ

```
DIŞ FRUKTOZ ──────────────────────────┐
                                      ▼
YÜKSEK TUZ / dehidrasyon / hiperglisemi ──► hiperozmolalite ──► aldoz redüktaz (polyol) ──► ENDOJEN FRUKTOZ
                                      │                                                          │
                                      └──────────────────────────────────────────────────────────┘
                                                                  ▼
                                                          FRUKTOKİNAZ-C
                          ┌────────────────┬──────────────────────┼──────────────────────┬──────────────────┐
                          ▼                ▼                      ▼                      ▼                  ▼
                    ATP↓ → AMP →     gliseraldehit →       VAZOPRESSİN ↑            tokluk sinyali      leptin direnci
                    ürik asit        NADH↑ = REDÜKTİF       (kopeptin ↑)            kurulmaz            (Lanaspa 2018)
                    (E3'te güçlü,    STRES                  │                        (Page 2013)
                    izokalorik       ├→ ChREBP → lipogenez  ├→ V1b → met. sendrom         │
                    insanda zayıf)   └→ paradoksal ROS      ├→ V2 → su tutulması         ▼
                                       (antioksidan         └→ 15.8 yıl sonra         ALIM ↑ ──► KİLO ↑
                                        işe yaramaz)           obezite (Malmö)        (tek yol — Sievenpiper)

İNSÜLİN ──► renal Na tutulması ──► doku Na (Titze) ──► lokal hiperozmolalite ──► polyol ──► [yukarı: DÖNGÜ]
İNSÜLİN ──► hücre şişmesi ──► SWELL1 (adiposit, insan) ──► GRB2/Cav1 ──► PI3K–AKT2 ──► GLUT4, lipid ↑ ──► hipertrofi ──► SWELL1 ↑ [DÖNGÜ]
```

**İki pozitif geri besleme döngüsü** ortaya çıktı: (1) sodyum–polyol–fruktoz–vazopressin–sodyum; (2) hipertrofi–SWELL1–insülin sinyali–hipertrofi. Her halka ayrı ayrı gösterilmiş; **döngü olarak gösterilmemiş** — hipotez.

### Öznenin gözlemleriyle eşleşme

| Gözlem | Ağdaki karşılığı | Durum |
|---|---|---|
| [G09](../04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md)-d fruktoz → şişkinlik | Vazopressin V2 + su tutulması; hücre içi su (Häussinger/SWELL1) | mekanizma var, büyüklük belirsiz (+0.8 pmol/L) |
| [G09 §5](../04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md) cilt altı şişlik | Titze doku sodyumu + vazopressin interstisyel dağılımı | uyumlu |
| [G10](../04_GOZLEMLER/G10-antioksidan-denemesi.md) antioksidan fayda yok/kötü | **Redüktif stres paradoksu** + Ristow mitohormesis | **iki bağımsız mekanizma aynı yönde** |
| [G06](../04_GOZLEMLER/G06-tirzepatide-karbonhidrat-etkilesim.md)-c karbonhidrat → hafiflik kaybı | İnsülin → Na tutulması + hücre şişmesi (SWELL1) + glikojen | uyumlu, üç yol birden |
| [G11](../04_GOZLEMLER/G11-agirlik-kronolojisi.md) sıcak ortam etkili | Terleme → Na kaybı → doku Na ↓ → polyol yolu baskılanır? | **spekülatif** — Na kaybı yolu gösterilmiş, polyol bağlantısı değil |
| [G03](../04_GOZLEMLER/G03-tirzepatide-fruktoz-istah.md) fruktoz iştahı açıyor | Tokluk kurulmaz (Page) + leptin direnci (Lanaspa) → **Sievenpiper sonrası H03'ün tek kalan kilo yolu** | uyumlu, **merkezi** |
| [G12](../04_GOZLEMLER/G12-stevia-sisknlik.md) stevia → şişkinlik | **AĞDA KARŞILIĞI YOK.** Stevia fruktokinaz substratı değil, hiperozmolalite üretmiyor | **açıklanamıyor** — etiket sorusu hâlâ açık |

## 5. TUR SONU DENETİMİ (§10)

- **Hangi iddiam zayıfladı:** H03'ün "fruktoz metabolik yoldan kilo yapar" iddiası — Sievenpiper ile **çürütüldü** (izokalorik). Kalan: davranışsal/iştah yolu.
- **Hangi öngörüm yanlış çıktı:** Ö6'nın insan karşılığı zayıf çıktı (izokalorik değişimde ürik asit artmıyor). Ö7 aranmadı.
- **Aleyhte veri:** Sievenpiper 2012 (D1, n=635). Bu tur yapı olarak aleyhte aramayı içerdi.
- **Beklenmedik:** ChREBP'nin redüktif stresle aktive olması — Tur 08 ile Tur 10'u birleştirdi. Ve SWELL1'in pozitif geri besleme yapısı.
- **Erişim:** Hepsi abstract düzeyi. Sah 2017 ve Goodman 2020 PMC açık — figür düzeyinde okunmalı.

## 6. YENİ ÖLÇÜM ADAYLARI — n-of-1 tasarımına eklendi

| Belirteç | Neyi ölçüyor | Kaynak |
|---|---|---|
| **Plazma kopeptin** | Vazopressin ekseni; obezite öncülü | Malmö |
| **Serum α-hidroksibütirat** | Hepatik redüktif stres | Goodman 2020 |
| Serum ürik asit | Fruktokinaz aktivitesi (insanda zayıf) | — |
| ²³Na-MRI (erişilebilirse) | Doku sodyumu | Titze |

## KAYNAKLAR

- Zhang Y ve ark. *SWELL1 is a regulator of adipocyte size, insulin signalling and glucose homeostasis.* Nat Cell Biol 2017 — [nature](https://www.nature.com/articles/ncb3514) · takip: [pubmed 28873008](https://pubmed.ncbi.nlm.nih.gov/28873008/)
- Lanaspa MA ve ark. *High salt intake causes leptin resistance and obesity in mice by stimulating endogenous fructose production.* PNAS 2018 — [pnas](https://www.pnas.org/doi/pdf/10.1073/pnas.1713837115)
- Enhörning S ve ark. *Copeptin ... in abdominal obesity, diabetes and microalbuminuria: the prospective Malmö Diet and Cancer Study.* IJO 2012 — [pubmed](https://pubmed.ncbi.nlm.nih.gov/22614056/)
- Goodman RP ve ark. *Hepatic NADH reductive stress underlies common variation in metabolic traits.* Nature 2020 — [PMC7536642](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7536642/)
- *ChREBP is activated by reductive stress and mediates GCKR-associated metabolic traits.* Cell Metab 2023 — [cell](https://www.cell.com/cell-metabolism/fulltext/S1550-4131(23)00421-7)
- *Reductive stress — a common metabolic feature of obesity and cancer.* 2024 — [PMC11725146](https://pmc.ncbi.nlm.nih.gov/articles/PMC11725146/)
- Sievenpiper JL ve ark. *Effect of fructose on body weight in controlled feeding trials: systematic review and meta-analysis.* Ann Intern Med 2012 — [doi](https://doi.org/10.7326/0003-4819-156-4-201202210-00007)
