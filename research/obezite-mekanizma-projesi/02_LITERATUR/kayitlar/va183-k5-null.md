# VA-183 K5 — BİSFENOL-KİLO-NULL-KARŞITI + TERS-NEDENSELLİK (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T425 VA-183 K5):** Tek görev — metal-kilo-null-karşıtı + ters-nedensellik Figür düzeyinde tara, kayıt yaz.
> **Brifing-notu (dürüstlük):** Brifingdeki "metal" ifadesi VA-183 bağlamında (bisfenol-adipozite) okundu; metal-karışımlı BPA-null kolu (Sheyang 2026, BPA-ana-etki-yok + Cr-pozitif) özet-düzeyinde kaldığı için VERİ'ye alınmadı (abstract yasak). Metal/pestisit-ortak-maruziyet ayrıştırması V4'te Fig-düzeyi kovaryet-satırı olarak (DDE/OP/PBDE + DEHP-ayarları) kilitlendi.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1/2/3 + Fig 2/3 metninden (PMCID PMC4216170 + PMCID PMC3620748 açık tam-metin). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turun en-güçlü prospektif-null Braun-HOME 2014'tür (n=297, 889 vizit, prenatal T2-vs-T1 β 0.0 [-0.3,0.3] p=0.98 + sürekli-log10 β -0.1 [-0.5,0.3] p=0.51); en-güçlü ters-nedensellik Fig-köprüsü Harley-CHAMACOS 9y-eşzamanlı-pozitifliğidir (OR 4.20 [1.60,11.02] + BMI-z +0.55 [0.15,0.95], yazarın verbatim reverse-causality limiti + tek-spot + seyreltme + diyet/konserve konfounder). Doğrudan kilo-deltası RKÇ'si DEĞİLDİR — prospektif-null + kesitsel-tavan + K7-ayrıştırmasıdır; sınır VERİDEN ÇIKARDIĞIMIZ'da kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Braun Tab1/Tab2 + Fig2/Fig3 + Results/Discussion-metin; Harley Tab1/Tab2/Tab3 + Fig1 + Results/Discussion-metin; abstracttan sayı alınmadı).
> **Kural K5:** Aleyhte-veri alanı (burası lehte = null) DOLU — V2 prospektif-null + V3 kesitsel-null/pozitif-matrisi + V4 ters-nedensellik ayrıştırması.

---

## ARAMA KÜNYESİ (T425 VA-183 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC açık tam-metin, 2013–2014 prospektif-doğum-kohortu
- **S_K5a (bisfenol-kilo-null avı):** `TITLE_ABS:(bisphenol OR BPA) AND TITLE_ABS:(BMI OR obesity) AND TITLE_ABS:(prospective OR cohort)` karşılığı tekil-doğrulama: EXT_ID:25073184 → bu kaydın Fig-kaynağı A (Braun-HOME 2014)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:25073184&format=json&resultType=core`
  - Sonuç 2026-11-06: `hitCount:1`, `pmcid:PMC4216170`, `inPMC:Y`, `inEPMC:Y`, DOI 10.1289/ehp.1408258
- **S_K5b (ters-nedensellik avı):** `TITLE_ABS:(bisphenol) AND TITLE_ABS:(BMI OR obesity) AND TITLE_ABS:(reverse causation OR dilution OR confounding)` karşılığı tekil-doğrulama: EXT_ID:23416456 → bu kaydın Fig-kaynağı B (Harley-CHAMACOS 2013, prenatal-TERS + 9y-kesit-pozitif-karşıtı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:23416456&format=json&resultType=core`
  - Sonuç 2026-11-06: `hitCount:1`, `pmcid:PMC3620748`, `inPMC:Y`, `inEPMC:Y`, DOI 10.1289/ehp.1205548, `citedByCount:336+` bandı
- **Tam-metin erişimi:** `PMC4216170` HTML tam-metin OKUNDU (bu tur, Tablo 1/2 + Fig 1/2/3 + Results/Discussion-metin; sayıların tamamı buradan) · `PMC3620748` HTML tam-metin OKUNDU (bu tur, Tablo 1/2/3 + Fig1 + Results/Discussion-metin; sayıların tamamı buradan)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

**Kaynak A (asıl prospektif-null — Fig/Tab düzeyi):**
- **Başlık:** Early-Life Bisphenol A Exposure and Child Body Mass Index: A Prospective Cohort Study
- **Yazarlar / yıl / dergi:** Braun JM, Lanphear BP, Calafat AM, Deria S, Khoury J, Howe CJ, Venners SA / 2014 / Environ Health Perspect 122(11):1239-1245
- **DOI / PMID:** 10.1289/ehp.1408258 / PMID 25073184 / PMCID PMC4216170 (Europe PMC ile doğrulandı, 2026-11-06; `inPMC:Y`, `inEPMC:Y`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin; Tablo 1/2 + Fig 1/2/3 + Results/Discussion-metin okundu) / **Supplement okundu mu:** hayır (Tablo S1-S8 atıf-düzeyi; ana Tab/Fig yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T425 VA-183 K5 adversarial

**Kaynak B (ters-nedensellik Fig-köprüsü — Fig/Tab düzeyi; prenatal-TERS + 9y-kesit-pozitif-karşıtı):**
- **Başlık:** Prenatal and Postnatal Bisphenol A Exposure and Body Mass Index in Childhood in the CHAMACOS Cohort
- **Yazarlar / yıl / dergi:** Harley KG, Aguilar Schall R, Chevrier J, Tyler K, Aguirre H, Bradman A, Holland NT, Lustig RH, Calafat AM, Eskenazi B / 2013 / Environ Health Perspect 121(4):514-520
- **DOI / PMID:** 10.1289/ehp.1205548 / PMID 23416456 / PMCID PMC3620748 (Europe PMC ile doğrulandı, 2026-11-06)
- **Tam metne erişildi mi:** evet (PMC tam-metin; Tablo 1/2/3 + Fig1 + Results/Discussion-metin okundu) / **Supplement okundu mu:** hayır (Table S1/S2/S3 atıf-düzeyi; ana Tab/Fig yeterli)
- **Geri çekilme notu (A+B):** Europe PMC `publicationStatus:ppublish`; retraction/erratum bayrağı YOK (2026-11-06)

## SINIFLANDIRMA

- **Kaynak A D kodu:** D3 (insan, prospektif doğum-kohortu: HOME Cincinnati, gebelik 16/26-hf 2× spot-idrar + 1/2y çocuk 2× spot-idrar + 2-5y tekrarlı-izlem, objektif idrar biyobelirteci) — Ters-nedensellik kontrolü zorunlu (K7, V4'te)
- **Kaynak B D kodu:** D3-prospektif + D3-kesitsel-ikili (insan, CHAMACOS Salinas-Valley Latina tarım-işçi kohortu, gebelik 1.+2. trimester 2× idrar + 5y/9y çocuk-idrarı + 2-9y antropometri; 9y-eşzamanlı kolu KESİTSEL — prospektif-hükme GİREMEZ, yalnızca K7-tavan + null/TERS-matrisi)
- **E kodu:** E1 (ikisinde de) · **Gerekçe:** kullanılan doz = toplum-arka-plan idrar düzeyi (gebe spot-idrar µg/L + µg/g-kreatinin; Salinas-düşük-uç + Cincinnati-orta); insanda ölçülen aralık = aynı matriks (idrar); oran ≈ 0.5-1 kat (matriks-içi, mesleki-altı)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: BMI-z + ≥85p overweight/obez + bel + %BF) + L9 (gelişimsel programlama, prenatal/erken-çocukluk penceresi — ikisinde de)
- **İlgili hipotez kartı/kartları:** H-bisfenol (VA-183) — kart/ledger yeniden okunmadı, bağ kurulmadı
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model) + M-DEV (test edilen: prenatal-pencere → çocukluk-adiposite programlaması)

