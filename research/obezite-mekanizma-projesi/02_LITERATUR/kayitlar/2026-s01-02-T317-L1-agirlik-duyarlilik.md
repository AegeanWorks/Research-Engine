# ÇALIŞMA KAYDI — S01.2 T317 L1 TEK-DİZE TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metin düzeyinden alındı, abstract'tan taşınan her sayı kaynağıyla işaretlendi. Tam-metinsizlerden sayı UYDURULMADI; Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.2 turu T317 — TEK arama-dizesi taraması (L1): NHANES nonresponse / weighting + trend / bias (ağırlık-duyarlılık taraması)
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.2, T317
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (Haddad-2020 PMC9356284 HTML okundu: Fig + Tablo 1/2/3 + metin; Salerno-2025 PMC12636266 HTML kısmen okundu: Abstract + Giriş/Metot + Tablo 1; Fakhouri-2020 + diğer adaylar abstract/core-düzeyi → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır (Haddad eTable/eFigure/eAppendix çekilmedi → CI-detay borcu; Salerno Appendix A çekilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T317-L1

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama)
- **İlgili hipotez kartı/kartları:** S01.2 NHANES trend-muhakeme hattı; T317 ağırlık-duyarlılık falsifikatör-kolu (nonresponse + örneklem-ağırlığı + konum-değişkenliği trend/bias'ı sürüklüyor mu; ham-vs-ağırlıklı ayrışması)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu **45** (hitCount=45, pageSize=100 → 45/45 tek dilimde çekildi) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** TEK arama-dizesi, aynen:
  - `TITLE_ABS:(NHANES) AND TITLE_ABS:(nonresponse OR "non-response" OR weighting) AND TITLE_ABS:(trend OR bias)` + filtre `PUB_YEAR:[2000 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'u al; (2) adayların figür/tam-metnine bak; ağırlık-duyarlılık / muhakeme-yanlılığı Fig-kanıtlarını öne çıkar (ham-vs-ağırlıklı karşılaştırması yapanlar özellikle); (3) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=100`, `format=json`; sıralama S01.2 relevans sırası (manuel rank: NHANES nonresponse + alternatif-ağırlık Fig'i > ham-vs-ağırlıklı bias-analizi > survey-weighting metodolojisi > trend + weighting-beyanı > konu-dışı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrı (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| L1 tek-dize | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(NHANES)%20AND%20TITLE_ABS:(nonresponse%20OR%20%22non-response%22%20OR%20weighting)%20AND%20TITLE_ABS:(trend%20OR%20bias)%20AND%20PUB_YEAR:%5B2000%20TO%202026%5D&format=json&pageSize=100&resultType=core` <br> Sorgu: `TITLE_ABS:(NHANES) AND TITLE_ABS:(nonresponse OR "non-response" OR weighting) AND TITLE_ABS:(trend OR bias)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **45** (45/45 tek dilim) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Haddad-2020 Fig + Tablo 1/2/3 sayıları aşağıda (V3); Salerno-2025 abstract-RHR sayıları aşağıda (V4); diğer adaylardan Fig-sayısı ALINMADI (Fig-borcu, V6).

### V2. Aday eleme (45 → S01.2-relevanlar; başlık/özet-düzeyi, relevans sırasıyla)

| # | PMID / PMCID | Yıl / dergi | Tip | S01.2 hükmü (başlık/özet-düzeyi) |
|---|---|---|---|---|
| B1 ★ | 33541513 / yok (NCHS Vital Health Stat Ser-2 No.185) | 2020 / Vital Health Stat 2 (Fakhouri vd.) | NCHS teknik raporu (NHANES 2017–2018 nonresponse + konum-değişkenliği; tam-metin kapalı — CDC-403, abstract-düzeyi) | NHANES nonresponse + ALTERNATİF-AĞIRLIK karşılaştırması VAR (üç-yaklaşım: respondent-içi varyasyon + benchmark/eksternal + alternatif-ağırlık; 30-county konum + 5000-örneklem simülasyonu) → **T317 merkezi Fig-borcu (ham-vs-ağırlıklı metin-kanıtı; sayı YOK)** |
| B2 ★ | 31764278 / PMC9356284 | 2020 / Epidemiology 31(2):248–258 (Haddad vd.) | Birincil bias-analizi (NHANES 1971-72/1999-2000/2011-12 TST; tam-metin HTML okundu) | HAM-VS-AĞIRLIKLI doğrudan malzeme (conventional + household + reclass + MAR-imputasyon; Fig + Tablo 1/2/3) → **ağırlık-duyarlılık Fig-kanıtı (V3)** |
| B3 ★ | 41055541 / PMC12636266 | 2025 / Stat Med 44:e70289 (Salerno vd.) | Metodoloji + NHANES uygulaması (telomer, ırk-farkı ACD; tam-metin kısmen okundu) | Survey-weight + propensity (OM/IPW1/IPW2/DR) formülleri + NHANES ırk-bağımlı-örnekleme → **muhakeme-yanlılığı metod-kanıtı (abstract-RHR sayıları V4; simülasyon-Fig'leri borç)** |
| B4 ★ | 41164738 / PMC12560259 | 2025 / Soc Sci Comput Rev 43:1001-12 (Antoun/Wenz) | Birincil araştırma (NHANES 2013-14 akselerometre + LISS; abstract/core-düzeyi) | Nonparticipation-bias + propensity-weight DUYARLILIĞI VAR ("not fully corrected, non-ignorable") → **muhakeme-yanlılığı doğrudan malzeme (Fig-borcu)** |
| B5 | 26171595 / PMC4751870 | 2015 / Hepatology (Edlin vd.) | Sistematik derleme + modelleme (NHANES 2003-10 Hep-C; abstract-düzeyi) | Örneklem-dışı (hapishane/evsiz/rezervasyon) + nonresponse-kaynaklı eksik-sayım → kapsam-bias'ı (sayı abstract'ta; bu dosyaya Fig-borcu) |
| B6 | 25238941 / PMC4476533 | 2014 / Ann Epidemiol (Brookhart vd.) | Karşılaştırma (rutin-bakım lab vs NHANES; abstract-düzeyi) | IP-selection-weighting ham-vs-ağırlıklı ("small effect, some selected tests improved") → **ham-vs-ağırlıklı mini-kanıt (Fig-borcu)** |
| B7 | 33622016 / yok | 2021 / Stat Med (Conover vd.) | Plazmod-simülasyon (NHANES 1999-2014 n=6063 tabanlı) | IPTW-trimming bias-düzeltmesi (differential misclass. RR 0.37→0.49) → metodolojik, NHANES-trend DEĞİL (Fig-borcu) |
| B8 | 19745160 / yok ; 19432778 / yok | 2010 Biostatistics (She vd.) ; 2009 Biometrics (Li/Graubard) | Metodoloji (NHANES-III genetik trend/HWE, complex-survey) | Trend-test + HWE'nin weighting-varyans düzeltmesi → trend + weighting-beyanı (Fig-borcu) |
| B9 | 31170140 / PMC6553692 | 2019 / PLoS One (Chemaitelly vd.) | Birincil trend (NHANES 1999-2016 9-dalga HSV-1/2; abstract-düzeyi) | Survey-design + weighting ile trend (erkek HSV-1 -%2.84/yıl vb.) → trend + weighting-beyanı (Fig-borcu) |
| B10 | 42214109 / yok | 2026 / NCHS Data Brief (Stierman vd.) | NCHS teknik raporu (NHANES supplement-trendi 2013-14→Ağu2021-23) | Nonresponse/noncoverage/selection-muhasebeli trend-testi (ortogonal-polinom) → trend-metod beyanı (Fig-borcu) |
| B11 | 32663529 / PMC7780230 | 2021 / Ophthalmology (Rein vd.) | Kesitsel karşılaştırma (5-survey + NHANES 2005-08 muayene) | Surveyler-arası bias-değişkenliği (VI %1.6-24.8 vb.) → muhakeme-yanlılığı dolaylı (Fig-borcu) |
| B12 | 41513267 / PMC7618619 | 2026 / J Epidemiol Community Health (Zivich vd.) | Metodoloji + NHANES 2017-18 uygulaması (SBP 2-17 yaş) | Complete-case vs synthesis-model karşılaştırması → ham-vs-model mini-kanıt (Fig-borcu) |
| B13 | 42348262 / PMC13716494 | 2026 / Epidemiology (Wang vd.) | Reweight-uygulaması (All of Us → NHANES 1999-2018) | Reweight-duyarlılığı (RHR örneği) → weighting-duyarlılık (Fig-borcu) |
| B14 | 41999641 / yok ; 42214109-sequel | 2026 / South Med J ; NCHS DB | Alt-grup + teknik rapor | Complex-design + weighting beyanı, bias-testi YOK → düşük öncelik (Fig-borcu) |

- **Konu-dışı gürültü (kural gereği kayıt açılmadı, sayı YOK):** 45 vuruşun ~30'u `weighting` jeton-eşleşmesidir — survey-ağırlığı DEĞİL: (a) antropometrik "weight-adjusted waist index" (B-41124163, B-39441792, B-41121286); (b) Mendel-randomizasyon "inverse-variance weighting / weighted-median" (örn. 42699382 sodyum-osteoporoz, 41272273 CKM, 38896856 TG-stroke, 39850480 TG-endometriosis, 38835514 sigara-prostat, 37636579 smoke-kidney, 37457977 lean-COPD, 38608855 OPE-fatr, 40635886 LE8-uyku, 42030351 thiamine-hipertansiyon); (c) "overlap weighting / ATO / TMLE / SIMEX" hedef-deneme (41978913 protein-kas); (d) "inverse-variance weighting" meta-eşleşme (32663529 VI-trend-line). `TITLE_ABS:(trend OR bias)` jetonu ayrıca p-trend / "trend" geçen kesitsel MR-kayıtlarını toplar. Bu kayıtlar S01.2 Fig-borcu DIŞIDIR.
- **Duyarlılık tavanı:** başlık/özette "nonresponse/weighting" yazmayan klasik NHANES trend-bias kayıtları (Flegal/Ogden/Hales/Stierman obezite-trend serisi, NCHS E-Stat obezite eğrileri) bu TEK dizeye takılmaz; hitCount=45 "literatürde bu kadar var" kanıtı DEĞİLDİR.

### V3. Fig-seviyesi mini-ekstraksiyon — B2 Haddad 2020 (PMID 31764278, PMC9356284; tam-metin HTML)

- **Tanımlar (Metot, aynen):** sonlanım = TST ≥10 mm; item-nonresponse: 1971-72'de 1891'de 397 (%21), 1999-2000'de 8832'de 1466 (%16), 2011-12'de 7821'de 1693 (%22). Conventional = maskeli-PSU + standart 2-yıllık exam-weight + SUDAAN SUBPOPX (Taylor-linearizasyon, with-replacement).
- **Fig (pooled %95 CI + nokta-tahmin; başlık aynen "Pooled 95% Confidence Intervals and Point Estimates for Prevalence of TST ≥10mm ... 1971-72, 1999-2000, 2011-12"):**
  - Conventional 2011-12: **%4.3 [%3.0–%5.9]** → borderline-reclass (IGRA-pozitif 8/9 mm, n=40, 16 profilde) sonrası **%4.6 [%3.3–%6.3]** = **+0.3 pp** (Fig notu f/h).
  - MAR-imputasyon (30-replikat Bernoulli; profil × TB-öyküsü koşullu) pooled-etkisi: 1999-2000 **-0.2 pp**, 2011-12 **+0.3 pp**; yeni CI'lar **%3.3–%5.2** ve **%3.6–%6.6** (conventional-CI ile benzer, cycle'lar-arası overlap).
  - Bennett/Miramontes inverse-probability-reweight karşılaştırması Fig-bandında gösterilir (1971-72'de %73/%80; 1999-2000'de U.S-born %75-88 / non-U.S. %66-83 tabakalı-ağırlık; detay Fig-lejantı d/f).
  - Within-household: masked→unmasked + Census-tract/block-group/block/household eklenmesi **nokta-tahmini değiştirmedi, precision arttı** (eTable 2; Fig notu e).
- **Tablo 1 (nonresponse-mekanizması, ham-n):** 1999-2000'de TST-place-but-no-result 227; no-place-unknown 1219; 2011-12'de 222 + 1384 (+87 past-severe-reaction kontraendikasyon). Önceki-pozitif-TST öyküsü olanlarda item-nonresponse yüksek (örn. 1999-2000'de önceki-pozitif 275 complete / 93 no-place / suppressed placed-but-noresult).
- **Tablo 2/3 (profil-tabakalı ağırlıklı %; ham-vs-düzeltilmiş):** 24 (1999-2000) + 32 (2011-12) yaş × ırk × doğum-yeri profili; ör. siyah non-U.S. 40-59: unadjusted %22.9 → adjusted %30.8 (n=49, unstable-notu); Hispanik non-U.S. 40-59 (2011-12): %25.7 → reclass %28.4 → adjusted %28.5. Çoğu profilde artış küçük.
- **Kaynak:** PMC9356284 HTML (Results + Figure + Table 1/2/3 + Fig-lejantı d/e/f/g/h).

### V4. Metin-düzeyi kritik sayılar (abstract-düzeyi; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

| Aday | Sonlanım (abstract aynen) | Mutlak fark / yön | Kaynak |
|---|---|---|---|
| B1 Fakhouri-2020 | 2017-18 örnekleminde önceki-cycle'lara göre college-mezunu ve yüksek-gelirli ORANI DÜŞÜK; 2017-18 county'leri önceki-cycle + seçilmeyen-county'lere göre college/income DÜŞÜK (NRB + konum-etkileşimi); prior-cycle weighting YETERSİZ, enhanced education+income-ağırlığı bias'ı AZALTTI | yön: nonresponse-aşağı-yanlı (eğitim/gelir); enhanced-ağırlık düzeltir (büyüklük abstract'ta YOK → sayı YAZILMADI) | Abstract (Background/Results/Conclusions) |
| B3 Salerno-2025 | Telomer ırk-farkı (ACD) SES-karıştırması + uygun propensity+survey-weight ile ATTENÜE; AoU→NHANES benzetmesinde RHR-örneği: hipertansiyon unweighted **RHR 1.5 [%1.4–1.7]** → clinical-interaction-weight ile **1.2 [%0.9–1.5]**; 35 HR'ın 17'si >%20 divergent kaldı | yön: weighting ile FARK KÜÇÜLÜR ama tam-genellenebilirlik YOK | Abstract |
| B4 Antoun-2025 | Yüksek self-report-fiziksel-aktiviteliler katılımcıda OVERREPRESENTED (fark modest); LISS'te bu fark fiziksel-aktiviteyi YUKARI-yanlı tahminletti, propensity-weight ile TAM DÜZELMEDİ (non-ignorable) | yön: YUKARI-yanlı, düzeltme EKSİK | Abstract |
| B13 Wang-2026 | (Salerno-atıflı paralel) weighting balance'ı İYİLEŞTİRDİ ama 35 HR senaryosunda genellenebilirlik TAMAMLANMADI (B3 ile aynı RHR-örneği; bu dosyada tekrar-sayı YAZILMADI) | yön: kısmi-düzeltme | Abstract |
| B12 Zivich-2026 | Sentez-model ortalama-SBP **100.5 [%99.9–101.0]**, complete-case / ekstrapolasyondan NOTABLY DÜŞÜK | yön: complete-case YUKARI-yanlı | Abstract |
| B6 Brookhart-2014 | Rutin-bakım lab-ortalamaları NHANES'e YAKIN; IP-selection-weighting etkisi SMALL, bazı selektif-testlerde iyileşme | yön: ~nötr/küçük | Abstract |
| B9 Chemaitelly-2019 | HSV-1 odds erkek **-%2.84/yıl [%1.70–%4.00]**, kadın **-%2.22 [%1.23–%3.21]**; HSV-2 erkek **-%2.23 [%0.71–%3.82]**, kadın **-%2.89 [%1.57–%4.28]** (survey-design + weighting ile) | yön: AŞAĞI-trend | Abstract |
| B5 Edlin-2015 | NHANES 2003-10 Hep-C antikor **~3.6M (2.7M aktif)**; örneklem-dışı **+1.0M [0.4–1.8]** (hapishane 500k, evsiz 220k, rezervasyon 120k, hastane 75k) → toplam **≥4.6M [3.4–6.0]** (aktif ≥3.5M [2.5–4.7]); nonresponse/eksik-risk ek-eksik-sayım HARİÇ | yön: NHANES AŞAĞI-sayar | Abstract |
| B7 Conover-2021 | Plazmod IPTW: outcome-diferansiyel misclass.'da **RR 0.38–0.63** (bias'lı) → %5-trim ile **0.49–0.52** (≈unbiased); vaka-örneği RR 0.37 (SE 0.21) → %1-trim 0.49 (SE 0.12) | yön: trimming bias'ı AZALTIR | Abstract |
| B10 Stierman-2026 (DB) | Ağu2021–Ağu2023: genç %35.7 / erişkin %60.2 supplement-kullanımı; ≥2-supplement genç %11.3 / erişkin %38.7; 2013-14→2023 ≥2-kullanım ARTTI (genç+erişkin), herhangi-kullanım erişkinde ARTTI | yön: YUKARI | Abstract (Key findings) |
| B11 Rein-2021 | Self-report körlük <%65yaş %0.1–5.6, ≥65 %0.6–16.6; VI <%65 %1.6–24.8, ≥65 %2.2–26.6; NHANES-muayene ekstrapolasyonu 23.4M (%7.2) vs self-report 24.8M (%7.7) | yön: survey-arası DEĞİŞKEN | Abstract |
| B8 She-2010 / Li-2009 | NHANES-III genetik trend/HWE testleri complex-design'e UYARLANDI (Wald/quasi-score, Rao-Scott); ADRB2-obezite / VDR-kurşun / TGFB1-astım uygulaması | yöntem-beyanı (trend-sayı YOK) | Abstract |

- **Dağılım ölçüsü:** bu tabloda Fig/Tab-dağılım YOK (abstract-düzeyi; B3/B9/B12 CI'ları abstract'tan aynen alındı, SE'ye çevrilmedi)
- **Baz değer ve mutlak ölçek (K8):** B2: conventional %4.3 (2011-12); B12: sentez 100.5 mmHg; B5: NHANES-bazı 3.6M; diğerleri Fig-borcu
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** B2: 1971-72/1999-2000/2011-12 üç-cycle; B9: 1999→2016 9-dalga; B10: 2013-14→Ağu2021-23; B1: 2017-18 vs önceki-cycle'lar
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; sayı yok)
- **Dropout / kayıp veri:** B2: %21/%16/%22 item-nonresponse (V3); B1: response-rate düşüşü (oran-sayı abstract'ta YOK); diğerleri Fig-borcu
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** B1'in county-karşılaştırma + alternatif-ağırlık Fig/Tab'ları YOK (Fig-borcu, V6); B3'ün simülasyon + telomer-outcome Fig/Tab'ları YOK; B4'ün katılımcı/nonkatılımcı aktivite Fig'i YOK.

### V5. AĞIRLIK-DUYARLILIK + MUHAKEME-YANLILIĞI işareti ★

- ★ **Ham-vs-ağırlıklı (Fig-düzeyi, B2):** 2011-12 conventional %4.3 → reclass %4.6 (**+0.3 pp**); MAR-imputasyon 1999-2000 **-0.2 pp** / 2011-12 **+0.3 pp**; CI'lar benzer ve cycle'lar-arası overlap → **düşük-prevalans TST-örneğinde standart-weight + SUBPOPX ROBUST** (Fig-kanıtı; obezite-trendine taşınamaz — outcome-farkı şerhiyle).
- ★ **Ağırlık-duyarlılık (metin-düzeyi, B1):** prior-cycle weighting 2017-18'de YETERSİZ; enhanced education+income-ağırlığı bias'ı AZALTTI + konum-değişkenliği (30-county outlier + 5000-simülasyon) NRB'yi BÜYÜTTÜ → **T317'nin "ağırlık S01.2-trendini sürükler mi" sorusuna en-doğrudan malzeme, ama Fig-borcu (hangi Fig/Tab, hangi tahmin ne kadar oynadı YOK).**
- ★ **Muhakeme-yanlılığı (metin-düzeyi, B4):** propensity-weight NON-IGNORABLE selection'ı TAM DÜZELTMEDİ (LISS-yönü) → NHANES-akselerometre trend-muhakemesinde weighting'e GÜVENME-şerhi (Fig-borcu).
- ★ **Metodolojik çerçeve (B3):** OM/IPW1/IPW2/DR formülleri (Denklem 1-4/8) + NHANES'te selection'ın ırka-bağımlılığı (oversample) → survey-weight'in propensity/outcome-aşamasına nerede gireceği sorusu; telomer-örneğinde SES-düzeltmesi + weighting ile ırk-farkı ATTENÜE (RHR 1.5→1.2) ama 17/35 HR >%20 divergent → **kısmi-düzeltme paterni (Fig-borcu: simülasyon-bias/MSE/coverage eğrileri + telomer-Forest-Fig'i yok).**
- **Falsifikatör-kolu (ham ≈ ağırlıklı mı):** B2'de EVET (TST-örneğinde ±0.3 pp, robust); B6'da ~EVET (small-effect); B4/B1/B3'te HAYIR/kısmi (non-ignorable + yetersiz-prior-weight + residual-divergence) → **outcome-bağımlı heterojenite; obezite-trendi için tek-hüküm VERİLEMEZ (Fig-borcu).**
- **A3 notu (T305'ten devir):** ortalama-vs-kuyruk ayrışması bu dilimde YOK (metod-dilimi); T305-A2 (%7.7→%9.7) + Kranjac-Fig7'nin ağırlık-duyarlılığı bu TEK-dizeyle SINANAMADI (dilim-kısıtı).

### V6. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- B1 (PMID 33541513): NCHS Ser-2 No.185 Fig/Tab'ları (respondent-içi varyasyon eğrileri; ACS/NHIS-benchmark Tabloları; prior-cycle vs enhanced-education+income alternatif-ağırlık karşılaştırma-Tablosu; 30-county vs önceki-cycle + stratum-içi-PSU + 5000-simülasyon Fig'leri) — HANGİ Fig no, ham/ağırlıklı tahminler, CI/p → Stage-3'e borç (bu dosyaya sayı YAZILMADI; CDC-403 kapalı).
- B3 (PMID 41055541): simülasyon bias/MSE/coverage Fig'leri + telomer ACD Forest/Tablo'ları + Appendix-A proof → borç (abstract-RHR dışında sayı YAZILMADI).
- B4 (PMID 41164738): LISS + NHANES-2013-14 katılımcı/nonkatılımcı aktivite-dağılım Fig'i + propensity-weight öncesi/sonrası Tablo'su → borç.
- B5/B6/B7/B8/B9/B10/B11/B12/B13: tüm Fig/Tab detayları → borç (abstract-sayıları V4'te, Fig-kanıtı YOK).
- B2-supplement (PMC9356284 eTable 1/2/3 + eFigure + eAppendix SUDAAN-kodu): multilevel-clustering precision-kazancı + household-konkordans CI'ları → SE-borcu (nokta-tahmin V3'te, varyans-detayı borç).
- Tohum-üstü not: NHANES obezite/şiddetli-obezite trendinin ham-vs-ağırlıklı eğim-farkını DOĞRUDAN test eden bir kayıt bu 45'lik dilimde başlık/özet-düzeyinde BULUNAMADI (dilim-kısıtı, yokluk kanıtı değil).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V1) TEK dize 45 vuruş verir; 45/45 tek dilimde çekildi (2026-11-04). ~30'u jeton-gürültüdür (weight-adjusted-WC, IVW-MR, overlap/TMLE); S01.2-relevan çekirdek B1–B13'tür.
  - (V3) Fig-düzeyinde kanıt (B2): TST-örneğinde reclass +0.3 pp, MAR -0.2/+0.3 pp, CI'lar benzer → düşük-prevalans koşullarında standart-weight robust GÖRÜNÜR.
  - (V4) Metin-düzeyinde kanıt (B1+B4+B3): 2017-18'de prior-weight YETERSİZ + enhanced-düzeltme GEREKTİ; propensity non-ignorable'ı TAM DÜZELTMEDİ; RHR 1.5→1.2 ama 17/35 >%20 divergent → weighting KISMİ-düzeltir.
  - (V4) Kapsam-kanıtı (B5): örneklem-dışı +1.0M [0.4–1.8] Hep-C antikoru → NHANES çerçeve-dışı eksik-sayım BÜYÜK olabilir (nonresponse hariç).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=45 "nonresponse-literatürü 45 çalışmadır" DEMEK DEĞİLDİR (çoğu MR/antropometri gürültüsü; V2).
  - B2'nin ±0.3 pp robustness'ı "NHANES obezite-trendi ağırlığa DUYARSIZDIR" DEMEK DEĞİLDİR (outcome TST, prevalans ≤%6.3, tasarım-gücü ≥%10; obezite-trendine taşınamaz).
  - B1'in "enhanced-azalttı" cümlesi "obezite-trendi bias'lıdır" DEMEK DEĞİLDİR (Fig-borcu; hangi tahmin ne kadar oynadı YOK).
  - B3'in RHR-örneği "telomer-farkı kapandı" DEMEK DEĞİLDİR (17/35 divergent; Fig-borcu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. B2/B4/B6 gözlemseldir; B3/B7/B12 metod/simulasyondur (müdahale yok).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** ABD temsilî örneklemde ÖLÇÜLMÜŞ veriye dayalı bias-analizleri (dış geçerlik ABD için güçlü); obezite-trendine ve bireysel-tahmine mesafe BÜYÜK (outcome + dönem-farkı + ekolojik veri).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - B1 (Fakhouri 2020): "Weighting adjustments used in prior cycles were not sufficient ... Instead, enhanced weighting adjustments for education and income reduced the bias" + konum-değişkenliği NRB'yi exacerbate-etti.
  - B2 (Haddad 2020): "conventional NHANES analysis using standard participant weights ... appears robust" (TST-üç-cycle için).
  - B3 (Salerno 2025): "evidence of racial differences in telomere length ... attenuates after accounting for confounding ... and utilizing appropriate propensity score and survey weighting" + IPW1/IPW2/DR önerisi.
  - B4 (Antoun 2025): overestimates "not fully corrected by propensity score weighting (i.e., non-ignorable selection bias)."
  - B5–B13 yazar-iddiası detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
- **Veriyle uyumlu mu:** B2 için uyumlu (Fig-sayıları iddia yönüyle aynı yönde; bağımsız doğrulama YOK) · **Fark nerede:** B1/B3/B4 için Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; Europe PMC jeton-OR eşleşmesi 45 vuruşun çoğunluğunu MR/antropometri-gürültüsü üretir (V2). Tam-metinde "nonresponse/weighting" geçen ama başlık/özete yazmayan NHANES-trend kayıtları KAÇAR (duyarlılık tavanı).
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04); tekrar-taranabilirlik için tam sorgu V1'de aynen korundu.
  - B1 NCHS-raporu akran-değerlendirmeli makale DEĞİL, teknik rapordur (yöntemleri SUDAAN/ağırlıklı, güçlü; ama iddia-defterine birincil-kanıt statüsünde girmez).
  - B2 TST-örneği düşük-prevalans + ≥%10-tasarım-gücü sınırında → obezite (prevalans ~%40) trend-varyansına GENELLENEMEZ.
  - B3/B7 simülasyon-parametrelerine bağımlı (overlap/misspecification); B3 telomer-örneği ırk-SES-örnekleme yapısına özgü.
- **İstatistik sorunları:** (çoklu karşılaştırma, alt-grup gücü, uygunsuz test — B2 Tablo-2/3 hücre-n'leri küçük, örn. siyah-non-U.S. 40-59 n=49; B1/B3/B4 dahil tüm adaylarda Fig-borcu/supplement-borcu nedeniyle bu dosyada açılmadı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** B2: CDC/Emory; B1: NCHS/CDC kamu fonu; B3: NIH/Fred Hutch; B4: NICHD P2C-HD041041 — çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **kısmen** (B2 + B6 AYNI yönde "standart-weight ~robust/küçük-etki"; B1 + B4 + B3 AYNI yönde "kısmi/yetersiz-düzeltme" — ama outcome'lar FARKLI, obezite-trendi TEKRARSIZ) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, T317 ağırlık-hattı): B1 NCHS Ser-2 No.185 tam-rapor Fig/Tab'ları (prior vs enhanced-ağırlık tahmin-tablosu + county-simülasyon Fig'i; CDC-kütüphane borcu); B4 tam-metin Fig/Tab (ham-vs-propensity aktivite-farkı); B3 telomer-Forest + simülasyon-Fig'leri (bias/MSE/coverage).
  - Öncelik-2 (ham-vs-ağırlıklı arka-plan): B2 eTable/eFigure (multilevel-precision + household-konkordans CI'ları); B6 tam-metin Tablo (hangi lab-testinde weighting ne kadar oynattı); B12 sentez-model Fig'i.
  - Öncelik-3 (kapsam-köprüsü): B5 tam-metin (örneklem-dışı Hep-C Tablosu; obezite-kapsamına taşınamaz-notuyla).
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) NHANES obezite/şiddetli-obezite trendinin ham-vs-ağırlıklı eğim-farkı bu TEK-dize dilimiyle test edilemedi — mevcut Fig-malzeme yalnızca TST-örneğindendir (B2 ±0.3 pp); 2017-18 enhanced-ağırlık etkisi + akselerometre-nonparticipation + telomer-RHR paterni Fig-borcuyla Stage-3'e devredildi.

(End of file — T317-L1, 2026-11-04, hitCount=45)
