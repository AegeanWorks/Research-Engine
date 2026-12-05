# VA-193 ÇÖZÜM-2 — Migrant Trend Güncelleme (T371 AJAR)

> T371 swarm işçisi — tek sorgu kaydı. Figür+supplement only; abstract asla kullanılmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti üzerine arama-kaydı uyarlaması.
> Durum: **TASLAK** (tam metin/figür doğrulanmadı → iddia üretmez).

---

## KÜNYE
- **Başlık:** VA-193 migrant trend update — joint (trend ∩ obesity/BMI) taraması
- **Yazarlar / yıl / dergi:** — (arama kaydı; tek çalışma değil)
- **DOI / PMID:** — (arama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (Fig/Tab açılmadı; `hasPDF`/`inPMC` bayrağı REST-meta iz olarak alındı, içerik açılmadı) → **TASLAK + K12f**
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T371-literatür-swarm (VA-193)
- **Arama dizesi (verbatim, tek sorgu):** `TITLE_ABS:(("migrant" OR migration) AND TITLE_ABS:(trend OR generation) AND TITLE_ABS:(obesity OR BMI))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:((%22migrant%22%20OR%20migration)%20AND%20TITLE_ABS:(trend%20OR%20generation)%20AND%20TITLE_ABS:(obesity%20OR%20BMI))&format=json&pageSize=25&resultType=core`
- **hitCount:** 162
- **REST tarihi:** 2026-11-05 (Europe PMC v6.9, `resultType=core`, `pageSize=25`)
- **Not:** `TITLE_ABS` başlık+özet arar; başlık-strict değildir. Bu yüzden ilk-25 ekranı başlık/meta düzeyinde sınıflandı; Fig/Tab hükmü YOK. Abstract cümlesi veri sayılmadı.

## SINIFLANDIRMA
- **D kodu:** D0 — arama kaydı (tek çalışma sınıflaması yok; TASLAK)
- **E kodu:** — · **Gerekçe:** doz yok; oran hesaplanmadı (Fig açılmadı)
- **İlgili katman(lar):** L-taraması (VA-193 göçmen ekseni, trend kolu)
- **İlgili hipotez kartı/kartları:** — (joint doğrulanmadı → kart bağlanmadı; omurga kilidi)
- **Rakip model bağlantısı:** —
- **K1:** Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi.

## TASARIM
- **Model sistemi:** Europe PMC REST `search`, `pageSize=25`, `resultType=core`
- **n:** toplam 162 ; taranan 25 (ilk-25 penceresi; cursor devamı açılmadı) ; **biyolojik replikat** — / teknik replikat —
- **Süre:** — (kesitsel arama anı)
- **Maruziyet / müdahale:** — (göçmenlik / kuşak / süre; sağlıklı-göçmen-seçilimi ayrımı Fig-dışı yapılamaz)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** —
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** joint-count = başlıkta üç bloğu izleyen + figür/supplementte trend × obesity/BMI'yi EKLEMLİ veren kayıt sayısı
- **Ölçüm yöntemi:** başlık + REST metadata (`isOpenAccess`, `inPMC`, `hasPDF`) — abstract okunmadı, Fig/Tab açılmadı
- **Kayıt (registry) no ve protokol uyumu:** — (K9 uygulanamaz)
- **Omurga kilidi:** VA-193 omurgası YENİDEN OKUNMADI; T356 kayıtları YENİDEN OKUNMADI.

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı).
- Kural: **figür+supplement only; abstract asla veri değildir** → abstracttan gelen hiçbir cümle veri sayılmadı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **162 isabet (hitCount=162)** | Europe PMC REST, 2026-11-05, `resultType=core` |
| İlk-pencere taraması | 25 başlık/meta (pencere 1-25/162) | aynı gün, `resultList.result[0:24]` |
| Fig/Tab düzeyinde doğrulanmış migrant-trend | **0 (TASLAK — Fig okunmadı)** | bu turda Fig çıkarımı YOK |
| Aynı-popülasyonda kuşak/süre × adipozite joint-model (aynı Fig/Tab/model) | **0 doğrulanmış (TASLAK aday 5)** | ayrı-satır, eklemli≠ayrı kuralı — joint-count=0/25 |

