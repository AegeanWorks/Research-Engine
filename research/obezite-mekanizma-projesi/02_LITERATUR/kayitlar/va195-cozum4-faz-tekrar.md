# VA-195 ÇÖZÜM-4 — FAZ-TEKRAR-AVI (T387 AJAR-resolution-4) — TASLAK

> Swarm worker kaydı — gather-only. Tek sorguluk faz-tekrar avı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` (arama-tarama uyarlaması; tek-çalışma çıkarımı değildir).
> Kurallar: figures+supplements only, never abstracts · **FAZ-TAVANI + FAZ-AYRIMI (two-phase separation) her vuruşa uygulandı.**
> Kapsam: ledger / Z / synthesis / iddia-defteri / INDEX'e dokunulmadı. Omurga T373 + T358 kayıtları yeniden okunmadı.
> Durum: **TASLAK** — Fig/Supp doğrulanmadı, iddia üretmez.

---

## ARAMA (exactly ONE search string — 1/1)

- **Arama dizgisi (exact, atama-verbatim, değiştirilmedi):**
  `(wanting AND TITLE_ABS:(weight OR intake) AND TITLE_ABS:(prospective OR cohort))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%28wanting%20AND%20TITLE_ABS%3A%28weight%20OR%20intake%29%20AND%20TITLE_ABS%3A%28prospective%20OR%20cohort%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 316
- **Tarih:** 2026-11-05 (UTC)
- **API version:** 6.9 (Europe PMC `version` alanı)
- **Parametreler:** format=json · pageSize=25 · resultType=core · cursorMark=`*` (ilk sayfa; nextCursorMark=`AoIIQAkzTCg1NTcwODMwNg==`)
- **Not:** Bu kayıtta başka arama dizgisi kullanılmadı; tek sorgu kuralına uyuldu. T387 §3 L2-satırındaki dış `TITLE_ABS(...)` sarmalayıcısı kullanılmadı; atama-dizgisi birebir koşuldu (T373/T380 ile aynı). `wanting` klozu TITLE_ABS-kısıtsızdır (tam-metin-eşleşir) → terim-kirliliği yüksektir; bu beklenen-gürültü eleme-tablosunda belgelendi. hitCount üç-tur replike (T373-cozum2 316 → T380-cozum3 316 → T387-cozum4 316); ilk-25 sıralaması üç turda dahi aynı — indeks-stabil.

## KÜNYE (şablon uyumu — arama düzeyi)

