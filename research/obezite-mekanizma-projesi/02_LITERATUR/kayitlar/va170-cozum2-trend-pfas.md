# VA-170 ÇÖZÜM-2 TREND PFAS — PFAS TREND UPDATE (T376 VA-170 AJAR-resolution-2) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga va170 kayıtları ve T369 yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: İKAME-TAVANI + EKLEMLİ≠AYRI (aynı popülasyonda PFAS×trend×obesity/BMI joint figür/tabaka gerekli; ayrı popülasyon / ayrı yayın sayılmaz; legacy-düşüş ≠ toplam-yük-düşüşü).

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Tur:** T376 VA-170 AJAR-resolution-2 PFAS trend update (çözüm-2)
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
  `TITLE_ABS:(PFAS AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28PFAS%20AND%20TITLE_ABS%3A%28trend%20OR%20%22time%20series%22%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20BMI%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 19
- **Tarih (UTC):** 2026-11-05
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core · **cursorMark:** `*` (ilk sayfa; 19 < 25 → tek pencere evreni kapsar)

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz; bu turda 19/19)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|---|
| 1 | MED:41967749 | 2026 | Per- and polyfluoroalkyl substances and incident metabolic syndrome in midlife women: The Study of Women's Health Across the Nation (SWAN). | Environmental research | 10.1016/j.envres.2026.124487 | ELENDİ: PFAS×metabolik-sendrom var ama trend serisi yok; joint yok |
| 2 | MED:40490542 | 2025 | Longitudinal and cross-sectional analysis of perfluoroalkyl substances and kidney function. | Journal of exposure science & environmental epidemiology | 10.1038/s41370-025-00785-z | ELENDİ: sonlanım böbrek-fonksiyonu; obesity/BMI joint yok |
| 3 | MED:39319151 | 2024 | Sex and obesity influence the relationship between perfluoroalkyl substances and lean body mass: NHANES 2011-2018. | Heliyon | 10.1016/j.heliyon.2024.e35888 | FİGÜR-KONTROL ADAYI (sayılmadı): PFAS×lean-mass + obesity-modifikasyonu + NHANES 2011–2018 dönemi başlıkta; seküler PFAS-trend×adiposity joint figürü/supplementi görülmeden EKLEMLİ sayılmaz |
| 4 | MED:39260512 | 2024 | Metabolic changes associated with PFAS exposure in firefighters: A pilot study. | The Science of the total environment | 10.1016/j.scitotenv.2024.176004 | ELENDİ: pilot/metabolik; trend serisi yok |
| 5 | MED:41023872 | 2025 | Estimating the causal effects of exposure mixtures: a generalized propensity score method. | BMC medical research methodology | 10.1186/s12874-025-02673-4 | ELENDİ (İLGİSİZ): metodoloji çalışması; PFAS/trend/obesity abstract-örnek eşleşmesi |
| 6 | MED:37561199 | 2023 | Serum perfluoroalkyl substances and growth and development in US adolescents: a nationally representative cross-sectional study. | European journal of pediatrics | 10.1007/s00431-023-05136-4 | ELENDİ: kesitsel büyüme-gelişme; trend serisi yok |
| 7 | MED:38423340 | 2024 | Associations between serum per- and polyfluoroalkyl substances as mixtures and lipid levels: A cross-sectional study in Jinan. | The Science of the total environment | 10.1016/j.scitotenv.2024.171305 | ELENDİ: sonlanım lipid; trend×adiposity joint yok |
| 8 | MED:39195715 | 2024 | Perfluoroalkyl and Polyfluoroalkyl Substances in Relation to the Participant-Reported Total Pregnancy and Live Birth Numbers among Reproductive-Aged Women in the United States. | Toxics | 10.3390/toxics12080613 | ELENDİ: sonlanım gebelik/can-doğum; trend joint yok |
| 9 | MED:38377901 | 2024 | Effect of liver cancer on the accumulation and hepatobiliary transport of per- and polyfluoroalkyl substances. | Journal of hazardous materials | 10.1016/j.jhazmat.2024.133743 | ELENDİ: karaciğer-kanseri mekanistiği; trend×adiposity joint yok |
| 10 | MED:36965679 | 2023 | Exposure to per- and polyfluoroalkyl substances in early pregnancy, risk of gestational diabetes mellitus, potential pathways, and influencing factors in pregnant women: A nested case-control study. | Environmental pollution | 10.1016/j.envpol.2023.121504 | ELENDİ: sonlanım GDM; trend serisi yok |
| 11 | MED:35399113 | 2022 | Per- and polyfluoroalkyl substances and incident diabetes in midlife women: the Study of Women's Health Across the Nation (SWAN). | Diabetologia | 10.1007/s00125-022-05695-5 | ELENDİ: sonlanım diyabet; trend×obesity joint yok |
| 12 | PPR:PPR411409 | 2021 | Non-monotonic association between chlorinated polyfluorinated ether sulfonic acids exposure and the risk of overweight/obesity status in adults | — (preprint) | 10.21203/rs.3.rs-977468/v1 | ELENDİ (ayrı-satır): ikame-PFAS (klorlu-PFESA) kesiti + overweight/obesity var ama trend YOK → İKAME-TAVANI adayı, Fig YOK |
| 13 | MED:34333293 | 2021 | Temporal trends of concentrations of per- and polyfluoroalkyl substances among adults with overweight and obesity in the United States: Results from the Diabetes Prevention Program and NHANES. | Environment international | 10.1016/j.envint.2021.106789 | FİGÜR-KONTROL ADAYI (sayılmadı): başlıkta temporal-trends + overweight/obesity VAR (DPP + NHANES); aynı-popülasyon yıl-tabakalı PFAS-trend×adiposity joint figürü/supplementi görülmeden EKLEMLİ sayılmaz |
| 14 | MED:33984575 | 2021 | Environmental exposure to perfluoroalkyl substances in early pregnancy, maternal glucose homeostasis and the risk of gestational diabetes: A prospective cohort study. | Environment international | 10.1016/j.envint.2021.106621 | ELENDİ: sonlanım maternal-glukoz/GDM; trend serisi yok |
| 15 | MED:31931806 | 2020 | Associations of Perfluoroalkyl substances with blood lipids and Apolipoproteins in lipoprotein subspecies: the POUNDS-lost study. | Environmental health | 10.1186/s12940-020-0561-8 | ELENDİ: sonlanım lipid/apolipoprotein; trend joint yok |
| 16 | MED:29758015 | 2018 | Determinants and Temporal Trends of Perfluoroalkyl Substances in Pregnant Women: The Hokkaido Study on Environment and Children's Health. | International journal of environmental research and public health | 10.3390/ijerph15050989 | ELENDİ (TREND-AYRI): temporal-trends başlıkta + PFAS var ama kohort gebe-kadınlar; obesity/BMI TITLE_ABS eşleşmesi determinant düzeyinde; adiposity-trend joint Fig yok |
| 17 | MED:36673742 | 2023 | Effectiveness of Psychological First Aid e-Orientation among the General Population in Muntinlupa, the Philippines. | International journal of environmental research and public health | 10.3390/ijerph20020983 | ELENDİ (İLGİSİZ): PFA kısaltma/false-positive; PFAS-trend×adiposity yok |
| 18 | MED:30731307 | 2019 | Perfluoroalkyl substances exposure and risk of polycystic ovarian syndrome related infertility in Chinese women. | Environmental pollution | 10.1016/j.envpol.2019.01.039 | ELENDİ: sonlanım PCOS-infertilitesi; trend serisi yok |
| 19 | MED:27003842 | 2016 | Perfluoroalkyl substances in older male anglers in Wisconsin. | Environment international | 10.1016/j.envint.2016.03.012 | ELENDİ: yaşlı-erkek maruziyet profili; trend×obesity joint yok |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı. 19 < 25 olduğundan ilk-25 penceresi evreni kapsar; cursor devamı yok.

---

## VERİ (tek-çalışma sayısı yok — boş)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** yok (figür doğrulanmadı)
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=19 olan tek-string taramada ilk-19'da doğrulanmış joint yok.
- **Ne göstermiyor:** Abstract/title eşleşmesi joint sayılmaz (EKLEMLİ≠AYRI). Legacy-PFAS düşüşü toplam-yük düşüşü demek değildir (İKAME-TAVANI).
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** aynı-popülasyon PFAS×trend×obesity/BMI joint figürü görülmedi; İKAME-TAVANI uygulanamadı (GenX/Cl-PFESA/kısa-zincir eş-ölçümü Fig'de ayrışmadı).
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — prospektif/negatif-kontrol figürü + supplement kontrolü gerekir.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu kayıt arama-tur kaydı; tek-çalışma metodoloji değerlendirmesi yapılmadı. Europe PMC `TITLE_ABS` başlık+abstract indeksler; figür içeriğini garanti etmez — renal/lipid/GDM/diyabet/infertilite/kanser/gebelik sonlanımları ve metodoloji/preprint/PFA-kısaltma false-positif içerir — bu yüzden joint sayımı 0.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount=19 + tarih 2026-11-05 ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## EKLEMLİ-SAYIM (İKAME-TAVANI + EKLEMLİ≠AYRI)
- **joint-count (Fig-düzeyinde doğrulanmış):** 0
- **Figür-kontrol adayı (sayılmadı):** 2 (#3 Heliyon NHANES 2011–2018 sex/obesity×PFAS-lean-mass; #13 Environ Int DPP+NHANES temporal-trends among overweight/obesity) — yalnızca başlık/meta uyumu; figür/supplement görülmeden EKLEMLİ sayılmaz.
- **İKAME-TAVANI uygulaması:** uygulanamadı (figürde legacy vs ikame ayrımı yapılamadı; #12 Cl-PFESA preprint ikame-kesiti trend içermez → tavan kalkmadı; #13 legacy-trend ikame-yükünü aklamaz/karalamaz).
- **EKLEMLİ≠AYRI uygulaması:** ayrı popülasyon / ayrı yayın / ayrı zaman-kesiti joint sayılmaz; aynı-kökende PFAS×yıl-trend tabakalı obesity/BMI joint tablo/figürü şartı arandı — ilk-19'da doğrulanmış örnek yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #13 (Temporal trends DPP+NHANES, Fig/Tab + supplement) ve #3 (NHANES 2011–2018 lean-mass, Fig/Tab + cinsiyet/obesity tabakası) — figür+supplement okuması için aday (bu turda okunmadı)
- **Açtığı veri açığı:** PFAS + trend + obesity/BMI üçlüsünün aynı-köken joint figürüyle + ikame-ayrışmasıyla gösterilmesi açığı sürüyor

## SONRAKİ ADIM (bu turda yapılmadı)
1. #13 ve #3 için tam-metin figür + supplement joint kontrolü (İKAME-TAVANI: GenX/Cl-PFESA/kısa-zincir paneli var mı).
2. Gerekirse #12 ikame-kesit Fig kontrolü (trend yok → joint olamaz; yalnızca ikame-tavan notu).
