# ÇALIŞMA KAYDI — S01.4 T307-K5 ADVERSARİAL KARŞI-KANIT AVI (yaş-cinsiyet gradyanını sıfırlayan en güçlü kanıt)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "kilo-artışı belirli yaş-cinsiyet hücrelerinde yoğunlaşır (kadın 20–29, erkek 60–74 en dik; Advance Data 347 Tablo 7)". Bu kayıt SADECE gradyanı SIFIRLAYAN kanıtı taşır: (a) homojen-kayma/dağılım eleştirisi (hücre-ortalaması kuyruk-şişmesinin özetidir; Penman-Johnson/Razak/Flegal çizgisi), (b) kompozisyon-artefaktı (hücre-içi yaş-kayması + örneklem-tasarım değişimi + yanıt-düşüşü), (c) gradyanı TERSİNE çeviren kesit/kohort/ülke serisi (2021–23 kesit-tepesi + CARDIA-boyuna + AusDiab).
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsiz her hücre Fig-borcu işaretlendi, sayı UYDURULMADI. **Lehte-bulgular bu kayda yazılmadı** (Advance 347'nin hücre-fark sayıları T307-P1 kayıttadır, buraya taşınmadı).
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — A-kolu tam-metin (Penman) + B-kolu birincil-metot + C-kolu web-birincil tablo düzeyindedir; abstract-düzeyinde kalan her hücre Fig-borcu işaretlidir.

---

## ARAMA KÜNYESİ (S01.4 T307-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST + web (CDC/NCHS birincil dokümanları, CDC Data Brief HTML/PDF aynaları), 2000–2026
- **S_A1 (dağılım-şekil):** `"changing shape of the body mass index distribution"` → **hitCount 1** (2026-11-04, `resultType=core`); isabet: Penman AD, Johnson WD. *Prev Chronic Dis* 2006;3(3):A74 (PMID 16776875, PMCID PMC1636707)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22changing%20shape%20of%20the%20body%20mass%20index%20distribution%22&format=json&resultType=core`
- **S_A2 (dağılım-ikili):** `EXT_ID:10918526` → **hitCount 1** (Flegal KM, Troiano RP. *Int J Obes* 2000;24:807–818, DOI 10.1038/sj.ijo.0801232); `EXT_ID:27935518` → **hitCount 1** (Razak F ve ark. *Am J Clin Nutr* 2016;104:1497–1507, DOI 10.3945/ajcn.115.127357)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10918526&format=json&resultType=core` ve `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27935518&format=json&resultType=core`
- **S_A3 (devam-serisi):** `EXT_ID:30707668` → **hitCount 1** (Fryar CD ve ark. *Natl Health Stat Report* 2018;(122):1–16, PMID 30707668)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30707668&format=json&resultType=core`
- **S_C1 (boyuna-ters):** `EXT_ID:27569121` → **hitCount 1** (Dutton GR ve ark. *Obesity* 2016;24:1962–1968, DOI 10.1002/oby.21573, PMCID PMC5004783); `EXT_ID:10905529` → **hitCount 1** (Lewis CE ve ark. *Am J Epidemiol* 2000;151:1172–1181); `"Changes in the rates of weight and waist circumference gain"` → **hitCount 1** (Peeters A ve ark. *BMJ Open* 2014;4:e003667, PMID 24440794, PMCID PMC3902308)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:27569121&format=json&resultType=core` ; `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:10905529&format=json&resultType=core` ; `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Changes%20in%20the%20rates%20of%20weight%20and%20waist%20circumference%20gain%22&format=json&resultType=core`
- **S_C2 (kesit-ters):** `EXT_ID:39808758` → **hitCount 1** (Emmerich SD ve ark. NCHS Data Brief 508, 2024, DOI 10.15620/cdc/159281)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39808758&format=json&resultType=core`
- **S_B (kompozisyon-web):** Europe PMC-dışı birincil-çekiş: CDC `ad/ad347.pdf` metin-çıkarımı (websearch-özeti) + NCHS OverviewBrief 2021–2023 + NHANES Tutorials (SampleDesign/Weighting) + Analytic Guidelines 2011–12 (web-özet düzeyi)
- **Tam-metin erişimi:** Penman `PMC1636707/fullTextXML` okundu (Fig 1/Fig 2 + metin-hükümleri → hüküm üretir); Flegal/Razak/Fryar/Dutton/Lewis/Peeters Europe PMC-abstract + PubMed-özet düzeyinde kaldı (**Fig-borcu**, iddia üretmez); db508 CDC-HTML/PDF veri-tabloları websearch-ayna-özetleriyle çapraz-tutarlı alındı (doğrudan `cdc.gov` çekişi 403 → web-birincil-özet düzeyi, aşağıda dürüstlük notu); Adv-Data-347 Methods-cümlesi P1-tam-metin + websearch-PDF-metin-çıkarımıyla çift-doğrulandı.
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** S01.4 turu T307-K5 adversarial avı: A (dağılım-şekil: Penman-Johnson/Flegal-Troiano/Razak) + B (kompozisyon-artefaktı: hücre-içi yaş-kayması + tasarım-değişimi) + C (tersine-çeviren kesit/kohort serisi: db508-2021–23 + CARDIA-boyuna + AusDiab)
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial kayıt (birincil çalışma değil); tur S01.4, T307-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Penman PMID 16776875 / PMCID PMC1636707 · Flegal PMID 10918526 / DOI 10.1038/sj.ijo.0801232 · Razak PMID 27935518 / DOI 10.3945/ajcn.115.127357 · Fryar PMID 30707668 · Dutton PMID 27569121 / PMCID PMC5004783 · Lewis PMID 10905529 · Peeters PMID 24440794 / PMCID PMC3902308 · Emmerich-db508 DOI 10.15620/cdc/159281)
- **Tam metne erişildi mi:** kısmen (Penman tam-metin XML okundu → hüküm üretir; Adv-347 Methods P1-tam-metininden devralındı → hüküm üretir; db508 veri-tabloları web-birincil-özet düzeyinde → yön-hükmü; geri-kalan abstract/web-özet → o kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır (Penman eki yok; db508 ek-tablosu bu tura çekilmedi — borç)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T307-K5

## SINIFLANDIRMA
- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; A-kolu ekolojik-dağılım, B-kolu metot/örneklem, C-kolu D9-gözetim/kohort)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim-derlemesi) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + gözetim-artefaktı/dağılım)
- **İlgili hipotez kartı/kartları:** S01.4 yaş-cinsiyet ters-desen sorusu (T307-P1 hedef-kayıt; falsifikatör hattı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST + CDC/NCHS birincil web-dokümanları + hakemli-özet taraması; insan/hayvan/hücre yok (literatür + resmî-istatistik taraması)
- **n:** A: Penman Mississippi-BRFFS 1990–2003 kesitsel-dağılım + atıf-kohortlar (Minnesota Heart Health, Norveç Nord-Trøndelag, NHANES III, CARDIA-atıfı) ; B: NHES/NHANES 5-dalga metot-notu + NHANES 1999–2023 tasarım-kılavuzları ; C1: NHANES Ağu2021–Ağu2023 kesiti (db508) ; C2: CARDIA n=5.109/5.115 genç-erişkin (18–30) 10/25-yıl boyuna + AusDiab n=11.247 taban / n=3.351 üç-dalga-tamamlayan ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler A: 1985→2006, B: 1960→2023, C: 1985→2023
- **Maruziyet / müdahale:** üç adversarial kol (S_A1/S_A2/S_A3 + S_B-web + S_C1/S_C2, dizeler aynen yukarıda) + hedefli web-birincil çekiş (Penman-XML, CDC-PDF-metin, OverviewBrief, db508-aynaları)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hücre-ortalaması gradyanını açıklayan dağılım-içi kuyruk-payını Fig-düzeyinde kilitle; (2) ham-hücre-farkına giren hücre-içi-yaş/tasarım payının birincil-metot dayanağını kilitle; (3) gradyanı SIFIRLAYAN/TERSİNE-çeviren en az bir Fig-tablo-düzeyi karşı-seri çıkar; (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize` yukarıda; Penman `fullTextXML` etiket-sıyırma; CDC-PDF/HTML websearch-metin-çıkarımı + ayna-tutarlılık
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (tarama + insan gözetimi/kohort derlemesi)

Hücre çalışması ise (§3.4):
- uygulanamaz (tarama + insan gözetimi/kohort derlemesi)

_(Bu kayıt adversarial tarama-derlemesidir; yukarıdaki iki blok uygulanmaz — boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| S_A1 | `"changing shape of the body mass index distribution"` | 2026-11-04 | yok | **1** |
| S_A2a | `EXT_ID:10918526` (Flegal-Troiano 2000) | 2026-11-04 | yok | **1** |
| S_A2b | `EXT_ID:27935518` (Razak 2016) | 2026-11-04 | yok | **1** |
| S_A3 | `EXT_ID:30707668` (Fryar 2018 NHSR-122) | 2026-11-04 | yok | **1** |
| S_C1a | `EXT_ID:27569121` (Dutton-CARDIA 25-yıl) | 2026-11-04 | yok | **1** |
| S_C1b | `EXT_ID:10905529` (Lewis-CARDIA 10-yıl) | 2026-11-04 | yok | **1** |
| S_C1c | `"Changes in the rates of weight and waist circumference gain"` (AusDiab) | 2026-11-04 | yok | **1** |
| S_C2 | `EXT_ID:39808758` (Emmerich-db508 2024) | 2026-11-04 | yok | **1** |
| S_B | web-birincil (CDC ad347-PDF + OverviewBrief + Tutorials) | 2026-11-04 | Europe PMC-dışı | hitCount yok (web) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Penman Fig 1 şematik + Fig 2 Mississippi histogram-piksel-değerleri okunmadı (metin/atıf sayıları alındı); db508 Fig 1/Fig 3 eğri-pikselleri okunmadı (veri-tablosu yüzdeleri alındı); CARDIA/AusDiab Fig/Tab detayları borç (V5).

### V2. A — dağılım-şekil kolu: hücre-ortalaması kuyruk-şişmesinin özetidir (Fig-düzeyi: Penman; abstract-düzeyi: Flegal/Razak)

**A1. Penman AD, Johnson WD. 2006 (PMID 16776875, PMC1636707 — tam-metin XML okundu, bu turda yeniden doğrulandı):**

| Girdi | Sayı / aynen-metin | Kaynak |
|---|---|---|
| Rose tek-popülasyon-öngörüsü (eleştirilen) | "within a single population over time, an increase in the mean value ... would represent an upward shift ... in the entire population distribution" (Fig 1A şeması) | metin + Fig 1A |
| Yazar-karşı-şeması | "more correctly described by a positively skewed distribution and ... degree of skewing has increased; ... proportionately much more shifting ... at the upper end than the lower (Figures 1B and 1C)" | metin + Fig 1B/1C |
| Minnesota Heart Health | "the greatest increase over time in BMI ... occurred in the upper part of the distribution curve" (cinsiyet-ayrımı bu kayda çekilmedi) | metin (Ref 9 atfı) |
| Norveç Nord-Trøndelag | "the BMI distribution curve shifted to the right over time" | metin (Ref 10 atfı) |
| NHANES III grafiği | "increasing skewness in the distribution of BMI for all sex–age groups and a greater shift in the upper part of the distribution" | metin (Ref 11–12 atfı = Flegal hattı) |
| Mississippi 1990→2003 | "positively skewed and has become increasingly skewed over time" (BRFSS kesitsel-verisi; Fig 2 üst-1990 / alt-2003 + bindirilmiş-normal) | Fig 2 + başlık |
| Ortalama-prevalans korelasyonu (Mississippi) | **R = 0.93** (mean-BMI ↔ obezite-prevalansı; çarpık-dağılımda da güçlü-korelasyon gösterimi) | metin (Ref 13 tez-atfı) |
| Kohort-notu (CARDIA-atıfı) | "weight gain is greatest in those already overweight at baseline" + "results may not be generalizable to the larger population" | metin (Ref 14–15 atfı) |
| Rose-alıntı (eleştirilen sabit-varyasyon) | "Proportionately speaking, there is as much movement at the lower part ... as at the upper, with the 'coefficients of variation' ... being roughly constant" | metin (Ref 7 atfı) |
| Simülasyon-iddiası | "by progressively increasing the ... coefficient of variation, a log-normal curve can be shown to change shape ... with an increase in the mean and the prevalence of extreme values but with little shift in the lower end" (sayı yok, mekanik-gösterim) | metin |

- Dürüstlük notu: Fig 2'nin histogram-kova-sayıları bu kayda PİKSEL-olarak okunmadı (sayı-borcu değil, yöntem-sınırı); hüküm metin+şema+R-değeridir. Mississippi BRFSS öz-bildirime dayanır (ölçülmüş-NHANES değildir) → çeviri-mesafesi aşağıda.

**A2. Flegal KM, Troiano RP. 2000 (PMID 10918526 — abstract-düzeyi, Fig-borcu; tam-metin kapalı, `inEPMC=N/inPMC=N`):**

| Girdi | Sayı / aynen-metin | Kaynak |
|---|---|---|
| Kapsam | NHANES III (1988–94) vs önceki kesitsel-temsilî anketler; yetişkin 20–74 + çocuk 6–17; Tukey mean-difference grafikleri | abstract (Methods) |
| Yön (tüm cinsiyet-yaş-hücreleri) | "For all sex-age groups, there was increasing skewness with a greater shift in the upper part of the distribution so that, within each group, the heaviest subgroup was heavier in NHANES III than in prior surveys" | abstract (Results, aynen) |
| Alt-kısım | "For the youngest children, the lower part of the distribution showed virtually no change" | abstract (Results, aynen) |
| Yaş-gradyanı-içi | "With increasing age the whole distribution tended to shift upward slightly, suggesting an increase in BMI across the entire population" | abstract (Results, aynen) |

**A3. Razak F ve ark. 2016 (PMID 27935518 — abstract-düzeyi, Fig-borcu; tam-metin kapalı):**

| Girdi | Sayı / aynen-metin | Kaynak |
|---|---|---|
| Tez | "there is considerable evidence of a widening of the BMI distribution in populations over time" + "the idea of using statistical measures of a population solely on the basis of means and the assumption that populations ... change uniformly over time may not fully capture the true nature of changes" | abstract (aynen-özet) |
| Politika-çıkarımı | "implications for the balance between universal and targeted strategies" (sayı yok) | abstract |

- **Dağılım ölçüsü:** A1 R-değeri (Pearson, ham-seri); A2–A3 dağılım YOK (abstract).
- **Baz değer (K8):** A1 Mississippi 1990-dağılımı (Fig 2-üst; kova-sayıları bu kayda alınmadı); A2 NHANES-öncesi-dalgalar (baz-sayılar bu kayda alınmadı — borç).
- **Doz–yanıt (K4):** yok (dağılım-şekil tartışması).
- **Zaman seyri:** A1 1990→2003 (Mississippi) + NHANES-III-karşılaştırması; A2 NHANES-III-vs-önceki; A3 popülasyon-serisi (yıl-detayı abstract-dışı — borç).
- **Etki büyüklüğü (standardize):** hesaplanmadı.
- **Dropout / kayıp veri:** BRFSS-yanıt-oranı bu kayda çekilmedi — borç.
- **Yalnızca figürden okunabilenler:** Penman-Fig 2 kova-yükseklikleri + Fig 1 eğri-kayma-miktarları okunmadı (metin-hükmü alındı).

### V3. B — kompozisyon-artefaktı kolu (birincil-metot + tasarım-kılavuzu; sayı-üretmez, ham-farkı kirletir)

**B1. Adv Data 347 Methods-uyarısı (P1-tam-metinden devralındı + CDC-PDF-metin-çıkarımıyla çift-doğrulandı, bu turda websearch-özetiyle yeniden doğrulandı):**

| Girdi | Aynen-metin / sayı | Kaynak |
|---|---|---|
| Hücre-içi-yaş-kayması | "All models included interaction terms for age and survey because mean age within an age group (e.g., 20–29 years) may have varied by survey." | s.2 Methods (P1-tam-metin + `cdc.gov/nchs/data/ad/ad347.pdf` metin-çıkarımı) |
| Toplam-vs-hücre | "Tests for trends on the total groups of adults (20–74 years of age) were done on age-adjusted values; consequently, no interaction terms were included" (hücreler HAM-hücre, toplamlar yaş-düzeltilmiş) | s.2 Methods |
| Trend-testi | WALD-F, anlamlılık 0.05; tüm-hücre p<0.05 (dipnot-1, P1-Tablo 7) | s.2 + Tablo-dipnotu |
| RSE-eşiği | RSE >%30 eşiği — tüm-hücreler geçti (s.1–2) | Methods |

- Hüküm-değeri: ham-hücre-farkı (P1'deki +13.1/+14.9 bu kayda TAŞINMADI) bu kompozisyon-kaymasını İÇERİR; model-etkileşimle düzeltir ama ham-farkı ayrıştırmaz → miktar P1'de borç (V1–V3 açık).

**B2. NHANES tasarım-değişimi + yaş-kompozisyonu uyarıları (web-birincil-özet düzeyi; doğrudan-CDC çekişi 403, search-özeti + kılavuz-alıntısı):**

| Girdi | Aynen-özet | Kaynak |
|---|---|---|
| Ağu2021–Ağu2023 hane-seçimi | "all the people ... ages 0–19 years and 60 years and older were selected ... 20–59: one at random (1–3 eligible) / two (4+)" + temas-azaltma + çok-modlu-tarama | NCHS OverviewBrief 2021–2023 (websearch-özeti) |
| Alt-grup-uyarısı | "sample sizes are higher for persons ages 60 and older and lower for younger age groups" + "estimates for age and race-Hispanic origin subgroups ... may show unexpected patterns" + "Analysts should use caution when combining August 2021–August 2023 with earlier cycles" | OverviewBrief (websearch-özeti, aynen) |
| Aşırı-örneklem-tarihçesi | 2007-öncesi Meksika-kökenli→tüm-Hispanik; 2011-12 Asya-eklemesi; 2021–23 ırk-örneklemesizliği (COVID-temas-azaltma); yaş-örneklemesi her-dönem-farklı | NHANES Tutorials-SampleDesign + Health-United-States-NHANES-sayfası (websearch-özeti) |
| Yaş-standardı (trend-karşılaştırma) | 20–74-trend: 20–39 %43.32 / 40–59 %40.62 / 60–74 %16.06 (NHANES-III-kılavuzu; 20+-trend: 20–39 %39.66 / 40–59 %37.18 / 60+ %23.16) — ham-hücre ile düzeltilmiş-toplam karıştırılmamalı | Analytic Guidelines 2011–12 (websearch-özeti) |
| Yanıtsızlık-arka-planı | 2013–16 nonresponse-soruşturması: domain-analizleri 0–19 / 20–59 / 60+; "Nonresponse bias is variable dependent"; 2017–18 ek-ağırlık-düzeltmeleri (T305-K5'ten devralındı, sayı-borcu yok) | NCHS 2013–16 nonresponse-executive-summary (websearch-özeti) |

**B3. Fryar CD ve ark. 2018 devam-serisi (PMID 30707668 — abstract-düzeyi, Fig-borcu):**

| Girdi | Aynen-özet | Kaynak |
|---|---|---|
| Kapsam | n-ağırlık 45.047 / boy 46.481 / bel 43.169 / BKİ 44.859; 1999–2000→2015–16; yaş + ırk/Hispanik-kırılımlı | abstract (Methods) |
| Paralel-artış | "Since 1999, mean weight, waist circumference, and BMI increased for all age groups, for non-Hispanic white and Mexican-American men and women, and for non-Hispanic black women" | abstract (Results, aynen) |
| Dönem-bağımlılığı (ırk-cinsiyet) | "Among non-Hispanic black men, weight, waist circumference, and BMI increased until 2005-2006 and then remained level" | abstract (Results, aynen) |
| Asya-null | "No significant trends were seen in any of the four body measures for non-Hispanic Asian men and women (data available only for 2011-2016)" | abstract (Results, aynen) |

- **Dağılım ölçüsü:** B1 WALD-F p + SE (P1'de); B2 ağırlıksız-yanıt-oranları (T305-K5'te); B3 yok (abstract).
- **Baz değer (K8):** uygulanamaz (metot-kolu).
- **Doz–yanıt (K4):** yok.
- **Zaman seyri:** B1 1960–2002 (5 dalga); B2 1999→2023 (tasarım-kırılmaları); B3 1999→2016.
- **Etki büyüklüğü (standardize):** hesaplanmadı.
- **Dropout / kayıp veri:** B-kolunun KONUSU kayıp-veri/tasarım-kaymasıdır (ham-hücre-n'leri P1'de; tasarım-ağırlık-detayı borç).
- **Yalnızca figürden okunabilenler:** OverviewBrief-ağırlık-bölümü Fig/Tab'ı + 2013–16 nonresponse-Fig'leri bu kayda çekilmedi — borç.

### V4. C — gradyanı TERSİNE çeviren karşı-seriler (Fig/tablo-düzeyi: db508 web-birincil; boyuna-kohort abstract-düzeyi)

**C1. Emmerich SD ve ark. NCHS Data Brief 508, Ağu2021–Ağu2023 (DOI 10.15620/cdc/159281 — CDC-HTML veri-tabloları + PDF-metin; doğrudan-`cdc.gov` çekişi 403, çok-aynalı-search-özetiyle çapraz-tutarlı, bu turda yeniden doğrulandı):**

| Sonlanım (20+; BKİ≥30 obezite / ≥40 şiddetli; ölçülmüş) | Sayı (aynen) | Kaynak |
|---|---|---|
| Obezite-toplam | **%40.3** (erkek %39.2 / kadın %41.3; toplamda ve hiçbir-yaş- grubunda M–F farkı YOK) | Fig 1 + Tablo 1 (CDC-HTML veri-tablosu; `cdc.gov/nchs/products/databriefs/db508.htm` + `db508.pdf` aynaları: govinfo/vivaupr/foxnews-static) |
| Obezite-yaş-tepesi | 40–59 **%46.4** > 20–39 **%35.5** ve 60+ **%38.9** ("This pattern was seen in both men and women") | Fig 1-metni + Tablo 1 |
| Şiddetli-obezite-toplam | **%9.4** (erkek %6.7 / kadın %12.1; toplamda ve HER-yaş-grubunda kadın>erkek) | Fig 3 + Tablo 3 |
| Şiddetli-yaş-tepesi | 20–39 **%9.5** ve 40–59 **%12.0** > 60+ **%6.6**; erkeklerde en-yüksek 40–59; kadınlarda 20–39-ve-40–59 > 60+ | Fig 3-metni + Tablo 3 |
| 10-yıl-trend | yaş-düzeltilmiş obezite ANLAMLI-değişmedi; şiddetli **%7.7→%9.7** arttı (2013–14→2021–23) | Fig 4 + Tablo 4 |

- Dürüstlük notu: yaş-bantları db508'de 20–39/40–59/60+ (Advance-347 10-yıllık-hücreleriyle BİREBİR-değil) → aynı-parametre falsifikasyonu DEĞİL, yön-kanıtıdır. Doğrudan-HTML çekişi 403 verdiği için yüzde-noktaları search-ayna-özetlerinden alındı; beş-ayna (cdc/restoredcdc/govinfo/vivaupr/foxnews-static) birebir-tutarlıdır; SE/örneklem-hücre-detayı (Tablo 1/3 tam-satırları) bu kayda çekilmedi — borç. Kesit-prevalans-tepesi ≠ boyuna-kazanç-hızı (yorum-bölümünde ayrıldı).

**C2. CARDIA boyuna-tersi (abstract-düzeyi, Fig-borcu; tam-metin `PMC5004783?pdf` 403/500 → sayı-üretmez):**

| Girdi | Sayı / aynen-metin | Kaynak |
|---|---|---|
| Dutton-25yıl-kapsam | n=5.109 siyah-beyaz E/K, 18–30 (1985–86) → 43–55 (2010–11); zaman-vs-yaşlanma ayrıştırmalı lineer/nonlineer modeller | abstract (Methods) |
| Dutton-zaman-bileşeni | "nonlinear trends in time-related weight gain in W, with larger weight gains early that attenuated at subsequent exams. Time-related trends were linear in M" | abstract (Results, aynen) |
| Dutton-yaşlanma-bileşeni | "nonlinear trends in aging-related weight gain in BM, BW, and WM, with the greatest weight gains at younger ages. Aging-related trends were linear in WW" + "overweight or obesity in early adulthood had greater attenuation ... during middle adulthood" | abstract (Results, aynen) |
| Dutton-hüküm | "aging-related weight gain is greatest in the 20s and may begin attenuating as early as the mid-30s among some groups" | abstract (Conclusions, aynen) |
| Lewis-10yıl-seküler-hız | Afrikalı-Amerikalı-kadın **0.96 kg/yıl** (%95 CI: 79, 1.13 [kaynakta-baskı-eksik-ondalık aynen]) → Beyaz-kadın **0.55 kg/yıl** (%95 CI: 0.41, 0.69); HER-ırk-cinsiyette anlamlı-seküler-kazanç, HER-takip-aralığında | abstract (Results, aynen) |
| Lewis-şiddetli-yayılım | "prevalence of severe obesity (BMI ≥40) doubled in all race-sex groups" + "significant weight increases related to aging during their early to midtwenties" (her-grup) | abstract (Results, aynen) |

**C3. AusDiab yavaşlama-testi (PMID 24440794 — abstract-düzeyi, Fig-borcu):**

| Girdi | Sayı (aynen) | Kaynak |
|---|---|---|
| Kapsam | taban n=11.247 (≥25 yaş); üç-dalgayı-tamamlayan n=3.351; 1999/2000 → 2004/05 → 2011/12; yaş-düzeltilmiş-karışık-modeller | abstract (Methods) |
| Kilo-hızı | dönem-1 **0.34 kg/yıl** → dönem-2 **0.13 kg/yıl**; fark **0.11 kg/yıl** (%95 CI 0.06–0.15) DAHA-AZ | abstract (Results) |
| Bel-hızı | dönem-1 **0.43 cm/yıl** → dönem-2 **0.46 cm/yıl**; fark **0.07 cm/yıl** (%95 CI 0.01–0.12) DAHA-FAZLA | abstract (Results) |
| İstisnalar (adversarial-aleyhine-dürüstlük) | "Lesser annual weight gain ... was not seen for those with greatest area-level socioeconomic disadvantage, or in men over the age of 55" + "increase was greatest in men aged 55+ years" (bel) | abstract (Results, aynen) |

- **Dağılım ölçüsü:** C1 % + SE (Tablo-SE'leri bu kayda çekilmedi — borç); C2 kg/yıl + %95 CI; C3 kg/yıl + cm/yıl + %95 CI.
- **Baz değer ve mutlak ölçek (K8):** C1 2021–23 kesit-prevalansları (yukarıda); C2 1985–86 taban-ağırlığı (sayı-borcu); C3 dönem-1-hızları (0.34/0.43).
- **Doz–yanıt (K4):** yok (dönem/yaş-trendleri).
- **Zaman seyri:** C1 2013–14→2021–23 (4-dalga) + 2021–23 kesit-yaş-tepesi; C2 1985→2011 (5-ölçüm) + 1999/2000→2011/12 (3-ölçüm); C3 dönem-1-vs-dönem-2.
- **Etki büyüklüğü (standardize):** hesaplanmadı.
- **Dropout / kayıp veri:** CARDIA-25yıl-kayıp + AusDiab-üç-dalga-tamamlayıcı-seçilimi (n=3.351/11.247) bu kayda çekilmedi — borç; db508-son-dalga yanıt-oranı T305-K5'te (%25.6 muayene).
- **Raporlanan ama tabloda olmayanlar:** db508 Tablo-1/3 SE-örneklem-satırları + Fig-4-eğri-değerleri (borç); Dutton Tablo-2-spline-eğimleri + Fig-ek-yörüngeler (borç); Peeters Tablo-cinsiyet-yaş-hücre-hızları (borç).

### V5. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- Flegal-Troiano 2000 (PMID 10918526): hücre-içi-Tukey-mean-difference Fig'leri + persentil-kayma-miktarları borç (kütüphane/tez-borcu).
- Razak 2016 (PMID 27935518): dağılım-genişlemesi Fig/Tab'ı + ülke-paneli borç.
- Fryar-2018 NHSR-122 (PMID 30707668): Tablo-1/2 (yaş-kırılımlı-ortalama-kütle) + Tablo-7 (BKİ) doğrudan-çekilemedi (CDC-403) → 1999–2016 hücre-gradyan-sayıları BORÇ; abstract-yön-hükmüyle yetinildi.
- Dutton-2016 (PMID 27569121): Tablo-2-spline + Fig-yörüngeler borç (`fullTextXML` 500, HTML 403).
- Lewis-2000 (PMID 10905529): Tablo-yaş-seküler-ayrışımı borç (kapalı-erişim).
- Peeters-2014 (PMID 24440794): Tablo-cinsiyet-yaş-hücre-hızları + Ek-Tablo borç (abstract-aşıldı-hüküm-verilmedi).
- db508 (DOI 10.15620/cdc/159281): Tablo-1/3 tam-SE-satırları + Fig-4-trend-tablosu + Supplement borç (doğrudan-çekiş 403 notuyla).
- Adv-347→db508 yaş-bant-harmonizasyonu (10-yıllık-hücre ↔ 20–39/40–59/60+) NHANES-mikroverisiyle hesaplanmadı — açık-veri-açığı.
- Penman-Fig-2 kova-sayıları + Mississippi-BRFFS-yanıt-oranı borç.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (A) Hücre-ortalaması gradyanı dağılım-içi-heterojenliği gizler: tam-metin Penman'da TÜM-cinsiyet-yaş-hücrelerinde çarpıklık-artışı + üst-kısımda-daha-büyük-kayma (Flegal-hattı), Mississippi'de giderek-çarpık-dağılım (Fig 2) ve ortalama-prevalans-korelasyonu R=0.93'ün çarpık-dağılımda da görülmesi, Rose-homojen-kayma (Fig 1A) varsayımını BKİ-için geçersiz kılar. En-dik-hücre-okuması ("kadın-20–29 / erkek-60–74 duyarlı") yerine "her-hücrede-ağır-kuyruk-çeker" okuması Fig-düzeyinde güçlenir; Flegal'in "en-ağır-alt-grup daha-ağır" + "genç-çocuk-alt-kısım-değişmez" + "yaşla-tüm-dağılım-hafif-yukarı" üçlüsü hücre-ortalama-sıralamasının kuyruk-kompozisyonuna bağımlı olduğunu gösterir (abstract-düzeyi, yön-tutarlı).
  - (B) Ham-hücre-farkı kompozisyon-kirlidir: Adv-347'nin kendi-Methods-cümlesi hücre-içi-ortalama-yaşın dalgalar-arası değiştiğini itiraf eder ve toplamları yaş-düzeltip hücreleri HAM-bırakır → P1'deki ham-sıralama yaş-kompozisyonunu İÇERİR (miktar-ayrışmadı). 2021–23-tasarım-kırılması (60+-tam-seçim / 20–59-kısıt + ırk-örneklemesizliği + "unexpected patterns" + birleştirme-uyarısı) ve dönem-bağımlı-ırk-cinsiyet-seyri (Fryar: siyah-erkek 2005–06-platosu + Asya-null; tüm-yaş-ortak-artışı) gradyanın dönem-tasarım-bağımlı olduğunu gösterir; evrensel-yaş-cinsiyet-biyolojisi okuması zayıflar.
  - (C) Gradyan TERSİNE-döner: 2021–23-kesitinde obezite-tepesi 40–59'dadır (%46.4 > %35.5/%38.9, iki-cinsiyette), 60+ EN-DÜŞÜK-değilse-bile-tepe-DEĞİLDİR; şiddetlide 60+ AÇIK-ARA-en-düşüktür (%6.6 < %9.5/%12.0) ve erkek-tepesi 40–59, kadın-tepesi 20–39+40–59'dur — "erkek-yaşlı-en-ağır / kadın-genç-en-ağır" 1960–2002-sıralamasının 2021–23-kesit-karşılığı YOKTUR (bant-farkı-notuyla). Boyuna-CARDIA'da yaşlanma-kazancı EN-BÜYÜK-20'lerdedir ve 30'ların-ortasında sönümlenir (Dutton) + ırk-cinsiyet-hızı 0.96-vs-0.55 ile yaş-cinsiyetten-BÜYÜKTÜR (Lewis) → kesitsel-"yaşlı-erkek-en-dik" boyuna-tersle çelişir. AusDiab'da kilo-hızı YAVAŞLADI (0.34→0.13, fark-0.11) → monoton-artış varsayımı kırılır (yaşlı-erkek/bel-istisnası dürüstlükle not edildi).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Dağılım-çarpıklığı gradyanı ÇÜRÜTMEZ (falsifikasyon-değil): kuyruk-şişmesi hücre-sıralamasını AÇIKLAR-ama-SİLMEZ; ortalama-fark hâlâ gerçektir, mekanik-duyarlılık-çıkarımı yasaktır.
  - Hücre-içi-yaş-kayması MİKTAR-kanıtı DEĞİLDİR (uyarı-cümlesi etki-büyüklüğü vermez); tasarım-uyarıları YANLILIK-kanıtı DEĞİLDİR (katılım-düşüşü ≠ seçilim-yanlılığı; NCHS "giderilemeyen-major-bias-bulunamadı" hükmü T305-K5'tedir).
  - db508-kesit-tepesi boyuna-kazanç-hızı DEĞİLDİR (prevalans ≠ insidans; sağkalım + kohort + ilaç-baskısı karışır; GLP-1-baskısı T305-K5 B2'dedir). Bant-farkı (10-yıllık ↔ 20–39/40–59/60+) birebir-karşılaştırma YASAKLAR; yön-kanıtıdır.
  - CARDIA-temsilî-DEĞİLDİR (4-kent, siyah-beyaz, 18–30-girişli) → ABD-geneli-falsifikasyon DEĞİL, mekanik-yön-kanıtıdır. AusDiab-yaşlı-erkek-istisnası tersine-çevirmeyi SINIRLAR (saf-ters-yok).
  - S-dizeleri-hitCount'ları literatür-büyüklüğü DEĞİLDİR (S_B-web + S_C-genişlik-notu).
- **Nedensellik etiketi (K6):** KORELE (A: ekolojik-dağılım; B: metot/tasarım-ekolojisi; C: kesit + kohort-ekolojisi) · **Gerekçe:** üç-kolda da maruziyet-manipülasyonu yok; hiçbiri hücre-trendini nedensel-ayrıştırmaz, yalnızca "belirli-hücre-duyarlı" mekanik-okumaya artefakt-şüphesi düşürür
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (trend/dağılım-artefaktı taraması) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** A1-Mississippi-BRFFS (öz-bildirim, tek-eyalet) UZAK; A2-NHANES-III YAKIN; B-doğrudan-ABD (NCHS-içi, YAKIN); C1-doğrudan-ABD-kesit (YAKIN, bant-farklı); C2-CARDIA-kentsel-siyah-beyaz (ORTA); C3-Avustralya (UZAK, tanım-farklı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - Penman-Johnson: "Rose-popülasyon-stratejisi BKİ-için-en-iyi-olmayabilir; ... obezite-önleme ... üst-kısma/üst-kuyruğa (kısmen-yüksek-risk-önlemeye-dönüş) odaklanmayı-yeniden-düşünmeli" (tam-metin-hüküm; Fig-borcu-değil).
  - Flegal-Troiano: "derin-çevresel-belirleyiciler + yüksek-duyarlıklı-popülasyon kombinasyonu; prevalans-artışının-nedenleri kısmen-tüm-popülasyondaki-artışı-anlayarak-aranmalı" (abstract-hüküm; Fig-borcu).
  - Razak: "ortalamaya-dayalı-ölçüler + homojen-değişim-varsayımı popülasyon-sağlığını-tam-yakalamaz; evrensel-vs-hedefli-dengeyi-etkiler" (abstract-hüküm; Fig-borcu).
  - Fryar-2018: "1999'dan-beri-tüm-yaşlarda-artış (siyah-erkek-2005–06-platosu + Asya-null-istisnalarıyla)" (abstract-hüküm; Fig-borcu).
  - Dutton: "yaşlanma-kazancı-en-büyük-20'ler, 30'ların-ortasında-sönümlenebilir; son-yıllardaki-yavaşlama-kısmen-desteklenir" (abstract-hüküm; Fig-borcu).
  - Lewis: "seküler-kazanç-sürüyor ama büyüklük-ırk-cinsiyete-göre-farklı" (abstract-hüküm; Fig-borcu).
  - Peeters: "kilo-kazancı-yavaşlıyor-ama-yaşlı-erkek/dezavantajlıda-değil; bel-için-aynı-değil" (abstract-hüküm; Fig-borcu).
  - NCHS-OverviewBrief: "eski-döngülerle-birleştirmede-dikkat + alt-grup-beklenmedik-örüntü + ek-ağırlık-metotları" (kurumsal-hüküm; web-özet).
  - db508: "40–59-tepesi (iki-cinsiyet) + şiddetli-kadın-fazlalığı (her-yaş) + obezite-plato/şiddetli-artış" (web-birincil-hüküm; SE-satırları-borç).
- **Veriyle uyumlu mu:** Penman-tam-metin evet (R + Fig-açıklamaları + atıf-yönleri metinle birebir); Adv-347-Methods-cümlesi evet (P1 + PDF-metin birebir); db508-yüzdeleri evet (beş-ayna birebir-tutarlı); Flegal/Razak/Fryar/Dutton/Lewis/Peeters için **uyum-hükmü VERİLEMEZ** (Fig-borcu).
- **Fark nerede:** NCHS'in "major-bias-yok" + "ağırlık-telafisi" hükümleri B-okumasını SINIRLAR (bu kayıt NCHS-hükmünü devralmaz, yalnızca raporlar); AusDiab-yaşlı-erkek-istisnası C-tersini SINIRLAR; bant-farkı C1-birebirliğini SINIRLAR.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (i) Üç-kol farklı-kanıt-seviyesindedir (A-tam + B-metot + C-karma) — tek-kayıtta-toplanması sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR. (ii) A1-BRFFS öz-bildirim + tek-eyalet (Mississippi-bellwether-iddiası yazar-iddiasıdır, kanıt-değil) → NHANES-ölçülmüş-dağılıma genelleme YOKTUR. (iii) B2-web-özetleri doğrudan-PDF-çekişiyle doğrulanamadı (403) → ayna-tutarlılığına-dayanır, SE-satır-borcu-var. (iv) C1-kesit ≠ C2-boyuna (prevalans-tepesi kazanç-hızı-değil) → iki-ters FARKLI-parametredir, toplanamaz. (v) C2-CARDIA temsilî-değil (4-kent) + C3-AusDiab kayıp-seçilimi (3.351/11.247) → genelleme-sınırlı. (vi) Yaş-bant-uyumsuzluğu (10-yıllık ↔ 20–39/40–59/60+) harmonize-edilmedi.
- **İstatistik sorunları:** Penman-R=0.93 ekolojik-korelasyon (nedensel-değil) + çoklu-hücre-düzeltmesi YOK; db508-SE'leri bu-kayıda-alınmadı (anlamlılık-hükmü CDC-t-testine-emanet); CARDIA/AusDiab-CI'ları abstract-düzeyinde (model-detayı-borç); Flegal-Tukey-grafikleri NİTEL-görsel (etki-büyüklüğü-yok); çoklu-karşılaştırma-düzeltmesi C2/C3'te raporlanmadı-borç.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Penman-intramural-UMMC/CDC-PCD (kamu); Flegal-NCHS-intramural; Razak-RWJ + Harvard (kâr-amacı-gütmeyen); Fryar/Emmerich-NCHS-intramural; CARDIA-NHLBI-sözleşmeleri; AusDiab-BakerIDI + devlet-fonları (detay-borcu).
- **Tekrarlanabilirlik (K10):** A1-metni XML-düzeyinde-iç-tutarlı + Flegal-atfıyla-dış-tutarlı (yön-güçlü); B1-P1 + PDF-metin-çift-tutarlı (güçlü); C1-beş-ayna-tutarlı (yön-güçlü, SE-borçlu); C2-Dutton↔Lewis-yön-tutarlı (hız-miktarı-model-borçlu); C3-tek-kohort (bağımsız-tekrar-YOK); ham-hücre-yaş-standardize-tekrarı + bant-harmonize-tekrarı YOK (açık-veri-açığı).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "kilo-artışı kadın-20–29 + erkek-60–74-hücrelerinde-biyolojik-olarak-yoğunlaşır" (A: kuyruk-artefaktı + B: hücre-içi-yaş/tasarım-kiri + C: kesit-tepesi-40–59 ve boyuna-tepe-20'ler-tersliği) ; "ham-hücre-sıralaması doğal-seyir-hızıdır" (B: ham-hücre-kompozisyon-içerir + C: kesit≠boyuna) ; "tüm-dönemlerde-aynı-hücre-en-dik" (B3-dönem-bağımlı-plato + C3-yavaşlama) ; "ağırlıklandırma tüm-dönem-karşılaştırılabilirliği-garantiler" (B2: tasarım-kırılması + birleştirme-uyarısı; garanti-değil, metot-güvencesi)
- **Bu çalışmanın zayıflatMAdığı (dürüstlük-sınırı):** "ABD-1960–2002-ham-hücre-farkı Tablo-7'deki-sıralamadadır" (P1-Fig/Tab-hükmü bu-üç-kolla çürütülmedi; A-kuyruk-açıklaması + B-miktarsız-uyarı + C-parametre-farkı nedeniyle falsifikasyon TAMAMLANMADI — T307-falsifikatör-hattı AÇIK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Flegal-2000 tam-metin (Tukey-Fig'leri); Razak-2016 tam-metin (Tablo/Fig); Fryar-2018 NHSR-122 Tablo-1/2/7 (kütüphane-PDF-borcu: 1999–2016-hücre-gradyanı); Dutton-2016 Tablo-2-spline + Fig-yörüngeler; Lewis-2000 Tablo-seküler/yaş-ayrışımı; Peeters-2014 Tablo-cinsiyet-yaş-hücre-hızları; db508 Tablo-1/3-tam-SE-satırları + Fig-4-trend-tablosu; NCHS-2017–18-nonresponse-bias-raporu + 2013–16-executive-summary-Fig'leri; NHANES-mikroveri yaş-standardize-hücre-trendi (V1–V3-borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) B-ayrıştırma (Tablo-7-hücre-farklarının hücre-içi-ortalama-yaş + yaş-standardize-hücre-trendiyle-ayrışması; NHANES-kamu-mikroverisiyle-hesaplanabilir) ; C-bant-harmonizasyonu (10-yıllık-hücre ↔ 20–39/40–59/60+; 1960→2023-hücre-köprüsü) ; C-birebir-karşı-seri (ABD-dışı yetişkin-yaş-cinsiyet-kazanç-hızı; NCD-RisC-şiddetli-kuyruk-genişletmesi)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=%22changing%20shape%20of%20the%20body%20mass%20index%20distribution%22&format=json&resultType=core
# hitCount=1 (2026-11-04) · isabet: Penman AD, Johnson WD. 2006, PMID 16776875, PMC1636707
# Fig 1A (Rose-homojen) vs Fig 1B/1C (carpiklik-artisi) + Fig 2 Mississippi-1990/2003 + R=0.93 — tam-metin hukmu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:10918526&format=json&resultType=core
# hitCount=1 (2026-11-04) · Flegal KM, Troiano RP. 2000, DOI 10.1038/sj.ijo.0801232
# "all sex-age groups increasing skewness, greater shift upper, heaviest heavier" — abstract-duzeyi, Fig-borcu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:27935518&format=json&resultType=core
# hitCount=1 (2026-11-04) · Razak F ve ark. 2016, DOI 10.3945/ajcn.115.127357
# "widening of BMI distribution, uniform-change invalid" — abstract-duzeyi, Fig-borcu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:30707668&format=json&resultType=core
# hitCount=1 (2026-11-04) · Fryar CD ve ark. 2018, PMID 30707668
# "increased for all age groups; black men until 2005-06 then level; Asian null" — abstract-duzeyi, Fig-borcu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:27569121&format=json&resultType=core
# hitCount=1 (2026-11-04) · Dutton GR ve ark. 2016, DOI 10.1002/oby.21573, PMC5004783
# "aging gain greatest younger ages (BM/BW/WM nonlinear); greatest in 20s, attenuating mid-30s" — abstract-duzeyi, Fig-borcu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:10905529&format=json&resultType=core
# hitCount=1 (2026-11-04) · Lewis CE ve ark. 2000, DOI 10.1093/oxfordjournals.aje.a010167
# sekuler 0.96 (CI 79,1.13 aynen) vs 0.55 (0.41,0.69) kg/yil; siddetli ikiye-katlandi tum-irk-cinsiyet; yaslanma erken-ort-20ler — abstract-duzeyi, Fig-borcu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=%22Changes%20in%20the%20rates%20of%20weight%20and%20waist%20circumference%20gain%22&format=json&resultType=core
# hitCount=1 (2026-11-04) · Peeters A ve ark. 2014, PMID 24440794, PMC3902308
# 0.34->0.13 kg/yil (fark 0.11 [0.06,0.15]); bel 0.43->0.46 (fark 0.07 [0.01,0.12]); istisna 55+-erkek — abstract-duzeyi, Fig-borcu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:39808758&format=json&resultType=core
# hitCount=1 (2026-11-04) · Emmerich SD ve ark. NCHS Data Brief 508, 2024, DOI 10.15620/cdc/159281
# obezite 40-59 %46.4 > 20-39 %35.5 / 60+ %38.9 (iki-cinsiyet); siddetli 20-39 %9.5 / 40-59 %12.0 > 60+ %6.6; E %6.7 / K %12.1 — web-birincil-ozet duzeyi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1636707/fullTextXML
# Penman tam-metin (bu turda okundu): Fig 1/Fig 2 + R=0.93 + atif-yonleri bu kayda alindi
# Fig 2 kova-sayilari piksel-okunmadi; BRFSS oz-bildirim notu dusuldu

WEB (birincil, Europe PMC-disi):
- https://www.cdc.gov/nchs/data/ad/ad347.pdf (Methods: "mean age within an age group ... may have varied by survey" + age-adjusted-toplam vs ham-hucre + WALD-F; P1-tam-metinle cift-dogrulandi)
- https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023 (hane-secimi 0-19/60+-tam + 20-59-kisit; "unexpected patterns" + birlestirme-uyarisi — websearch-ozeti)
- https://wwwn.cdc.gov/nchs/nhanes/tutorials/SampleDesign.aspx + Weighting.aspx + Health-United-States-NHANES-sayfasi (asiri-ornekleme-tarihcesi + yas-standardi oranlari)
- https://wwwn.cdc.gov/nchs/data/nhanes/analyticguidelines/13-16-nonresponse-executive-summary.pdf (domain 0-19/20-59/60+; variable-dependent-bias)
- db508 aynalari (dogrudan-cdc 403; cok-ayna-tutarli-search-ozeti):
  https://cdc.gov/nchs/products/databriefs/db508.htm +
  https://cdc.gov/nchs/data/databriefs/db508.pdf +
  https://www.govinfo.gov/content/pkg/GOVPUB-HE20_6200-PURL-gpo234106/pdf/GOVPUB-HE20_6200-PURL-gpo234106.pdf +
  https://static.foxnews.com/foxnews.com/content/uploads/2024/09/db508.pdf
# yuzde-noktalari (46.4/35.5/38.9; 9.5/12.0/6.6; 6.7/12.1) bes-ayna birebir-tutarli; SE-satirlari borc
```

(End of file — T307-K5, 2026-11-04)