- **Başlık:** VA-195 çözüm-4 faz-tekrar avı — first-25 screen (search-level, tek-çalışma değil)
- **Yazarlar / yıl / dergi:** yok (arama kaydı; aşağıda 25 başlık metadata olarak listeli)
- **DOI / PMID:** yok (arama kaydı düzeyinde tek DOI/PMID atanamaz; bkz. tarama tablosu)
- **Tam metne erişildi mi:** hayır (yalnızca Europe PMC search metadata → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / swarm worker T387 VA-195 AJAR-resolution-4 (L2 faz-tekrar-avı)

## SINIFLANDIRMA

- **D kodu:** atanamaz (search-level; tek-çalışma D kodu verilmedi)
- **E kodu:** atanamaz · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (Fig açılmadı)
- **İlgili katman(lar):** atanamaz (tarama aşaması; L-kayıt; L1–L10 biyoloji katmanına bulgu taşınmaz)
- **İlgili hipotez kartı/kartları:** yok (gather-only; kart eşlemesi yapılmadı)
- **Rakip model bağlantısı:** yok (gather-only)

## TASARIM (tarama yöntemi)

- **Model sistemi:** yok (literatür taraması; insan/hayvan/hücre ayrımı bu düzeyde yapılmadı)
- **n:** toplam hit 316 ; ekrana alınan 25 ; **biyolojik replikat** ___ / teknik replikat ___
- **Süre:** yok (tarama-anlık)
- **Maruziyet / müdahale:** yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __
- **Birincil sonlanım (bu taramanın):** Fig/Supp düzeyinde doğrulanmış prospektif wanting (faz-1) → kilo/alım/adipozite (faz-2) joint'i var mı? (doğrulanmadı)
- **Ölçüm yöntemi:** yok (Fig açılmadı); tarama Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList.result[].id/title/journal` + `inPMC/hasSuppl` üstverisi)
- **Kayıt (registry) no ve protokol uyumu:** yok (K9 — search-levelde değerlendirilemez)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (search-level).
Hücre çalışması ise (§3.4): uygulanamaz (search-level).
> Not: prospektif-wanting taraması olduğundan §3.3/§3.4 işletilmedi.

---

## FAZ-AYRIMI (two-phase separation — okuma ÖNCESİ tanım, her satıra uygulandı)

- **Faz-1 (wanting-sinyali):** bazal/akut wanting / food-reward / striatal-gıda-yanıtı / food-motivation / iştah-kontrol-traiti ölçümü. Faz-1-pozitifi faz-2-kanıtı DEĞİL.
- **Faz-2 (adipozite-kanıtı):** ileriye-dönük ölçümlü kilo / vücut-kompozisyonu / adipozite-kazanımı sonlanımı. Faz-2-yokluğu faz-1-etki-büyüklüğüne taşınamaz.
- **Faz-dışı:** akut-kesitsel / protokol / derleme / validasyon / non-food / non-obez / konu-dışı — faz-hükmüne taşınamaz.
- **FAZ-TAVANI:** faz-etiketi Fig/protokolden doğrulanmadan fazlar arası taşıma YOK. Faz-1 ↔ faz-2 ↔ faz-dışı arası genelleme yapılmadı. Faz-duyarsız gradyan nedensel-kanıt sayılmadı. Aşağıdaki tablonun son sütunu her satırda faz-etiketini taşır.

---

## VERİ  ⟵ *sayılar buraya; yorum yok*

**FAZ-TAVANI uygulaması:** Başlık/metadata'dan sayısal etki büyüklüğü alınmadı. Tavan = 0 Fig-ölçümü; tablo yalnızca bibliyografik taramadır, Fig değeri içermez. Tüm 25 satırda faz-etiketi uygulandı.

**PROSPEKTİF-WANTING uygulaması:** wanting-ölçümü + kilo/alım-sonlanımı + ileriye-dönük-izlem + faz-ayrımı dörtlüsünden biri eksikse kısmi-etiketli; ilk-25'te dördü birden Fig-düzeyinde doğrulanan kayıt yok.

| No | Başlık (Europe PMC title) | Dergi / Yıl | PMID / PMCID / DOI | Fig/Supp durumu | FAZ-AYRIMI + Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|
| 1 | Ultraprocessed Food Intake, Striatal Response to Food Cues, and Adiposity Gain in Children. | JAMA Netw Open / 2026 | PMID 42912392 · PMCID PMC13695063 · DOI 10.1001/jamanetworkopen.2026.40252 | açılmadı (inPMC=Y, hasSuppl=Y → Fig-borcu) | **Faz-1 (striatal-gıda-yanıtı) + Faz-2 (adipozite-kazanımı) başlık-jointi VAR-görünüm** — ELENMEDİ-ancak-SAYILMADI (en-yakın faz-tekrar adayı; UPF-intake + striatal-cue + adiposity-gain üçlüsü başlıkta kuruluyor; abstract okunmadı, Fig/supplement görülmeden prospektif-wanting→adipozite sayısı YOK; FAZ-TAVANI: faz-1 nöral yanıt faz-2 kanıtı DEĞİL) |
| 2 | Modifying effects of folate, vitamin B12 status on associations between metals exposure and mild cognitive impairment incidence: A prospective cohort study of adults living along the Yangtze River, China. | Environ Pollut / 2026 | PMID 42887814 · PMCID yok · DOI 10.1016/j.envpol.2026.129280 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-dışı + konu-dışı (non-food, non-obez)** — ELENDİ: metal-maruziyeti + MCI kohortu; wanting/intake/weight klozları tam-metin/özet gürültüsü; gıda-faz-1 yok, adipozite-faz-2 yok |
| 3 | Exploring Sleep, Energy Balance, and Weight Loss Maintenance After Bariatric Surgery in Adult Females: A Cross-Sectional Study. | Obesity / 2026 | PMID 41565462 · PMCID PMC12933230 · DOI 10.1002/oby.70124 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (kesitsel)** — ELENDİ: başlıkta kesitsel-etiketli; ileriye-dönük wanting→kilo joint'i yok; faz-hükmü YOK |
| 4 | Brain and behavioural responses to food viewing in women during pregnancy and their relationship with metabolic health: study protocol for the FOODY Play Study - a prospective observational study. | BMJ Open / 2026 | PMID 42731837 · PMCID PMC13583829 · DOI 10.1136/bmjopen-2026-119379 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-1-protokolü / Faz-2-sonuç-YOK** — SAYILMADI: food-viewing (faz-1-adayı) + prospektif-gözlemsel etiket VAR ancak protokol (sonuç Fig'i yok); sayı YOK, faz-hükmü YOK |
| 5 | Analyses of neurotoxicity following multiple metal exposures among adults living along the Yangtze River in Anhui Province, China: In vitro experiments with mild cognitive impairment integrating community population cohort. | Ecotoxicol Environ Saf / 2026 | PMID 42710201 · PMCID yok · DOI 10.1016/j.ecoenv.2026.120766 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-dışı + konu-dışı** — ELENDİ: metal-nörotoksisite + MCI; gıda-wanting yok, obezite-faz-2 yok |
| 6 | The Food Motivation Battery [FMB]: preliminary validation of an acute, item-specific measure of food motivation in young adults. | Appetite / 2026 | PMID 41819267 · PMCID yok · DOI 10.1016/j.appet.2026.108535 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-dışı (akut-validasyon)** — ELENDİ: food-motivation (faz-1-benzeri) akut-ölçek-validasyonu; prospektif kilo/alım izlemi yok; akut ≠ prospektif |
| 7 | Does food reward predict changes in weight and body composition during multidisciplinary interventions in adolescents with obesity? Bayesian and frequentist meta-analyses. | Pediatr Obes / 2025 | PMID 40492340 · PMCID yok · DOI 10.1111/ijpo.70029 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-1→Faz-2 joint DERLEME-düzeyinde** — SAYILMADI: food-reward→kilo/kompozisyon başlık-jointi VAR-görünüm ancak meta-analiz (birincil prospektif-wanting Fig'i değil); derleme nedensel-kanıt DEĞİL; FAZ-TAVANI: derleme-düzeyi faz-ayrımı kurulamaz |
| 8 | Understanding obesity treatment choices: a mixed-methods study of patient preferences and shared decision-making. | Transl Behav Med / 2026 | PMID 42533869 · PMCID PMC13424445 · DOI 10.1093/tbm/ibag051 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (kalitatif-tercih)** — ELENDİ: tedavi-tercihi (preference ≠ wanting-ölçümü); wanting→kilo joint'i yok |
| 9 | Biological Aging Mediates the Associations Between Multiple Serum Micronutrients and All-Cause Mortality Among U.S. Adults. | Biol Trace Elem Res / 2026 | PMID 42393351 · PMCID yok · DOI 10.1007/s12011-026-05214-2 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-dışı + konu-dışı** — ELENDİ: mikronütrient + mortalite; gıda-wanting yok, adipozite-faz-2 yok |
| 10 | Associations Between Sleep, Appetite, and Food Reward over 6 Months in Black Emerging Adults-Findings from the Sleep, Health Outcomes and Body Weight (SHOW) Pilot Study. | Nutrients / 2025 | PMID 40732930 · PMCID PMC12299533 · DOI 10.3390/nu17142305 | açılmadı (inPMC=Y, hasSuppl=N) | **Faz-1 (appetite/food-reward) 6-ay-izlem VAR-görünüm / Faz-2 (body-weight) SHOW-açılımında** — ELENMEDİ-ancak-SAYILMADI (başlık-düzeyi kısmi-joint; Fig/supplement görülmeden prospektif-wanting sayısı YOK; FAZ-TAVANI: 6-ay trait-seyri kilo-kanıtı DEĞİL) |
| 11 | Appetite-Control and Eating-Behavior Traits Might Not Be Impacted by a Single Weight-Cycling Episode in Weight-Cycling Athletes: Results of the Wave Study. | Int J Sports Physiol Perform / 2025 | PMID 39870075 · PMCID yok · DOI 10.1123/ijspp.2024-0298 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-1-trait + Faz-2-ters-yön** — ELENDİ: yön weight-cycling→trait (wanting→kilo DEĞİL); atlet-örneklemi; prospektif-wanting→kilo joint'i kurulmadı |
| 12 | The intensive outreach programme for child and adolescent eating disorders: an uncontrolled case series of clinical characteristics and treatment outcomes. | J Eat Disord / 2026 | PMID 42374563 · PMCID PMC13487937 · DOI 10.1186/s40337-026-01664-0 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (non-obez, kontrolsüz-olgu-serisi)** — ELENDİ: yeme-bozukluğu; wanting→adipozite joint'i yok |
| 13 | Experience of Using Wearable Devices for Dietary Management for Chinese Americans With Type 2 Diabetes: One-Group Prospective Cohort Study. | JMIR Diabetes / 2025 | PMID 41037681 · PMCID PMC12490776 · DOI 10.2196/73381 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (tek-kol cihaz-deneyimi)** — ELENDİ: prospektif-kohort etiketli ancak wanting-ölçümü + kilo-joint'i başlıkta yok |
| 14 | Replacing Sedentary Time with Physical Activity and Sleep: A 24-Hour Movement Behaviour Perspective on Appetite Control. | Nutrients / 2025 | PMID 41097240 · PMCID PMC12526340 · DOI 10.3390/nu17193163 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (hareket-davranışı, appetite-kontrol)** — ELENDİ: faz-1-benzeri appetite-kontrol VAR-görünüm ancak prospektif wanting→kilo joint'i başlıkta kurulmadı |
| 15 | Validation of aortic valve calcification quantification on contrast-enhanced computed tomography against ex vivo gravimetric analysis: comparison of fixed Hounsfield unit thresholds and deep learning segmentation. | BMC Cardiovasc Disord / 2026 | PMID 42323538 · PMCID PMC13531888 · DOI 10.1186/s12872-026-06108-w | açılmadı (inPMC=Y, hasSuppl=N) | **Faz-dışı + konu-dışı** — ELENDİ: aort-kalsifikasyonu validasyonu; tam-metin gürültü-vuruşu |
| 16 | Identification and validation of chronic critical illness subphenotypes using urea-creatinine ratio trajectories. | Clin Nutr / 2025 | PMID 40897148 · PMCID yok · DOI 10.1016/j.clnu.2025.08.023 | açılmadı (inPMC=N, hasSuppl=N) | **Faz-dışı + konu-dışı** — ELENDİ: kritik-hastalık subfenotipi; gıda-fazı yok |
| 17 | AutoGluon-based interpretable machine learning for clinical risk stratification of retinopathy of prematurity in very preterm infants. | Front Pediatr / 2026 | PMID 42761332 · PMCID PMC13585999 · DOI 10.3389/fped.2026.1907714 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı + konu-dışı** — ELENDİ: prematüre-retinopatisi ML; tam-metin gürültü-vuruşu |
| 18 | Complications and risk factors of neonatal peripherally inserted central catheters lines. | BMC Pediatr / 2026 | PMID 42116009 · PMCID PMC13330040 · DOI 10.1186/s12887-026-06989-y | açılmadı (inPMC=Y, hasSuppl=N) | **Faz-dışı + konu-dışı** — ELENDİ: neonatal-kateter; tam-metin gürültü-vuruşu |
| 19 | Beyond Body Weight: Mapping Vitamin, Mineral, and Trace-Element Status in Anorexia Nervosa-Scoping Review. | Nutrients / 2026 | PMID 42943021 · PMCID PMC13708111 · DOI 10.3390/nu18203450 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (derleme + non-obez)** — ELENDİ: anoreksiya scoping-review; prospektif-wanting Fig'i yok |
| 20 | Multi-Level Health Outcomes of Local Food Procurement in United States Farm-to-School Programs: a Systematic Review. | Adv Nutr / 2026 | PMID 41482258 · PMCID PMC12857378 · DOI 10.1016/j.advnut.2025.100580 | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-dışı (derleme)** — ELENDİ: sistematik-derleme; birincil prospektif-wanting verisi yok |
| 21 | Decoding unintentional weight loss: How the right questions make a difference. | Clin Nutr / 2025 | PMID 40253812 · PMCID PMC7617719 · DOI 10.1016/j.clnu.2025.04.009 | açılmadı (inPMC=Y, hasSuppl=N) | **Faz-dışı (istenmeyen-kilo-kaybı, klinik-tarama)** — ELENDİ: wanting→kilo prospektif-joint'i başlıkta yok |
| 22 | Toward Precision Obesity Pharmacotherapy: Using the Eating Behavior Phenotype Scale (EFCA) in Real-World Clinical Practice. | Nutrients / 2026 | PMID 42124020 · PMCID PMC13165399 · DOI 10.3390/nu18091419 | açılmadı (inPMC=Y, hasSuppl=N) | **Faz-dışı (kesitsel-fenotip)** — ELENDİ: yeme-davranış-fenotipi (faz-1-benzeri) VAR-görünüm ancak prospektif kilo-joint'i + faz-etiketi başlıkta doğrulanmadı; taşınmadı |
| 23 | Determinants of binge eating and its impact on indicators of obesity among Finnish adolescents - a cohort study. | J Eat Disord / 2024 | PMID 39716307 · PMCID PMC11667981 · DOI 10.1186/s40337-024-01181-y | açılmadı (inPMC=Y, hasSuppl=N) | **Faz-1-benzeri (binge) + Faz-2 (obezite-göstergesi) kohort VAR-görünüm** — ELENMEDİ-ancak-SAYILMADI: binge ≠ wanting (farklı yapı); kohort-etiketli ancak Fig/supplement görülmeden prospektif-wanting sayısı YOK; FAZ-TAVANI: binge-kohortu wanting-kanıtı DEĞİL |
| 24 | Identification and validation of chronic critical illness subphenotypes using urea–creatinine ratio trajectories (AGR-duplikat). | Clin Nutr / 2025 | AGR:IND609286739 · PMCID yok · DOI yok | açılmadı (inPMC=N, hasSuppl=N) | **Duplikat + Faz-dışı** — ELENDİ: #16'nın AGR-indeks-ikizi; ayrı kayıt sayılmadı; gıda-fazı yok |
| 25 | Dietary restraint, binge eating and adherence to an adolescent intensive behavioural weight management intervention: a Fast Track to Health sub-study. | Eat Weight Disord / 2026 | PMID 42240841 · PMCID PMC13451412 · DOI 10.1007/s40519-026-01876-y | açılmadı (inPMC=Y, hasSuppl=Y) | **Faz-1 (restraint/binge) + ara-sonlanım (adherence)** — SAYILMADI: restraint/binge ≠ wanting; sonlanım adherence (kilo/adipozite DEĞİL); faz-1→faz-2 joint'i kurulmadı; FAZ-TAVANI uygulandı |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı. En-yakın gıda-adayı #1 (Alves 2026, JAMA Network Open: intake + striatal-cue + adiposity-gain; inPMC=Y, hasSuppl=Y) dahi Fig/supplement görülmeden sayılmadı. `wanting` klozunun TITLE_ABS-kısıtsız olması #2/#5/#9/#15–#18 tam-metin gürültüsünü açıklar (örn. "wanting to..." cümleleri).
FAZ-TAVANI + FAZ-AYRIMI tüm 25 satırda uygulandı (son sütun); faz-etiketi Fig/protokolden doğrulanmadan fazlar arası taşıma yapılmadı.
Replikasyon notu (T373→T380→T387): hitCount 316 sabit (üç tur); ilk-25 PMIDs/ordering birebir aynı; nextCursorMark tur-bağımlı rotasyonludur (`AoIIQAkzTCg1NTcwODMwNg==` bu turda; içerik-sıralama etkilenmedi).

- **Dağılım ölçüsü:** belirtilmemiş (Fig açılmadı; SEM→SD çevirisi uygulanmadı)
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok (Fig açılmadı)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___ (Fig açılmadı; wanting dozu Fig'de kurulmadı)
- **Zaman seyri:** ___ (Fig açılmadı)
- **Etki büyüklüğü (standardize):** yok (FAZ-TAVANI: başlıktan etki alınmadı)
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış ___ (Fig açılmadı; kohort-kayıp Fig-düzeyinde çekilmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (hiçbir figür okunmadı — K1)
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-05 anlık hitCount=316 geçerlidir, indeks zamanla değişir.
- **Joint-count (doğrulanmış, Fig/Supp düzeyinde):** **0 / 25** (ilk-25 içinde Fig ile doğrulanmış prospektif wanting→kilo/alım/adipozite joint'i yok)
- **Joint-aday (başlık düzeyinde, doğrulanmamış, sayıma dahil değil):** 1 güçlü (#1 Alves-striatal + intake + adiposity-gain) + 1 derleme-joint (#7 food-reward meta-analizi) + 3 kısmi (#10 SHOW 6-ay appetite/reward, #23 binge-kohort, #25 restraint/binge-adherence) + 1 protokol (#4 FOODY Play) — hiçbiri Fig-düzeyinde sayılmadı
- **Geri çekilme:** tarama düzeyinde çekilmedi (aday Fig yok)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=316 olan TEK-string taramada ilk-25'te doğrulanmış prospektif wanting → kilo/alım/adipozite joint'i **YOK (prospective-YOK, Fig-düzeyi)**. Terim-kirliliği baskındır: TITLE_ABS-kısıtsız `wanting` tam-metin "wanting to..." eşleşmeleriyle alakasız kohortları çeker (#2/#5 metal-MCI, #9 mortalite, #15 aort-kalsifikasyonu, #16/#24 kritik-hastalık, #17 ROP, #18 neonatal-kateter = 8/25 saf gürültü). Kalan 17'nin çoğu faz-dışıdır (kesitsel #3, protokol #4, validasyon #6, kalitatif #8, olgu-serisi #12, tek-kol #13, derleme #7/#19/#20).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, prospektif-wanting→kilo ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış joint'in bu TEK-sorguda ilk-25'te bulunamadığını gösterir. #1 Alves (UPF-intake + striatal-cue + adiposity-gain, çocuk) başlık-uyumludur ancak Fig/supplement okunmadan faz-1→faz-2 köprüsü kurulamaz (FAZ-TAVANI). #7 derlemesinden etki çıkarılamaz (K1; derleme nedensel-kanıt DEĞİL). #10 SHOW 6-ay appetite/reward + #23 binge-kohort + #25 restraint-adherence prospektif-wanting sayılmaz (binge/restraint ≠ wanting; adherence ≠ adipozite). #4 FOODY Play protokolden sayı çıkarılamaz.
- **Nedensellik etiketi (K6):** ATANAMAZ · **Gerekçe:** Fig/Supp verisi yok; abstracttan etiket ataması yasak (figures+supplements only). Faz-1/Faz-2 ayrımı Fig-düzeyinde kurulmadan nedensellik kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi hayır (bu turda) ; ayrıştırıcı veri var mı hayır — Fig-düzeyinde yön-testi yok; wanting-önceliği abstract-iddiasından kurulamaz.
- **İnsana çeviri mesafesi:** değerlendirilemez (TASLAK; Fig-düzeyi sıfır)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** okunmadı (kural: never abstracts — bu bölüme abstract cümlesi girilmedi)
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** Fig verisi yok

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** (1) Sorgu `wanting`-kısıtsızdır (TITLE_ABS-dışı): ilk-25'in 8'i saf tam-metin gürültüsüdür; gıda-wanting özgüllüğü düşüktür — 316 isabetin çoğu yanlış-pozitiftir. (2) 316 isabetin yalnızca ilk-25'i başlık+meta ile elendi; 291 isabet tek-tek elenmedi. (3) En-yakın gıda-adayı #1 Alves (hasSuppl=Y, inPMC=Y, OA) Fig-borcu taşır; prospektif-wanting sayılmaz. (4) Omurga T373 + T358 + mevcut-va195-kayıtları bilerek okunmadı (görev yasağı); zincir-bağı kurulmadı. (5) Duplikat (#16 MED vs #24 AGR) indeks-çiftidir; ayrı kayıt sayılmadı.
- **İstatistik sorunları:** hitCount anlıktır; abstract-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (tarama düzeyi) → değerlendirilemez
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih + API-version ile tekrarlanabilir; sonuç kümesi tarih-bağımlıdır

## PROSPEKTİF-SAYIM (FAZ-TAVANI + FAZ-AYRIMI + PROSPEKTİF-WANTING)

- **prospective-count (Fig-düzeyinde doğrulanmış):** 0 — **prospective-YOK**
- **faz-1-count (başlık-düzeyi, doğrulanmamış):** 6 (#1 striatal-cue, #6 FMB-motivation, #7 food-reward-derleme, #10 appetite/reward-6ay, #22 EFCA-fenotip, #4 food-viewing-protokol) — hiçbiri Fig-düzeyinde faz-1 sayılmadı
- **faz-2-count (başlık-düzeyi, doğrulanmamış):** 5 (#1 adiposity-gain, #3 weight-maintenance-kesitsel, #7 weight/body-comp-derleme, #21 weight-loss-klinik, #23 obesity-indicators-kohort) — hiçbiri Fig-düzeyinde faz-2 sayılmadı
- **faz-1+faz-2-joint (başlık-düzeyi, doğrulanmamış):** 1 güçlü (#1) + 1 derleme (#7) + 3 kısmi (#10/#23/#25) — Fig-düzeyinde joint **0/25**
- **Figür-kontrol adayı (sayılmadı):** 1 (#1 Alves 2026, JAMA Network Open, UPF-intake + striatal-response + adiposity-gain, çocuk — yalnızca başlık uyumu; Fig/supplement görülmeden prospektif-wanting sayılmaz) + 1 protokol (#4 FOODY Play — sonuç Fig'i yok) + 1 derleme (#7 Moore — birincil veri değil)
- **FAZ-TAVANI + FAZ-AYRIMI uygulaması:** tüm 25 satırda uygulandı (tablo son sütunu); faz-etiketi Fig/protokolden doğrulanmadan faz-1 ↔ faz-2 ↔ faz-dışı arası taşıma yapılmadı. Faz-duyarsız gradyan nedensel-kanıt sayılmadı. Fig görülse dahi faz-duyarlılık-analizi tavan-aşımı değil tavan-belirtimidir.
- **PROSPEKTİF-WANTING uygulaması:** wanting-ölçümü + kilo/alım-sonlanımı + ileriye-dönük-izlem + faz-ayrımı dörtlüsünden biri eksikse kısmi-etiketli; ilk-25'te dördü birden başlıkta kuran Fig-doğrulanmış kayıt yok.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #1 Alves 2026 (PMID 42912392, PMCID PMC13695063, hasSuppl=Y, OA) — Fig + supplement striatal-yanıt/intake/adipozite-kazanımı prospektif-joint kontrolü için aday (bu turda okunmadı); #10 SHOW (PMID 40732930, PMCID PMC12299533) — 6-ay appetite/reward-seyri karışım-notu; #23 Lehto 2024 kohort (PMID 39716307, PMCID PMC11667981) — binge≠wanting ayrım-notu
- **Açtığı veri açığı:** wanting/striatal-yanıt + ileriye-dönük kilo/alım/adipozite değişiminin aynı-popülasyon joint Fig'iyle gösterilmesi açığı sürüyor; TITLE_ABS-kısıtsız `wanting` terim-kirliliği nedeniyle gıda-özgül sorgu-iyileştirmesi ayrı tur konusu (bu görev TEK-sorgu ile sınırlı)

## SONRAKİ ADIM (bu turda yapılmadı)

1. #1 Alves için tam-metinsel Fig + supplement prospektif striatal-yanıt/intake/adipozite-kazanımı kontrolü (faz-ayrımıyla).
2. Gerekirse cursorMark ile 26–316 taraması (bu tur kapsam-dışı — exactly ONE string, first-25 screen).

(End of file — T387 VA-195 cozum4-faz-tekrar · tek-dize · TASLAK · Fig-düzeyi 0/25 · FAZ-TAVANI 25/25)
