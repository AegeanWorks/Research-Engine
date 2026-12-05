# VA-192 UNIFORM TREND EKLEMLİ — INFANT RE-PASS (T355) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga 12 va192-*.md yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI (aynı popülasyonda exposure×adiposity joint figür/tabaka gerekli; ayrı popülasyon / ayrı yayın sayılmaz).

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Tur:** T355 VA-192 infant uniform re-pass
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 (UTC) / literature swarm worker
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
  `TITLE_ABS:(("infant" OR "early life" OR "birth cohort") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR adiposity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22infant%22%20OR%20%22early%20life%22%20OR%20%22birth%20cohort%22%29%20AND%20TITLE_ABS%3A%28trend%20OR%20%22time%20series%22%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20adiposity%20OR%20BMI%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 443
- **Tarih (UTC):** 2026-11-04
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core · **cursorMark:** `*` (ilk sayfa)

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|---|
| 1 | MED:42773222 | 2026 | Adiposity trajectory as a predictor of chronic and multisite pain in the transition from childhood to adolescence: A prospective study of a large birth cohort. | Int J Obes | 10.1038/s41366-026-02227-8 | ELENDİ: sonlanım ağrı; exposure×adiposity trend joint yok |
| 2 | MED:42449280 | 2026 | The association between prenatal and early-life antibiotic use and obesity at 4-5 years in the Born in Bradford birth cohort. | BMC Public Health | 10.1186/s12889-026-28420-y | ELENDİ (aday-değil): birth cohort + obesity var ama time-trend yok; joint figür doğrulanmadı |
| 3 | MED:42641651 | 2026 | Impact of Prepregnancy Body Mass Index in Low-Risk Pregnancies with Adequate Gestational Weight Gain: Trend and Adverse Outcomes. | Am J Perinatol | 10.1055/a-2936-5889 | ELENDİ: maternal BMI trend; infant adiposity joint yok |
| 4 | MED:41820981 | 2026 | Maternal body mass index and association with breast milk intake in three-month-old infants. | BMC Pediatr | 10.1186/s12887-026-06645-5 | ELENDİ: trend yok; kesitsel ilişki |
| 5 | MED:42681957 | 2026 | Secular Trend in Age at Menarche and Associated Determinants in the Valencian Population (Spain). | Am J Hum Biol | 10.1002/ajhb.70322 | ELENDİ: sonlanım menarş; adiposity joint yok |
| 6 | MED:41036826 | 2025 | Early infant appetitive traits are associated with growth status and adiposity in African-American infants and toddlers. | Ann Hum Biol | 10.1080/03014460.2025.2557266 | ELENDİ: trend / time-series yok |
| 7 | MED:40208595 | 2025 | Trajectory of Early Life Adiposity Among South Asian Children. | JAMA Netw Open | 10.1001/jamanetworkopen.2025.4439 | FİGÜR-KONTROL ADAYI (sayılmadı): trajectory + early-life adiposity; aynı-popülasyon exposure×adiposity joint figürü görülmeden sayılmaz |
| 8 | MED:42097911 | 2026 | Association of sleep duration at 1.5 years with overweight/obesity at 3 years and effect modification by allergic conditions: The Japan Environment and Children's Study. | Obes Res Clin Pract | 10.1016/j.orcp.2026.04.008 | ELENDİ: trend yok; tek-izlem kohort |
| 9 | MED:42649977 | 2026 | Perinatal and Early-Life Exposures and Risk of Non-Hodgkin Lymphoma. | Cancers | 10.3390/cancers18162666 | ELENDİ: sonlanım lenfoma |
| 10 | MED:41244205 | 2025 | The association of maternal pre-pregnancy body mass index with macrosomia: a birth cohort study from China. | PeerJ | 10.7717/peerj.20332 | ELENDİ: trend yok |
| 11 | MED:42864169 | 2026 | The trajectories of free sugar intake and its main sources during childhood and cardiometabolic clusters at 13 years of age. | Nutr Metab Cardiovasc Dis | 10.1016/j.numecd.2026.105003 | ELENDİ: exposure trajektori var ama infant + trend + adiposity üçlüsü aynı-popülasyon joint değil; infant değil childhood |
| 12 | MED:41848103 | 2026 | Antibiotic overuse as a modifiable early-life risk factor for non-communicable diseases in sub-Saharan Africa. | Glob Health Action | 10.1080/16549716.2026.2646042 | ELENDİ: derleme/perspektif; trend verisi yok |
| 13 | PPR:PPR998761 | 2025 | The association between prenatal and early-life antibiotic use and obesity at 4-5 years in the Born in Bradford birth cohort [preprint] | — (preprint) | 10.1101/2025.04.02.25325113 | ELENDİ: #2'nin prepringi; trend yok |
| 14 | MED:41607547 | 2025 | Global and China burden and trend prediction of thyroid cancer attributed to high BMI from 1990 to 2021. | Front Oncol | 10.3389/fonc.2025.1670286 | ELENDİ: infant yok; kanser yükü |
| 15 | PPR:PPR1265405 | 2026 | Secular trends in age at menarche and associated determinants in the Valencian population (Spain) [preprint] | — (preprint) | 10.64898/2026.04.29.26351926 | ELENDİ: #5'in prepringi |
| 16 | MED:42167751 | 2026 | The generational health drift: A systematic review of evidence from the British birth cohort studies. | Popul Stud | 10.1080/00324728.2026.2652038 | ELENDİ: sistematik derleme; joint figür yok |
| 17 | MED:42780412 | 2026 | Workplace lactation support attenuates the association between early maternal return to work and preschool overweight/obesity in China. | Front Public Health | 10.3389/fpubh.2026.1881827 | ELENDİ: trend yok |
| 18 | MED:41853156 | 2026 | Body height, body weight, BMI, and nutritional status among male adolescents in Montenegro: a nationwide archival study from 1979 to 1987. | Front Public Health | 10.3389/fpubh.2026.1767488 | ELENDİ: infant değil; adolescent arşiv |
| 19 | MED:41466323 | 2025 | A theoretical model of secular body mass index dynamics among Russian adults under changing socio-economic conditions. | J Physiol Anthropol | 10.1186/s40101-025-00415-5 | ELENDİ: infant yok; teorik model |
| 20 | MED:42249795 | 2026 | Social Isolation and Excessive Weight Gain in Infants: A Nationwide Cohort Study of 1.8 Million Infants. | J Paediatr Child Health | 10.1111/jpc.70457 | ELENDİ: infant kohort ama time-trend joint yok |
| 21 | MED:39788539 | 2025 | Perinatal Mortality Trend Associated with Maternal Obesity in United States between 2015 and 2020. | Am J Perinatol | 10.1055/a-2511-8759 | ELENDİ: sonlanım mortalite |
| 22 | MED:41120461 | 2025 | Obesity trends and early-life risk factors in preschool children in Northwest China from 2012 to 2024. | Sci Rep | 10.1038/s41598-025-20661-y | FİGÜR-KONTROL ADAYI (sayılmadı): başlıkta trend + early-life + obesity üçlüsü geçiyor; EKLEMLİ≠AYRI için aynı-popülasyon yıl-tabakalı exposure×adiposity figür/supplement görülmeden sayılmaz |
| 23 | MED:42006275 | 2026 | Maternal obesity alters adipogenic potential and mitochondrial maximal respiration in infant mesenchymal stem cells. | Front Endocrinol | 10.3389/fendo.2026.1786389 | ELENDİ: mekanistik hücre; trend yok |
| 24 | MED:42577376 | 2026 | Trends in type 2 diabetes incidence and BMI at diagnosis by age, sex, and ethnicity, 2011-2024: a population-based analysis of the English National Diabetes Audit. | Lancet Reg Health Eur | 10.1016/j.lanepe.2026.101764 | ELENDİ: infant yok; diyabet insidansı |
| 25 | MED:41194994 | 2025 | Infant buccal telomere length: associations with maternal distress in pregnancy and offspring temperament. | Front Public Health | 10.3389/fpubh.2025.1657714 | ELENDİ: sonlanım telomer/mizaç |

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
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=443 olan tek-string taramada ilk-25'te doğrulanmış joint yok.
- **Ne göstermiyor:** Abstract/title eşleşmesi joint sayılmaz (EKLEMLİ≠AYRI).
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** aynı-popülasyon exposure×adiposity joint figürü görülmedi; ÖLÇÜM-TAVANI uygulanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — figür/supplement kontrolü gerekir.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu kayıt arama-tur kaydı; tek-çalışma metodoloji değerlendirmesi yapılmadı. Europe PMC `TITLE_ABS` alan araması başlık+abstract indeksler; figür içeriğini garanti etmez — bu yüzden joint sayımı 0.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## EKLEMLİ-SAYIM (ÖLÇÜM-TAVANI + EKLEMLİ≠AYRI)
- **joint-count (Fig-düzeyinde doğrulanmış):** 0
- **Figür-kontrol adayı (sayılmadı):** 2 (#7 trajectory early-life adiposity; #22 obesity trends + early-life risk factors 2012–2024) — yalnızca başlık uyumu; figür/supplement görülmeden EKLEMLİ sayılmaz.
- **ÖLÇÜM-TAVANI uygulaması:** uygulanamadı (figürde doğrudan adiposity ölçümü — DXA/BIA/cilt-kıvrımı vs yalnızca-BMI — ayrımı yapılamadı).
- **EKLEMLİ≠AYRI uygulaması:** ayrı popülasyon / ayrı yayın / ayrı zaman-kesiti joint sayılmaz; aynı popülasyonda yıl-trend tabakalı exposure×adiposity joint tablo/figürü şartı arandı — ilk-25'te doğrulanmış örnek yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #7, #22 — figür+supplement okuması için aday (bu turda okunmadı)
- **Açtığı veri açığı:** infant + time-trend + adiposity üçlüsünün aynı-popülasyon joint figürüyle gösterilmesi açığı sürüyor

## SONRAKİ ADIM (bu turda yapılmadı)
1. #7 ve #22 için tam-metinsel figür + supplement joint kontrolü.
2. Gerekirse cursorMark ile 26–443 taraması (bu tur kapsam dışı — exactly ONE string, first-25 screen).