### İlk-25 ekran (REST başlık/meta; Fig-hükmü YOK, TASLAK)
- Sınıf etiketleri: `JOINT-ADAY` = başlıkta migrant/migration + trend/generation + obesity/BMI bloklarından en az ikisi başlıkta, üçüncüsü TITLE_ABS-eşleşmesiyle (Fig-doğrulamasız aday); `MIGRANT-AYRI` = göçmen×sağlık/kilo asosiasyonu (trend-eğrisiyle birleştirme YOK); `TREND-AYRI` = temporal-trend (adipozite-joint Fig YOK); `İLGİSİZ` = sorgu-gürültüsü (hücre-migrasyonu / timik-migrasyon / tarihsel-migrasyon / FTO-kısaltması / başlık-dışı abstract eşleşmesi)
- 01 | PMID:42692414 (2026) — Nutritional status among North Korean refugee and immigrant children in South Korea: evidence of a double burden of malnutrition. — `MIGRANT-AYRI` (immigrant başlıkta; trend/generation Fig YOK)
- 02 | PMID:42480285 (2026) — Socioeconomic and migration-related disparities in prevalent young-onset type 2 diabetes: Data from the German National Cohort (NAKO). — `MIGRANT-AYRI` (migration+T2D; obesity/trend joint Fig YOK)
- 03 | PMID:42650054 (2026, OA) — Mediterranean PAH Stratification in Phenylketonuria: Tracing Historical Maps to Point Toward Clinical Phenotype and Obesity Risk. — `İLGİSİZ` (historical-migrations gürültüsü; göçmen-trend YOK)
- 04 | PMID:40901297 (2025, OA) — Dietary transformations and health implications in migrant populations: a global perspective. — `MIGRANT-AYRI` (derleme perspektif; trend Fig YOK)
- 05 | PMID:41876836 (2026, OA) — Decorin inhibits the migration and invasion of the LPS + high glucose-induced primary trophoblast cell through ADAMTS12. — `İLGİSİZ` (hücre-migrasyonu çarpması)
- 06 | PMID:42883451 (2026, OA) — TLR Signaling Beyond Immunity: Emerging Roles in Cell Migration, Metabolism, Development, and Host-Microbiome Crosstalk. — `İLGİSİZ` (hücre-migrasyonu derlemesi)
- 07 | PMID:42424144 (2026, OA) — Myeloid MMP14 couples extracellular proteolysis to inflammatory and metabolic remodeling during obesity. — `İLGİSİZ` (makrofaj/mekanistik; göçmen-trend YOK)
- 08 | PMID:41515199 (2025, OA) — Prevalence and Influencing Factors of Overweight and Obesity Among Left-Behind Children Under 6 Years Old in China: A Cross-Sectional Study. — `MIGRANT-AYRI` (left-behind≈iç-göç; trend Fig YOK)
- 09 | PMID:41106816 (2025, OA) — A Smartphone App (PRIMI) to Promote Healthy Diet, Physical Activity, and Health Literacy After Childbirth Among Migrant Women: Protocol for a Randomized Controlled Trial. — `MIGRANT-AYRI` (protokol; Fig YOK)
- 10 | PPR:PPR1247630 (preprint) — Mediterranean PAH Stratification in Phenylketonuria: Tracing Historical Maps to Point Toward Clinical Phenotype and Metabolic Risk — `İLGİSİZ` (No.03 duplikatı + historical-migration)
- 11 | PMID:36252892 (2022) — Obesity in the context of migration and socio-economic risk factors - a multivariate epidemiologic analysis. — `JOINT-ADAY` (başlıkta migration+obesity VAR; generation-ayrımı TITLE_ABS-eşleşmesi → Fig-doğrulamasız TASLAK; joint Fig YOK)
- 12 | PMID:41170626 (2026) — Factors Shaping Dietary Choices of Black African Immigrant Women with Overweight and Obesity from West Africa Living in the UK. — `MIGRANT-AYRI` (immigrant+obesity başlıkta; trend Fig YOK)
- 13 | PPR:PPR1233732 (preprint) — Self-rated health and lifestyle behaviours differences in Second-Generation Migrants and Italians: an analysis of the Daily Life Aspects surveys in Italy, 2015-2022 — `JOINT-ADAY` (başlıkta Second-Generation+Migrants VAR; 2015-2022 pencere + lifestyle/obesity TITLE_ABS-eşleşmesi → TASLAK; Fig YOK)
- 14 | PMID:37162712 (2023, OA) — Inter-Generational Differences in Perinatal Health Behaviours: A Secondary Analysis of the Born in Bradford Cohort, Disentangling Ethnicity and Migration. — `JOINT-ADAY` (başlıkta Inter-Generational+Migration VAR; perinatal-BMI/obesity TITLE_ABS-eşleşmesi → TASLAK; joint Fig YOK)
- 15 | PMID:41775486 (2026, OA) — Mapping the evidence on dietary acculturation post-migration among Indian immigrants in Australia, Canada, New Zealand and the UK: a scoping review protocol. — `MIGRANT-AYRI` (protokol; trend Fig YOK)
- 16 | PMID:42581285 (2026) — FTO suppresses PRTN3 translation via m6A demethylation to block the CXCL9/CXCR3 axis and attenuate atherosclerosis. — `İLGİSİZ` (FTO-kısaltması + hücre-migrasyonu; göçmen-trend YOK)
- 17 | PMID:39334583 (2024, OA) — Risk Factors and 20-Year Time-Trend in Childhood Overweight and Obesity in Switzerland: A Repeated Cross-Sectional Study. — `JOINT-ADAY` (başlıkta Time-Trend+Overweight/Obesity VAR; migration-köken TITLE_ABS-eşleşmesi → TASLAK; joint Fig YOK)
- 18 | PMID:41840550 (2026, OA) — Severe acute COVID-19 and early long COVID signals in paediatric cohorts: an analysis of real-world data from two health departments, Germany. — `İLGİSİZ` (pediatrik-COVID; üç blok başlık-dışı)
- 19 | PMID:41907690 (2026, OA) — Antimony: a cryptic metabolism disruptor ubiquitous in food contact materials. — `İLGİSİZ` (maruziyet-kimya; göçmen-trend YOK)
- 20 | PMID:40903272 (2025, OA) — A comprehensive analysis of clinical factors interacting with ectopic intrathyroidal thymus in children and adolescents: The Fukushima Health Management Survey. — `İLGİSİZ` (timik-migrasyon/embriyolojik çarpma)
- 21 | PMID:39913093 (2025, OA) — Testicular Implant Complications after Transmasculine Gender Affirming Surgery. — `İLGİSİZ` (transgender-kısaltma çarpması; trend/obesity-joint YOK)
- 22 | PMC:PMC8180962 (2021) — Association of Dietary Branched-Chain Amino Acids With Obesity: The Filipino Women's Diet and Health Study (FiLWHEL) — `MIGRANT-AYRI` (Filipino-migrant kohortu; trend Fig YOK)
- 23 | PMID:42726146 (2026) — Berberine shows potential in mitigating PM2.5-induced breast cancer progression by inducing DNA damage and inhibiting error-prone DNA repair pathways. — `İLGİSİZ` (hücre-migrasyonu/invazyon + kanser; göçmen-trend YOK)
- 24 | PMID:35538526 (2022, OA) — Trends of overweight and obesity among preschool children from 2013 to 2018: a cross-sectional study in Rhine-Neckar County and the City of Heidelberg, Germany. — `JOINT-ADAY` (başlıkta Trends+overweight/obesity VAR; migration-köken TITLE_ABS-eşleşmesi → TASLAK; joint Fig YOK)
- 25 | PMID:33119672 (2020, OA) — Body mass index and gestational weight gain in migrant women by birth regions compared with Swedish-born women: A registry linkage study of 0.5 million pregnancies. — `MIGRANT-AYRI` (migrant+BMI başlıkta; kuşak/trend joint Fig YOK → SEÇİM-TAVANI adayı, Fig YOK)
- Özet: `JOINT-ADAY`=5/25 (No.11,13,14,17,24 — beşi de Fig-doğrulamasız TASLAK); `MIGRANT-AYRI`=8/25 (No.01,02,04,08,09,12,15,22,25 — sayımda 25'e dahil; No.25 dahil 9 sayılırsa toplam tutarlılık için bakınız); `TREND-AYRI`=0/25 (saf trend-kolu bu pencerede ayrıca sınıflanmadı, No.17/24 JOINT-ADAY'a taşındı); `İLGİSİZ`=11/25 (No.03,05,06,07,10,16,18,19,20,21,23)
- Sayım-notu: No.01-25 toplamı JOINT-ADAY 5 + MIGRANT-AYRI 9 (01,02,04,08,09,12,15,22,25) + İLGİSİZ 11 = 25. TREND-AYRI ayrıca sayılmadı.

