# VA-175 K5 — AD36-KİLO-NULL-KARŞITI + ÇAPRAZ-KESİT-TUTARSIZLIĞI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T417 VA-175 K5):** Tek görev — Ad36-kilo-null-karşıtı + çapraz-kesit-tutarsızlığı Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–2 + Fig 1 + Discussion-metin'den (PMC11209367 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turda TEK Fig-kaynağı vardır (Brito 2024 Güney-Şili çocuk kesiti, PMID 38932286 / PMCID PMC11209367, açık erişim, ELISA-serostatus + CDC-BMI-z + HOMA-IR-Barja + lipid-paneli + Fig 1 nutritional-bağımsızlık). Doğrudan kilo-sonlanımlı Ad36 prospektif-RKÇ Fig-kanıtı YOKTUR (etik-dışı). Bu turun en güçlü Fig-düzeyli kilo-null + tutarsızlık-ayrışması kanıtı Tablo 1 nutritional-seroprevalans-null (p=0.089, ters-gradyan) + Tablo 2 BMI-z-null (p=0.174) + 7/7 lipid-glisemi-null + Fig 1 HOMA-IR-nutritional-bağımsızlığı dörtlüsüdür. Lin-2013 longitudinal-prospektif + Voss-askerî-BMI-null + Sabin-Finns + Goossens-SNA/PCR bu turda yeniden-OKUNMADI — sayıları taşınmadı, V5 Fig-borcunda kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2 + Fig 1 + Results/Discussion-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T417 VA-175 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2013–2026
- **S_K5a (Ad36-kilo-null avı):** `TITLE_ABS:(adenovirus-36 OR "Ad-36") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association")` → **hitCount 44** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra: Bostan 2024 PMID 39534296 / PMCID PMC11551655 — Ad-5/Ad-37 serotipi, Ad-36 DEĞİL, konu-dışı; bu kaydın Fig-kaynağı DEĞİL, sorgu-gürültüsü)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(adenovirus-36%20OR%20%22Ad-36%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=1&resultType=core`
- **S_K5b (çapraz-kesit-tutarsızlığı avı):** `TITLE_ABS:(adenovirus-36 OR "Ad-36") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(inconsist* OR paradox* OR subgroup)` → **hitCount 14** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra: Brito 2024 PMID 38932286 / PMCID PMC11209367 — bu kaydın Fig-kaynağı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(adenovirus-36%20OR%20%22Ad-36%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(inconsist*%20OR%20paradox*%20OR%20subgroup)&format=json&pageSize=1&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:38932286 → 1 (Brito 2024, `inPMC=Y`, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`) · EXT_ID:23160725 → 1 (Lin 2013, `inPMC=Y`, `isOpenAccess=Y` — bu turda yeniden-okunmadı) · EXT_ID:20010727 → 1 (Goossens 2011, `inPMC=N`, `isOpenAccess=N` — kapalı, sayı ALINMADI)
- **Tam-metin erişimi:** `PMC11209367/fullTextXML` OKUNDU (bu tur, Table 1/2 + Fig 1 + Results/Discussion-metin; sayıların tamamı buradan) · `PMC3579356/fullTextXML` bu turda yeniden-OKUNMADI (Lin Fig-borcu değil — V5-köprüde yalnızca yöntem-atası olarak anıldı, sayı taşınmadı) · `PMC4154092/fullTextXML` HTTP-500 (Voss Fig-borcu, sayı ALINMADI) · `PMC11551655/fullTextXML` bu turda açılmadı (Bostan Ad-5/37 konu-dışı)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Influence of Seropositivity against Adenovirus-36 on the Risk of Obesity and Insulin Resistance in the Child Population of Southern Chile.
- **Yazarlar / yıl / dergi:** Brito R, Sapunar J, Aguilar-Farías N, Navarro-Riquelme J, Pavez M, Hirata MH, Cerda A / 2024 (epub 2024-06-20) / Viruses 16(6):995
- **DOI / PMID:** 10.3390/v16060995 / 38932286 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC11209367, `isOpenAccess=Y`, `hasPDF=Y`, `inPMC=Y`, `inEPMC=Y`, `hasSuppl=N`)
- **Tam metne erişildi mi:** evet (PMC11209367 fullTextXML; Tablo 1–2 + Fig 1 + §Results + §Discussion okundu; sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=N`)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T417 VA-175 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (insan, kesitsel okul-çocuk kohortu; maruziyet ELISA-serostatus, sonlanım CDC-BMI-z + BIA-olmayan antropometri + lipid/gisemi/insülin-paneli; retrospektif-linkage yok)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = doğal HAdv-D36 enfeksiyon öyküsü (ikili serostatus, ELISA OD cut-off 0.15) ; insanda ölçülen aralık = aynı toplum-seroprevalans aralığı (%3.8–8.8 bu seride, overall %5.4) ; oran ≈ 1 kat (gözlemsel, müdahale yok)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: 9–13y BMI-z + vücut-yağ-% + çevreler) + L7 (metabolik: lipid-paneli + glukoz/insülin/HOMA-IR + dislipidemi/IR)
- **İlgili hipotez kartı/kartları:** VA-175 (Ad-36 → çocuk-adiposite sürücüsü; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel kesitsel seropozitivite-obezite testi; driver-öngörüsünün ALEHTE cephesi bu kayıtta test edildi)

## TASARIM

- **Model sistemi:** insan popülasyonu; Şili Güneyi Carahue komünü 4–6. sınıf okul çocukları, 9–13 yaş; kentsel + kırsal; 6 okuldan multi-stage random sampling; erkek %48.3 (obez-grupta %58.0)
- **n:** toplam 208 çocuk (kan-alınan 205; analiz HAdv-D36(+) 11 / (−) 194) ; normal-kilo 60 / overweight 79 / obez 69 ; **biyolojik replikat** yok (kesit) / teknik replikat: ELISA duplicate + %15 random-tekrar %100 uyum + inconclusive OD 0.14–0.16 reprocess
- **Süre:** tek-kesit (kesitsel; izlem yok; yayın 2024, örneklem-tarih-aralığı makalede verilmedi)
- **Maruziyet / müdahale:** doğal HAdv-D36 enfeksiyon öyküsü (Adenovirus-36 Antibody ELISA Kit MyBioSource MBS9310682, cut-off 0.15 OD); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** seronegatif grup (n=194) AÇIK referans; diyet kontrolü yok; SNA-altın-standart kontrolü YOK (yazar-limiti)
- **Randomizasyon:** yok (gözlemsel kesit) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (ölçüm: pediatrik muayene + Tanner + standart antropometri + Roche-Cobas kemilüminesans)
- **Birincil sonlanım (önceden belirlenmiş):** nutritional status (CDC BMI-z kategorisi: normal −1/+1, overweight +1/+2, obez >+3) + insülin-direnç (HOMA-IR + Şili-pediatrik Barja kriteri, Tanner+cinsiyet) + lipid profili (TC/HDL/TG + Friedewald LDL + VLDL + non-HDL + dislipidemi)
- **Ölçüm yöntemi:** terazi/stadiometre + bel/kalça/servikal/kol çevresi (non-extensible tape, umbilikus/trokanter) + WHR + pediatrik sfigmomanometre SBP/DBP (2-ölçüm-ort, NHBPEP-90p) + açlık (10–12sa) glukoz/TC/HDL/TG enzimatik-kolorimetrik + insülin kemilüminesans + HOMA-IR + Tanner-evre + ki-kare/Fisher + t/ANOVA-Tukey veya Mann-Whitney/Kruskal-Dunn (Kolmogorov-Smirnov-normallik)
- **Kayıt (registry) no ve protokol uyumu:** (K9) gözlemsel kesit; ön-kayıt yok; Minitab v17 + GraphPad Prism v8; anlamlılık p<0.05 (çoklu-karşılaştırma-düzeltmesiz — sınır V-sınırında); etik UFRO 026/15 + 148/21, assent + ebeveyn-consent

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kesit-kohortu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Fig/Results/Discussion-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 + Results-metin — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 208 çocuk (kan 205; HAdv-D36(+) 11 / (−) 194); normal 60 / overweight 79 / obez 69 | Tablo 1 başlığı + Tablo 2 başlığı + Methods |
| Yaş | 10.4 ± 1.0 (gruplar-arası p=0.647, NS) | Tablo 1 + Results-metin |
| Cinsiyet [M/F] | total %48.3/51.7 (101/107); obez-grupta erkek-baskın %58.0/42.0 (40/29), p=0.029 | Tablo 1 + Results-metin |
| Tanner [1–2/3–5] | total %66.2/%33.8; gruplar-arası p=0.144 (NS) | Tablo 1 |
| Dislipidemi prevalansı | total %38.3 (78); normal %24.6 / overweight %34.2 / obez %54.4, p=0.002 | Tablo 1 + Results-metin |
| IR prevalansı (total) | total %19 (39); normal %5 (3) / overweight %15 (12) / obez %35 (24), p<0.001 | Tablo 1 + Results-metin |
| BMI z-score (total) | 1.50 ± 0.67 (normal 0.35±0.55 / overweight 1.42±0.28 / obez 2.58±0.40, p<0.001) | Tablo 1 |
| Vücut-yağ-% (total) | 28.4 ± 8.7 (normal 21.7±6.8 / overweight 27.3±5.7 / obez 36.4±7.1, p<0.001) | Tablo 1 |
| SBP | total 109.6±18.6; obez-normal-farkı p<0.001 (DBP p=0.190 NS) | Tablo 1 + Results-metin |
| Hipertansiyon | total %35.5 (55); obez %49.0 vs normal %28.8, p=0.050 sınırda | Tablo 1 |
| Glukoz (nutritional-arası) | 85±6 / 85±6 / 86±9, p=0.844 (NS — obezitede glisemi oynamıyor) | Tablo 1 |
| İnsülin / HOMA-IR (nutritional-arası) | insülin 10.1±5.5 → 13.5±8.2 → 18.0±11.6, p<0.001; HOMA-IR 2.15±1.25 → 2.86±1.82 → 3.86±2.81, p<0.001 | Tablo 1 |
| ELISA kalite | duplicate + OD 0.14–0.16 reprocess + %15 random-tekrar %100 uyum | Methods |

### V2. Ad36-kilo-null — birincil karşı-kanıt (Tablo 1-seroloji + Tablo 2-antropometri + Results-metin — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma | Sayı | %95 CI / p | Kaynak |
|---|---|---|---|
| Seroprevalans-nutritional (Tablo 1) | total %5.4 (11); normal %8.8 (5) / overweight %3.8 (3) / obez %4.4 (3) | p=0.089 (null, ters-gradyan: normal > obez) | Tablo 1-seroloji-satırı |
| ★ **BMI z-score HAdv-D36(+) vs (−)** | **1.12 ± 0.90 (n=11) vs 1.53 ± 0.97 (n=194)** | **p=0.174 (null)** | **Tablo 2** |
| Vücut-yağ-% (+) vs (−) | 24.0 ± 7.5 vs 28.8 ± 8.8 | p=0.084 (null, seropozitif-daha-düşük-yön) | Tablo 2 |
| Abdominal-obezite | yalnızca seronegatif-grupta mevcut | kategorik (Results-metin) | Results-metin |
| Bel / servikal / kol çevresi | seronegatif-grupta anlamlı-daha-yüksek | yön-metin (Results-metin; Tablo 2-sayı-satırı bu-XML'de çevrim-dışı, metin-hükmü) | Results-metin |
| Yaş (+) vs (−) | 9.7±1.01 vs 10.4±1.02 | p=0.054 (NS trend) | Tablo 2 |
| Tanner (+) vs (−) | %72.7/%27.3 vs %66.2/%33.9 | p=0.647 (NS) | Tablo 2 |
| Cinsiyet (+) vs (−) | %45.5/%55.6 vs %49.5/%50.5 | p=0.795 (NS) | Tablo 2 |
| Dislipidemi (+) vs (−) | %36.4 (4) vs %38.2 (74) | p=0.906 (null) | Tablo 2 |
| SBP / DBP (+) vs (−) | 107.7±15.5 vs 109.4±18.7 / 67.0±18.4 vs 61.2±16.7 | p=0.864 / p=0.642 (ikisi de null) | Tablo 2 |

### V3. Lipid + glisemi-tam-null (Tablo 2-biyokimya — Fig-düzeyi)

| Sonlanım (+) vs (−) | Sayı | p (tümü NS) | Kaynak |
|---|---|---|---|
| Total-kolesterol | 153.3±17 vs 154±29 | 0.895 (null) | Tablo 2 |
| Trigliserid | 99±54 vs 100±69 | 0.953 (null, sıfıra-en-yakın) | Tablo 2 |
| LDL-kolesterol | 88±13 vs 84±24 | 0.346 (null) | Tablo 2 |
| HDL-kolesterol | 46±8 vs 51±14 | 0.063 (NS) | Tablo 2 |
| Non-HDL-kolesterol | 107±13 vs 103±29 | 0.347 (null) | Tablo 2 |
| VLDL-kolesterol | 21±12 vs 20±14 | 0.833 (null) | Tablo 2 |
| Glukoz (açlık) | 83±5 vs 85±7 | 0.134 (null) | Tablo 2 |

### V4. Çapraz-kesit-tutarsızlığı ayrıştırması (Tablo 2-IR/insülin + Fig 1 + Discussion-metin — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| IR prevalansı (+) vs (−) | %0 (0/11) vs %20.1 (39/194), p=0.029 (seropozitifte SIFIR-IR) | Tablo 2 + Results-metin |
| İnsülin (+) vs (−) | 8.9±4.7 vs 14.4±9.5 μU/mL, p=0.003 (seropozitif-düşük) | Tablo 2 + Results-metin |
| HOMA-IR (+) vs (−) | 1.81±0.86 vs 3.07±2.21, p=0.001 (seropozitif-düşük) | Tablo 2 + Results-metin |
| Fig 1 HOMA-IR-nutritional-bağımsızlığı | 3 BMI-katmanında da HAdv-D36(+) barı (−) barından-düşük (mean±SEM bar; yön-tutarlı) | Fig 1-caption + Results-metin ("trend ... maintained regardless of nutritional status") |
| Glisemi-insülin ayrışması | glukoz-null (p=0.134) + insülin-significant (p=0.003) BİRLİKTE — insülin-düşüklüğü glisemiye yansımıyor | Tablo 2 (çift-satır) |
| Obezite-IR vs serostatus-IR ayrışması | nutritional-arası IR %5→%15→%35 (p<0.001) GÜÇLÜYKEN serostatus-arası %0 vs %20.1 TERS-YÖNDE (p=0.029) — iki-IR-gradyanı çakışmıyor | Tablo 1 + Tablo 2 |
| Coğrafya-tersi (Discussion-köprüsü, bu-kayıt-ölçümü DEĞİL) | aynı-ülke erişkin-bariatrik seride OR-pozitif (Discussion-atfı) vs bu-çocuk seride nutritional-null (p=0.089) + BMI-z-null (p=0.174) — aynı-ülke çocuk-erişkin ayrışması; ekolojik-paralellik nedensellik-değil | Discussion-metin (prior-Şili-erişkin atfı; sayı bu-kayıta taşınmadı, köprü-notu) |
| Meta-köprü (Discussion-metin, bu-kayıt-ölçümü DEĞİL) | Fernandes-2021 meta-ort-seroprevalans %28.9 (aralık %7.5–73.9) vs bu-seri %5.4 — düşük-seroprevalans-serilerde obezite-ilişkisi görülmüyor paterni (Discussion-metin) | Discussion-metin (literatür-bağlamı; bu-kayıt-ölçümü değil) |

### V5. Fig-borcu (tam-metinsiz / bu-turda-yeniden-okunmadı — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Lin 2013 (PMID 23160725 / PMC3579356): longitudinal adipozite + Bonferroni-48-test-sönmesi + obez-alt-grup-glisemi-null sayıları BU kayda TAŞINMADI (peer-kayıt va175-k5a..., bu turda yeniden-okunmadı).
- Voss 2014 askerî-kohort (PMID 24971666 / PMC4154092): takip-BMI 26.4 vs 27.2-null + tanı-HR 1.8/3.9 sayıları ALINMADI (`PMC4154092/fullTextXML` bu turda HTTP-500 — Fig-borcu).
- Sabin 2015 Young Finns (PMID 26055076): yaşam-boyu-BMI/bel-null + erişkin-seropozitivite-seçici-kalıcılık sayıları ALINMADI (`inPMC=N` — kapalı, TASLAK).
- Goossens 2011 Hollanda/Belçika (PMID 20010727): SNA-%5.5 + BMI-NS + 31-visseral-PCR-negatif sayıları ALINMADI (`inPMC=N` — kapalı, TASLAK; SNA-altın-standart-köprü V4'te yöntem-atası olarak anıldı).
- Aldhoon-Hainerova 2014 Çek (PMID 23732656): %26.5 + overweight-OR-2.61/obez-OR-1.46 sayıları ALINMADI (`inPMC=N` — kapalı, ters-yön V5-borcu).

- **Dağılım ölçüsü:** ort ± SD (yaş, BMI-z, yağ-%, SBP/DBP, lipid, glukoz/insülin/HOMA-IR) + n/N (%) + Fig 1 mean±SEM-bar ← *SEM yalnızca Fig-bar; Tablo-SD'ye çeviri yapılmadı*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) tek-kesit baz: seroprevalans %5.4 (11/205) düşük-güç-tavanı; nutritional-dağılım normal %28.8 / overweight %38.0 / obez %33.2 (yüksek-arka-plan-obezite, yazar-maskeleme-uyarılı); BMI-z 1.50±0.67 + yağ-% 28.4±8.7 kohort-bazı; mutlak-ölçek yukarıda
- **Doz–yanıt (K4):** serostatus ikili (titre-süreklilik YOK); nutritional-3-kategori vekil-gradyanı MONOTON-DEĞİL + TERS (normal %8.8 → overweight %3.8 → obez %4.4); doz→etki gradyanı YOK
- **Zaman seyri:** tek-kesit; ara-nokta yok; serokonversiyon/antikor-sönmesi izlenmedi (temporalite kurulamaz)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar vermedi; bu kayıt üretmedi); yön-büyüklük: BMI-z-farkı −0.41 (havuz-SD ~0.96'ya göre ~−0.43 SD ama CI-verilmedi + p=0.174 null); yağ-%-farkı −4.8 puan (p=0.084 null)
- **Dropout / kayıp veri:** kan 205/208 (%98.6); seroloji-alt-grup dengesizliği (11 vs 194); Fig 1 nutritional-alt-hücreleri özellikle seropozitif-obez n=3 ile güç-sınırlı; ITT/per-protocol uygulanmaz (gözlemsel)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 HOMA-IR-nutritional-3-katman bar-grafiği (mean±SEM, Tablo-dışı görsel; sayısal bar-değerleri Tablo 2-ortalamalarıyla tutarlı); Results-metin abdominal-obezite-sadece-seronegatif + bel/servikal/kol-çevre-seronegatif-yüksekliği (Tablo 2-sayı-satırı bu-XML-çevriminde satır-dışı, metin-hükmü)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Kilo-null bu-örneklemde ÜÇ koldan tutarlıdır: seroprevalans-nutritional p=0.089 TERS-gradyanlı (normal-en-yüksek %8.8, obez %4.4) + BMI-z p=0.174 null (★) + yağ-% p=0.084 null (seropozitif-daha-düşük-yön) + abdominal-obezite-sadece-seronegatif + çevreler-seronegatif-yüksek. Driver-öngörüsünün (seropozitif-daha-ağır) gerektirdiği yön TUTMUYOR, TERSİNE dönüyor.
  - (V3) Lipid + glisemi TAM-nulldur (7/7 NS; TG p=0.953 sıfıra-en-yakın, total-C p=0.895, glukoz p=0.134) — metabolik-geniş-panel kilo-null ile aynı-yönde sönüyor.
  - (V4) Aynı-örneklemde insülin/HOMA-IR-significantlığı (p=0.003/p=0.001 + IR-%0 vs %20.1 p=0.029 + Fig 1 nutritional-bağımsız) kilo-null'dan AYRIŞIYOR: insülin-düşüklüğü var, glisemi-düşüklüğü YOK, adipozite-fazlalığı YOK. Tek-mekanizma (adipogenez→insülin) anlatısı bu-tablolarda KİLİTLENEMEZ — glisemi-köprüsü kopuk, lipid-köprüsü kopuk, kilo-köprüsü ters.
  - (V1+V4) Arka-plan-obezitesi yüksek (%71 overweight+obez) + seroprevalans düşük (%5.4) kombinasyonu yazar-maskeleme-uyarısıyla birlikte okunur: düşük-güç + yüksek-gürültü zemininde bile yön tersine-dönüyor, monoton-pozitif iz YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Ad36 korur" göstermez (HOMA-IR-düşüklüğü + IR-%0, n=11'de kırılgan; HDL p=0.063 sınırda-null; glukoz-null ile birlikte koruyuculuk-kliniği kurulamaz; kesit-tasarım yön-kuramaz — K7).
  - "Ad36 etkisizdir-kanıtı" göstermez (n=11 seropozitif güç-sınırlı; ELISA-SNA-uyumsuzluğu + tek-komün + diyet/aktivite/SES-yokluğu + serokonversiyon-körlüğü; yokluk-kanıtı DEĞİLDİR).
  - "Lipid-null metabolik-nötrlük-kanıtıdır" göstermez (çocuk-lipid-gürültüsü + dislipidemi-arka-planı %38.3; erişkin-lipid-paradoksuna taşınamaz).
  - "Şili-erişkin-pozitifi çürütüldü" DEMEK DEĞİLDİR (erişkin-bariatrik-seçim + SNA/ELISA-farkı + yaş/kırsallık-farkı; aynı-ülke-tersi ekolojik-uyarıdır, çürütme-değil).
  - Fig 1 nutritional-bağımsızlığı "doz-bağımsız-koruma-kanıtıdır" DEMEK DEĞİLDİR (SEM-bar + n=3-hücreli + düzeltmesiz-çoklu-test).
- **Nedensellik etiketi (K6):** KORELE-null / YETERSİZLİK-kanıtı · **Gerekçe:** kesit-tasarım; maruziyet-manipülasyonu yok; zaman-önceliği kurulamaz; kilo-lipid-glisemi üçlü-null + insülin-ayrışması aynı-örneklemde; driver-iddiasının gerektirdiği doz→etki zinciri (seropozitif-daha-ağır + monoton-gradyan) bu-tablolarda yok, tersi var
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kesit; enfeksiyon-zamanı bilinmiyor) ; ayrıştırıcı veri yok — ancak obezite-IR-güçlülüğünün (Tablo 1 p<0.001) serostatus-IR-tersliğiyle (Tablo 2 p=0.029) BİRLİKTELİĞİ, obezitenin enfeksiyon-yatkınlığı/antikor-kalıcılığı kanalını dışlamaz
- **İnsana çeviri mesafesi:** doğrudan insan + aynı-ülke-çocuk (Carahue 9–13y) — popülasyon-mesafe KISA; ancak evren-mesafe ORTA (tek-komün + yüksek-kırsallık + yüksek-arka-plan-obezite + düşük-seroprevalans + ELISA-tek); erişkin-bariatrik + ABD/Kore/Avrupa-serilerine çevrilemez (yazar-uyarılı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Discussion tam-metinden: "seropositivity to HAdv-D36 was not related to nutritional status; however, individuals previously infected had lower insulin and lower IR-risk (Fig 1 nutritional-bağımsız); lack-of-relationship may be due to low seropositivity + high background overweight/obesity masking; ELISA (hızlı/objektif) vs SNA (gold-standard) non-spesifisite-uyarısı + exhaustive-QC + low-prevalence-güç-uyarısı + single-commune-genelleme-limiti; adult-Chile-OR-pozitifiyle disparity rurality/seçim-farkıyla açıklanabilir; no-glycemia-relationship Brazilian/Mexican-children ile tutarlı (kompanzasyon-çerçevesi)."
- **Veriyle uyumlu mu:** evet (Tablo 1 p=0.089 + Tablo 2 BMI-z p=0.174/yağ p=0.084 + 7/7 lipid-glukoz NS + IR/insülin/HOMA-IR p=0.029/0.003/0.001 + Fig 1 nutritional-bağımsızlık + Results-metin abdominal-sadece-seronegatif ile birebir) · **Fark nerede:** yok — yazar nedensellik KURMUYOR; SNA-doğrulamasızlık + diyet/egzersiz-yokluğu + tek-komün + düşük-n-gücü açıkça limit olarak yazıldı; "ensure that HAdv-D36 does not have an impact" cümlesi özellikle KURULMADI (yazar-inkâr-değil-tavanda).

## AD36 / ÇAPRAZ-KESİT ELE ALIŞI (VA-175 zorunlu notu)

- Çalışmanın maruziyeti = doğal HAdv-D36 serostatusu (ELISA-tek, SNA-değil); **kilo-diyet/obezite-endikasyonu yok, diyet/aktivite/SES-kovaryeti yok, titre-sürekliliği yok.**
- Çapraz-kesit-tutarsızlığı bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) kilo-null (nutritional p=0.089 ters-gradyan + BMI-z p=0.174 ★ + yağ-% p=0.084 + abdominal-sadece-seronegatif + çevreler-seronegatif-yüksek); (ii) lipid+glisemi-tam-null (7/7 NS, TG p=0.953) vs insülin/HOMA-IR-significant ayrışması + Fig 1 nutritional-bağımsızlığı + glukoz-null/insülin-significant kopukluğu; (iii) coğrafya-tersi (Discussion-köprüsü: aynı-ülke erişkin-bariatrik-pozitif vs bu-çocuk-null + Fernandes-meta-düşük-seroprevalans-null-paterni — ekolojik-uyarı, çürütme-değil).
- SNA-negatif-kontrol YOK (ELISA-tek; yazar-limit) — seroloji-özgüllük iddiası bu-kayıtta TEST-EDİLEMEDİ (Goossens-SNA-%5.5 + 31-PCR-negatif yöntem-atası V5'te anıldı, sayı taşınmadı).
- T243 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** kesit-tasarım (nedensellik kurulamaz — yazar-notlu); seropozitif n=11 (güç-sınırlı, özellikle Fig 1 obez-hücresi n=3); ELISA-tek (SNA-gold-standard YOK — yazar-limitli, exhaustive-QC'ye-rağmen non-spesifisite-artığı kalır); tek-komün Carahue (genelleme-tavanı); diyet/egzersiz/SES/hijyen-kovaryeti YOK; enfeksiyon-zamanı + serokonversiyon/sönme bilgisi YOK; örneklem-tarih-aralığı verilmedi.
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi yok (Tablo 2'de ~20 test; IR p=0.029 + HDL p=0.063 sınır-bölgede); Fig 1 SEM-bar (SD-değil) + küçük-hücre; yaş-trendi p=0.054 (konfounder-artığı); nutritional-arka-plan-yüksekliği (%71) + seroprevalans-düşüklüğü (%5.4) etkileşim-gücü-sınırlı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** UNETE UNT15-004 (UFRO 1301) + SOCHED #2021-04 + ANID-doktora-bursu (R.B.); yazar-beyanlı çıkar-çatışması YOK.
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-uyumu V5-yöntem-atalarında (Sabin-Finns-lifetime-null + Voss-BMI-null + Goossens-SNA-null — sayılar taşınmadı, peer-kayıtlarda) + ters-yön-uyumsuzluğu V5-borcunda (Çek-%26.5 + Kore-%28.57 + Türk-%27.1 — sayılar ALINMADI).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3+V4 Fig-sayıları "HAdv-D36 çocuk-adipositeyi artırır" formunu bu-örneklemde tutmaz + "seropozitif-daha-ağır + monoton-gradyan + lipid-bozukluğu" üçlü-bek­lentisinin üçünü de tutmadığını gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) nutritional-seroprevalans %8.8 → %3.8 → %4.4, p=0.089 null ters-gradyan (Tablo 1),
  - (ii) BMI-z 1.12±0.90 vs 1.53±0.97, p=0.174 null + yağ-% 24.0±7.5 vs 28.8±8.8, p=0.084 null + abdominal-obezite-sadece-seronegatif (Tablo 2 + Results-metin),
  - (iii) 7/7 lipid-glukoz-null (TG p=0.953 + total-C p=0.895 + glukoz p=0.134 dahil) (Tablo 2),
  - (iv) kilo-null'a-rağmen insülin/HOMA-IR-düşüklüğü (p=0.003/p=0.001) + IR-%0 vs %20.1 (p=0.029) + Fig 1 nutritional-bağımsızlığı — driver-bütünlüğü-kırığı (Tablo 2 + Fig 1).
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Ad36 kilo-yapmaz/yaptırmaz" (n=11 + ELISA-tek + tek-komün + kesit + diyet/SES-yok; serokonversiyon-körlüğü; yokluk-kanıtı DEĞİLDİR); "çapraz-kesit-tutarsızlığı VA-175'te kapatıldı" (bu-örneklem Carahue-9–13y + ELISA + yüksek-arka-plan-obezite — SNA-doğrulamalı + diyet/aktivite-ayarlı + multi-komün prospektif seroinsidans-kohorta taşınamaz); "erişkin-pozitifleri çözüldü" (Şili-erişkin-bariatrik + ABD/Kore/Türk-pozitifleri V5-borcu — SNA/ELISA-karşılaştırması bu-kayıtta yapılmadı); "insülin-düşüklüğü korumadır" (glukoz-null + n=11 + kesit — koruma-kliniği DEĞİLDİR)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Voss 2014 tam-metin (askerî-BMI/HR Tab/Fig; PMC4154092 `fullTextXML`-HTTP-500 borcu) · Sabin 2015 tam-metin (Finns çift-seroloji Tab/Fig; paywall borcu) · Goossens 2011 tam-metin (SNA-%5.5 + 31-PCR Tab; kapalı-erişim borcu) · Aldhoon-Hainerova 2014 tam-metin (Çek-%26.5 Tab 1–3; paywall borcu) · Lin 2013 tam-metin (bu turda yeniden-okunmadı; PMC3579356 açık — Bonferroni-sönmesi Tab-tablosu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) SNA-doğrulamalı + titre-sürekli + diyet/aktivite/SES-ayarlı + multi-komün + tekrarlı-serolojili (seroinsidans) prospektif çocuk-kohortu + aynı-popülasyonda erişkin-çocuk-eklemli-seroprevalans-trendi gerekli — VA-175'in açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(adenovirus-36%20OR%20%22Ad-36%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=1&resultType=core
# hitCount=44 (2026-11-06) · ilk-sıra 39534296 (Bostan 2024 Ad-5/37, konu-dışı — bu kaydın Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(adenovirus-36%20OR%20%22Ad-36%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(inconsist*%20OR%20paradox*%20OR%20subgroup)&format=json&pageSize=1&resultType=core
# hitCount=14 (2026-11-06) · ilk-sıra 38932286 (Brito 2024, bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A38932286&format=json&resultType=core
# hitCount=1 (2026-11-06) · Brito, DOI 10.3390/v16060995, PMCID PMC11209367, inPMC=Y, isOpenAccess=Y, hasPDF=Y, hasSuppl=N

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11209367/fullTextXML
# Brito tam-metin (bu turda okundu)
# Tablo 1: n=208 (kan 205); normal 60 / overweight 79 / obez 69; yaş 10.4±1.0; IR %19→obez %35 p<0.001; seroprevalans %5.4 (11) normal %8.8 / overweight %3.8 / obez %4.4 p=0.089 ters-gradyan
# Tablo 2: BMI-z 1.12±0.90 vs 1.53±0.97 p=0.174 null ★; yağ-% 24.0±7.5 vs 28.8±8.8 p=0.084 null; IR %0 vs %20.1 p=0.029; insülin 8.9±4.7 vs 14.4±9.5 p=0.003; HOMA-IR 1.81±0.86 vs 3.07±2.21 p=0.001; lipid 6/6 + glukoz p=0.134–0.953 tam-null (TG p=0.953 en-sıfır)
# Fig 1: HOMA-IR-düşüklüğü 3-nutritional-katmanda korunuyor (mean±SEM bar)
# Results-metin: abdominal-obezite-sadece-seronegatif + bel/servikal/kol-çevre-seronegatif-yüksek + yaş p=0.054 NS
# Discussion-metin: low-prevalence + high-background-mask + ELISA-vs-SNA + single-commune + adult-Chile-disparity + Fernandes-meta-%28.9-bağlamı (bu-kayıt-ölçümü-değil, köprü-notu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4154092/fullTextXML
# Voss 2014 · bu turda HTTP-500 (Fig-borcu; sayı ALINMADI)
```

(End of file — T417 VA-175 K5, 2026-11-06)
