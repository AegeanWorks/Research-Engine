# VA-195 ÇÖZÜM-4 (T387 AJAR-resolution-4) — 2024-2026 MAKRO DAĞILIM VALIDATION GÜNCELLEME — TASLAK (doğrulanmadı)

> Round: T387 VA-195 AJAR-resolution-4 — Task: exactly ONE search string (2024-2026 macro distribution validation update).
> Yöntem: figures+supplements only, never abstracts. DAĞILIM-TAVANI + YÖN-TAVANI uygulandı.
> Durum: **TASLAK** — REST hitCount + first-25 alındı ancak hiçbir aday Fig/Supplement düzeyinde doğrulanmadı; sayı uydurulmadı, abstract'tan veri alınmadı.
> Kural: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı · omurga va195 + T373 / T358 yeniden okunmadı · yeni dosya yalnızca toplama.

---

## KÜNYE
- **Başlık:** 2024-2026 craving/"macronutrient" + obesity/weight makro-dağılım güncelleme taraması (Europe PMC TITLE_ABS)
- **Yazarlar / yıl / dergi:** — (seri taraması; tek çalışma değil)
- **DOI / PMID:** — (seri taraması; Fig-doğrulanan aday YOK)
- **Tam metne erişildi mi:** hayır (seri taraması; yalnızca arama çıktısı hedeflendi → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / literature swarm worker (T387 VA-195 cozum4-guncelleme)

## SINIFLANDIRMA
- **D kodu:** D0 (seri taraması; tek çalışma sınıflandırması yok)
- **E kodu:** — · **Gerekçe:** kullanılan doz = — ; insanda ölçülen aralık = — ; oran = — kat
- **İlgili katman(lar):** — (tek çalışma yok; TASLAK atama yok)
- **İlgili hipotez kartı/kartları:** — (TASLAK; kart bağlanmadı)
- **Rakip model bağlantısı:** — (TASLAK)

## TASARIM
- **Model sistemi:** insan kilo/ağırlık makro-dağılım + craving hedefli literatür taraması (başlık+özet alanı, 2024-2026 penceresi)
- **n:** toplam 1 arama, 69 isabet, ilk-25 ekranı yapıldı (Fig açılmadı) ; grup başına uygulanamaz ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** —
- **Maruziyet / müdahale:** — (tarama; müdahale yok; DAĞILIM-TAVANI aşağıda)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __
- **Birincil sonlanım (önceden belirlenmiş):** Europe PMC hitCount + ilk-25 başlık taraması + update-found? (Fig-düzeyi evet/hayır)
- **Ölçüm yöntemi:** Europe PMC REST `search` (resultType=core, pageSize=25) — doğrudan ölçüm yok; figures+supplements only: abstract cümlesi veri sayılmaz
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] yok (insan makro-dağılım taraması hedeflendi; Fig yok)

Hücre çalışması ise (§3.4):
- [ ] yok (insan makro-dağılım taraması hedeflendi; Fig yok)

## ARAMA — TEK SORGU (exactly ONE search string)
- **Kullanılan sorgu (verbatim, tek sorgu; başka sorgu çalıştırılmadı):**
  `TITLE_ABS:((craving OR "macronutrient") AND TITLE_ABS:(2024 OR 2025 OR 2026) AND TITLE_ABS:(obesity OR weight))`