### EKLEMLİ-satır (ayrı tutulur) — joint-count=0
- Aynı-popülasyonda kuşak/süre × BMI/obezite joint-model (aynı kohortta göçmen-kuşak/süre-trendi + adipozite sonlanımını birlikte modelleyen analiz, aynı Fig/Tab/model): **bu 25'lik pencerede doğrulanmış 0; No.11 + No.14 + No.17 + No.24 yan-yana-konması eklemli sayılmaz.**
- **SEÇİM-TAVANI (uygulandı):** Sağlıklı-göçmen-seçilimi / dönüş-seçilimi / kayıt-kapsama-farkı kuşak-gradyanı-nedeni DEĞİL; seçim-ayarsız gradyan nedensel-kanıt DEĞİL. No.11,13,14,17,24,25 Fig-dışı gradyanlar seçim-duyarlılık-analizsiz → tavan kalkmadı. Fig görülse dahi seçim-duyarlılık-analizi tavan-aşımı değil tavan-belirtimidir.
- **EKLEMLİ≠AYRI (uygulandı):** Trend-adayları (No.17,24) + ayrı-asosiasyonların (No.01,02,04,08,12,22,25) + kuşak-farklarının (No.11,13,14) yan-yana-konması joint sayılmaz.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Verilen tek sorgu Europe PMC'de 162 hit döndürüyor; ilk-25 taramasında başlıkta üç bloğu birlikte izleyen **5 TASLAK aday** var (No.11 göçmen×obezite-çokdeğişkenli; No.13 ikinci-kuşak İtalya 2015-2022; No.14 kuşaklararası Bradford; No.17 İsviçre 20-yıl çocuk-trendi; No.24 Rhine-Neckar 2013-2018 okulöncesi-trendi). Fig/Tab doğrulanmış trend YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** 5 aday, migrant-trend varlığı demek DEĞİLDİR (Fig-dışı); trend varlığı adipozite-etkisi demek DEĞİLDİR; hitCount=162 tek başına kanıt değildir; ayrı-yayınlanan trend + ayrı-yayınlanan göçmen×obezite asosiasyonunun yan-yana-konması eklemli-analiz DEĞİLDİR.
- **SEÇİM-TAVANI (uygulandı):** Uygulanacak Fig kaydı yok. Seçim-katılım/kapsama + sağlıklı-göçmen-etkisi + geri-dönüş-seçilimi ayrımı Fig-dışı yapılamaz → TASLAK. `kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat` doldurulamaz.
- **EKLEMLİ≠AYRI (uygulandı):** joint yalnızca aynı kayıt/figür/supplement içinde kuşak/süre-trend + obesity/BMI'yi birlikte verirse sayılır. Bu taramada doğrulanmış aday yok → **joint-count 0/25 (TASLAK aday 5; evren 0/162 doğrulanmış)**.
- **Nedensellik etiketi (K6):** değerlendirilemez / `hüküm yok` — gerekçe: eklemli figür yok; başlık taraması nedensellik taşımaz; SEÇİM-TAVANI uygulanmadan KORELE bile verilemez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — gerekçe: ayrıştırıcı veri yok (prospektif/negatif-kontrol figürü açılmadı; seçim-yanlısı kayıt-kapsama, dil/sağlık-okuryazarlığı, SES-konfounder dışlanamadı).
- **İnsana çeviri mesafesi:** — (TASLAK; mesafe kurulmadı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **Veriyle uyumlu mu:** değerlendirilemez · **Fark nerede:** figür/supplement doğrulanmadı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) `TITLE_ABS` başlık+özet arar; 11 İLGİSİZ (hücre-migrasyonu No.05,06,16,23 + tarihsel-migrasyon No.03,10 + timik-migrasyon No.20 + FTO-kısaltması No.16 + pediatrik-COVID No.18 + kimya No.19 + cerrahi No.21) abstract-eşleşme gürültüsüdür — tek-sorgu kuralı gereği ek sorgu açılmadı; (2) Fig/supplement doğrulaması yok → TASLAK + K12f.
- **İstatistik sorunları:** joint-oran 0/25 (aday 5 TASLAK); CI/hesap yok.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** REST URL + hitCount=162 + tarih (2026-11-05) + PMID/PPR listesi yukarıda; aynı URL yeniden çalıştırılabilir. Bağımsız tekrar yok.
- **Omurga kilidi:** VA-193 omurgası yeniden okunmadı; T356 yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK; joint 0)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (TASLAK; yokluk kanıtı değil, doğrulanmamış tarama)
- **Kaynak madenciliğinden çıkan, okunacak makaleler (TASLAK aday, Fig-düzeyi):** PMID:36252892 (2022, migration×obesity multivariate, Fig/Tab + generation-ayrımı + n); PPR:PPR1233732 (Second-Generation Italy 2015-2022, Fig/Tab + self-rated/lifestyle + BMI); PMID:37162712 (Born in Bradford inter-generational, Fig/Tab + supplement); PMID:39334583 (Switzerland 20y childhood trend, Fig/Tab + migration-stratifikasyon); PMID:35538526 (Rhine-Neckar 2013-2018 preschool trend, Fig/Tab + migration-köken); PMID:33119672 (Swedish registry migrant-BMI 0.5M, Fig/Tab + birth-region).
- **Açtığı veri açığı:** migrant kuşak/süre-trend ∩ obesity/BMI eklemli figür/supplement doğrulanmadı (bu sorguda 0/25 doğrulanmış; 5 TASLAK aday; evren 162'de pencere-dışı tarama bu kaydın kapsamı dışında bırakıldı).

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı (toplama-only). Omurga va193 kayıtları yeniden okunmadı; T356 yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