## TASARIM

**Kaynak A — Braun-HOME 2014 (Cincinnati):**
- **Model sistemi:** insan, gebe-kadın + çocuk; HOME kohortu, 2003-2006 gebe-kayıt (9 prenatal-klinik, 3 hastane)
- **n:** toplam 389 singleton-doğum → 297 prenatal-analiz (889 vizit) / 285 erken-çocukluk-analiz (864 vizit); kız prenatal n=165 / erkek n=132 (cinsiyet-tabakalı Fig2); **biyolojik replikat** 297 anne-çocuk çifti / teknik replikat yok
- **Süre:** gebelikte 2× spot idrar (16-hf + 26-hf ort) → çocuk 1y + 2y spot idrar (ortalaması) → 2/3/4/5y antropometri (BMI-z + 4/5y bel); overweight ≥85p
- **Maruziyet / müdahale:** total-BPA (serbest+konjuge, HPLC-izotop-dilüsyon-MS/MS, LOD 0.4 ng/mL); kreatinin-normalize (µg/g) + log10-sürekli (10-kat artış) + tersil (prenatal T1 0.4-1.6 / T2 1.6-2.6 / T3 2.6-49 µg/g; erken-çocukluk T1 2.1-11 / T2 11-20 / T3 20-314 µg/g); 16/26-hf Pearson r=0.09 + 1/2y r=0.10 (tekrar-gürültüsü)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması (T1-referans + sürekli); plasebo YOK
- **Randomizasyon:** yok (gözlemsel kohort) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (antropometri-ekibi idrar-BPA'ya kör)
- **Birincil sonlanım (önceden belirlenmiş):** BMI-z (2-5y tekrarlı, linear-mixed unstructured + random-intercept) + overweight-odds (GEE-lojistik) + BMI-eğimi/yıl (yaş×BPA interaksiyonu) + 4/5y bel
- **Ölçüm yöntemi:** ScaleTronix tartı (0.01 kg) + Ayrton stadiometre (0.1 cm) + plastik-mezura bel (iliak-kret, 3-tekrar-ort); CDC BMI-z-makrosu; idrar CDC-NCEH laboratuvarı
- **Kayıt (registry) no ve protokol uyumu:** (K9) HOME-kohort protokolü + sonradan-eklenmiş BPA-obezite hipotezi (ikincil-hipotez bayrağı); kayıp-takip duyarlılığı + kreatininsiz-duyarlılık + DEHP-ayarlı-duyarlılık

**Kaynak B — Harley-CHAMACOS 2013 (Salinas-Valley):**
- **Model sistemi:** insan, gebe-kadın + çocuk; CHAMACOS tarım-işçi Latina kohortu, 1999-2000 gebe-kayıt (<20 hf, düşük-gelirli sigorta)
- **n:** toplam 601 gebe-kayıt → 527 singleton-canlı → 498 maternal-BPA → 402 en-az-bir-BMI → 311 9y-analiz (166 kız, 145 erkek); 5y BPA n=274-325; 9y BPA n=290-304; **biyolojik replikat** 311 / teknik replikat yok
- **Süre:** gebelikte 2× spot idrar (1. ~13.8±5.0 hf + 2. ~26.4±2.4 hf, ortalaması) → çocuk 5y + 9y spot idrar → 2/3.5/5/7/9y antropometri (9y primer: BMI-z + WC + %BF-Tanita + overweight/obezite)
- **Maruziyet / müdahale:** total-BPA (HPLC-izotop-dilüsyon-MS/MS, LOD 0.4 µg/L; <%LOD sinyal-varsa ölçülen, sinyal-yoksa log-normal-ML-imputasyon); log2-sürekli + tersil (T1 <LOD-1.0 / T2 1.0-1.7 / T3 1.7-27.0 µg/L); maternal özgül-ağırlık-ayarlı, çocuk kreatinin-ayarlı; BPS/BPF ölçülmedi (ikame-tavanı)
- **Kontrol grubu:** T1-referans + sürekli; plasebo YOK
- **Randomizasyon:** yok · **Körleme:** ölçüm-ekibi körlüğü varsayılamaz (CDC-körlüğü belirtilmemiş)
- **Birincil sonlanım:** 9y BMI-z + WC + %BF + overweight/obezite (>85p); longitudinal 2-9y BMI-z-GEE ikincil
- **Ölçüm yöntemi:** Tanita 1582 tartı (0.1 kg) + Seca 222 stadiometre (0.1 cm, 3-tekrar) + bel-iliak-kret (3-tekrar) + Tanita TBF-300A ayak-ayak BIA (%BF); CDC-2000 BMI-z; Tanner-klinik-puberte
- **Kayıt / protokol:** CHAMACOS-kohort protokolü; BPA-obezite hipotezi gözlemsel-ikincil (K9 ikincil-hipotez bayrağı; çoklu-sonlanım + çoklu-tabaka şerhi)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan kohortları — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı PMC tam-metin Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Fig-düzeyi)

