# VA-162 K5 — ANTİBİYOTİK-KİLO-NULL-KARŞITI + ENDİKASYON/MİKROBİYOTA-KARIŞMASI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T407 VA-162 K5):** Tek görev — antibiyotik-kilo-null-karşıtı + endikasyon/mikrobiyota-karışması Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 3–4 + Fig 1 + eFig 1–2 atıflarından (PMC6991276 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Doğrudan mikrobiyota-ölçümlü antibiyotik-kilo Fig-kanıtı YOKTUR (Leong/Jess/Sejersen/Gerber dördünde de 16S/SCFA ölçümü yok — mikrobiyota mekanizması yazar-gerekçesi düzeyindedir). Bu turun en güçlü Fig-düzeyli null + aile-paylaşımlı-karıştırma ayrıştırması Leong 2020 sibling/twin sabit-etkidir (açık erişim, dispensing-kurs + 4-yaş tarama + discordant sabit-etki). Endikasyon-kanalı bu kayıtta TEST-EDİLEMEDİ (enfeksiyon/endikasyon verisi yok — yazar-limit); endikasyon-ayrıştırması V5 Fig-borcunda kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 3/4 + Fig 1 + Results-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T407 VA-162 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + yayıncı/PMC tam-metin XML, 2016–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:(antibiotic*) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association")` → **hitCount 474** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Feil 2026 PMID 42457938 / DOI 10.1038/s41366-026-02164-6 — Hollanda ikiz-null, bu turda kapalı-erişim olduğu için Fig-kaynağı DEĞİL, V5-borcu; bu kaydın Fig-kaynağı Leong 2020 PMID 31968118 / PMCID PMC6991276 — sorgu-kümesinde doğrulanmış açık-erişim null)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(antibiotic*)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (endikasyon/mikrobiyota-karışması avı):** `TITLE_ABS:(antibiotic*) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(indication OR confounding OR sibling OR "negative control")` → **hitCount 101** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra yine Feil 2026 ikiz-kontrol — kapalı; açık-erişim karşılığı: Leong 2020 sibling/twin sabit-etki + Jess 2019 dar-spektrum-negatif-kontrol, ikisi de bu sorguda doğrulanır)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(antibiotic*)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20sibling%20OR%20%22negative%20control%22)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:31968118 → 1 (Leong 2020, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`) · EXT_ID:31395930 → 1 (Jess 2019, `inPMC=Y`, `isOpenAccess=Y`) · EXT_ID:42457938 → 1 (Feil 2026, `inPMC=N`, `isOpenAccess=N` — kapalı, sayı ALINMADI) · EXT_ID:31804609 → 1 (Li 2020 maternal-enfeksiyon taslağı, `inPMC=N` — abstract-sayısı ALINMADI)
- **Tam-metin erişimi:** `PMC6991276/fullTextXML` OKUNDU (bu tur, Tab 1–4 + Fig 1 + Results-metin §; sayıların tamamı buradan) · `PMC6687733/fullTextXML` bu turda yeniden-OKUNMADI (Jess Fig-borcu değil — V5-köprüde yalnızca yöntem-atası olarak anıldı, sayı taşınmadı) · `DOI 10.1038/s41366-026-02164-6` abonelik-duvarı (`isOpenAccess=N` — Feil abstract-sayısı ALINMADI)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Associations of Prenatal and Childhood Antibiotic Exposure With Obesity at Age 4 Years.
- **Yazarlar / yıl / dergi:** Leong KSW, McLay J, Derraik JGB, Gibb S, Shackleton N, Taylor RW, Glover M, Audas R, Taylor B, Milne BJ, Cutfield WS / 2020 / JAMA Network Open 3(1):e1919681
- **DOI / PMID:** 10.1001/jamanetworkopen.2019.19681 / PMID 31968118 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC6991276, `isOpenAccess=Y`, `hasPDF=N` ama `fullTextXML` açık, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC6991276 fullTextXML; Tablo 1–4 + Fig 1 + §Results-metin okundu; Fig-yok-değil Tablo+Fig-düzeyi kanıt)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=Y`; eTab 1–4 + eFig 1–2 seçim/dağılım + dar/geniş-spektrum ham-tablolar — yalnızca ana-metin atıfları alındı; ham satır-satır okunmadı — ana Fig/Tab yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T407 VA-162 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 + iç-içe kardeş/ikiz sabit-etki (insan, ulusal-register bağlantılı kesitsel kohort + discordant-sabit-etki aile-içi karıştırma kontrolü; retrospektif-linkage, STROBE-uyumlu)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = terapötik dispensing-kurs adedi (gebelik-boyu + trimester + çocuk 0–24ay; truncate: gebelik ≥5, çocuk ≥10) ; insanda ölçülen aralık = aynı toplum-eczane dispensing pratiği ; oran ≈ 1 kat
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: 4y BMI-z + obezite ≥95p) + L9 (gelişimsel pencere: prekonsepsiyon-3ay + T1/T2/T3 + doğum–24ay) + L7 (mikrobiyota — ölçülmedi, yalnızca zamanlama + paylaşılan-aile kapısı) + L8 (ksenobiyotik: antibiyotik kurs-adedi, dar/geniş-spektrum)
- **İlgili hipotez kartı/kartları:** VA-162 (erken-yaşam antibiyotiği → geç-adiposite programlaması; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-DEV (test edilen: erken-pencere → 4y adiposite programlaması) + M-MB (mikrobiyota-aracılığı iddiasının popülasyon-ayağına ALEHTE; aile-paylaşımlı konfounder lehine)

## TASARIM

- **Model sistemi:** insan popülasyonu; Yeni Zelanda ulusal IDI-bağlantılı kohort (B4 School Check 2012–2016, 2008–2011 doğumları); tekiller + ikizler/üçüzler; %51.3 erkek
- **n:** toplam 284.211 katılımcı (132.852 anne + 151.359 çocuk); analiz 150.699 çocuk; kovaryat-ayarlı kardeş 30.696 + ikiz 4.188; sabit-etki (discordant-sonlanım) kardeş 6.249 + ikiz 522; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet maternal prekonsepsiyon-3ay + trimester 1/2/3 + çocuk doğum–24ay (alt-kırılım 0–5.9 / 6–11.9 / 12–24ay); sonlanım 4–5y (B4 School Check)
- **Maruziyet / müdahale:** eczane-dispensing kaydı (Pharmaceutical Management Agency, 01.07.2007+; IV <100 vaka dışlandı); kurs-adedi sürekli (doz birimi = kurs sayısı; truncate yukarıda); dar ≥4/≥2 + geniş ≥10/≥2 ayrı (eTab 2 geniş ≈4× dar); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** hiç-dispensing (referans); diyet kontrolü yok; negatif-kontrol-zaman: prekonsepsiyon-3ay (Fig eFig 1 DÜZ)
- **Randomizasyon:** yok (gözlemsel; iç-içe sabit-etki aile-randomizasyonu DEĞİL — gözlenmemiş-paylaşılanı kontrol eder, randomize etmez) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (ölçüm: hemşire stadiometre SECA/Leicester + terazi SECA/Tanita, yılda ≥2 kalibrasyon)
- **Birincil sonlanım (önceden belirlenmiş):** 4y obezite-odds (BMI-z ≥95p) + BMI-z-skoru (WHO Anthro macro v3.2.2)
- **Ölçüm yöntemi:** hemşire-ölçümü boy (0.1 cm) + kilo (100 g) → BMI → WHO-z + ≥95p obezite
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt yok (rutin-kayıt ikincil analizi); ön-kayıt yok; istatistik Stata 15.1, anne-kümeleme sandwich-SE; çoklu pencere/spektrum düzeltmesiz (sınır V-sınırında)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kohortu + sibling/twin sabit-etki — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1–2 + Results-metin — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 150.699 / 151.359 (%99.6 linkage) | Tab 1 + metin |
| Obezite prevalansı (4y) | %15.8 (23.922 çocuk) | Tab 1 + metin |
| Mean BMI-z | 0.68 (SD 1.05) | Tab 1 + metin |
| Maternal maruziyet ≥1 kurs | %35.7 (≥5 kurs %1.2) | Tab 2 |
| Çocuk maruziyeti ≥1 kurs (0–24ay) | %82.3 (≥5 kurs %30.8; ≥10 kurs %8.4) | Tab 2 |
| Çocuk 0–6ay maruz | %22.2 | Tab 2 |
| Kovaryat-ayarlı sibling / twin | 30.696 / 4.188 | Tab 4 başlığı |
| Discordant sabit-etki sibling / twin | 6.249 / 522 | Tab 4 başlığı |

### V2. Popülasyon doz-yanıtı — kovaryat-ayarlı (Tablo 3 + Fig 1 — Fig-düzeyi; null-karşıtı zemin)

| Pencere (per-kurs aOR) | aOR | %95 CI | Kaynak |
|---|---|---|---|
| Prekonsepsiyon-3ay (negatif-kontrol-zaman) | 1.02 | 0.99–1.05 (null) | Tab 3 |
| T1 | 1.05 | 1.02–1.08 | Tab 3 |
| T2 | 1.11 | 1.08–1.14 | Tab 3 |
| T3 | 1.05 | 1.03–1.08 | Tab 3 |
| Gebelik-boyu | 1.06 | 1.04–1.07 | Tab 3 |
| Çocuk 0–5.9ay | 1.08 | 1.06–1.10 | Tab 3 |
| Çocuk 6–11.9ay | 1.07 | 1.06–1.08 | Tab 3 |
| Çocuk 12–24ay | 1.06 | 1.05–1.07 | Tab 3 |
| Çocuk 0–24ay | 1.04 | 1.04–1.05 | Tab 3 |
| BMI-z beta per-kurs (gebelik-boyu) | 0.026 | 0.020–0.031 | Tab 3 |
| Fig prevalans: gebelik 1-kurs → 5-kurs | %17.1 → %22.3 (+5.2 puan) | SE-barlı Fig | Fig panel D |
| Fig çocuk-kurs eğrileri (E–H) | monoton-artan eğri | SE-barlı Fig | Fig E–H |
| Prekonsepsiyon Fig (eFig 1) | DÜZ çizgi (artış YOK) | görsel | eFig 1 atfı |

### V3. Sabit-etki null — aile-paylaşımlı-karıştırma sönmesi (Tablo 4 — Fig-düzeyi; **en-güçlü-null ★**)

| Model (n) | Tahmin | %95 CI | p / hüküm | Kaynak |
|---|---|---|---|---|
| Kardeş kovaryat-ayarlı — maternal per-kurs (n=30.696) | aOR 1.02 | 0.99–1.06 | popülasyonla-aynı | Tab 4 |
| Kardeş kovaryat-ayarlı — çocuk per-kurs | aOR 1.04 | 1.03–1.05 | popülasyonla-aynı | Tab 4 |
| İkiz kovaryat-ayarlı — çocuk per-kurs (n=4.188) | aOR 1.05 | 1.02–1.09 | popülasyonla-aynı | Tab 4 |
| ★ **Kardeş sabit-etki — maternal per-kurs (discordant n=6.249)** | **aOR 0.95** | **0.90–1.00** | **null** | **Tab 4** |
| ★ **Kardeş sabit-etki — çocuk per-kurs (discordant n=6.249)** | **aOR 1.02** | **0.99–1.04** | **null (en-dar CI)** | **Tab 4** |
| ★ **İkiz sabit-etki — çocuk per-kurs (discordant n=522)** | **aOR 0.91** | **0.81–1.02** | **null** | **Tab 4** |
| Sabit-etki BMI-z — maternal beta (kardeş) | −0.008 | −0.024 ila 0.008 (null) | null | Tab 4 |
| Sabit-etki BMI-z — çocuk beta (kardeş) | 0.006 | 0.000–0.012 (null) | null | Tab 4 |
| Sabit-etki BMI-z — çocuk beta (ikiz) | −0.011 | −0.026 ila 0.005 (null) | null | Tab 4 |

### V4. Negatif-kontrol + konfounder/endikasyon-mikrobiyota ayrıştırması (Tab 3–4 + Discussion-metin — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Prekonsepsiyon per-kurs (zaman-negatif-kontrol) | aOR 1.02 (0.99–1.05) null — DÜZ Fig | Tab 3 + eFig 1 |
| Dar/geniş-spektrum ham-ayrışma (eFig 2) | iki-kolda da ham-artış (spektrum-farkı hamda YOK) | eFig 2 atfı |
| Maternal-BMI kovaryatı | YOK (IDI'de mevcut değil — yazar-limit) | Discussion-limit |
| Endikasyon (enfeksiyon-tipi/şiddeti) kovaryatı | YOK (reçete=içim varsayımı + compliance/doz-gün bilgisi YOK — yazar-limit) | Discussion-limit |
| Hastane/peripartum tek-doz | YOK (dispensing-dışı — yazar-limit) | Discussion-limit |
| Yazar-konfounder-listesi (ölçülmemiş) | host genetics + maternal BMI + environmental factors + infection itself | Discussion-metin |
| Azad-editoryali (aynı-sayı e1919694) | dozu-sorgular (nedensellik-kurmaz) | Discussion-atfı |

### V5. Fig-borcu (tam-metinsiz/taslaklar — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Feil 2026 (PMID 42457938 / DOI 10.1038/s41366-026-02164-6): Hollanda ikiz-null (obezite OR 0.82 + overweight/obezite OR 1.00 abstract-sayısı ALINMADI — kapalı-erişim `isOpenAccess=N`).
- Li 2020 (PMID 31804609): maternal-enfeksiyon 1.09 vs antibiyotik 0.97 ayrıştırması abstract-sayısı ALINMADI (`inPMC=N` — tam-metin Fig/Tab YOK, kayıt TASLAK).
- Jess 2019 (PMID 31395930 / PMC6687733): dar-spektrum 0.99-null + broad-geçici + doz-monoton-değil sayıları BU kayda TAŞINMADI (açık-erişim ama bu turun Fig-kaynağı Leong; Jess yöntem-atası olarak anıldı, V4-köprü).
- Gerber 2016 + Sejersen 2019 + Chelimo 2020: bu turda yeniden-okunmadı (peer-kayıtlar; sayı taşınmadı).
- Block 2020 PCORnet (NBK604850): BMI-z +0.04-küçük-pozitif sayıları ALINMADI (bu-kayıt-null odağı + EHR-prescribing-vekil-farkı — doğrudan-tekrar-değil).

- **Dağılım ölçüsü:** aOR %95 CI (lojistik, anne-küme sandwich-SE) + beta %95 CI (lineer) + prevalans n/N + SE-bar (Fig) ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) obezite %15.8, mean-z 0.68 (SD 1.05); maruziyet maternal %35.7 / çocuk %82.3; per-kurs aOR'lar 1.02–1.11 aralığında küçük-mutlak-etki (popülasyonda bile %4–6/kurs); sabit-etkide 0.91–1.02 null-bandında
- **Doz–yanıt (K4):** kovaryat-ayarlı popülasyonda monoton-pozitif (Tab 3 tüm-pencereler + Fig 1A–H + prekonsepsiyon DÜZ); sabit-etkide eğri DÜZ/null (Tab 4 üç-tahminde CI 1'i kapsar / beta CI 0'ı kapsar) — doz-yanıt AİLE-KONTROLÜNDE BUHARLAŞIR
- **Zaman seyri:** tek sonlanım (4–5y B4 Check); hız yok; pencere-kırılımı T2'de en-dik (1.11) ama sabit-etkide pencere-farkı da söner (gebelik-boyu sabit-etki 0.95 null)
- **Etki büyüklüğü (standardize):** sabit-etki aOR'lar 0.91–1.02 (null, dar CI özellikle çocuk-kardeş 0.99–1.04); BMI-z beta'lar −0.011–0.006 (SD~1.05'e göre <0.02 SD)
- **Dropout / kayıp veri:** 151.359 çocuktan 150.699 analizde (%99.6 linkage); sabit-etki obezitede yalnızca discordant-sonlanımlı çiftler (6.249 kardeş + 522 ikiz); BMI-z'de tüm 30.696 + 4.188
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 prevalans-eğrileri (1-kurs %17.1 → 5-kurs %22.3; prekonsepsiyon DÜZ — eFig 1); dar/geniş-spektrum ham-artış eğrileri (eFig 2); eTab 2 geniş ≈4× dar; eTab 3–4 spektrum-spesifik ayarlı tahminler (ana-metin atfı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) Kovaryat-ayarlı tüm-popülasyonda hem prenatal hem postnatal maruziyette ders-kitabı doz-yanıtı var (Tab 3 + Fig 1); AYNI veri kardeş/ikiz discordant sabit-etkide üç tahminde de null'a düşüyor (Tab 4: maternal 0.95 [0.90–1.00], çocuk-kardeş 1.02 [0.99–1.04], çocuk-ikiz 0.91 [0.81–1.02]; beta'lar da null). Kovaryat-ayarlı kardeş/ikiz kohortlarında etkinin bütün-popülasyonla aynı büyüklükte kalması (Tab 4 kovaryat-sütunu 1.02/1.04/1.05) + sabit-etkide sönmesi, etkinin ölçülmemiş-aile-düzeyi karıştırmadan geldiğini gösterir.
  - (V4) Zaman-negatif-kontrol DÜZDÜR (prekonsepsiyon 1.02 null + eFig 1 düz) — maruziyet-zamanı-özgüllüğü YOKTUR; maternal-BMI + enfeksiyon/endikasyon + compliance/peripartum üçü de ÖLÇÜLMEDİ (yazar-limit) → kalan sinyalin taşıyıcısı aile-paylaşımlı-gözlenmemiştir.
  - (V1) Maruziyet E1-köprüsü kuruludur (oran ≈1; toplum-eczane dispensing pratiği) — doz-bilinmiyor borcu bu-kayıt-içi kapanır (bu-kayıt-içi; mikrobiyota-ölçümüne taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Doz-yanıt = nedensellik" göstermez — kovaryat-ayarlı doz-yanıtı aile-sabit-etkide buharlaşır; "geniş-spektrum daha zararlı" ayrımı bu-kayıtta sabit-etkide TEST-EDİLMEDİ (eFig 2 ham-artış, ayarlı-spektrum Tab 3–4 eTab-atfı — Fig-borcu).
  - "Antibiyotik korur" göstermez (twin 0.91 GA 0.81–1.02 alt-sınır <1 ama null; maternal 0.95 GA 0.90–1.00 sınırda-null). "Mikrobiyota etkisizdir" de göstermez — mikrobiyota ÖLÇÜLMEDİ (yazar fekal-transfer spekülasyonu verisizdir).
  - Prekonsepsiyon-null'u "gebelik-özgüllüğü kanıtı" DEĞİLDİR (popülasyon-pozitifi de prekonsepsiyonda null — zaman-özgüllüğü zayıftır; güç-sınırlı-değil yön-sorunudur).
- **Nedensellik etiketi (K6):** KORELE (kovaryat-ayarlı) → SABİT-ETKİDE NULL · **Gerekçe:** aynı maruziyet-ölçümü, aynı sonlanım; yalnızca aile-paylaşımlı gözlenmemiş karıştırıcı kontrol edilince tahmin null'a iner; enfeksiyon-endikasyonu + maternal-BMI + ev-ortamı ayrışmadı
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet sonlanımdan önce; ancak sık-başvuran ailenin hem reçete hem kilo-yörüngesini etkilemesi dışlanamaz; yazar mikrobiyota-paylaşımı alternatifini tartışıyor — Ridaura-ko-housing atfı)
- **İnsana çeviri mesafesi:** doğrudan insan; evren NZ 2008–11 ulusal (genelleme güçlü, ancak dispensing=içim varsayımı + peripartum tek-doz bilgisi YOK + maternal-BMI YOK)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "Kovaryat-ayarlı analizler doz-bağımlı ilişki gösterdi; ancak discordant kardeş/ikiz sabit-etkilerde ilişki YOK; discordant bulgular ölçülmemiş karıştırmayı yansıtır; antibiyotikler çocukluk-obezitesine majör katkı yapmıyor olabilir."
- **Veriyle uyumlu mu:** evet (Tablo 3 vs Tablo 4 sayılarıyla birebir: popülasyon 1.04–1.11 + sabit-etki 0.91–1.02 null; beta'lar null) · **Fark nerede:** yok — yazarlar pozitif-kısmı da null-kısmı da aynı tablolarda raporluyor; "antibiyotikler obeziteye neden olur" okumasını kendileri reddediyor

## ENDİKASYON / MİKROBİYOTA ELE ALIŞI (VA-162 zorunlu notu)

- Çalışmanın endikasyonu = dispensing-kaydındaki her-endikasyon (enfeksiyon-tipi/şiddeti AYRILMADI); **enfeksiyon-yükü kovaryatı yok, mikrobiyota-ölçümü yok.**
- Endikasyon/mikrobiyota-karışması bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) zaman-negatif-kontrol (prekonsepsiyon 1.02 null + DÜZ Fig — endikasyon-zamanı-özgüllüğü yok); (ii) aile-sabit-etki (kardeş 0.95/1.02 + ikiz 0.91 null — paylaşılan-genetik/ev/mikrobiyota-havuzu kontrolü; kovaryat-ayarlı sinyalin aynı-kalması + sabit-etkide sönmesi = gözlenmemiş-aile-taşıyıcısı); (iii) yazar-limit-itirafı (maternal-BMI YOK + endikasyon/uyum/peripartum YOK + dispensing=içim varsayımı — kalan-sinyalin mikrobiyota-atfı KİLİTLENEMEZ).
- Dar/geniş-spektrum negatif-kontrol VAR-ama-TAMAMLANMADI (eFig 2 ham-artış + eTab-atfı; sabit-etkide spektrum-ayrımı YOK — bu-kayıt mikrobiyota-spektrum-farkı KURMAZ; Jess-2019 dar-null/broad-geçici köprüsü V5'te yöntem-atası olarak anıldı, sayı taşınmadı).
- T243 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** endikasyon/compliance/doz-gün bilgisi YOK (yazar-notlu); maternal-BMI YOK (en güçlü karıştırıcılardan biri eksik); peripartum tek-doz YOK; dispensing=içim varsayımı; retrospektif-kesitsel linkage (nedensellik kurulamaz — yazar-notlu, RCT etik-dışı)
- **İstatistik sorunları:** sabit-etki obezite-analizi discordant-çiftlere daralır (6.249/522 — güç kaybı, ancak CI'lar dar ve 1'e centrilidir; twin 0.81–1.02 genişliği güç-sınırını gösterir); çoklu pencere/spektrum karşılaştırması düzeltmesiz; prekonsepsiyon-karşılaştırması negatif-kontrol gibi davranır (DÜZ Fig — güçlü-yan)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A Better Start National Science Challenge (NZ MBIE); yazar-beyanlı competing-interest notları
- **Tekrarlanabilirlik (K10):** Gerber-46-ikiz + Li-547-ikiz null'larıyla yön-uyumlu (ref 5,6,12); Azad-editoryali (e1919694) aynı-sayıda dozu-sorgular; Feil-2026 Hollanda-ikiz-null yön-uyumu V5-borcu (kapalı-erişim, sayı ALINMADI)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "erken-yaşam antibiyotiği geç-obeziteyi doz-bağımlı artırır" formunu bu-örneklemde tutmaz + V4 "mikrobiyota-aracılı doz-kanıtı" formunun aile-kontrolsüz okumasını tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Antibiyotik kilo-yapmaz/yaptırmaz" (mikrobiyota ÖLÇÜLMEDİ; endikasyon AYRILMADI; twin CI 0.81–1.02 iki-yönü de dışlamaz); "endikasyon-karışması VA-162'de kapatıldı" (bu-örneklemde enfeksiyon-verisi YOK — prospektif enfeksiyon-kayıtlı + maternal-BMI'lı + mikrobiyota-ölçümlü sibling-kohorta taşınamaz); "1993–2019-pozitifleri çözüldü" (Chelimo/Heyman-pozitifleri Fig-borcu — doz/pencere-karşılaştırması bu-kayıtta yapılmadı); "dar/geniş-spektrum-eşdeğerdir" (sabit-etkide spektrum-ayrımı YOK — eşitlik DEĞİLDİR)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Feil 2026 tam-metin (Hollanda 34.142-ikiz, ko-twin-kontrol Tab/Fig; kütüphane/ILL borcu) · Li 2020 tam-metin (KPNC 145.393-çift, enfeksiyon-vs-ilaç Tab 1–3 + sibling-sayıları; paywall borcu) · Jess 2019 tam-metin (bu turda yeniden-okunmadı; dar 0.99-null + broad-geçici Tab 4; PMC6687733 açık) · Block 2020 PCORnet (NBK604850 açık-kitap; 362k-5y + maternal-null; EHR-vekil-farkı) · Gerber 2016 + Sejersen 2019 (peer-kayıtlar; yeniden-okuma-yok)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) maternal-BMI + enfeksiyon-yükü + DDD-gün + içim-uyumu dörtlüsünü içeren kardeş-sabit-etki tekrarı + trimester-spesifik sabit-etki (bu kayıt gebelik-boyu verir) + mikrobiyota-ölçümlü discordant-ikiz tekrarı — VA-162'nin açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(antibiotic*)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core
# hitCount=474 (2026-11-06) · ilk-sıra 42457938 (Feil 2026, kapalı — bu kaydın Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(antibiotic*)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20sibling%20OR%20%22negative%20control%22)&format=json&pageSize=5&resultType=core
# hitCount=101 (2026-11-06) · ilk-sıra 42457938 (Feil 2026, kapalı); açık-karşılık 31968118 (Leong, bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A31968118&format=json&resultType=core
# hitCount=1 (2026-11-06) · Leong, DOI 10.1001/jamanetworkopen.2019.19681, PMCID PMC6991276, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6991276/fullTextXML
# Leong tam-metin (bu turda okundu)
# Tab 2: maternal ≥1 kurs %35.7 / çocuk ≥1 kurs %82.3 / obezite %15.8 / z 0.68±1.05
# Tab 3: prekonsepsiyon 1.02 (0.99-1.05) null; T1 1.05 / T2 1.11 / T3 1.05; gebelik 1.06; çocuk 0-5.9ay 1.08 / 6-11.9ay 1.07 / 12-24ay 1.06 / 0-24ay 1.04; beta 0.026
# Fig 1: gebelik 1-kurs %17.1 → 5-kurs %22.3; çocuk E-H monoton; eFig 1 prekonsepsiyon DÜZ
# Tab 4: kovaryat sibling maternal 1.02 / çocuk 1.04 / ikiz 1.05; sabit-etki maternal 0.95 (0.90-1.00) / çocuk-kardeş 1.02 (0.99-1.04) / çocuk-ikiz 0.91 (0.81-1.02); beta -0.008 / 0.006 / -0.011 (üçü de null)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A42457938&format=json&resultType=core
# hitCount=1 (2026-11-06) · Feil 2026, DOI 10.1038/s41366-026-02164-6, inPMC=N, isOpenAccess=N (kapalı — abstract-sayısı ALINMADI)
```

(End of file — T407 VA-162 K5, 2026-11-06)
