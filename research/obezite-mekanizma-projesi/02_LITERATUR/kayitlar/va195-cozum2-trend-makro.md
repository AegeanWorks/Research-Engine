# VA-195 ÇÖZÜM-2 TREND MAKRO — MACRONUTRIENT TREND UPDATE (T373 VA-195 AJAR-resolution-2) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga va195 kayıtları ve T358 yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: DAĞILIM-TAVANI + EKLEMLİ≠AYRI (aynı popülasyonda preference/wanting×trend/distribution×adiposity joint figür/tabaka gerekli; ayrı popülasyon / ayrı yayın sayılmaz).

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Tur:** T373 VA-195 AJAR-resolution-2 macro trend update (çözüm-2)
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
  `TITLE_ABS:(("macronutrient preference" OR wanting) AND TITLE_ABS:(trend OR distribution) AND TITLE_ABS:(obesity))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22macronutrient%20preference%22%20OR%20wanting%29%20AND%20TITLE_ABS%3A%28trend%20OR%20distribution%29%20AND%20TITLE_ABS%3A%28obesity%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 12
- **Tarih (UTC):** 2026-11-05
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core · **cursorMark:** `*` (ilk sayfa; 12 < 25 → pencere 13–25 boş)

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz; 12 kayıt döndü)
| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) |
|---|---|---|---|---|---|---|
| 1 | MED:41287584 | 2025 | Whole-brain Mapping Reveals Diet-dependent Neuronal Activation and Selective Resistance to Exogenous FGF21. | Endocrinology | 10.1210/endocr/bqaf176 | ELENDİ: başlıkta üç blok yok (abstract-eşleşme gürültüsü); trend/distribution×preference/wanting×obesity joint başlıkta yok |
| 2 | MED:37774844 | 2023 | The energy content of meals with a similar macronutrient distribution may have a greater impact on appetite sensations than food preferences in adolescents with obesity: A secondary analysis. | Appetite | 10.1016/j.appet.2023.107063 | FİGÜR-KONTROL ADAYI (sayılmadı): başlıkta distribution+preferences+obesity var; wanting/trend abstract-eşleşmesi → aynı-popülasyon joint figürü/supplementi görülmeden EKLEMLİ sayılmaz |
| 3 | MED:38376518 | 2024 | The association between obesity severity and food reward in adolescents with obesity: a one-stage individual participant data meta-analysis. | European journal of nutrition | 10.1007/s00394-024-03348-4 | FİGÜR-KONTROL ADAYI (sayılmadı): başlıkta obesity+reward var; wanting/distribution/trend abstract-eşleşmesi → seküler-trend×%E-dağılım joint figürü görülmeden sayılmaz |
| 4 | MED:38608946 | 2024 | Graduate Student Literature Review: A systematic review of articles influencing United States retail cheese packaging, labeling, and market trends related to cheese in the marketplace and during consumption. | Journal of dairy science | 10.3168/jds.2023-23977 | ELENDİ (İLGİSİZ): market-trends derlemesi; preference/wanting×obesity joint yok |
| 5 | MED:36414146 | 2023 | A comparison of meal-related appetite, food reward and eating behaviour traits in people with and without spinal cord injury. | Appetite | 10.1016/j.appet.2022.106384 | ELENDİ: food-reward var ama trend/distribution×obesity joint başlıkta yok; seküler-trend yok |
| 6 | MED:35276808 | 2022 | Food Reward after Bariatric Surgery and Weight Loss Outcomes: An Exploratory Study. | Nutrients | 10.3390/nu14030449 | ELENDİ: bariatrik-sonrası reward; trend/distribution×obesity joint figürü başlıkta yok |
| 7 | PPR:PPR441239 | — (preprint) | Alterations in Food Reward Regarding Bariatric Surgery Type and Weight Loss Outcomes: An Exploratory Study | — (preprint) | 10.20944/preprints202201.0055.v1 | ELENDİ: #6'nın prepringi (aynı çalışma; ayrı sayılmaz) |
| 8 | MED:34620519 | 2022 | How to talk with patients about weight? Viewpoints of 1697 individuals with overweight and obesity. | Patient education and counseling | 10.1016/j.pec.2021.09.031 | ELENDİ: tutum/iletişim çalışması; makro-dağılım×trend joint yok |
| 9 | PPR:PPR496462 | — (preprint) | Non-invasive vagus nerve stimulation in a hungry state decreases heart rate variability and wanting of a palatable drink | — (preprint) | 10.1101/2022.05.18.492424 | ELENDİ: akut wanting-deneyi; trend/distribution×obesity joint yok |
| 10 | MED:31980285 | 2020 | Effects of lorcaserin on oxycodone self-administration and subjective responses in participants with opioid use disorder. | Drug and alcohol dependence | 10.1016/j.drugalcdep.2020.107859 | ELENDİ (İLGİSİZ): opioid sonlanımı; makro-trend×obesity joint yok |
| 11 | MED:17684199 | 2007 | Methylphenidate reduces energy intake and dietary fat intake in adults: a mechanism of reduced reinforcing value of food? | The American journal of clinical nutrition | 10.1093/ajcn/86.2.308 | ELENDİ: farmakoloji×alım; seküler-trend/distribution joint yok |
| 12 | MED:21920157 | 2011 | Weight evolution and perceptions of adults living with HIV following initiation of antiretroviral therapy in a South African urban setting. | South African medical journal | — | ELENDİ: ART-sonrası ağırlık-evrimi; preference/wanting×makro-dağılım joint yok |
| 13–25 | — | — | — (hitCount=12 < 25; pencere boş) | — | — | — |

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
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=12 olan tek-string taramada ilk-12'de doğrulanmış joint yok.
- **Ne göstermiyor:** Abstract/title eşleşmesi joint sayılmaz (EKLEMLİ≠AYRI); hitCount tek başına kanıt değildir.
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** aynı-popülasyon preference/wanting×trend/distribution×adiposity joint figürü görülmedi; DAĞILIM-TAVANI uygulanamadı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — figür/supplement kontrolü gerekir.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Bu kayıt arama-tur kaydı; tek-çalışma metodoloji değerlendirmesi yapılmadı. Europe PMC `TITLE_ABS` alan araması başlık+abstract indeksler; figür içeriğini garanti etmez — bariatrik/ödül/ilaç/HIV/iletişim/pazarlama sonlanımları ve preprint-duplikat (#7=#6) false-positif içerir — bu yüzden joint sayımı 0.
- **İstatistik sorunları:** yok (veri yok).
- **Finansman / çıkar çatışması (K11):** bakılmadı.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## EKLEMLİ-SAYIM (DAĞILIM-TAVANI + EKLEMLİ≠AYRI)
- **joint-count (Fig-düzeyinde doğrulanmış):** 0
- **Figür-kontrol adayı (sayılmadı):** 2 (#2 Appetite 2023 adolescents-with-obesity macronutrient-distribution×preferences secondary analysis; #3 Eur J Nutr 2024 obesity-severity×food-reward IPD meta-analysis) — yalnızca başlık/meta uyumu; figür/supplement görülmeden EKLEMLİ sayılmaz; #7 #6'nın prepringi, ayrı sayılmaz.
- **DAĞILIM-TAVANI uygulaması:** uygulanamadı (figürde doğrudan tercih-dağılımı — valide %E-dağılım seti — ve adiposity ölçümü — DXA/BIA/cilt-kıvrımı vs yalnızca-BMI/ağırlık — ayrımı yapılamadı; `distribution` terimi makro-dağılım ile istatistiksel dağılım anlamını ayırt etmez).
- **EKLEMLİ≠AYRI uygulaması:** ayrı popülasyon / ayrı yayın / ayrı zaman-kesiti joint sayılmaz; aynı-kökende preference/wanting×trend/distribution tabakalı obesity joint tablo/figürü şartı arandı — ilk-12'de doğrulanmış örnek yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #2 ve #3 — figür+supplement okuması için aday (bu turda okunmadı)
- **Açtığı veri açığı:** macronutrient-preference/wanting + trend/distribution + obesity üçlüsünün aynı-köken joint figürüyle gösterilmesi açığı sürüyor

## SONRAKİ ADIM (bu turda yapılmadı)
1. #2 ve #3 için tam-metin figür + supplement joint kontrolü.
2. Gerekirse cursorMark ile pencere-dışı tarama (bu tur kapsam dışı — exactly ONE string, first-25 screen; hitCount=12 → pencere tamamlandı).