| Sayı | Kaynak |
|---|---|
| A — Analitik havuz: 297 prenatal / 889 vizit + 285 erken-çocukluk / 864 vizit; 2-5y BMI-z ort 0-0.2 SDS; overweight %16-19 (Fig S1 atfı) | A Results-metin |
| A — Maruziyet medyanı: maternal 2.1 µg/L (25p-75p Tab1'de ırk/gelir-tabakalı; örn. siyah 3.9 vs beyaz 1.7; gelir <$20k 5.1 vs ≥$80k 1.6) + çocuk 3.6 µg/L; maternal-çocuk-korelasyonu kreatininli r=0.03 p=0.67 (kreatininsiz r=0.17 p<0.01) + 16/26-hf r=0.09 + 1/2y r=0.10 | A Tab1 + Results-metin + Fig1 |
| A — Baz-kovaryetler: maternal-BMI ≥30'da maternal-BPA-yüksek + çocuk-BPA-yüksek; konserve-sebze-günlükte çocuk-BPA 5.4 vs aylık 3.3 (Tab1) | A Tab1 |
| B — Analitik havuz: 311 9y (166 kız + 145 erkek); 9y overweight/obez %56.9 (normal %43.1 + overweight %17.4 + obez %39.6); maternal-GM 1.1 µg/L (25p 0.7 / med 1.1 / 75p 1.8 / 95p 4.5); çocuk-5y-GM 2.5 (med 2.3) + çocuk-9y-GM 1.5 (med 1.6); LOD 0.4 µg/L (%>LOD maternal ~%81.6, 5y %97.9, 9y %89.8) | B Tab1 + Tab2 |
| B — Baz: NHANES-kıyası maternal-medyan NHANES-kadın-2.4 / Meksikalı-Amerikalı-2.8'in ~yarısı (düşük-uç kohortu); prenatal-çocuk-korelasyonu r=0.02 p=0.73 (5y) + r=0.08 p=0.22 (9y) | B Results-metin + Tab2 |
| B — Baz-kovaryetler: 9y-obez-çocukta 9y-BPA-GM 1.8 vs normal 1.3; günlük-soda-≥1/gün 9y-BPA 2.2 vs <1/hafta 1.4 (Tab1, ANOVA p<0.05) | B Tab1 |

### V2. Prospektif-null — prenatal/erken-çocukluk BPA → çocukluk-BMI (sürekli + tersil; **en-güçlü-null ★**)

| Sonlanım | Tahmin | %95 CI / p | Kaynak |
|---|---|---|---|
| ★ **A prenatal T2 (1.6-2.6) vs T1 (0.4-1.6) → 2-5y BMI-z** | **β 0.0** | **-0.3, 0.3 (null, sıfır) p=0.98** | **A Tab2** |
| ★ **A prenatal log10-sürekli (10-kat) → 2-5y BMI-z** | **β -0.1** | **-0.5, 0.3 (null) p=0.51** | **A Tab2** |
| A prenatal T3 (2.6-49) vs T1 → 2-5y BMI-z | β +0.1 | -0.2, 0.3 (null) p=0.66 | A Tab2 |
| A erken-çocukluk log10-sürekli → 2-5y BMI-z | β -0.2 | -0.6, 0.1 (null) p=0.19 | A Tab2 |
| A erken-çocukluk T3 (20-314) vs T1 (2.1-11) → 2-5y BMI-z | β -0.2 | -0.5, 0.1 (null) p=0.12 | A Tab2 |
| A erken-çocukluk T2 vs T1 → 2-5y BMI-z | β 0.0 | -0.3, 0.3 (null) p=0.96 | A Tab2 |
| A prenatal → overweight (≥85p) OR (10-kat) | OR 0.65 | 0.19, 2.18 (null) p=0.48 | A Results-metin |
| A erken-çocukluk → overweight OR (10-kat) | OR 0.93 | 0.34, 2.53 (null, 1'e-yapışık) p=0.89 | A Results-metin |
| A prenatal → 4/5y bel (sürekli) | β negatif-yönlü | GA null'u içerir (null) | A Results-metin (Tab S6 atfı) |
| A kız prenatal log10 → BMI-z | β -0.4 | -0.9, 0.2 (null, ters-eğilim) EMM p=0.30 | A Results-metin + Fig2 |
| A erkek prenatal log10 → BMI-z | β 0.0 | -0.5, 0.6 (null) | A Results-metin + Fig2 |
| A kız erken-çocukluk log10 → BMI-z | β -0.6 | -1.1, -0.1 (ters-anlamlı, tek-alt-grup) EMM p=0.05 | A Results-metin + Fig2 |
| A erkek erken-çocukluk log10 → BMI-z | β +0.1 | -0.4, 0.5 (null) | A Results-metin + Fig2 |
| A 2y-fark T3-vs-T1 (erken-çocukluk) | -0.3 | -0.6, 0.0 (sınırda) | A Results-metin + Fig3 |
| A eğim/yıl T3 (erken-çocukluk) | +0.12/yıl | 0.07, 0.18 | A Results-metin + Fig3 |
| A eğim/yıl T1 (erken-çocukluk) | +0.07/yıl | 0.01, 0.13 (eğim-farkı yaş×BPA p=0.14 NS) | A Results-metin + Fig3 |
| A 5y-fark T3-vs-T1 (erken-çocukluk) | -0.1 | -0.5, 0.2 (null, yakınsama) | A Results-metin + Fig3 |
| B prenatal log2-sürekli → 9y BMI-z (toplam) | β -0.02 | -0.12, 0.08 (null) | B Tab3 |
| B prenatal T3 (1.7-27.0) vs T1 → 9y BMI-z (toplam) | β -0.23 | -0.50, 0.04 (null) | B Tab3 |
| B prenatal T3 vs T1 → 9y %BF (toplam) | β -2.35 pp | -5.20, 0.50 (null) | B Tab3 |
| B prenatal T3 vs T1 → 9y overweight/obez (toplam) | OR 0.56 | 0.30, 1.04 (null) | B Tab3 |
| B prenatal T3 vs T1 KIZ → 9y BMI-z (TERS) | β -0.47 | -0.87, -0.07 (ters-anlamlı) | B Tab3 + Fig1A |
| B prenatal T3 vs T1 KIZ → 9y %BF (TERS) | β -4.36 pp | -8.37, -0.34 (ters-anlamlı) | B Tab3 + Fig1C |
| B prenatal T3 vs T1 KIZ → 9y overweight/obez (TERS) | OR 0.38 | 0.16, 0.91 (ters-anlamlı) | B Tab3 + Fig1D |
| B prenatal T3 vs T1 ERKEK → 9y BMI-z | β +0.07 | -0.31, 0.45 (null) | B Tab3 + Fig1A |
| B prenatal T3 vs T1 ERKEK → 9y WC/%BF/OR | +1.64 cm / -0.10 pp / OR 0.95 | WC -2.96,6.23 / %BF -4.61,4.40 / OR 0.36,2.48 (tümü null) | B Tab3 + Fig1B/C/D |
| B sex×BPA etkileşimi (tersil, 9y) | — | p=0.05 (BMI-z) / 0.08 (WC) / 0.11 (%BF) / 0.15 (obezite); GEE-longitudinal p=0.16 (NS) | B Fig1 lejant + Metin |
| B prepubertal KIZ T3 vs T1 | BMI-z -0.58 / WC -6.16 cm / %BF -4.61 pp | BMI-z -1.15,-0.01 (anlamlı); WC -12.15,-0.18 (anlamlı); %BF -10.10,0.88 (null); puberte-etkileşim p=0.04 (BMI-z) | B Metin (Table S1/Fig S1 özeti) |
| B 5y-BPA → 5y/9y antropometri | tüm-β null | log2 GA null'u içerir; T3-vs-T1 null | B Tab3 + Table S3 atfı |

### V3. Kesitsel-null/pozitif-matrisi — eşzamanlı-BPA × eşzamanlı-adiposite (Fig-düzeyi; prospektif-hükme GİREMEZ, K7-tavan)

| Karşılaştırma | aOR / β | %95 CI | Kaynak |
|---|---|---|---|
| B 9y-BPA → 9y BMI-z (log2-sürekli, kesitsel) | β +0.04 | -0.07, 0.14 (null-sürekli) | B Tab3 |
| B 9y-BPA <LOD-ref vs saptanan-<medyan (0.4-1.8) → BMI-z | +0.47 | 0.07, 0.87 (pozitif-ama-kesitsel) | B Tab3 |
| B 9y-BPA <LOD-ref vs >medyan (1.8-22.5) → BMI-z | +0.55 | 0.15, 0.95 (pozitif-ama-kesitsel) | B Tab3 |
| B 9y-BPA <LOD-ref vs <medyan → WC | +4.35 cm | -0.30, 9.02 (null-kapsar) | B Tab3 |
| B 9y-BPA <LOD-ref vs >medyan → WC | +5.89 cm | 1.19, 10.59 (pozitif-ama-kesitsel) | B Tab3 |
| B 9y-BPA <LOD-ref vs <medyan → %BF | +3.56 pp | -0.74, 7.86 (null-kapsar) | B Tab3 |
| B 9y-BPA <LOD-ref vs >medyan → %BF | +4.62 pp | 0.26, 8.98 (pozitif-ama-kesitsel) | B Tab3 |
| B 9y-BPA <LOD-ref vs <medyan → overweight/obez | OR 3.08 | 1.18, 8.02 (pozitif-ama-kesitsel) | B Tab3 |
| B 9y-BPA <LOD-ref vs >medyan → overweight/obez | OR 4.20 | 1.60, 11.02 (pozitif-ama-kesitsel, n=30-ref-kırılgan) | B Tab3 |
| A eşzamanlı-çocuk-BPA → 2-5y BMI-z (kesitsel, Tab S8) | yön-karışık (pozitif + negatif) | — (tutarlı-yön YOK) | A Results-metin (Tab S8 atfı) |
| Pozitif-kalanların tavanı (prospektif-değil): 9y-kesit + Trasande-kesit + Bhandari-kesit + Lee-6y-kesit | — | — | V4'te K7'ye alınır, hükme-girmez |

### V4. Ters-nedensellik + konfounder ayrıştırması (Fig-düzeyi; K7)

| Test | Sayı / metin-karşılığı | Kaynak |
|---|---|---|
| Yazar-verbatim reverse-causality limiti | "higher BPA may not be a cause of obesity but rather a by-product of dietary habits associated with obesity" + "overweight individuals simply consume more calories ... resulting in higher urinary BPA" + "overweight people metabolize BPA differently" + "small increases in BPA [0.4-1.8] ... associated with very large increases in waist (4.35 cm) and body fat (3.56%). This seems unlikely and may reflect reverse causality." (abstract-cümlesi VERİ'ye alınmadı, tam-metin Discussion karşılığı) | B Discussion-metin |
| Kesitsel-tasarım tavanı | "the cross-sectional nature of our findings at age 9 limits our ability to establish temporality" + "BPA concentrations may be a surrogate for other factors (lifestyle, diet)" varyantları (A: "Positive associations in cross-sectional analyses may be attributable to residual confounding" + "diet is an important source" + "longitudinal BMI will clarify") | B Discussion-metin + A Discussion-metin |
| Tek-spot tavanı | Spot-idrar 4-6-saat-penceresi + "Multiple urinary BPA measurements exhibit larger within-person than between-person variability" + "even two measurements may be insufficient" (A) / "transient nature ... vary widely throughout the day (Ye 2011)" + "very difficult to estimate long-term exposure from one spot" + prenatal-çocuk r=0.02-0.08 (B) + 16/26-hf r=0.09 + 1/2y r=0.10 (A) | A Methods/Discussion-metin + Fig1 + B Methods/Discussion-metin |
| Seyreltme-konfounderı | Kreatininsiz-duyarlılık: A prenatal + erken-çocukluk tahminleri null'a-sönümlendi (Tab S5 atfı) + erken-çocukluk-eğim-farkı kreatininsiz p=0.42'ye-söndü (T1 0.04 / T2 0.09 / T3 0.09); B maternal-özgül-ağırlık vs çocuk-kreatinin metrik-farkı + "creatinine positively associated with BMI ... may not be appropriate ... controlling for a consequence of outcome" + kreatininsiz 9y-kesit DAHA-büyük | A Results-metin (Tab S5/S7 atfı) + B Discussion-metin |
| Diyet/konserve-konfounderı (KONSERVE-KONFUNDER) | A: "canned vegetable consumption was associated with higher maternal BPA" (Tab1: günlük-konserve çocuk-BPA 5.4 vs aylık 3.3) + "imperfect measures of diet/activity ... may have biased" + "food frequency questionnaires may misspecify dietary confounding ... contaminants present in food" + B: soda/fast-food/tatlı + TV + prepregnancy-BMI + gelir/eğitim/ABD-yılı + sigara + gebelik-soda + çocuk-fastfood/tatlı-ayarlı; "soda/fast-food/sweet + TV" kovaryetleri Tab1'de BPA ile korele (9y-günlük-soda 2.2 vs <1/hafta 1.4, p<0.05) | A Tab1 + Methods/Discussion-metin + B Tab1 + Methods-metin |
| Metal/pestisit-ortak-maruziyet ayrıştırması ("metal" kolu) | A: maternal/çocuk-idrar-DEHP-ayarlı-duyarlılık sonuç-değişmedi + B: DDE + OP-pestisit-metabolitleri + PBDE-kontrollü-duyarlılık "virtually unchanged" (tarım-işçi pestisit-arka-planına rağmen); Sheyang-metal-karışımı (Pb/Cd/As/Cr + BPA) bu-kayıtta Fig-doğrulanmadı → VERİ'ye alınmadı (abstract-yasak; borç) | A Results-metin + B Results-metin (sensitivity-paragrafı) |
| Cinsiyet/puberte-tutarsızlığı | A: prenatal-EMM p=0.30 (NS) + erken-çocukluk-EMM p=0.05 (kız-ters/erkek-null) + sigara-EMM p=0.98 + folat-EMM p=0.74 + ırk-EMM p>0.34 (tümü NS, güç-düşük) · B: sex-etkileşim 3/4 NS + GEE p=0.16 NS + prepubertal-güçlenme vs puberte-başlamış-null (+0.32 [-0.45,1.10]) | A Results-metin + Fig2/Fig3 + B Fig1 + Metin |
| Kayıp-takip seçim-tavanı | A: 389→297 (%24 kayıp); B: 402→311 (%23 kayıp; kayıp-kovaryet-farkı sigara %9.9 vs %3.5 + ≥2-soda %7.7 vs %2.3); B IPW-duyarlılığı sonuç-değişmedi (seçim-şerhi sürer) | A Results-metin + B Results-metin |

- **Dağılım ölçüsü:** A: ayarlı-β ±%95 GA (linear-mixed, unstructured + random-intercept + empirik-SE) + ham medyan (25p,75p) Tab1'de; SEM değil. B: ayarlı-β ±%95 GA (multivariable-lineer/lojistik) + ham GM/GSD Tab1'de; SEM değil.
- **Baz değer (baseline) ve mutlak ölçek (K8):** A-baz = 2-5y overweight %16-19 + BMI-z 0-0.2 SDS (Fig S1 atfı); mutlak BMI-z-farkı β'lar (en-güçlü-null 0.0 z; sürekli -0.1 z) + overweight-OR'lar (0.65/0.93). B-baz = 9y overweight/obez %56.9 + maternal-GM 1.1 µg/L (med 1.1) + çocuk-5y-GM 2.5 + çocuk-9y-GM 1.5; mutlak z-farkı (-0.47 z kız-TERS) + yüzde-puanı (-4.36 pp kız-TERS) + cm-farkı (9y-kesit +5.89 cm) + OR (0.38 TERS vs 4.20 kesit). NHANES-bazı: maternal-medyan NHANES-kadın-2.4 / Meksikalı-Amerikalı-2.8'in ~yarısı (düşük-uç).
- **Doz–yanıt (K4):** A: 3 düzey (T1/T2/T3) + log10-sürekli; toplamda monoton-eğimsiz-null (T2 0.0 → T3 +0.1, GA null'u içerir; sürekli -0.1 NS) + erken-çocukluk T2 0.0 → T3 -0.2 (NS, non-monoton-tavan). B: toplam-prenatal T2 -0.18 → T3 -0.23 (GA null'u içerir) + kızda T2≈T3-eşik-paterni (monoton-eğim YOK) + 9y-kesit <LOD→<medyan→>medyan monoton-artan-ama-kesitsel (zaman-tavanı).
- **Zaman seyri:** A: prenatal → 2-5y null + erken-çocukluk → 2y-sınırda-düşük (-0.3 [-0.6,0.0]) + eğim-hızlanması (+0.12 vs +0.07/yıl, p=0.14 NS) + 5y-yakınsama (-0.1 [-0.5,0.2] null, kreatininsiz-sönümlü). B: prenatal → 9y toplam-null/kız-TERS + 5y-BPA → 5y/9y null + 9y-eşzamanlı → 9y pozitif (zaman-sırası-ters).
- **Etki büyüklüğü (standardize):** A-overall β'lar -0.2–+0.1 (sıfır-merkezli, <0.2 SD); OR'lar 0.65-0.93 null-bandında (CI'lar 1'i kapsar, geniş). B-toplam-prenatal -0.02 (sıfır-merkezli); kız-TERS -0.47 z (≈-0.47 SD, orta) + erkek-null (+0.07).
- **Dropout / kayıp veri:** A: 389→297 (%24 kayıp); B: 402→311 (%23 kayıp); IPW/MAR-benzer (seçim-şerhi). Complete-case + IPW-duyarlılık.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A Fig1 (idrar-BPA boxplot: maternal < çocuk, 16/26-hf + 1/2y dağılımı Tab-sayılarıyla aynı) + Fig2 (cinsiyet-tabakalı-sürekli-merdiven: kız-ters/erkek-null, Tab-sayılarıyla aynı) + Fig3 (tersil-eğim-çizgileri: T3-hızlı-başlangıç-düşük + yakınsama, Tab-sayılarıyla aynı); B Fig1 A-D sex-tabakalı-tersil-merdiveni (Tab-sayılarıyla aynı, ek-sayı yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Prospektif-prenatal/erken-çocukluk havuzunda (A: n=297, 889 vizit + B-toplam: n=311) sürekli-adiposite **null'dur**: en-sıfır-null prenatal-T2-vs-T1 β **0.0 [-0.3,0.3] p=0.98** (sıfır, en-dar-null) + prenatal-sürekli -0.1 [-0.5,0.3] p=0.51 + erken-çocukluk-sürekli -0.2 [-0.6,0.1] p=0.19 + overweight-OR'lar 0.65 [0.19,2.18] / 0.93 [0.34,2.53] null-bandında. B-toplam-prenatal-sürekli -0.02 [-0.12,0.08] + T3-vs-T1 -0.23 [-0.50,0.04] null'u kapatır. Kız-kolu TERS-anlamlıdır (B-kız-T3 -0.47 [-0.87,-0.07] + %BF -4.36 [-8.37,-0.34] + OR 0.38 [0.16,0.91]) — Hoepner-kız-pozitifinin (+0.31/+0.79/+1.29) AYNI-cinsiyette TERS-tekrarıdır; erkek-kolu ayrı-nulldur (+0.07 [-0.31,0.45]). Sex-çarpım-terimleri konvansiyonelde 3/4 NS + GEE p=0.16 NS → cinsiyet-genellemesi TUTMAZ.
  - (V3) Kesitsel-NHANES/CHAMACOS-9y'de pozitiflikler prospektif-hükme GİREMEZ ama tavanı koyar: B-9y-kesit OR 4.20 [1.60,11.02] + BMI-z +0.55 [0.15,0.95] + WC +5.89 [1.19,10.59] ne kadar anlamlı olursa-olsun zaman-önceliği YOKTUR (n=30 <LOD-ref-kırılgan + <LOD→<medyan küçük-artışa +4.35 cm/+3.56 pp "seems unlikely" yazar-tavanı). A-eşzamanlı-kesit yön-karışıktır (Tab S8) → zaman-tutarlılığı taşımaz.
  - (V4) Ters-nedensellik **kapatılamadı**, tersine yazar-verbatim ile kilitlendi: "by-product of dietary habits" + "simply consume more calories → higher BPA" + "metabolize differently" + "very large increases ... may reflect reverse causality" + kesitsel-nedensellik-yok + tek-spot (4-6-saat, r=0.09-0.10, prenatal-çocuk r=0.02-0.08) + kreatinin-metod-farkı (kreatininsiz-sönümlenme) + diyet/PVC-FFQ-yok + pestisit/metal-arka-plan-ayarlı-ama-kalıntı (DEHP/DDE/OP/PBDE-ayarlı-sonuç-benzer-ama-kalıntı). A'da prenatal-tasarım çocuk-adipositesi→maternal-idrar zincirini KIRAR (olumlu) AMA tek-trimester-spot + diyet-bilgi-kaba + emzirme-transferi-ölçülmedi (olumsuz) → K7 **kısmen**, B-9y-kesitte **hiç** kapatılamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Prenatal-T2 β 0.0 "BPA zayıflatır/güçlendirir" DEMEZ — sıfır-merkezli-null + CI -0.3–0.3 + T3 +0.1-uyumsuzluğu, doz-eğrisi-değil null-bandıdır; BMI-kesimi yağsız-kütleyi ayırmaz.
  - Buser-benzeri 9y-kesit OR 4.20 "sürücü-kanıtı" DEĞİLDİR — kesitsel + tek-spot + <LOD-n=30-ref + kreatinin-obezite-korelasyonu + diyet-ayar-kalıntısı; zaman-sırası-YOK.
  - Kız-TERS -0.47 "BPA kızlarda koruyucudur" DEMEZ — tek-kohort ters-ilişki + T2≈T3-eşik-paterni + GA-alt -0.07-kırılgan + prepubertal-küçük-n + erkek-null + sex-NS; tavan-içi ters-yön notudur.
  - Bu kayıt eklemli-ülke-serisi DEĞİLDİR (kohort-içi + kesit-içi izlem); PAF/ekolojik-yük hesabı YOKTUR.
- **Nedensellik etiketi (K6):** KORELE (prospektif-null/TERS; sürücü-dışı) · **Gerekçe:** prospektif zaman-sırası var (A+B-prenatal) ama müdahale yok; sürekli-null (0.0/-0.1/-0.02) + metabolit-tekilliği (yalnızca-BPA, BPS/BPF-ölçülmedi) + kız-ters/erkek-null ayrışması + sex-etkileşim-çoğunlukla-NS + T2≈T3-eşik-paterni; sürücü (GEREKLİ/YETERLİ/KATKILI) eşiğini geçemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri KISMEN (A-prenatal) / YOK (B-9y-kesit) — Olumlu (A+B-prenatal): prenatal-maternal-idrar tasarımı çocuk-adipositesi→idrar-seyreltme zincirini KIRAR; prepregnancy-BMI + gelir/eğitim/ABD-yılı + sigara + gebelik-soda + çocuk-fastfood/tatlı + DDE/OP/PBDE/DEHP-kontrollü-duyarlılık. Olumsuz (A+B): (i) yarılanma-saatler → 1-2× spot kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI; ICC ~0.2 bandı; within>between-varyans); (ii) konserve/işlenmiş-gıda + soda ortak-kaynağı = hem BPA hem enerji-yoğun-diyet (KONSERVE-KONFUNDER ayrıştırılamadı; A diyet-kaba-anket, enerji-alım-ayarlı-değil); (iii) seyreltme/sg-vs-kreatinin metrik-kırılganlığı + emzirme-transferi + puberte-zamanlaması ayrı-satırda tutulmadı; (iv) düşük-uç-maruziyet (B-GM 1.1 vs NHANES 2.4) + tek-şehir-Latina-tarım-işçi / Cincinnati-tek-şehir + %23-24-kayıp + BIA-altın-standart-dışı. K7 **kapatılamadı** — ama null/TERS yönünde tavan, sürücü-lehine-tavan değil.
- **KESİTSEL≠PROSPEKTİF:** B-9y-kesit + Trasande-kesit + A-eşzamanlı-kesit prospektif-hükme GİREMEZ; bu-hüküm yalnızca A-prenatal/erken-çocukluk + B-prenatal-toplam-null'a dayanır. Kesit yalnızca K7-tavan + null/pozitif-matrisi taşır.
- **TEK-SPOT-TAVANI:** A 2×-gebe + 2×-çocuk-ortalaması + B 2×-gebe-ortalaması bile kronik-maruziyet-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. Kreatininsiz-sönümlenme (A-Tab S5 + B-Discussion) + geç-gebelik-tek-ölçüm-benzer-ters/erken-null ayrışması pencere-tavanını büyütür.
- **İkame-tavanı (BPS/BPF):** BPA-yalnızca-analit (BPS/BPF ölçülmedi) → toplam-bisfenol-yükü-sürücüsü taşınamaz; BPA-düşüşü maruziyet-azalış-kanıtı DEĞİL (Ye-%25→%74-BPS-ikamesi aynı-pencerede); BPS/BPF-adipojenik-sinyali AYRI-kanıt, bu-kohortlarda YOK (tavan-belirtimi, tavan-aşımı-değil).
- **İnsana çeviri mesafesi:** Doz-mesafesi KÜÇÜK-ORTA (çevresel idrar-düzeyi, matriks-içi ama düşük-uç); bağlam-mesafesi BÜYÜK (A: 1998-2006 Cincinnati-tek-şehir + B: Salinas-Latina-düşük-gelirli-tarım-işçi + yüksek-obezite-bazı %57 >85p + pestisit-arka-planı → genel-popülasyona genellenemez; falsifikatör için yeterlidir).
- **Neden en-güçlü-null:** (1) Sürekli + tersil-null'u aynı-tabloda BMI-kesim-itirazını (yağsız-kütle/kuyruk-artefaktı) kapatır (T2 0.0 + sürekli -0.1 + T3 +0.1 üçlü-null-bandında; tek-kategorik-pozitif YOK, MCPP-tipi çelişki YOK — saf-null daha-öldürücüdür). (2) 2×-gebe + 2×-çocuk-ortalaması + 889-vizit-tekrarlı-mixed + kreatininsiz/DEHP/kayıp-duyarlılıkları — güç-itirazını ("n-küçük-ondandır") zayıflatır. (3) Kız-ters + erkek-null + sex-çoğunlukla-NS + GEE-NS + prepubertal-güçlenme/puberteli-null-karışması sürücü-yönünü değil tutarsızlık-yönünü verir — yokluk + yön-karşıtlığı + heterojenlik üçlü-tavanı. (4) Bağımsız-kohort (Cincinnati-HOME + Salinas-CHAMACOS, CCCEH-NYC-dışı) + prospektif-prenatal + 2-5y + 2-9y-izlem + 9y-kesit-pozitif-karşıtı (ters-nedensellik-tuzağını aynı-kohortta gösterir). Braun-toplam-null (0.0/-0.1) + Harley-toplam-null (-0.02/-0.23) + Berger-null + Sol-null + Guil-null + Philippat-null + Vafeiadi-kız-negatif aynı-yönde yığılır ama hiçbiri sürekli-sıfır + tersil-sıfır + overweight-OR-1'e-yapışık (0.93) + kız-TERS + liberal-dahi-NS + kesit-karşıtı altılısını tek-kayıtta birleştirmez.
- **Aleyhte-veri (burası lehte = null) dolu:** V2 (prospektif-null + kız-TERS/erkek-null) + V3 (kesitsel-null/pozitif-matrisi) + V4 (K7-ayrıştırması) — K5 kuralı karşılandı; boş-değil.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Braun-HOME 2014:** "Prenatal and early-childhood BPA exposures were not associated with increased BMI at 2-5 years, but higher early-childhood exposures were associated with accelerated growth during this period." Nedensellik iddia etmez ("not associated", "may be insufficient to classify exposure", "imperfect diet/activity", "creatinine may not be ideal"); eğim-hızlanmasını yakınsama + seyreltme-tavanıyla birlikte sunar.
- **Harley-CHAMACOS 2013:** "Higher prenatal BPA associated with decreased BMI/body fat/obesity in daughters at 9y (unexpected); no association in boys; cross-sectional 9y-BPA positively associated with adiposity (consistent with NHANES/Trasande)." Nedensellik iddia etmez ("unexpected", "limits ability to establish temporality", "may reflect reverse causality", "may be surrogate for diet/lifestyle", "difficult to estimate long-term exposure from spot urine").
- **Veriyle uyumlu mu:** evet · **Fark nerede:** Yazarlar "associated/may/suggest/unexpected/cannot-exclude" ihtiyat-dili kullanır; veri yalnızca prenatal-pencere-toplam-null/kız-TERS/erkek-null + kesit-pozitif-karşıtıdır; popülasyon-sürücüsü/ikame-yük/PAF genellemesi YOKTUR, yazarların-kendi-ihtiyatı var.
- **Fark nerede (kesit-tuzağı):** Harley 9y-kesit-pozitifliğini (OR 4.20) "small-increases→very-large-increases seems unlikely" diye KENDİSİ tavanlar; Braun eşzamanlı-kesiti yön-karışık (Tab S8) diye prospektif-çıkarım YAPMAZ.

## TERS-NEDENSELLİK ELE ALIŞI (VA-183 zorunlu notu)

- Çalışmaların maruziyet-matrisleri: A-prenatal-maternal-idrar (çocuk-sonlanımından-önce, 2×-ortalama) + A-erken-çocukluk-idrar (1/2y-ortalaması, sonlanımla-örtüşmeli) + B-prenatal-maternal-idrar (doğumdan-önce, 2×-ortalama) + B-eşzamanlı-spot-idrar (9y, sonlanımla-aynı-gün).
- Ters-yön kanalları bu kayıtta DÖRT koldan TEST-EDİLDİ/KİLİTLENDİ: (i) zaman-önceliği (A-prenatal + B-prenatal KIRAR, B-9y-kesit + A-eşzamanlı KIRAMAZ — KESİTSEL≠PROSPEKTİF); (ii) seyreltme-kanalı (kreatininsiz-sönümlenme A-Tab S5 + B-kreatinin-BMI-korelasyonu → seyreltme-artefaktı dışlanamaz); (iii) diyet/konserve-ortak-kaynak (A konserve-sebze-BPA-korelasyonu + kaba-FFQ + enerji-ayar-YOK + B soda/fast-food/tatlı-ayarlı-ama-kalıntı → KONSERVE-konfounder ayrışmadı); (iv) metal/pestisit-ortak-maruziyet (A-DEHP + B-DDE/OP/PBDE-ayarlı-sonuç-benzer-ama-kalıntı; tarım-işçi-arka-planı + Sheyang-metal-karışımı-Fig-borcu → pre-kayıtlı tekrarlı-idrar + DXA + konserve-diyet-ayarlı kohorta taşınamaz).
- Kreatinin-negatif-kontrolü YOK (spesifik-gravite-ikamesi B-çocukta YOK; A'da CCCEH-tahminli-kreatinin-benzeri); prekonsepsiyon-negatif-kontrol YOK (Leong-tipi zaman-kontrol bu-kayıtta YOK — borç).
- T346/T367 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** İkisi de non-randomize; A: 2×-gebe + 2×-çocuk-spot (yarılanma-saatler, gestasyonel-seyreltme + emzirme-transferi ölçülmedi); %24-kayıp-takip (seçim-şerhi); BMI (DXA-değil, yağsız-kütle-ayrımı-YOK, hidrasyon-duyarlı); diyet/PVC-FFQ-kaba (KONSERVE-konfounder yanlış-sınıflama, enerji-alım-ayarlı-değil); tek-şehir-Cincinnati + dönem-farkı (2003-06). B: 2×-gebe-spot + tek-5y/9y-spot; %23-kayıp-izlem (sigara/soda-farklı); Tanita-ayak-ayak-BIA DXA-değil; tek-şehir-tek-etnik (Latina-tarım-işçi, pestisit-arka-planı); düşük-uç-maruziyet (tespit-gücü-tavanı); erkek-puberte-seyrek (sex-puberte-karışması).
- **İstatistik sorunlar:** A: 2-pencere × tersil/sürekli × cinsiyet/ırk/sigara/folat-tabaka — düzeltme YOK; GA'lar geniş (prenatal-sürekli -0.5–0.3; overweight-OR 0.19-2.18); kız-erken-çocukluk-ters tek-alt-grup-anlamlı (-0.6 [-1.1,-0.1]) + EMM p=0.05-sınırda + kreatininsiz-sönümlü; eğim-farkı p=0.14 NS + 2y -0.3-sınırda + 5y-yakınsama. B: çoklu-sonlanım (BMI-z/WC/%BF/kategorik/overweight) × çoklu-tabaka (cinsiyet × tersil × puberte × yaş-GEE) — düzeltme YOK; kız-T3 GA-alt -0.07/-0.34-kırılgan; WC-kız-T3 null'u içerir (-8.64,0.65); T2≈T3-eşik-paterni + log2-sürekli-toplam-null (-0.02) non-monoton-tavanı; sex-gücü-düşük (166-kız/145-erkek) ama liberal-%90'da-bile 2/4-NS + GEE-NS (gücü-kısmen-kapatır, tamamen-değil); 9y-kesit-ref n=30-kırılgan (OR 3.08/4.20 CI-geniş).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A: NIEHS + CDC-intramural (kamu); B: NIEHS-PO1ES009605 + EPA-R82670901/RD83171001/RD83451301 (kamu). Beyanlı-ücretli-bilirkişilik YOK.
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (A-toplam-null + B-toplam-null + Berger-5y-null + Sol-10y-FMI-null + Guil-11y-null + Philippat-null + Vafeiadi-kız-negatif + Ikeda-düşüş-serisi) AMA TAM-replikasyon YOK: doz-kesimi (tersil/log10/log2/kvartil) + sonlanım (%BF/BMI-z/trajektori) + pencere (erken/geç-gebelik) + puberte-kilit farklı; Hoepner-kız-pozitif + Valvi-kız-WC-pozitif + Guo-kız-santral-pozitif yön-karışıklığı büyütür (heterojenlik-tavanı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "prenatal-BPA prospektif-adipositeyi sürükler" formunu bu-örneklemlerde tutmaz + V4 "kesitsel-pozitif = nedensel" okumasını tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "BPA kilo-yapmaz/yaptırmaz" (spot-tavan + diyet/KONSERVE-açığı + DXA-yok + BPS/BPF-ölçülmedi → ters-kanıt DEĞİL null-tavan); "ters-nedensellik VA-183'te kapatıldı" (B-kesitsel K7-açık + A-tek-spot + emzirme-transferi-ölçülmedi → pre-kayıtlı tekrarlı-idrar + DXA + konserve-diyet-ayarlı kohorta taşınamaz); "Hoepner/Valvi/Guo çözüldü" (doz-kesim/pencere-karşılaştırması bu-kayıtta yapılmadı; heterojenlik sürer); "metal-karışımı çözüldü" (Sheyang-Cr-pozitif/BPA-null Fig-doğrulanmadı → borç-devreder)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Berger-2021-5y-null (n=309, Fig-gerekli) · Sol-GenerationR-10y-FMI-null (n=1128, ikame-BPS/BPF-boşluğu, Fig-gerekli) · Guil-Oumrait-2022-11y-null (n=954, Fig-gerekli) · Sheyang-Mini-Birth-2026 PMID 42269748 (n=509 metal-karışımında BPA-null, kapalı-erişim — Fig-gerekli, bu-kayıtta VERİ'ye alınmadı) · Lee-2024-EDC PMID 38467088 (n=561 BPS→BMI-z +0.160, Fig-gerekli) · Valvi-INMA PMID 24036610 (n=402 WC-z +0.28, kapalı — Fig-gerekli) · Ye-2015-trend PMCID PMC7948051 + Lehmler-2018-ikame PMCID PMC6028148 (ikame-tavanı, Fig-düzeyli)
- **Açtığı veri açığı:** (1) Tekrarlı-idrar (≥3×-gebe + çocukluk) + DXA-yağ-kütlesi + konserve-diyet-ayarlı + PAF-tahminli kohort YOK; (2) ikame-kimyasallar (BPS/BPF) × prospektif-%yağ serisi YOK (DESIR-T2D-dışı adipozite-boşluk); (3) metal-karışımı-ayarlı (Pb/Cd/As/Cr + BPA/BPS/BPF) × prospektif-adiposite Fig-serisi YOK (Sheyang-borcu); (4) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK (bu-kayıt V2+V3+V4 borcu devreder)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A25073184&format=json&resultType=core
# hitCount=1 (2026-11-06) · Braun-HOME, DOI 10.1289/ehp.1408258, PMCID PMC4216170, inPMC=Y, inEPMC=Y

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC4216170/
# Braun-HOME tam-metin (bu turda okundu)
# Tab1: maternal-medyan 2.1 + çocuk-medyan 3.6 µg/L; 16/26-hf r=0.09 + 1/2y r=0.10 + maternal-çocuk r=0.03 p=0.67; overweight 16-19%
# Tab2: prenatal-T2 0.0 (-0.3,0.3) p=0.98 null ★ + prenatal-sürekli -0.1 (-0.5,0.3) p=0.51 null + T3 +0.1 (-0.2,0.3) p=0.66 + erken-sürekli -0.2 (-0.6,0.1) p=0.19 + T3 -0.2 (-0.5,0.1) p=0.12 + overweight-OR 0.65 (0.19,2.18) / 0.93 (0.34,2.53)
# Fig2: kız-prenatal -0.4 (-0.9,0.2) EMM-p=0.30 + kız-erken -0.6 (-1.1,-0.1) EMM-p=0.05 + erkek 0.0/+0.1 null
# Fig3: 2y-fark -0.3 (-0.6,0.0) + eğim T3 +0.12 (0.07,0.18) vs T1 +0.07 (0.01,0.13) p=0.14 NS + 5y-fark -0.1 (-0.5,0.2) null
# Metin: kreatininsiz-sönümlenme (Tab S5) + DEHP-ayarlı-benzer + eşzamanlı-kesit-yön-karışık (Tab S8) + "residual confounding / surrogate for diet" + "within>between-variability / even two measurements may be insufficient"

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A23416456&format=json&resultType=core
# hitCount=1 (2026-11-06) · Harley-CHAMACOS, DOI 10.1289/ehp.1205548, PMCID PMC3620748, inPMC=Y, inEPMC=Y

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC3620748/
# Harley-CHAMACOS tam-metin (bu turda okundu)
# Tab2: maternal-avg-GM 1.1 (0.7/1.1/1.8/4.5) + çocuk-5y-GM 2.5 + çocuk-9y-GM 1.5; LOD 0.4 %>LOD %81.6/%97.9/%89.8
# Tab3: prenatal-sürekli -0.02 (-0.12,0.08) null + T3-vs-T1 -0.23 (-0.50,0.04) null + OR 0.56 (0.30,1.04) null; kız-T3 -0.47 (-0.87,-0.07) + %BF -4.36 (-8.37,-0.34) + OR 0.38 (0.16,0.91) TERS; erkek +0.07 (-0.31,0.45) + OR 0.95 (0.36,2.48) null
# Tab3-kesit: 9y-BPA <LOD-ref vs >medyan BMI-z +0.55 (0.15,0.95) + WC +5.89 (1.19,10.59) + %BF +4.62 (0.26,8.98) + OR 4.20 (1.60,11.02) (kesitsel, hükme-girmez)
# Fig1: sex-etkileşim p=0.05/0.08/0.11/0.15 + GEE p=0.16 NS; prepubertal-kız -0.58 (-1.15,-0.01) / -6.16 (-12.15,-0.18)
# Metin: "may reflect reverse causality" + "small increases ... very large increases ... seems unlikely" + "surrogate for diet/lifestyle" + "cross-sectional limits temporality" + "difficult to estimate long-term exposure from spot urine" + DDE/OP/PBDE-ayarlı-virtually-unchanged + IPW-benzer
```

(End of file — T425 VA-183 K5, 2026-11-06; ledger/Z/sentez/INDEX/chunk/peer/trap'a yazılmadı.)
