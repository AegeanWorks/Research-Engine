# VA-192 ÇÖZÜM-2 TREND BEBEKLİK — INFANT TREND UPDATE (T370 VA-192 AJAR-resolution-2) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga va192 kayıtları ve T355 yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI (aynı popülasyonda infant/early-life×trend×adiposity joint figür/tabaka gerekli; ayrı popülasyon / ayrı yayın sayılmaz).

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Tur:** T370 VA-192 AJAR-resolution-2 infant trend update (çözüm-2)
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 (UTC) / literature swarm worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma sayısı yok)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (joint doğrulanmadı)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi
- **İlgili hipotez kartı:** yok (gather-only)
- **Rakip model bağlantısı:** yok

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `TITLE_ABS:(("infant" OR "early life") AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity OR adiposity))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22infant%22%20OR%20%22early%20life%22%29%20AND%20TITLE_ABS%3A%28trend%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20adiposity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 172
- **Tarih (UTC):** 2026-11-05
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core · **cursorMark:** `*` (ilk sayfa)

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|---|
| 1 | MED:42449280 | 2026 | The association between prenatal and early-life antibiotic use and obesity at 4-5 years in the Born in Bradford birth cohort. | BMC public health | 10.1186/s12889-026-28420-y | ELENDİ: prenatal/early-life×obesity var ama trend serisi yok; joint yok |
| 2 | MED:42649977 | 2026 | Perinatal and Early-Life Exposures and Risk of Non-Hodgkin Lymphoma. | Cancers | 10.3390/cancers18162666 | ELENDİ: sonlanım lenfoma; adiposity/trend joint yok |
| 3 | MED:41820981 | 2026 | Maternal body mass index and association with breast milk intake in three-month-old infants. | BMC pediatrics | 10.1186/s12887-026-06645-5 | ELENDİ: sonlanım süt alımı; trend×adiposity joint yok |
| 4 | MED:41848103 | 2026 | Antibiotic overuse as a modifiable early-life risk factor for non-communicable diseases in sub-Saharan Africa. | Global health action | 10.1080/16549716.2026.2646042 | ELENDİ: derleme/görüş hattı; trend serisi×adiposity joint yok |
| 5 | MED:42641651 | 2026 | Impact of Prepregnancy Body Mass Index in Low-Risk Pregnancies with Adequate Gestational Weight Gain: Trend and Adverse Outcomes. | American journal of perinatology | 10.1055/a-2936-5889 | ELENDİ (ayrı-satır): prepregnancy-BMI trendi var ama sonlanım perinatal advers; infant adiposity joint yok |
| 6 | MED:42780412 | 2026 | Workplace lactation support attenuates the association between early maternal return to work and preschool overweight/obesity in China. | Frontiers in public health | 10.3389/fpubh.2026.1881827 | ELENDİ: trend serisi yok; kesitsel ilişki |
| 7 | MED:41036826 | 2025 | Early infant appetitive traits are associated with growth status and adiposity in African-American infants and toddlers. | Annals of human biology | 10.1080/03014460.2025.2557266 | ELENDİ: appetitif-özellik×adiposity var ama trend serisi yok |
| 8 | MED:40208595 | 2025 | Trajectory of Early Life Adiposity Among South Asian Children. | JAMA network open | 10.1001/jamanetworkopen.2025.4439 | FİGÜR-KONTROL ADAYI (sayılmadı): early-life adiposity trajektorisi başlıkta; seküler trend×adiposity joint figürü/supplementi görülmeden EKLEMLİ sayılmaz |
| 9 | MED:41120461 | 2025 | Obesity trends and early-life risk factors in preschool children in Northwest China from 2012 to 2024. | Scientific reports | 10.1038/s41598-025-20661-y | FİGÜR-KONTROL ADAYI (sayılmadı): 2012–2024 obesity-trend serisi başlıkta; aynı-popülasyon yıl-tabakalı trend×adiposity joint figürü/supplementi görülmeden sayılmaz |
| 10 | MED:41625556 | 2025 | Trends in the prevalence of early-onset cancer and associated early-life exposures among US adults: A serial cross-sectional study. | Preventive medicine reports | 10.1016/j.pmedr.2025.103135 | ELENDİ: sonlanım kanser; adiposity joint yok |
| 11 | PPR:PPR1053548 | 2025 | Trends and Associated Factors of Obesity in Preschool Children in Northwest China: a population-based cohort study from 2012 to 2024 | — (preprint) | 10.21203/rs.3.rs-6979077/v1 | ELENDİ: #9'un prepringi (aynı çalışma; ayrı sayılmaz) |
| 12 | PPR:PPR998761 | 2025 | The association between prenatal and early-life antibiotic use and obesity at 4-5 years in the Born in Bradford birth cohort | — (preprint) | 10.1101/2025.04.02.25325113 | ELENDİ: #1'in prepringi (aynı çalışma; ayrı sayılmaz) |
| 13 | MED:42459294 | 2026 | Arsenic Exposure During Pregnancy: Impacts to Maternal and Offspring Cardiovascular Health. | Medical research archives | 10.18103/mra.2026.0269 | ELENDİ: sonlanım kardiyovasküler; trend×adiposity joint yok |
| 14 | MED:42006275 | 2026 | Maternal obesity alters adipogenic potential and mitochondrial maximal respiration in infant mesenchymal stem cells. | Frontiers in endocrinology | 10.3389/fendo.2026.1786389 | ELENDİ: mekanistik/hücresel; trend serisi yok |
| 15 | MED:39788539 | 2025 | Perinatal Mortality Trend Associated with Maternal Obesity in United States between 2015 and 2020. | American journal of perinatology | 10.1055/a-2511-8759 | ELENDİ (ayrı-satır): mortalite-trendi var + maternal-obesity var ama infant adiposity joint yok |
| 16 | MED:41314390 | 2026 | Early-life exposure to tobacco smoke and chronic liver disease incidence in adulthood. | Annals of hepatology | 10.1016/j.aohep.2025.102168 | ELENDİ: sonlanım karaciğer hastalığı; adiposity joint yok |
| 17 | MED:38820573 | 2024 | Association Between Early-Life Exposure to Antibiotics and Development of Child Obesity: Population-Based Study in Italy. | JMIR public health and surveillance | 10.2196/51734 | ELENDİ: exposure×obesity var ama trend serisi yok |
| 18 | MED:40747567 | 2025 | Sociodemographic and lifestyle factors and the first 1000 days of life associated with obesity in Vietnamese preschool children. | Health promotion international | 10.1093/heapro/daaf129 | ELENDİ: ilk-1000-gün×obesity var ama trend serisi yok |
| 19 | MED:39113155 | 2024 | Beneficial effects of short-term breastfeeding versus non-breastfeeding in early life against childhood obesity: findings from the US-based population study NHANES. | International breastfeeding journal | 10.1186/s13006-024-00659-4 | ELENDİ: emzirme×obesity var ama yıl-trendi joint değil |
| 20 | MED:40393323 | 2025 | Perinatal exposure to 4-hydroxy-4'-isopropoxydiphenylsulfone alters the adipogenesis in adult mice: A sex-specific study. | Ecotoxicology and environmental safety | 10.1016/j.ecoenv.2025.118328 | ELENDİ: hayvan çalışması; trend serisi yok |
| 21 | MED:37832317 | 2023 | Understanding the health decline of Americans in boomers to millennials. | Social science & medicine (1982) | 10.1016/j.socscimed.2023.116282 | ELENDİ: kuşak-sağlık derlemesi; infant trend×adiposity joint yok (false-positive) |
| 22 | MED:42577376 | 2026 | Trends in type 2 diabetes incidence and BMI at diagnosis by age, sex, and ethnicity, 2011-2024: a population-based analysis of the English National Diabetes Audit. | The Lancet regional health. Europe | 10.1016/j.lanepe.2026.101764 | ELENDİ: trend+BMI var ama infant/early-life tabakası yok; sonlanım diyabet |
| 23 | MED:41244205 | 2025 | The association of maternal pre-pregnancy body mass index with macrosomia: a birth cohort study from China. | PeerJ | 10.7717/peerj.20332 | ELENDİ: maternal-BMI×makrozomi var ama trend serisi yok |
| 24 | MED:40077696 | 2025 | Breastfeeding Shapes the Gut Microbiota and Its Structure Is Associated with Weight Gain Trajectories in Mexican Infants. | Nutrients | 10.3390/nu17050826 | FİGÜR-KONTROL ADAYI (sayılmadı): infant weight-gain trajektorisi başlıkta; seküler trend değil + ağırlık-trajekori≠yağ (ÖLÇÜM-TAVANI figürde yapılamadı) |
| 25 | MED:40119308 | 2025 | Racial/ethnic disparities in the association of maternal diabetes and obesity with risk of preterm birth among 17 million mother-infant pairs in the United States: a population-based cohort study. | BMC pregnancy and childbirth | 10.1186/s12884-025-07352-2 | ELENDİ: sonlanım preterm doğum; trend×adiposity joint yok |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı.

---

## VERİ (tek-çalışma sayısı yok — boş)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=172 olan tek-string taramada ilk-25'te doğrulanmış joint yok.
- **Ne göstermiyor:** Abstract/title eşleşmesi joint sayılmaz (EKLEMLİ≠AYRI).
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** aynı-popülasyon infant/early-life×trend×adiposity joint figürü görülmedi; ÖLÇÜM-TAVANI uygulanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — figür/supplement kontrolü gerekir.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu kayıt arama-tur kaydı; tek-çalışma metodoloji değerlendirmesi yapılmadı. Europe PMC `TITLE_ABS` alan araması başlık+abstract indeksler; figür içeriğini garanti etmez — lenfoma/kardiyovasküler/mortalite/diyabet/preterm sonlanımları ve hücre/hayvan çalışmaları false-positif içerir — bu yüzden joint sayımı 0.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## EKLEMLİ-SAYIM (ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI)
- **joint-count (Fig-düzeyinde doğrulanmış):** 0
- **Figür-kontrol adayı (sayılmadı):** 3 (#8 JAMA Netw Open South-Asian early-life adiposity trajektorisi; #9 Sci Rep Northwest-China 2012–2024 preschool obesity-trend — #11 aynı çalışmanın prepringi, ayrı sayılmaz; #24 Nutrients Mexican-infant weight-gain trajektorisi) — yalnızca başlık/meta uyumu; figür/supplement görülmeden EKLEMLİ sayılmaz.
- **ÖLÇÜM-TAVANI uygulaması:** uygulanamadı (figürde doğrudan adiposity ölçümü — DXA/BIA/cilt-kıvrımı vs yalnızca-BMI/ağırlık — ayrımı yapılamadı; #24 ağırlık-trajekorisi yağ ölçüsü değildir).
- **EKLEMLİ≠AYRI uygulaması:** ayrı popülasyon / ayrı yayın / ayrı zaman-kesiti joint sayılmaz; aynı-kökende infant/early-life×yıl-trend tabakalı obesity/adiposity joint tablo/figürü şartı arandı — ilk-25'te doğrulanmış örnek yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #8, #9 ve #24 — figür+supplement okuması için aday (bu turda okunmadı)
- **Açtığı veri açığı:** infant/early-life + trend + obesity/adiposity üçlüsünün aynı-köken joint figürüyle gösterilmesi açığı sürüyor

## SONRAKİ ADIM (bu turda yapılmadı)
1. #8, #9 ve #24 için tam-metin figür + supplement joint kontrolü.
2. Gerekirse cursorMark ile 26–172 taraması (bu tur kapsam dışı — exactly ONE string, first-25 screen).
