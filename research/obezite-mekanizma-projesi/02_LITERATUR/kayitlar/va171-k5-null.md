# VA-171 K5 — PSİKOTROP-KİLO-NULL-KARŞITI + ENDİKASYON/POLİFARMASİ-KARIŞMASI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T415 VA-171 K5):** Tek görev — psikotrop-kilo-null-karşıtı + endikasyon/polifarmasi-karışması Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–6 + Fig 1–2 + Results-metin §Par20–Par35'ten (PMC12255610 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turda TEK Fig-kaynağı vardır (Heald 2025 GMCR retrospektif kohortu, PMID 40536599 / PMCID PMC12255610, açık erişim, 104 982 → 17 570 Fig 1 akışı + Tablo 1 demografik + Tablo 2/3 BMI-kategori-geçişi + Tablo 4/5 lineer + Tablo 6 lojistik + Fig 2 kernel-density). Doğrudan antidepresan-kol NULL'u bu kayıtta YOKTUR (antidepresan-kol Serretti 2026'da kapalı-erişim — V5 Fig-borcu). Endikasyon-kanalı bu kayıtta polifarmasi-sayısı + aripiprazol-%75-ko-reçete/2.-3.-basamak + yaş/cinsiyet/Townsend-ayarlı sönüm/flip + tanı-hetorojenliği (F20–F29 + affektif-psikoz) ile TEST-EDİLDİ; doz-gün + klozapin/depot + aile-obezite-öyküsü + fiziksel-aktivite YOK (yazar-limiti) → V4'te kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2/3/4/5/6 + Fig 1/2 + §Par20–Par35; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T415 VA-171 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 1997–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:(antipsychotic OR antidepressant) AND TITLE_ABS:(weight OR BMI OR obesity) AND TITLE_ABS:(null OR "no association" OR "no weight gain")` → **hitCount 3957** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Serretti 2026 PMID 42492718 transdiagnostik-harmonize kohort — kapalı-erişim olduğu için Fig-kaynağı DEĞİL, V5-borcu; bu kaydın Fig-kaynağı sorgu-kümesinde doğrulanmış açık-erişim null'dur: Heald 2025 PMID 40536599)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(antipsychotic%20OR%20antidepressant)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20%22no%20weight%20gain%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (endikasyon/polifarmasi-karışması avı):** `TITLE_ABS:(antipsychotic OR antidepressant) AND TITLE_ABS:(weight OR BMI OR obesity) AND TITLE_ABS:(indication OR confounding OR polypharmacy)` → **hitCount 296** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra olgu-sunumu/audit — sorgu geniş, Fig-kaynağı bu ilk-sıradan SEÇİLMEDİ; bu kaydın Fig-kaynağı sorgu-kümesinde doğrulanmış açık-erişim polifarmasi-ayarlı kohorttur: Heald 2025 PMID 40536599)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(antipsychotic%20OR%20antidepressant)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20polypharmacy)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:40536599 → 1 (Heald 2025, `inPMC=Y`, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`, `hasData=Y`, DOI 10.1007/s40120-025-00780-4) · EXT_ID:34907655 → 1 (Hales 2022 NHANES, `inPMC=Y`, `inEPMC=Y` — NIHMS-makalesi, `fullTextXML` bu turda HTTP-500, V5-borcu) · EXT_ID:42492718 → 1 (Serretti 2026, `inPMC=N`, `isOpenAccess=N` — kapalı, sayı ALINMADI)
- **Tam-metin erişimi:** `PMC12255610/fullTextXML` OKUNDU (bu tur, Tablo 1–6 + Fig 1–2 + §Par20–Par35 Results-metin; sayıların tamamı buradan) · `PMC8842491/fullTextXML` HTTP-500 (Hales NIHMS — T-kayıt `va171-recete-trend-eklemli` özetine ek sayı taşınmadı) · Serretti abonelik-duvarı (`isOpenAccess=N` — abstract-sayısı ALINMADI)
- **Geri çekilme notu:** Heald 2025 Europe PMC core: `publicationStatus=ppublish`, `is-retracted=no` (fullTextXML `custom-meta`); `pubType` içinde retraction/erratum YOK; webde geri-çekme duyurusu arandı, bulunamadı (2026-11-06)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Impact of Early Antipsychotic Prescription Choice on Weight Gain in the First 5 Years of Psychotic Illness: a Retrospective Cohort Study
- **Yazarlar / yıl / dergi:** Heald A, Tilston G, Warner-Levy JJ, Wilkins L, Williams R, Pillinger T, Deakin W, Longson D, Hassan L, Dalton C, Reynolds GP, Firth J / 2025 / Neurol Ther 14(4):1657–1670
- **DOI / PMID:** 10.1007/s40120-025-00780-4 / PMID 40536599 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC12255610, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC12255610 serbest tam-metin XML; Tablo 1–6 + Fig 1–2 + §Par20–Par35 Results-metin okundu; Fig-düzeyi kanıt)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=N`; duyarlılık Suppl Tab 1–2 yalnızca ana-metin atfı §Par34 — ham satır okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T415 VA-171 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (insan, retrospektif-EHR kohortu + 5-yıllık izlem; Greater Manchester Care Record bağlantılı, birinci-basamak reçete + BMI kaydı; maruziyet ilk-yıl reçetesi, sonlanım 4–6-yıl BMI; STROBE-benzeri akış Fig 1)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = rutin-primer-bakım terapötik reçetesi (ilaç-bazında doz-gün bilgisi YOK — yazar-limiti §Par46); insanda ölçülen aralık = aynı-primer-bakım reçete-pratiği (ilk-reçete dağılımı: olanzapin %54, risperidon %12, ketiapin %10, aripiprazol %6, amisulprid %4, haloperidol %4, klorpromazin %2, diğer %8 — §Par25); oran ≈ 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: BMI + BMI-kategori-geçişi + ≥%7-artış) + L3 (kohort izlem: 5-yıllık yörünge)
- **İlgili hipotez kartı/kartları:** VA-171 (psikotrop-kilo sürücüsü; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-tedavi-kümesi (endikasyon-tavanı modeli — bu kayıt bu modele karşı test edilir; polifarmasi + klinisyen-seçimi konfounder-ayrıştırması)

## TASARIM

- **Model sistemi:** insan popülasyonu; Greater Manchester birinci-basamak EHR havuzu; ilk-tanı psikoz/şizofreni/şizoaffektif/delüzyonel-bozukluk/affektif-psikoz/bipolar-psikoz (ICD-10 F20–F29 + affektif-psikoz; SNOMED/READ; demans-dışlanmış, ilaç-kaynaklı-psikoz-dışlanmış); yaş ≥18 ilk-tanıda (ilk-reçetede 20–59 çoğunluk §Par21)
- **n:** kaynak-havuz 104 982 (psikoz-öykülü + antipsikotik-reçeteli, Greater Manchester) → Fig 1 akışıyla filtre-sonrası **17 570** analiz (§Par14–Par15: Nisan-1990–Haziran-2022 ilk-reçete + öncesi-1-BMI + 4–6-yıl-sonrası-1-BMI; BMI <12 veya >70 dışlanmış); Tablo 1 cinsiyet-kırılımı kadın 10 443 (%59) + erkek 7143 (%41); regresyonda 359 eksik-etnisite/Townsend-dışı (§Par30) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** ilk-tanı 01-01-1997–01-01-2018; veri-penceresi 1998–2023; maruziyet-penceresi ilk-yıl reçetesi; sonlanım-penceresi bazal-öncesi-en-yakın-BMI → 4–6-yıl-sonrası-BMI (5-yıllık-izlem); Townsend sosyoekonomik-kovaryetli; analiz R 1.4.1103 (§Par13–Par18)
- **Maruziyet / müdahale:** ilk-yılda reçetelenmiş 12 antipsikotik (kolon-başına ikili: reçetelendi = 1 / reçetelenmedi = 0; bir-birey çok-sırada görünebilir — Tablo 2/3 dipnotu); düşük-n-6-ilaç dışlandı (<100 reçete: levomepromazin/sülpirid/klozapin/zuklopentiksol/pimozid/paliperidon; klozapin/depot primer-bakımda kayıtsız — §Par24/§Par47); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo-kol YOK; referans = ilaç-içi-karşılaştırma (her-ilaç-kolu diğer-reçeteliler + reçetesizler karışımına karşı; cinsiyet-referansı kadın, Tablo 4/5/6); negatif-kontrol-zaman YOK; diyet-kontrolü yok
- **Randomizasyon:** yok (gözlemsel; klinisyen-seçimli reçete) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (ölçüm: rutin-primer-bakım BMI kayıtları, en-yakın-BMI-eşleşmesi)
- **Birincil sonlanım (önceden belirlenmiş):** BMI-%-artışı (lineer-regresyon, Tablo 4/5) + BMI-kategori-geçişi (normal→fazla-kilolu/obez; fazla-kilolu→obez, Tablo 2/3 + Fig 2) + ≥%7-BMI-artışı (lojistik-regresyon, Tablo 6)
- **Ölçüm yöntemi:** primer-bakım boy/kilo → BMI kg/m² (IOTF-benzeri kategori: zayıf <18.5 / normal 18.5–24.9 / fazla-kilolu 25.0–29.9 / obez ≥30) + kernel-density-%-değişim-grafiği (Fig 2) + HbA1c/Townsend-kovaryetleri
- **Kayıt (registry) no ve protokol uyumu:** (K9) gözlemsel EHR ikincil-analizi; ön-kayıt yok; etik GMCR IDCR-RQ-036 (§Par10–Par11); istatistik R, eksik-veri-dışlama (359), çoklu-karşılaştırma-düzeltmesiz (sınır V-sınırında)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan retrospektif kohortu + kategori-geçiş + regresyon — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 + §Par20–Par21 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Kaynak-havuz → analiz (Fig 1 akışı) | 104 982 → **17 570** (öncesi-1-BMI + 4–6-yıl-sonrası-1-BMI filtresi) | Fig 1 + §Par14–Par15 |
| Cinsiyet | kadın 10 443 (%59) / erkek 7143 (%41) | Tablo 1 + §Par20 |
| Etnisite | Beyaz %84/%81; Siyah %2/%3; Asyalı %7/%8; Karma %1/%1; Diğer %4/%4; bilinmeyen %3/%3 (kadın/erkek) | Tablo 1 |
| Bazal BMI (ort) | kadın **27.5** (n=10 443) / erkek **27.1** (n=7143) — benzer | Tablo 1 + §Par21 |
| 5-yıl BMI (ort) | kadın **29.7** / erkek **29.0** — kadınlarda daha-fazla-artış | Tablo 1 + §Par21 |
| Bazal BMI-kategorisi (kadın) | zayıf 469 (%4); normal 3939 (%38); fazla-kilolu 2880 (%28); obez ~%30 | Tablo 1 |
| Bazal BMI-kategorisi (erkek) | zayıf 281 (%4); normal 2457 (%34); fazla-kilolu 2528 (%35); obez ~%26 | Tablo 1 |
| İlk-reçete dağılımı (tüm-izlem) | olanzapin %54; risperidon %12; ketiapin %10; aripiprazol %6; amisulprid %4; haloperidol %4; klorpromazin %2; diğer %8 | §Par25–Par26 |
| Dışlanan-düşük-n | 6 ilaç (<100 reçete) + klozapin/depot (primer-bakımda kayıtsız) | §Par24 + §Par47 |

### V2. Psikotrop-null — kategori-geçişi (Tablo 2 normal-bazal + Tablo 3 fazla-kilolu-bazal + Fig 2 + §Par21–Par29 — Fig-düzeyi)

| Karşılaştırma | Sayı | Kaynak |
|---|---|---|
| Obez-kategori kayması (kadın) | bazal ~%30 → 5-yıl **%43** | §Par21 Results-metin |
| Obez-kategori kayması (erkek) | bazal ~%26 → 5-yıl **%39** | §Par21 Results-metin |
| **Kilo-almayan-alt-grup** | **%42 anlamlı-artış-göstermedi** (5-yılda) | §Par21 + Fig 2 kernel-density |
| Fig 2 kernel-density | normal-bazal vs fazla-kilolu-bazal %-BMI-değişim eğrileri; fazla-kilolu-bazalda **hafif-daha-az-artış** | Fig 2 + §Par21–Par23 |
| Tablo 2 normal-bazal: perfenazin (en-yüksek-kalan) | **80 (%61) normal-kaldı** / 41 (%31) fazla-kiloluya / 9 (%7) obeze / <5 (%1.5) zayıfa / Toplam 132 | Tablo 2 |
| Tablo 2: flupentiksol | **769 (%58) kaldı** / 410 (%31) / 104 (%8) / 34 (%2.6) / 1317 | Tablo 2 |
| Tablo 2: amisulprid | **78 (%56)** / 41 (%29) / 18 (%13) / <5 (%2.1) / 140 | Tablo 2 |
| Tablo 2: flufenazin | **59 (%56)** / 36 (%34) / 7 (%7) / <5 (%2.9) / 105 | Tablo 2 |
| Tablo 2: klorpromazin | 282 (%55) / 165 (%32) / 54 (%11) / 9 (%1.8) / 510 | Tablo 2 |
| Tablo 2: haloperidol | 161 (%54) / 98 (%33) / 26 (%9) / 13 (%4.4) / 298 | Tablo 2 |
| Tablo 2: ketiapin (karşıt-uç) | 663 (%44) / 568 (%37) / 242 (%16) / 45 (%3.0) / 1518 | Tablo 2 |
| Tablo 2: olanzapin | 594 (%44) / 499 (%37) / 219 (%16) / 37 (%2.7) / 1349 | Tablo 2 |
| Tablo 2: risperidon | 356 (%44) / 301 (%38) / 116 (%14) / 28 (%3.5) / 801 | Tablo 2 |
| Tablo 2: aripiprazol (%75 ko-reçete/2.-3.-basamak) | 210 (%40) / 199 (%38) / 109 (%21) / 10 (%1.9) / 528 | Tablo 2 + §Par25 |
| Tablo 3 fazla-kilolu-bazal: perfenazin (en-düşük-yükselme) | **76 (%60) fazla-kilolu-kaldı** / 40 (%31) obeze / 11 (%9) normale-döndü / 127 | Tablo 3 + §Par29 |
| Tablo 3: flupentiksol | 598 (%54) / 379 (%34) / 127 (%12) / 1104 | Tablo 3 |
| Tablo 3: risperidon (normal-bazala-göre-daha-düşük-geçiş) | 264 (%50) / 157 (%30) / 104 (%20) / 525 | Tablo 3 + §Par29 |
| Tablo 3: ketiapin | 546 (%43) / 547 (%43) / 175 (%14) / 1268 | Tablo 3 |
| Tablo 3: aripiprazol | 162 (%37) / 222 (%51) / 51 (%12) / 435 | Tablo 3 |

### V3. Psikotrop-null — ayarlı-model null'ları (Tablo 4 univariate + Tablo 5 multivariate + Tablo 6 lojistik — Fig-düzeyi; **en-güçlü-null-sayı ★**)

| Model | Tahmin | %95 GA | p | Kaynak |
|---|---|---|---|---|
| Tablo 4 univariate: tioridazin | −0.40 | −2.03 ila 1.24 (null) | 0.634 | Tablo 4 |
| Tablo 4 univariate: flufenazin | −2.44 | −5.15 ila 0.26 (null-eşik) | 0.080 | Tablo 4 |
| Tablo 4 univariate: amisulprid | −0.09 | −2.45 ila 2.27 (null) | 0.94 | Tablo 4 |
| Tablo 5 multivariate: **flupentiksol** | **0.04** | **−1.13 ila 1.20 (null)** | **0.951** | **Tablo 5** |
| Tablo 5 multivariate: amisulprid | −0.11 | −2.48 ila 2.26 (null) | 0.924 | Tablo 5 |
| Tablo 5 multivariate: haloperidol | −0.58 | −2.27 ila 1.11 (null) | 0.501 | Tablo 5 |
| Tablo 5 multivariate: trifluoperazin | 0.61 | −1.15 ila 2.36 (null) | 0.498 | Tablo 5 |
| Tablo 5 multivariate: klorpromazin | 0.53 | −0.84 ila 1.91 (null) | 0.447 | Tablo 5 |
| Tablo 5 multivariate: flufenazin | 0.91 | −1.87 ila 3.70 (null) | 0.521 | Tablo 5 |
| Tablo 5 multivariate: perfenazin | 1.28 | −1.16 ila 3.72 (null) | 0.304 | Tablo 5 |
| Tablo 5 multivariate: Townsend (sönüm) | 0.01 | −0.08 ila 0.11 (null; univariate 0.27 p<0.001 idi) | 0.794 | Tablo 4→5 + §Par32–33 |
| ★ **Tablo 6 lojistik ≥%7-artış: flupentiksol** | **OR 1.00** | **0.90–1.12 (tam-null)** | **0.966** | **Tablo 6** |
| Tablo 6: perfenazin | OR 1.05 | 0.81–1.36 (null) | 0.689 | Tablo 6 |
| Tablo 6: klorpromazin | OR 1.05 | 0.92–1.20 (null) | 0.426 | Tablo 6 |
| Tablo 6: haloperidol | OR 1.09 | 0.94–1.29 (null) | 0.256 | Tablo 6 |
| Tablo 6: ketiapin (sınır-null) | OR 1.09 | 1.00–1.21 (alt-sınır 1.00) | 0.058 | Tablo 6 + §Par35 |
| Tablo 6: amisulprid | OR 1.20 | 0.97–1.48 (null) | 0.095 | Tablo 6 |
| Tablo 6: flufenazin | OR 1.21 | 0.90–1.62 (null) | 0.204 | Tablo 6 |
| Tablo 6 pozitif-kontrol (ölçek için): tioridazin | OR 1.45 | 1.20–1.74 | <0.001 | Tablo 6 |
| Tablo 6 pozitif-kontrol: aripiprazol (ko-reçete) | OR 1.39 | 1.24–1.58 | <0.001 | Tablo 6 |
| Tablo 6 pozitif-kontrol: olanzapin | OR 1.27 | 1.15–1.40 | <0.001 | Tablo 6 |

### V4. Endikasyon/polifarmasi-karışması ayrıştırması (Tablo 4/5/6 + §Par25/Par31–Par33/Par37–Par39 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Polifarmasi-yükü (univariate lineer) | Total-antipsikotik-yıl-1: 0.12 (0.09–0.14), p<0.001 | Tablo 4 + §Par33 |
| Polifarmasi-yükü (multivariate lineer) | 0.06 (0.01–0.09), p<0.001 (etki-yarıya-indi, anlamlı-kaldı) | Tablo 5 + §Par33 |
| Polifarmasi-yükü (lojistik ≥%7) | OR 1.00 (1.00–1.00), p<0.001 (ölçek-artefaktlı; yazar-pozitif-okur) | Tablo 6 |
| Aripiprazol-endikasyon-paradoksu | **%75 ko-reçete veya 2.-3.-basamak** (olanzapin/ketiapin-sonrası); univariate 6.11 (4.85–7.36) p<0.001 → multivariate 3.75 (2.44–5.07) p<0.001 → lojistik OR 1.39 (1.24–1.58) | §Par25 + Tablo 4/5/6 + §Par31 + §Par38–39 Discussion |
| RCT-beklentisi vs gözlem (yazar-atfı, sayı-taşınmadı) | RCT-derlemesinde aripiprazol ortalama-kazanımı düşük (kariprazin/lurasidon-hariç en-düşüklerden); gözlemde en-güçlü-pozitif → klinisyen-seçimi (önceden-kilolu/persistan-semptom/augmentasyon/kilo-verdirme-amacı) | §Par38–39 Discussion (mekanik-gerekçe, veri-değil) |
| Yaşlı-ajan ham-koruyucu → ayarlı-null (konfounder-taşıyıcı) | haloperidol univariate −3.26 (−4.86 ila −1.65) p<0.001 → multivariate −0.58 p=0.501; flupentiksol −3.27 p<0.001 → 0.04 p=0.951; trifluoperazin −2.12 p=0.013 → 0.61 p=0.498; klorpromazin −1.68 p=0.070 → 0.53 p=0.447 | Tablo 4→5 + §Par32 |
| Tioridazin-flip (bastırılmış-konfounder) | univariate −0.40 (−2.03 ila 1.24) p=0.634 null → multivariate **3.02 (1.23–4.81) p<0.001** | Tablo 4→5 + §Par31–32 |
| Townsend-sönümü (sosyoekonomik-konfounder) | univariate 0.27 (0.18–0.36) p<0.001 → multivariate 0.01 (−0.08 ila 0.11) p=0.794 null | Tablo 4→5 + §Par33 |
| Demografi-ayarlı-persistan | erkek −2.60 (−3.30 ila −1.89) p<0.001; yaş −0.25 (−0.27 ila −0.23) p<0.001 (iki-modelde-de); sigara null (0.06, p=0.878); etnisite Siyah univariate 2.16 p=0.056 → multivariate −0.02 p=0.988 null | Tablo 4→5 + §Par31–33 |
| Tanı-hetorojenliği (endikasyon-havuzu) | F20–F29 + affektif-psikoz/bipolar-psikoz karışık-havuz; yazar-sonuç: real-world-hiyerarşi RCT-hiyerarşisinden-farklı, çok-faktörlü (§Par50) | §Par11–12 + §Par50 Discussion |
| Doz/klozapin/aile/aktivite YOK | doz-değişkenliği YOK (§Par46); klozapin/depot YOK (§Par47); aile-obezite-öyküsü + fiziksel-aktivite YOK (§Par48) | §Par46–48 Limitasyon |

### V5. Fig-borcu (tam-metinsiz/kapalılar — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Serretti 2026 (PMID 42492718): 5-NIMH-harmonize transdiagnostik kohort (CATIE/ACLAIMS + CO-MED + STEP-BD/LiTMUS, n=4945, ≥1-tartılı 4436); kümülatif ≥%7: antipsikotik %41 / duygudurum-dengeleyici %29 / antidepresan %16 + ortak-6-ay-penceresi OR 1.29 (0.91–1.81) p=0.148 null + yazar-şerhi (ilaç-sınıfı/tanı/deneme hizalı, izole-sınıf-etkisi okunamaz) abstract-sayıları ALINMADI (`isOpenAccess=N`, `inPMC=N` — kapalı).
- Hales 2022 (PMID 34907655 / PMCID PMC8842491): NHANES 1999–2018 n=52 340, 2017–18 obezojenik-ilaç %20.3, antipsikotik %1.0 (en-düşük), proportional-use kilo-durumuyla-ilişkisiz (antipsikotik-hariç) abstract-sayıları ALINMADI (`fullTextXML` HTTP-500 NIHMS — Fig-borcu; `va171-recete-trend-eklemli` özetine ek sayı taşınmadı).
- Gafoor 2018 / Correll 2009 / Lassalle 2024 / Blumenthal 2014 / Speyer 2021-bırakma / Parabiaghi-aripiprazol-%37/%47/%42-metabolik-sendrom-ITI-atfı (§Par40): peer-kayıtlar veya Discussion-atfı, bu tura SAYI TAŞINMADI (ayrı kayıtlar; Fig-borcu değil yöntem-atası).
- Suppl Tab 1–2 duyarlılık (5-yıl-tüm-reçeteler + multikolinearite-kontrolü, §Par34 "majör-fark-yok"): ham-satır okunmadı — sayı taşınmadı.

- **Dağılım ölçüsü:** ort-BMI (n-bazlı) + satır-% + tahmin + %95 GA + p + OR + Hosmer-benzeri-yok (R-lineer/lojistik; SEM/SD-çevirisi gerekmez — yazar GA/OR verdi, ham-farkın havuz-SD ile d'si uydurulmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bazal BMI kadın 27.5 / erkek 27.1 + 5-yıl 29.7/29.0 (Tablo 1); obez-prevalans kadın ~%30→%43 / erkek ~%26→%39 (§Par21); mutlak-kilo-deltası kg-olarak YOK (BMI-% + kategori-geçişi var); normal-bazal-kalan %40–61 aralığı (Tablo 2) + fazla-kilolu-bazal-kalan %37–60 (Tablo 3) mutlak-ölçeği kurar
- **Doz–yanıt (K4):** doz-basamaklı Fig/Tab YOK (doz-gün bilgisi YOK §Par46); doz-vekilİ polifarmasi-sayısıdır: total-antipsikotik-yıl-1 univariate 0.12 → multivariate 0.06 (doz-yanıt-persistan ama yarıya-iner); ilaç-sıralaması monoton-değil (flupentiksol OR 1.00 null vs tioridazin OR 1.45 — sınıf-içi-heterojenite)
- **Zaman seyri:** tek-ara-nokta (4–6-yıl-tek-sonlanım); hız YOK; ilk-yıl-reçetesi → 5-yıl-sonlanım (maruziyet-penceresi erken, sonlanım geç — §Par15); kernel-density Fig 2 yalnızca dağılım-şekli verir, eğim-vermez
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar tahmin/OR verdi; multivariate lineer 0.04–3.75 aralığı BMI-%-puanı, lojistik OR 1.00–1.45 aralığı)
- **Dropout / kayıp veri:** 104 982 → 17 570 (%16.7 analizde; BMI-kayıt-filtreli); regresyonda 359/17 570 (%2.0) eksik-etnisite/Townsend-dışı (§Par30); ITT/per-protocol kavramı uygulanamaz (gözlemsel); HbA1c yalnızca-alt-örnekte (bazal n=1875+1490 → 5-yıl n=4883+4036, Tablo 1)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 akış (104 982 → 17 570 filtre-basamakları); Fig 2 kernel-density (normal vs fazla-kilolu-bazal %-değişim-eğrileri, fazla-kiloluda hafif-sola-kayık); Tablo 2/3 dipnotu (<5-gizleme + çok-sıra-görünme); §Par38–39 aripiprazol-RCT-beklentisi Discussion-atfı (sayı-taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) 5-yıllık gerçek-dünya kohortunda psikotrop-kilo-etkisi **evrensel-değildir**: %42 anlamlı-artış-göstermedi (§Par21 + Fig 2) + normal-bazalda perfenazin %61 / flupentiksol %58 / amisulprid %56 / flufenazin %56 normal-kaldı (Tablo 2) + fazla-kilolu-bazalda perfenazin %60 kaldı / %31 obeze-geçti (en-düşük-yükselme, Tablo 3 + §Par29) + multivariate-lineerde 7/13-ilaç-nulldur (flupentiksol 0.04 p=0.951; amisulprid −0.11 p=0.924; haloperidol −0.58 p=0.501; trifluoperazin 0.61 p=0.498; klorpromazin 0.53 p=0.447; flufenazin 0.91 p=0.521; perfenazin 1.28 p=0.304) + lojistikte 6/13-ilaç-nulldur (**flupentiksol OR 1.00 [0.90–1.12] p=0.966 ★**; perfenazin 1.05 p=0.689; klorpromazin 1.05 p=0.426; haloperidol 1.09 p=0.256; ketiapin 1.09 [1.00–1.21] p=0.058 sınır-null; amisulprid 1.20 p=0.095; flufenazin 1.21 p=0.204).
  - (V4) Kalan-pozitif-sinyal **endikasyon/polifarmasi-yükü taşır**: total-antipsikotik-sayısı iki-modelde-de p<0.001 (0.12→0.06 yarıya-iner) + aripiprazol-pozitifi %75-ko-reçete/2.-3.-basamak-artefaktıdır (RCT'de benign-beklenen, gözlemde 6.11→3.75→OR-1.39 — klinisyen-seçimi: önceden-kilolu/persistan-semptom/augmentasyon/kilo-verdirme-amacı §Par38–39) + yaşlı-ajan-ham-koruyuculuğu ayarlamada-buharlaşır (haloperidol −3.26→−0.58 null vb.) + tioridazin-flipi (−0.40 p=0.634 → 3.02 p<0.001) + Townsend-sönümü (0.27 p<0.001 → 0.01 p=0.794) + tanı-havuzu F20–F29-karışık (§Par11–12). Yani "antipsikotik kilo-yapar" ham-okuması, bu-tablolarda ilaç-etkisine DEĞİL reçete-yükü + seçim-kanalına ayrışır — VA-171'in ihtiyaç-duyduğu tabakalama + ayarlama yönteminin çalışan-örneğidir.
  - (V1) Maruziyet E1-köprüsü kuruludur (oran ≈1; ilk-reçete-dağılımı §Par25) — doz-bilinmiyor borcunun bu-kayıt-içi karşılığı kısmen-kapanır (doz-gün-YOK §Par46, bu-kayıt-içi; mg-etkisine taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "%42-kilo-almadı = psikotrop-masumdur" OKUNAMAZ. %42 tanı-hetorojen-havuzda (F20–F29 + affektif) + BMI-kayıt-filtreli (%16.7) + klozapin/depot-dışlanmış + doz-bilinmez + tek-sonlanımlı-kohorttur; yokluk-kanıtı DEĞİLDİR (güç-sınırlı-null'lar: flupentiksol GA 0.90–1.12, amisulprid 0.97–1.48, perfenazin 0.81–1.36 — iki-yönü-dışlamaz).
  - "Flupentiksol OR 1.00 = eşitlik-kanıtı" OKUNAMAZ. İki-null-eşitlik DEĞİLDİR (tioridazin OR 1.45-pozitifine-karşı flupentiksol-null'u sınıf-ortak-etkiyi çürütür ama ilaç-eşitliği kurmaz; CI 0.90–1.12 küçük-etkiyi dışlamaz).
  - "Ketiapin OR 1.09 p=0.058 = trendsel-pozitif" OKUNAMAZ (sınır-null'dur; alt-sınır 1.00 — karar-eşiği-artefaktı).
  - "Aripiprazol-en-kötü" OKUNAMAZ (ko-reçete/augmentasyon-artefaktı §Par38–39; RCT-beklentisiyle-ters — endikasyon-paradoksudur, farmakolojik-sıralama DEĞİLDİR).
  - "Tioridazin-flipi gerçek-toksisitedir" DEMEK DEĞİLDİR (univariate-null → multivariate-güçlü-pozitif bastırılmış-konfounder-örüntüsüdür; doz-YOK, yön-kurulamaz — K7).
  - Obez-prevalans-artışı (~%30→%43 kadın) "ilaç-yaptı" DEMEK DEĞİLDİR (kontrolsüz-önce-sonra + yaşlanma + hastalık-doğası + kayıt-seçilimi ayrışmadı).
- **Nedensellik etiketi (K6):** KORELE (multivariate-ayarlı) → ALT-GRUPTA-NULL · **Gerekçe:** aynı-maruziyet-ölçümü, aynı-sonlanım; yalnızca polifarmasi/demografi/deprivasyon-kontrolünde 7-ilaç-null'a-iner + %42-stabil-kalır + aripiprazol-seçim-artefaktı + tanı-hetorojenliği; doz-manipülasyonu + randomizasyon YOK
- **Ters nedensellik kontrolü (K7):** uygulanabilir-kısmen; ayrıştırıcı-veri VAR-ama-kilitli-değil — aripiprazol-klinisyen-seçimi (§Par38–39: önceden-kiloluya-hedefleme + kilo-sonrası-geçiş + augmentasyon) ters-yön-kanalıdır; sodyum-valproat-benzeri kilo-öncesi-reçete-kaydıyla-zaman-önceliği bu-tasarımda KURULAMAZ (ilk-yıl-penceresi + tek-sonlanım + doz-YOK). K7 **kapatılamadı**.
- **İnsana çeviri mesafesi:** doğrudan insan + klinik-reçete + 5-yıl (E1 — farmakolojik-mesafe KISA); ancak popülasyon-mesafesi ORTA (Greater-Manchester-primer-bakım, %59-kadın, BMI-kayıtlı-alt-örnek, klozapin/depot-dışı, 1997–2018-tanı-penceresi); sonlanım-mesafesi KISA (BMI/kategori/≥%7-klinik-eşik).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "5-yıllık gerçek-dünya kohortunda BMI-değişimi ilaç + demografiden-bağımsız modüle-olur; polifarmasi-ilk-yılda uzun-dönem-kazanımla-ilişkilidir; yaşlı-bazı-ajanlar yeni-ajanlar-kadar-kazanımla-ilişkilidir; %40'tan-fazlası kilo-almadı; genç-kadın + çoklu-reçete risklidir; aripiprazol-ilişkisi klinisyen-seçimine-bağlı-olabilir (önceden-kilolu-hedefleme/augmentasyon/kilo-sonrası-geçiş); RCT-hiyerarşisi gerçek-dünyada daha-karmaşıktır, çok-faktörlüdür; düzenli-fiziksel-izlem + ilaç-değişimi-düşünülmelidir." (§Par36–Par43 + §Par49–Par52 Discussion/Conclusion)
- **Veriyle uyumlu mu:** evet (Tablo 2/3 sayılarıyla + Tablo 4/5/6 tahmin/OR/GA/p ile + §Par31–33 özetiyle + %42-Par21 ile birebir: perfenazin-en-yüksek-kalan + flupentiksol-OR-1.00-null + polifarmasi-p<0.001 + aripiprazol-%75-ko-reçete + Townsend-sönümü + tioridazin-flipi) · **Fark nerede:** "ilaç-değişimi-düşünülmelidir" tedavi-önerisi Tablo-dışıdır (bu-tasarımda test-edilmedi); "RCT-hiyerarşisi-gerçek-dünyada-karmaşık" mekanik-yorumu veri-ötesi-çerçevedir (ölçülmedi); Parabiaghi-%37/%47/%42-atfı (§Par40) primer-veri-değildir.
- **Farkın yönü:** Yazar nedensellik KURMUYOR; polifarmasi + aripiprazol-seçimi + yaşlı-ajan-paradoksu + %42-stabil limitlerini açıkça yazıyor (§Par38–39, §Par46–48) — bu-kayıt yazar-şerhini doğrular, genişletmez.

## ENDİKASYON / POLİFARMASİ ELE ALIŞI (VA-171 zorunlu notu)

- Çalışmanın endikasyonu = ilk-psikoz-tanısı (F20–F29 + şizoaffektif/delüzyonel/affektif-psikoz/bipolar-psikoz karışık-havuzu, §Par11–12); **antidepresan-endikasyonu yok, kilo-diyet/obezite-endikasyonu yok, reflü-dışı-kilo-stratifikasyonu yok.**
- Endikasyon/polifarmasi-karışması bu kayıtta DÖRT koldan TEST-EDİLDİ/KİLİTLENDİ: (i) polifarmasi-sayısı (total-antipsikotik-yıl-1 univariate 0.12 → multivariate 0.06, iki-modelde p<0.001 + lojistik OR 1.00 p<0.001 — Tablo 4/5/6); (ii) klinisyen-seçimi (aripiprazol %75-ko-reçete/2.-3.-basamak + RCT-benign-beklentisine-karşı gözlemde-en-güçlü-pozitif 6.11→3.75→OR-1.39 — §Par25/31/38–39); (iii) konfounder-sönüm/flip (yaşlı-ajan-ham-koruyuculuğu multivariate-null'a-iner + tioridazin −0.40-null → 3.02-güçlü-pozitif + Townsend 0.27→0.01-null + Siyah-etnisite 2.16-p=0.056 → −0.02-p=0.988-null — Tablo 4→5); (iv) tanı-havuzu-hetorojenliği (F20–F29-karışık + yazar-sonucu "RCT-hiyerarşisi-gerçek-dünyada-tutmaz, çok-faktörlü" §Par50 — Serretti-V5'teki ilaç-sınıfı/tanı/deneme-hizalanması-uyarısıyla-aynı-mantık).
- Antidepresan-negatif-kontrolü YOK (bu-kayıt antipsikotik-içidir; antidepresan-kolu Serretti-V5-borcu — kapalı).
- Doz-negatif-kontrolü YOK (doz-gün bilgisi YOK §Par46); klozapin/depot-negatif-kontrolü YOK (§Par47); aile-obezite/aktivite-negatif-kontrolü YOK (§Par48) — V4-borcu.
- T255 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** retrospektif-EHR (neden-sonuç kurulamaz — yazar-notlu §Par50); klinisyen-seçimli-reçete (randomizasyon YOK); doz-gün YOK (§Par46); klozapin/depot YOK (§Par47 — en-yüksek-risk-kolu eksik); aile-obezite-öyküsü + fiziksel-aktivite YOK (§Par48); BMI-kayıt-filtreli (%16.7 analizde — seçim-yanlılığı: tartılan-kaydedilen ≠ tüm-havuz); tek-sonlanım (4–6-yıl-tek-nokta, hız YOK); HbA1c-alt-örnekte (Tablo 1 n-asimetrisi); kategori-eşiği-artefaktı (24.9→25.1 geçişi kategori-değiştirir — yazar-kabulü §Par45); <5-gizleme (Tablo 2/3 nadir-hücreler) + çok-sıra-görünme (bir-birey çok-ilaç-sırasında — bağımsızlık-varsayımı-zayıf).
- **İstatistik sorunları:** çoklu-ilaç + çoklu-model (12-ilaç × univariate/multivariate/lojistik + etnisite/Townsend — düzeltme YOK); Tablo 4 klorpromazin-satırı iç-tutarsız (tahmin −1.68 GA −2.92 ila −0.45 sıfırı-dışlar ama p=0.070 — baskı/OCR-şüphesi, bu-kayıt p'yi aynen-taşıdı); lojistik total-antipsikotik OR 1.00 (1.00–1.00) p<0.001 ölçek-artefaktlı (sürekli-sayıcı-logitinde birim-etki, yazar-pozitif-okur — mutlak-risk-vermez); 359-eksik-dışlama (%2.0); Suppl-duyarlılık ham-satırsız (§Par34 "majör-fark-yok" — denetlenemez).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon/sponsorluk YOK beyanı (§Funding: "No funding or sponsorship"); hızlı-servis-ücreti yazarlarca-ödendi; çıkar-çatışması YOK beyanı (12-yazar, §Par53); kamu-EHR (GMCR IDCR-RQ-036).
- **Tekrarlanabilirlik (K10):** yön-uyumlu-tekrar VAR-ama-kısmi — Heald-ekibi-önceki-polifarmasi-artışı (Hum-Psychopharmacol 2017, §Par37-atfı) + Parabiaghi-aripiprazol-null-atfı (§Par40) + Serretti-6-ay-ortak-pencere-null-yönü (V5-borcu, kapalı) + Gafoor-mirtazapin-heterojenitesi-yönü (peer-kayıt) → tam-replikasyon DEĞİL (5-yıl-tek-kohort + bölgesel-EHR + klozapin-dışı), sinyal-çoğaltma.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3+V4 Fig-sayıları "antipsikotik-kilo-etkisi evrensel/sınıf-tekdüzedir" formunu bu-örneklemde tutmaz + "ham-ilaç-sıralaması nedenseldir" formunun polifarmasi/seçim-ayarlı-sönümle tutmaz olduğunu gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) %42-stabil (5-yılda anlamlı-artış-yok, §Par21 + Fig 2) + normal-bazalda perfenazin-%61/flupentiksol-%58/amisulprid-%56/flufenazin-%56 normal-kalan (Tablo 2),
  - (ii) multivariate-lineer 7-null (flupentiksol 0.04 [−1.13 ila 1.20] p=0.951 + amisulprid −0.11 p=0.924 + haloperidol −0.58 p=0.501 + trifluoperazin 0.61 p=0.498 + klorpromazin 0.53 p=0.447 + flufenazin 0.91 p=0.521 + perfenazin 1.28 p=0.304 — Tablo 5),
  - (iii) lojistik 6-null (**flupentiksol OR 1.00 [0.90–1.12] p=0.966 ★** + perfenazin 1.05 p=0.689 + klorpromazin 1.05 p=0.426 + haloperidol 1.09 p=0.256 + ketiapin 1.09 [1.00–1.21] p=0.058 sınır-null + amisulprid 1.20 p=0.095 — Tablo 6),
  - (iv) polifarmasi-persistan (0.12→0.06, iki-modelde p<0.001) + aripiprazol-%75-ko-reçete-artefaktı (6.11→3.75→OR-1.39) + yaşlı-ajan-sönümü + tioridazin-flipi (−0.40 p=0.634 → 3.02 p<0.001) + Townsend-sönümü (0.27→0.01-null) — Tablo 4→5 + §Par25/31–33/38–39.
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Antipsikotik kilo-yapmaz/yaptırmaz" (tek-bölgesel-EHR + BMI-kayıt-filtreli + klozapin/depot-dışı + doz-YOK + %42-tanım-belirsiz "anlamlı-artış" + CI'lar küçük-etkiyi-dışlamaz); "endikasyon-karışması VA-171'de kapatıldı" (bu-örneklem GMCR-primer-bakım + F20–F29-karışık + doz-YOK + aile/aktivite-YOK — Robson-benzeri-kesin-endikasyon + doz-gün + mikrobiyota-ölçümlü + aile-kontrollü diskordant-tekrarına taşınamaz); "antidepresan-kolu çözüldü" (bu-kayıt antipsikotik-içidir — Serretti-kapalı + Hales-500-borcu); "flupentiksol-perfenazin-eşdeğerdir" (iki-null eşitlik DEĞİLDİR — gradyan-yokluğu nedensellik-kanıtı değildir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Serretti 2026 tam-metin (5-NIMH-harmonize Tab/Fig, 6-ay-ortak-pencere OR 1.29 + kümülatif %41/%29/%16; paywall borcu) · Hales 2022 tam-metin (NHANES 1999–2018 n=52 340 Tab/Fig, obezojenik %20.3 + antipsikotik-%1.0-en-düşük + proportional-use-ilişkisizliği; PMC8842491-500 borcu, NIHMS-kopyası) · Heald Suppl Tab 1–2 (5-yıl-tüm-reçeteler-duyarlılık + multikolinearite; PMC12255610-suppl borcu) · Parabiaghi-atfı tam-metin (aripiprazol-%37/olanzapin-%47/haloperidol-%42 ITT-null; kütüphane borcu) · Gafoor 2018 / Correll 2009 (peer-kayıtlar; yeniden-okuma-yok)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) doz-gün + klozapin/depot + aile-obezite-öyküsü + fiziksel-aktivite dörtlüsünü içeren prospektif-ilk-epizod + diskordant-aile-kontrollü + antidepresan-kollu + eklemli-reçete-obezite-trend-serili + PAF-tahminli tekrar gerekli — VA-171'in açık-borcu sürer (eklemli-seri + PAF + antidepresan-doz-yanıt + genel-çocuk-popülasyon-insidansı + bırakma-sonrası-bazale-dönüş — `va171-k5a` + `va171-recete-trend-eklemli` satırları aynen durur)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(antipsychotic%20OR%20antidepressant)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20%22no%20weight%20gain%22)&format=json&pageSize=5&resultType=core
# hitCount=3957 (2026-11-06) · ilk-sıra 42492718 (Serretti 2026, kapalı — bu kaydın Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(antipsychotic%20OR%20antidepressant)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20polypharmacy)&format=json&pageSize=5&resultType=core
# hitCount=296 (2026-11-06) · ilk-sıra olgu-sunumu (konu-dışı; Fig-kaynağı ilk-sıra DEĞİL, bu kayıt PMID 40536599)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A40536599&format=json&resultType=core
# hitCount=1 (2026-11-06) · Heald, DOI 10.1007/s40120-025-00780-4, PMCID PMC12255610, inPMC=Y, isOpenAccess=Y, hasSuppl=N, hasData=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12255610/fullTextXML
# Heald tam-metin (bu turda okundu)
# Tablo 1: n=17 570 akış (Fig 1: 104 982 → 17 570); kadın 10 443 (%59) / erkek 7143 (%41); bazal BMI 27.5/27.1; 5-yıl 29.7/29.0
# §Par21: obez %30→%43 kadın / %26→%39 erkek; %42 anlamlı-artış-yok; Fig 2 kernel-density (fazla-kiloluda hafif-daha-az-artış)
# Tablo 2 (normal-bazal): perfenazin 80 (%61) / flupentiksol 769 (%58) / amisulprid 78 (%56) / flufenazin 59 (%56) normal-kaldı; ketiapin 663 (%44) / olanzapin 594 (%44) / aripiprazol 210 (%40)
# Tablo 3 (fazla-kilolu-bazal): perfenazin 76 (%60) kaldı / 40 (%31) obeze (en-düşük); ketiapin 546 (%43)/547 (%43); aripiprazol 162 (%37)/222 (%51)
# Tablo 4 univ: tioridazin -0.40 (-2.03-1.24) p=0.634 null; flufenazin -2.44 p=0.080; amisulprid -0.09 p=0.94; polifarmasi 0.12 (0.09-0.14) p<0.001
# Tablo 5 multiv: flupentiksol 0.04 (-1.13-1.20) p=0.951; amisulprid -0.11 p=0.924; haloperidol -0.58 p=0.501; trifluoperazin 0.61 p=0.498; klorpromazin 0.53 p=0.447; flufenazin 0.91 p=0.521; perfenazin 1.28 p=0.304; tioridazin 3.02 (1.23-4.81) p<0.001 (flip); polifarmasi 0.06 (0.01-0.09) p<0.001; Townsend 0.01 p=0.794 (sönüm)
# Tablo 6 lojistik ≥%7: flupentiksol OR 1.00 (0.90-1.12) p=0.966 ★; perfenazin 1.05 p=0.689; klorpromazin 1.05 p=0.426; haloperidol 1.09 p=0.256; ketiapin 1.09 (1.00-1.21) p=0.058; amisulprid 1.20 p=0.095; flufenazin 1.21 p=0.204; tioridazin 1.45 (1.20-1.74) p<0.001; aripiprazol 1.39 (1.24-1.58, %75 ko-reçete)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A42492718&format=json&resultType=core
# hitCount=1 (2026-11-06) · Serretti 2026, DOI 10.1016/j.pnpbp.2026.111854, inPMC=N, isOpenAccess=N (kapalı — abstract-sayısı ALINMADI)
```

(End of file — T415 VA-171 K5, 2026-11-06)