- **Anlam (parantez notu):** (craving OR "macronutrient") AND (2024 OR 2025 OR 2026) AND (obesity OR weight), iç-içe `TITLE_ABS:` sarmallı — Europe PMC sözdiziminde atipik; servis döndü ancak ilk-25 başlıkları sorgunun daraltıcı davranmadığını gösteriyor (yıl-tokenleri özet-içi sayı + smoking-craving + konu-dışı baskın).
- **REST URL (denenen, encode edilmiş):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28craving%20OR%20%22macronutrient%22%29%20AND%20TITLE_ABS%3A%282024%20OR%202025%20OR%202026%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20weight%29%29&format=json&pageSize=25&resultType=core`
- **Tarih (UTC):** 2026-11-05 ~09:29 UTC (görev damgası 09:29:38Z)
- **hitCount:** 69 (`hitCount` alanı; `resultList.result` 25 döndü, pageSize=25)
- **İlk-25 tarama:** Başlık/metadata düzeyinde yapıldı; Fig/Supplement açılmadı (kural gereği VERİ sayılmaz). Tam liste aşağıda.

| # | PMID / ID | Yıl | Başlık (tam) | Neden Fig-düzeyinde update DEĞİL |
|---|---|---|---|---|
| 1 | 42942981 | 2026 | Artificial Intelligence-Driven Dietary Assessment Software: A Structured Narrative Review of Technological Advances, Persistent Measurement Error and Barriers to Clinical Translation. | derleme-yöntem; makro-dağılım joint-Fig YOK; Fig açılmadı → TASLAK-dışı |
| 2 | 42897694 | 2026 | Influence of GLP-1-Based Pharmacotherapies on Eating Behavior, Appetite, and Energy Intake in Adults With Overweight or Obesity: A Systematic Review and Meta-Analysis. | iştah/enerji-alımı derlemesi; craving/makro-oran Fig YOK; Fig açılmadı |
| 3 | 42498030 | 2026 | Perspectives on the Protein Recommendations in the 2025-2030 Dietary Guidelines for Americans. | perspektif/görüş; yıl-tokeni başlıkta (2025-2030); dağılım-validasyon Fig YOK |
| 4 | PPR1183969 | 2026 | Appetite Dysregulation as a Driver of Weight Regain After GLP-1 Receptor Agonist-Induced Weight Loss: A Systematic Review | preprint derleme; appetite başlıkta AMA craving/makro-dağılım Fig doğrulanmadı |
| 5 | 42731837 | 2026 | Brain and behavioural responses to food viewing in women during pregnancy and their relationship with metabolic health: study protocol for the FOODY Play Study - a prospective observational study. | protokol; sonuç-Fig YOK (hasSuppl=Y olsa da konu protokol); craving-dağılım joint YOK |
| 6 | 42936370 | 2026 | Hepatic metabolic reprogramming after metabolic and bariatric surgery: Gene-nutrition interactions and precision nutrition. | bariatrik derleme; makro-dağılım Fig YOK |
| 7 | 42189538 | 2026 | Once-Weekly Semaglutide in Adults With Daily Cigarette Use: A Randomized Clinical Trial. | sigara-craving RCT'si; yemek-craving/makro-dağılım DEĞİL; kilo sekonder |
| 8 | 42799596 | 2026 | Nutritional Interventions for Weight Loss in Lactating Women: A Comprehensive Systematic Review of Clinical Trials. | laktasyon derlemesi; makro-oran joint-Fig YOK |
| 9 | 41515130 | 2025 | Dietary and Behavioral Strategies for Weight Loss and Weight Loss Maintenance: A Narrative Review. | anlatı-derlemesi; Fig-validasyon YOK |
| 10 | 42106813 | 2026 | Effects of personalized nutrition on cardiometabolic biomarkers in adults with overweight or obesity: a systematic review and meta-analysis of randomized controlled trials. | kişiselleştirilmiş-beslenme derlemesi; makro-dağılım joint-Fig doğrulanmadı |
| 11 | 42734908 | 2026 | Individually Targeted Human Milk Fortification: A Randomized Clinical Trial. | anne-sütü fortifikasyonu; obezite makro-dağılımı DEĞİL |
| 12 | 42868688 | 2026 | Contemporary nutritional strategies in severe burn care: A systematic review and meta-analysis on glutamine supplementation, vitamin C, and macronutrient ratios. | yanık-bakımı; "macronutrient" geçiyor AMA obezite/kilo-dağılım DEĞİL |
| 13 | PPR1245131 | 2026 | Self-Reported Side Effects Among Reddit Users Taking Nonapproved Retatrutide | preprint sosyal-medya öz-bildirimi; Fig-validasyon YOK |
| 14 | 41829986 | 2026 | Personalised Nutrition in Obesity and Prediabetes: Do Genotypes Matter? | genotip-derlemesi; makro-dağılım Fig YOK |
| 15 | 42095221 | 2026 | Translating nutrition science into national policy: comparative assessment of the 2025-2030 U. S. Dietary Guidelines and the Italian Mediterranean-based guidelines. | politika-karşılaştırması; craving/dağılım Fig YOK |
| 16 | 40897637 | 2025 | Real-World Efficacy and Safety of Setmelanotide in Adults With Monogenic or Syndromic Obesity: A Prospective Cohort Study. | monogenik-obezite kohortu; makro-dağılım/craving Fig YOK |
| 17 | 41373949 | 2025 | Macronutrient, Micronutrient Supplementation and Monitoring for Patients on GLP-1 Agonists: Can We Learn from Metabolic and Bariatric Surgery? | başlıkta "Macronutrient" AMA derleme/öğrenim-sorusu; eklemli makro-dağılım + kilo-kompozisyon joint-Fig doğrulanmadı (hasSuppl=N); Fig açılmadı |
| 18 | 41079472 | 2025 | Anti-obesity Medication (Naltrexon/ Bupropion) in Obesity Management: Single-Centre Early Experience. | tek-merkez deneyim; makro-dağılım Fig YOK |
| 19 | 41288225 | 2026 | Impact of Malnutrition on the Course of Helminth Infection and the Associated Immune Response. | malnütrisyon-helmint; obezite makro-dağılımı DEĞİL ("weight" özet-gürültüsü) |
| 20 | 39858209 | 2025 | Impact of Hypocaloric Diets on Weight Loss and Body Composition in Obese Dogs: A Meta-Analysis. | köpek-obezitesi (hasSuppl=Y olsa da tür-dışı); insan DAĞILIM-TAVANI-dışı |
| 21 | 41857743 | 2026 | Smoking cessation with CBT and mindfulness: study protocol for a randomized controlled trial. | sigara-craving protokolü; yemek-craving DEĞİL; kilo sekonder-sonlanım; sonuç-Fig YOK |
| 22 | 41107910 | 2025 | Circadian nutrition and obesity: timing as a nutritional strategy. | sirkadiyen-derleme; makro-dağılım joint-Fig YOK |
| 23 | 41578493 | 2026 | Comprehensive effects of aerobic training and dietary intervention on anthropometric and body composition parameters in obese adolescents. | ergen egzersiz+diyet; makro-oran joint-Fig doğrulanmadı; Fig açılmadı |
| 24 | 42433278 | 2026 | Effect of engineered mesoporous silica particles with tailored pore size on glycaemic control in individuals with prediabetes or type 2 diabetes: a randomised, double-blind, placebo-controlled SHINE trial. | silika-partikül glisemi RCT'si; "macronutrient uptake" özet-cümlesi; craving/makro-dağılım Fig DEĞİL |
| 25 | 41697556 | 2026 | GLP-1 receptor agonists and smoking cessation: therapeutic promise beyond glycemia. | sigara-craving derlemesi; yemek-craving/makro-dağılım DEĞİL; Fig açılmadı |

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (yok — figures+supplements only; abstract'tan sayı alınmadı) |  |  |  |  |  |  |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — yok; TASLAK; baz EI + makro-% + baz kilo Fig'siz kurulamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi ___ ; monotonik mi ___ ; eğrinin şekli ___
- **Zaman seyri:** ___
- **Etki büyüklüğü (standardize):** —
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış —
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** — (figür okunmadı; abstract'tan okuma yapılmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Tek sorgu 69 isabet döndürdü; ilk-25 başlık/metadata taramasında insan makro-dağılım validasyon Fig-sinyali YOK (1 makro-başlık #17 derleme-sorusu AMA joint-Fig doğrulanmadı; 1 köpek-makro #20 tür-dışı; 3 sigara-craving #7/#21/#25 yemek-craving DEĞİL; kalanlar derleme/protokol/politika/konu-dışı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** hitCount=69 yenilik kanıtı DEĞİLDİR; başlık-sayısı Fig-sinyali değildir; #17 makro-başlık-varlığı dağılım-başarısı sayılmaz; #20 köpek-makro insan-dağılımı sayılmaz; sigara-craving yemek-craving sayılmaz; #3/#15 başlıktaki 2025-2030 kılavuz-yılı yayın-penceresi sayılmaz; hasSuppl=Y bayrağı tek başına Fig-kanıtı DEĞİLDİR.
- **Nedensellik etiketi (K6):** verilemez (TASLAK) · **Gerekçe:** doğrulanmış makro-dağılım/Fig yok; başlık/metadata taraması nedensellik taşımaz; YÖN-TAVANI altında GEREKLİ/YETERLİ/KATKILI/İZİN-VERİCİ/KORELE dahi verilemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi ___ ; ayrıştırıcı veri var mı ___ (TASLAK — veri yok; craving-öncesi/makro-sonrası zaman-sırası Fig'siz ayrıştırılamaz)
- **İnsana çeviri mesafesi:** —

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** — (kural: never abstracts; doldurulmadı)
- **Veriyle uyumlu mu:** — · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Sorgudaki iç-içe `TITLE_ABS:` sarmalı Europe PMC sözdiziminde atipik; servis sonuç döndürdü AMA daraltıcı davranmadı (yıl-tokenleri + smoking-craving + konu-dışı baskın). Tam metin okunmadı; Fig/Supplement doğrulanmadı; tek-sorgu kuralı gereği normalize sorgu denenmedi — koordinatöre sorulmalı.
- **İstatistik sorunları:** hitCount var (69) AMA joint-count yok; ilk-25 Fig-düzeyi joint-sayısı = 0 (doğrulanmadı); makro-%/EI/SD/SEM ayrımı yapılamadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** —
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı ___ ; etki büyüklüğü tekrarda ___

## DAĞILIM-TAVANI + YÖN-TAVANI (uygulama kaydı)
- **DAĞILIM-TAVANI:** (i) makro-dağılım iddiası = eklemli Fig/Supplement joint'i ister (makro-%EI + toplam EI + kilo/kompozisyon aynı Fig zincirinde); (ii) öz-bildirim/derleme/politika/protokol tek başına dağılım sayılmaz; (iii) craving tek başına dağılım sayılmaz, yemek-craving + makro-%EI eklemi Fig'siz kurulmaz; (iv) sigara-craving yemek-craving sayılmaz; (v) köpek/hayvan-makro insan-dağılımı sayılmaz; (vi) başlıkta 2024/2025/2026 geçmesi yayın-penceresi sayılmaz; (vii) abstract-cümlesi + hasSuppl bayrağı tek başına Fig-kanıtı DEĞİLDİR. Sonuç: bu tavan altında doğrulanmış makro-dağılım joint-sayısı = 0 (TASLAK; sonuçsuz).
- **YÖN-TAVANI:** K6 hükmü `hüküm yok` tavanında tutuldu; KORELE dahi verilmedi (eklemli Fig yok); makro-dağılım → kilo-sonucu yönü kurulmadı; craving-betimi mekanizma-nedenselliği olarak okunmadı; derleme-varlığı etki-hükmüne çevrilmedi; VA-195 AJAR statüsü bu kayıtla değişmez.
- **Sonuç:** Bu tavanlar altında VA-195 için doğrulanmış güncelleme sayısı = 0 (doğrulanmadı).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (TASLAK; iddia-defterine işlenmedi — kural gereği dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** — (Fig-doğrulama adayı YOK; #17 GLP-1-makro derlemesi + #2 GLP-1-yeme-davranışı derlemesi Fig-öncelikli okuma adayı olarak ana oturuma bırakıldı — bu kayıtta öncelik-sırası DEĞİLDİR)
- **Açtığı veri açığı:** Aynı verbatim sorgunun normalize edilmiş karşılığıyla (alan-önekleri düzeltilmiş) retry + #17/#2/#10'un Fig/Supplement öncelikli kontrolü ana oturumda.

---
**Hüküm:** update-found? = HAYIR (Fig-düzeyinde 0; 69 isabetten ilk-25'te doğrulanmış sinyal YOK) · durum = **TASLAK** · Fig = doğrulanmadı · K6 = hüküm yok · K7 = ayrıştırılamadı
