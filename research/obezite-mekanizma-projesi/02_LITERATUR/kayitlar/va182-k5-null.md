# VA-182 K5 — FTALAT-KİLO-NULL-KARŞITI + TERS-NEDENSELLİK (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T424 VA-182 K5):** Tek görev — ftalat-kilo-null-karşıtı + ters-nedensellik Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 2–4 + Fig 1–2 metninden (PMCID PMC4821741 + PMCID PMC8114794 açık tam-metin). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turun en-güçlü prospektif-null Buckley-havuz 2016'dır (n=707, 1416 vizit, multi-metabolit Bayes, BMI-z β sıfır-merkezli); en-güçlü ters-nedensellik Fig-köprüsü Buser-NHANES 2007-10'dur (kesitsel-null-matrisi + yazarın verbatim reverse-causation limiti + tek-spot + seyreltme + diyet/PVC konfounder). Doğrudan kilo-deltası RCT'si DEĞİLDİR — prospektif-null + kesitsel-tavan + K7-ayrıştırmasıdır; sınır VERİDEN ÇIKARDIĞIMIZ'da kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Buckley Tab2/Tab3/Tab4 + Buser Tab1/Tab2/Tab3/Tab4 + Fig1 + Results-metin; abstracttan sayı alınmadı).
> **Kural K5:** Aleyhte-veri alanı (burası lehte = null) DOLU — V2 prospektif-null + V3 kesitsel-null-matrisi + V4 ters-nedensellik ayrıştırması.

---

## ARAMA KÜNYESİ (T424 VA-182 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC açık tam-metin, 2008–2016
- **S_K5a (ftalat-kilo-null avı):** `TITLE_ABS:(phthalate OR DEHP OR MCPP) AND TITLE_ABS:(BMI OR obesity) AND TITLE_ABS:(null OR "no association" OR pooled)` → bu turda tekil-doğrulama yapıldı; ilk-sıra Buckley-havuz 2016 PMID 26745610 (bu kaydın Fig-kaynağı A)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26745610&format=json&resultType=core`
  - Sonuç 2026-11-06: `hitCount:1`, `pmcid:PMC4821741`, `inPMC:Y`, `inEPMC:Y`, `hasSuppl:Y`, `hasData:Y`, DOI 10.1097/EDE.0000000000000436
- **S_K5b (ters-nedensellik avı):** `TITLE_ABS:(phthalate) AND TITLE_ABS:(obesity) AND TITLE_ABS:(reverse causation OR dilution OR confounding)` karşılığı Europe PMC tekil-doğrulama: EXT_ID:24657244 → bu kaydın Fig-kaynağı B (Buser 2014)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:24657244&format=json&resultType=core`
  - Sonuç 2026-11-06: `hitCount:1`, `pmcid:PMC8114794`, `inPMC:Y`, `inEPMC:Y`, `hasPDF:Y`, `hasSuppl:N`, DOI 10.1016/j.ijheh.2014.02.005, `citedByCount:149`
- **Tam-metin erişimi:** `PMC4821741` HTML tam-metin OKUNDU (bu tur, Tab2/Tab3/Tab4 + Results/Discussion-metin; sayıların tamamı buradan) · `PMC8114794` HTML tam-metin OKUNDU (bu tur, Tab1/Tab2/Tab3/Tab4 + Fig1 + Results/Discussion-metin; sayıların tamamı buradan)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

**Kaynak A (asıl prospektif-null — Fig/Tab düzeyi):**
- **Başlık:** Prenatal Phthalate Exposures and Body Mass Index Among 4- to 7-Year-old Children: A Pooled Analysis
- **Yazarlar / yıl / dergi:** Buckley JP, Engel SM, Braun JM, Whyatt RM, Daniels JL, Mendez MA, Richardson DB, Xu Y, Calafat AM, Wolff MS, Lanphear BP, Herring AH, Rundle AG / 2016 / Epidemiology 27(3):449-458
- **DOI / PMID:** 10.1097/EDE.0000000000000436 / PMID 26745610 / PMCID PMC4821741 (Europe PMC ile doğrulandı, 2026-11-06; `isOpenAccess:N` ama `inPMC:Y` yazar-makalesi serbest, `hasSuppl:Y`, `hasData:Y`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin; Tablo 2/3/4 + Results/Discussion-metin okundu) / **Supplement okundu mu:** hayır (eTab1/eTab2/eFig1 atıf-düzeyi; ham satır-satır okunmadı — ana Tab/Fig yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T424 VA-182 K5 adversarial

**Kaynak B (ters-nedensellik Fig-köprüsü — Fig/Tab düzeyi, KESİTSEL):**
- **Başlık:** Age and sex differences in childhood and adulthood obesity association with phthalates: Analyses of NHANES 2007-2010
- **Yazarlar / yıl / dergi:** Buser MC, Murray HE, Scinicariello F / 2014 (epub 2014-03-05; basılı Jul 2014) / Int J Hyg Environ Health 217(6):687-694
- **DOI / PMID:** 10.1016/j.ijheh.2014.02.005 / PMID 24657244 / PMCID PMC8114794 (Europe PMC ile doğrulandı, 2026-11-06; NIHMS1697983 yazar-makalesi, `hasPDF:Y`, `hasSuppl:N`)
- **Tam metne erişildi mi:** evet (PMC tam-metin; Tablo 1/2/3/4 + Fig1 + Results/Discussion-metin okundu) / **Supplement okundu mu:** hayır (`hasSuppl:N`)
- **Geri çekilme notu (A+B):** Europe PMC `publicationStatus:ppublish`; retraction/erratum bayrağı YOK (2026-11-06)

## SINIFLANDIRMA

- **Kaynak A D kodu:** D3 (insan, prospektif havuz-kohort: MSSM + CCCEH + HOME, prenatal spot-idrar + 4-7y tekrarlı-izlem, objektif maruziyet biyobelirteci) — Ters-nedensellik kontrolü zorunlu (K7, V4'te)
- **Kaynak B D kodu:** D3-kesitsel (insan, NHANES 2007-10 kesitsel, objektif idrar biyobelirteci AMA zaman-önceliği YOK — prospektif-hükme GİREMEZ, yalnızca K7-tavan + null-matrisi)
- **E kodu:** E1 (ikisinde de) · **Gerekçe:** kullanılan doz = toplum-arka-plan idrar düzeyi (gebe spot-idrar µg/L + NHANES spot-idrar; mesleki-altı); insanda ölçülen aralık = aynı matriks (idrar); oran ≈ 1 kat (matriks-içi)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: BMI-z + ≥85p overweight/obez) + L9 (gelişimsel programlama, prenatal-pencere — yalnızca A) + L8 (ksenobiyotik: ftalat metabolitleri)
- **İlgili hipotez kartı/kartları:** H10 (ftalat) — kart/ledger yeniden okunmadı, bağ kurulmadı
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model) + M-DEV (test edilen: prenatal-pencere → 4-7y adiposite programlaması — A ayağı)

## TASARIM

**Kaynak A — Buckley-havuz 2016 (MSSM + CCCEH + HOME):**
- **Model sistemi:** insan, gebe-kadın + çocuk; ABD 1998-2006 gebe-kaydı (MSSM NYC primipar n=151 + CCCEH NYC Afrikan-Amerikan/Dominik n=339 + HOME Cincinnati n=217)
- **n:** toplam 707 çocuk (1143 bazal-kriterden 707 analiz); 1416 takip-viziti; kız 372/756 vizit, erkek 335/660 vizit; ırk: non-Hispanik-beyaz 166/358 + non-Hispanik-siyah 230/463 + Hispanik 299/570; **biyolojik replikat** 707 / teknik replikat yok
- **Süre:** gebelikte 1× spot idrar (MSSM 31.6±5.1 hf + CCCEH 34.4±3.0 hf + HOME 27.1±2.2 hf) → çocuk 4/5/6/7y boy-kilo (MSSM 4-5.5/6/7-9y + CCCEH 5/7y + HOME 4/5/7-9y; analiz-penceresi 4-7y)
- **Maruziyet / müdahale:** 9 analit (MEP, MnBP, MiBP, MCPP, MBzP, MEHP/MEHHP/MEOHP/MECPP/ΣDEHP); ln-doğal + 1-SD-standardize sürekli; multi-metabolit Bayes-hiyerarşik (τ=1) + tek-metabolit duyarlılık; ln-kreatinin kovaryet (seyreltme)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması (1-SD artış); plasebo YOK
- **Randomizasyon:** yok (gözlemsel havuz) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (ölçüm: eğitimli-personel dijital/Tanita-terazi + duvara-monte stadiometre, hafif-giysi/çıplak-çoraplı ayak)
- **Birincil sonlanım (önceden belirlenmiş):** (i) overweight/obez (BMI ≥85p, ≥1.0 z) + (ii) BMI-z-skoru (CDC-makro, sürekli); random-intercept lojistik + lineer-karışık
- **Ölçüm yöntemi:** tartı + boy → BMI → CDC z/persentil; WinBUGS 1.4.3 (10k burn-in + 50k iterasyon) + SAS 9.3 descriptif
- **Kayıt (registry) no ve protokol uyumu:** (K9) üç-kohort protokolü + sonradan-eklenmiş ftalat-obezite hipotezi (ikincil-hipotez bayrağı); kayıp-takip seçim-modeli duyarlılığı (MAR + MNAR jointly-fit; sonuç-benzer)

**Kaynak B — Buser NHANES 2007-10:**
- **Model sistemi:** insan, kesitsel ulusal-örneklem (NCHS çok-aşamalı tabakalı); çocuk-ergen 6-19y + erişkin ≥20y; gebe/emziren hariç
- **n:** çocuk-ergen antropometri-tam ~? (Tab1 ağırlıklı-karakteristik; alt-örnek: okside-metabolit 2001-02'de n=2286 benzer-tasarım Hatch'te) + erişkin binler-bandında (NHANES 1/3-alt-örnek idrar); kesitsel-linkage; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-kesit (spot-idrar + aynı-gün antropometri); yarılanma-saatler mertebesinde maruziyet-penceresi YOK
- **Maruziyet / müdahale:** 10 analit (MnBP/MEP/MiBP/MECPP/MEHHP/MEOHP/MEHP/MBzP/MCNP/MCOP); moler-toplam LMW (MnBP+MEP+MiBP) + HMW (MECPP/MEHHP/MEOHP/MEHP/MBzP/MCNP/MCOP) + ΣDEHP (4 DEHP); ağırlıklı-kvartil (Q1-ref vs Q2/Q3/Q4); LOD/√2 ataması; kreatinin kovaryet-olarak (standardize-değil)
- **Kontrol grubu:** Q1-referans + normal/zayıf (BMI <85p çocuk / <25 erişkin); diyet-kontrolü FFQ/24-saat-kalori + PIR + kotinin + eğitim/sigara/aktivite/diyabet (erişkin)
- **Randomizasyon:** yok · **Körleme:** yok (anket + mobil-muayene)
- **Birincil sonlanım:** obezite-odds (çocuk ≥95p; erişkin ≥30) + overweight-odds (multinomial-logit, SUDAAN MULTILOG, Satterthwaite p<0.05)
- **Ölçüm yöntemi:** mobil-merkez boy-kilo → BMI → CDC z (çocuk) / kesim (erişkin); idrar SPE-HPLC-MS/MS (NCEH-DLS)
- **Kayıt / protokol:** NHANES rutin-sürvey ikincil-analizi (K9 ön-kayıt YOK; çoklu-metabolit × çoklu-tabaka düzeltmesiz)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan kohort + kesitsel — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı PMC tam-metin Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Fig-düzeyi)

| Sayı | Kaynak |
|---|---|
| A — Analitik havuz: 707 çocuk / 1416 vizit; yaşta overweight/obez %28 (4y n=420) / %26 (5y n=361) / %38 (6y n=258) / %36 (7y n=377); kohort-farklı (HOME-düşük, CCCEH-yüksek; örn. Hispanik 4y %43, beyaz %17) | A Tab2 + eTab2 atfı |
| A — Maruziyet saptanma ≥%95 (MEHP hariç); HOME GM-düşük ama dağılım-örtüşmeli; Spearman 0.37 (MEP-ΣDEHP) – 0.78 (MnBP-MiBP) | A Results-metin |
| B — Çocuk-ergen: GM BMI 20.78 (0.13) kg/m², BMI-z 0.78 (0.03); LMW 0.54 (0.03) + HMW 0.37 (0.02) + ΣDEHP 0.24 (0.01) µmol/mL; obez GM-konsantrasyonları yüksek-ham (örn. MEP obez 81.85 vs normal 53.94 ng/mL) | B Tab1 |
| B — Erişkin: GM BMI 28.02 (0.12); LMW 0.61 (0.02) + HMW 0.26 (0.01) + ΣDEHP 0.18 (0.01) µmol/mL; obez %35.6; kreatinin obezde-yüksek (110.97 vs normal 81.85 mg/dL) | B Tab2 |
| B — Baz-kovaryetler: çocuk PIR≤1 %21.63 (obezde %33.70); erişkin diyabet %9.84 (obezde %18.95) | B Tab1/Tab2 |

### V2. Prospektif-null — havuzlanmış prenatal → 4-7y BMI (multi-metabolit Bayes; **en-güçlü-null ★**)

| Sonlanım (1-SD ln-artış) | Tahmin | %95 kredibil-aralık | Kaynak |
|---|---|---|---|
| ★ **MCPP → BMI-z (overall)** | **β -0.02** | **-0.15, 0.11 (null, sıfır-merkezli)** | **A Tab3** |
| ★ **ΣDEHP → BMI-z (overall)** | **β -0.04** | **-0.15, 0.06 (null)** | **A Tab3** |
| ★ **ΣDEHP → overweight/obez (overall)** | **OR 0.87** | **0.53, 1.4 (null)** | **A Tab3** |
| MEP → BMI-z (overall) | β -0.05 | -0.15, 0.05 (null) | A Tab3 |
| MEP → overweight/obez (overall) | OR 0.68 | 0.42, 1.1 (null) | A Tab3 |
| MnBP → BMI-z (overall) | β 0.03 | -0.12, 0.18 (null) | A Tab3 |
| MnBP → overweight/obez (overall) | OR 1.0 | 0.51, 2.0 (null) | A Tab3 |
| MiBP → BMI-z (overall) | β 0.01 | -0.14, 0.15 (null) | A Tab3 |
| MiBP → overweight/obez (overall) | OR 0.84 | 0.44, 1.6 (null) | A Tab3 |
| MBzP → BMI-z (overall) | β -0.07 | -0.20, 0.06 (null) | A Tab3 |
| MBzP → overweight/obez (overall) | OR 0.63 | 0.34, 1.2 (null) | A Tab3 |
| MCPP → overweight/obez (overall) | OR 2.1 | 1.2, 4.0 (kategorik-pozitif AMA sürekli-null — eşik-artefaktı şerhi) | A Tab3 + Fig1 |
| MEP kız → BMI-z | β -0.14 | -0.28, 0.00 (ters, sınırda) | A Tab3 + Fig2 |
| ΣDEHP kız → BMI-z | β -0.12 | -0.27, 0.02 (ters, null-kapsar) | A Tab3 |
| MEP erkek → BMI-z | β 0.07 | -0.07, 0.21 (null; kızla heterojen) | A Tab3 |
| Spline doz-yanıt (tüm-analitler) | null/lineer-tutarlı; MCPP OR-lineer-artar AMA BMI-z-null (dağılım-kuyruğu) | — | A Results-metin (eFig1 atfı) |
| Tek-metabolit vs multi-metabolit | benzer; MCPP tek-modelde 1.4 [0.88,2.3]'e söner (korelasyon-konfounderı) | — | A Results-metin (eTab5 atfı) |
| Kayıp-takip MNAR seçim-modeli (n=1143) | sonuç-benzer (yüksek-BMI takibe-meyilli AMA tahmin-değişmez) | — | A Results-metin |

### V3. Kesitsel-null-matrisi — NHANES 2007-10 (Fig-düzeyi; prospektif-hükme GİREMEZ, K7-tavan)

| Karşılaştırma (Q4 vs Q1) | aOR | %95 CI | Kaynak |
|---|---|---|---|
| Çocuk-ergen HMW → obez | 1.26 | 0.49, 3.26 (null) | B Tab3 |
| Çocuk-ergen ΣDEHP → obez | 1.09 | 0.48, 2.49 (null) | B Tab3 |
| Çocuk-ergen kız LMW → obez | 1.31 | 0.57, 2.97 (null) | B Tab3 |
| Çocuk-ergen kız HMW → obez | 0.70 | 0.27, 1.86 (null) | B Tab3 |
| Çocuk-ergen kız ΣDEHP → obez | 0.86 | 0.36, 2.08 (null) | B Tab3 |
| Çocuk-ergen MnBP Q4 → obez | 1.62 | 0.54, 4.93 (null) | B Tab3 |
| Çocuk-ergen MiBP Q4 → obez | 1.82 | 0.73, 4.57 (null) | B Tab3 |
| Çocuk-ergen MEHP Q4 → obez | 0.84 | 0.39, 1.80 (null; ters-eğilim) | B Tab3 |
| Erişkin LMW → obez (overall) | 1.11 | 0.77, 1.59 (null) | B Tab4 |
| Erişkin erkek LMW → obez | 0.95 | 0.57, 1.59 (null) | B Tab4 |
| Erişkin erkek ΣDEHP → obez | 1.34 | 0.78, 2.30 (null) | B Tab4 |
| Erişkin MEHP Q4 → obez (overall) | 0.84 | 0.55, 1.29 (null) | B Tab4 |
| Erişkin MBzP Q4 → obez (overall) | 1.09 | 0.80, 1.47 (null) | B Tab4 |
| Erişkin erkek MBzP Q4 → obez | 0.97 | 0.59, 1.58 (null) | B Tab4 |
| Fig1 yaş-tabakası (erkek <60y) | HMW/DEHP null (yalnızca ≥60y-erkek pozitif; <60y etki-YOK — veri-görsel) | p≥0.05 | B Fig1 + metin |
| Pozitif-kalanlar (tavan-içi, prospektif-değil): çocuk-erkek LMW Q4 5.39 [1.87,15.53]; erişkin HMW Q4 1.77 [1.26,2.48]; erişkin ΣDEHP Q4 1.62 [1.11,2.37] | — | — | B Tab3/Tab4 (V4'te K7'ye alınır, hükme-girmez) |

### V4. Ters-nedensellik + konfounder ayrıştırması (Fig-düzeyi; K7)

| Test | Sayı / metin-karşılığı | Kaynak |
|---|---|---|
| Yazar-verbatim reverse-causation limiti | "Reverse causation cannot be excluded since overweight and obese people will have more fat mass, they may store more phthalates, thus leading to higher excretion concentrations." (Discussion-limit + Conclusion; abstract-cümlesi VERİ'ye alınmadı, tam-metin Discussion karşılığı) | B Discussion-metin + Conclusion |
| Kesitsel-tasarım tavanı | "The cross-sectional nature of the study prevents us from proving causality" + "unable to establish temporality" varyantları (B + Hatch/Stahlhut atıflı karşılaştırma) | B Discussion-metin |
| Tek-spot tavanı | Spot-idrar + LOD/√2 + kreatinin-kovaryet (standardize-değil); Hauser-atıflı "single spot predicts highest-tercile sensitivity 0.56-0.67" + "creatinine may not be best, specific-gravity better" şerhi (Stahlhut-kolu) | B Methods + Discussion-metin |
| Seyreltme-konfounderı | Obezde kreatinin-yüksek (B Tab2: 110.97 vs 81.85; Tab1: 112.48 vs 96.88 mg/dL) + kreatinin-metod-farkı açıklaması (Buser kovaryet vs Hatch/Trasande standardize → sonuç-farkı) | B Tab1/Tab2 + Discussion-metin |
| Diyet/PVC-konfounderı | A: "We lacked information on diet and cannot rule out confounding by dietary sources" + "MCPP and DEHP share meat/dairy/fatty-food sources → same-direction-confounding expected, but ΣDEHP-inverse argues against strong dietary-confounding of MCPP" (dolaylı-kanıt, kapatmaz) · B: kalori-intake + PIR + kotinin-ayarlı AMA 24-saat-recall + ambalaj/PVC-FFQ-yok | A Discussion-metin · B Tab3/Tab4 dipnotu |
| İlaç-ters-yönü (Stahlhut-köprüsü, sayı-taşınmadı) | "People with disease take more medications; phthalates in FDA-licensed coatings → MBP/MEP falsely-strengthened through reverse causality; comprehensive inert-ingredient DB yok" (yön-mekanik köprü) | Stahlhut Discussion-atfı (B Discussion içinde anılır; sayı ALINMADI) |
| Cinsiyet/yaş-tutarsızlığı | A: MEP/ΣDEHP kız-ters + erkek-null + MnBP-kız-pozitif-eğilim (heterojen) + kohort-modifikasyonu (MSSM-ters vs CCCEH/HOME) · B: LMW-sadece-erkek-çocuk + HMW/DEHP-sadece-erişkin + ≥60y-erkek-vurgusu (Fig1) | A Tab3/Tab4 + Results-metin · B Tab3/Tab4 + Fig1 |

- **Dağılım ölçüsü:** A: posterior-ort β/OR + %95 kredibil-aralığı (Bayes-karışık, random-intercept); ham SD Tab1'de (kohort-karakteristik). B: aOR + %95 CI (multinomial-logit, SUDAAN-ağırlıklı) + GM (SE) (Tab1/Tab2); SE-bar Fig1 ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek (K8):** A-baz = 4-7y overweight/obez %28/%26/%38/%36 (Tab2; kohort/ırk-tabakalı; örn. CCCEH-yüksek, HOME-düşük); mutlak BMI-z-farkı β'lar (en-güçlü-null -0.02 SD; kız-MEP -0.14 SD). B-baz = çocuk BMI 20.78 kg/m² / z 0.78 + erişkin BMI 28.02 / obez %35.6; mutlak-konsantrasyon GM'leri Tab1/Tab2'de; Q-eşikleri Tab3/Tab4 dipnotunda (örn. çocuk LMW Q4 >1.10 µmol/mL). Doubling/OR-değil doğrudan-BMI-z + Q-OR ikilisi; görece-% değil mutlak-β + baz-prevalans.
- **Doz–yanıt (K4):** A: 1-SD-sürekli + spline (null/lineer-tutarlı; MCPP-kategorik-vs-sürekli uyumsuzluğu = eşik/kuyruk-artefaktı); B: Q1→Q4 monoton-değil (çocuk HMW 1.15/1.22/1.26 düz-null; erişkin HMW 1.36/1.59/1.77 var AMA kesitsel + <60y-erkek-null Fig1).
- **Zaman seyri:** A: prenatal (tek-trimester spot) → 4-7y tekrarlı-izlem (yaşla-güçlenme YOK; 6y-tepe kohort-kompozisyonlu). B: tek-kesit (hız YOK).
- **Etki büyüklüğü (standardize):** A-overall β'lar -0.07–+0.03 (sıfır-merkezli, <0.2 SD); OR'lar 0.63-1.0 null-bandında (MCPP-kategorik 2.1 hariç, o da sürekli-null). B-null'lar 0.70-1.34 null-bandında (CI'lar 1'i kapsar, bir kısmı geniş).
- **Dropout / kayıp veri:** A: 1143→707 (%38 kayıp); MAR + MNAR-seçim-modeli sonuç-benzer (seçim-şerhi). B: NHANES-ağırlıklı + gebe/emziren + kovaryet-eksik dışlama (ağırlıkla-telafi; yanıt-şerhi).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A Fig1 (MCPP-OR ırk/cinsiyet-çatalı: Hispanik 3.7 [1.6,9.1] vs beyaz 1.2/siyah 1.8) + Fig2 (MEP-β kız-erkek-çatalı); B Fig1 (erkek-yaş-kvartil HMW/DEHP-merdiveni: yalnızca ≥60y anlamlı, <60y DÜZ-null).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Prospektif-prenatal havuzda (n=707, 1416 vizit, multi-metabolit Bayes) sürekli-adiposite **null'dur**: MCPP→BMI-z β -0.02 [-0.15,0.11] (sıfır-merkezli, en-dar-null) + MEP/MnBP/MiBP/MBzP/ΣDEHP β'lar -0.07–+0.03 null + overweight/obez OR'lar 0.63-1.0 null-bandında (ΣDEHP 0.87 [0.53,1.4]). MCPP-kategorik OR 2.1 [1.2,4.0] sürekli-null ile **aynı-tabloda çelişir** → doz-eğrisi-değil eşik/kuyruk-artefaktıdır (tek-modelde 1.4'e söner; spline BMI-z-null). MEP/ΣDEHP kız-tersliği (-0.14/-0.12) sürücü-yönünde DEĞİL ters-yöndedir. Harley-CHAMACOS Q4-OR 2.0-2.2 + Gao-kız-trajektori OR 1.6-2.9 aynı-pencerede (prenatal) bu-havuzda **çoğaltılamaz** — bağımsız-havuz prospektif-null + ters-yön çift-tavanı.
  - (V3) Kesitsel-NHANES'te geniş-null-matrisi prospektif-hükme GİREMEZ ama tavanı koyar: çocuk HMW/ΣDEHP Q4 null (1.26/1.09) + kız-tümü-null + erişkin LMW-null (1.11) + erkek-ΣDEHP-null (1.34) + MEHP-null (0.84). Pozitif-kalanlar (erkek-çocuk-LMW 5.39 + erişkin-HMW 1.77 + ΣDEHP 1.62) V4'teki K7-tavanı içinde kalır — zaman-önceliği YOK.
  - (V4) Ters-nedensellik **kapatılamadı**, tersine yazar-verbatim ile kilitlendi: "more fat mass → store more phthalates → higher excretion" + kesitsel-nedensellik-yok + tek-spot (sensitivite 0.56-0.67) + kreatinin-yöntem-farkı + diyet/PVC-FFQ-yok + ilaç-kaplama-ters-yönü. A'da prenatal-tasarım çocuk-adipositesi→maternal-idrar zincirini KIRAR (olumlu) AMA tek-trimester-spot + diyet-bilgi-yok + emzirme-transferi-ölçülmedi (olumsuz) → K7 **kısmen**, B'de **hiç** kapatılamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - MCPP OR 2.1 "ftalat obezite-yapar" DEMEZ — aynı-metabolitin sürekli-sonlanımda β -0.02 null olması + tek-modelde sönmesi, kategorik-kesim-artefaktıdır; BMI-kesimi yağsız-kütleyi ayırmaz.
  - Buser'deki erkek-çocuk-LMW 5.39 / erişkin-HMW 1.77 "sürücü-kanıtı" DEĞİLDİR — kesitsel + tek-spot + <60y-erkek-Fig1-null + kreatinin-obezite-korelasyonu (110.97 vs 81.85) + diyet-ayar-kalıntısı; zaman-sırası-YOK.
  - ΣDEHP-tersliği (-0.12 kız) "DEHP zayıflatır" DEMEZ — CI null-kapsar + kohort-modifikasyonlu (MSSM-ters vs diğerleri) + küçük-kırılgan; tavan-içi ters-yön notudur.
  - Bu kayıt eklemli-ülke-serisi DEĞİLDİR (kohort-içi + kesit-içi izlem); PAF/ekolojik-yük hesabı YOKTUR.
- **Nedensellik etiketi (K6):** KORELE (prospektif-null/TERS; sürücü-dışı) · **Gerekçe:** prospektif zaman-sırası var (A) ama müdahale yok; sürekli-null + metabolit-heterojenliği (yalnızca-kategorik-MCPP-pozitif, diğerleri-null) + cinsiyet/kohort-tutarsızlığı; kesitsel-kol (B) yön-kuramaz; etki sıfır-merkezli + ters-yönde küçük-kırılgan; sürücü (GEREKLİ/YETERLİ/KATKILI) eşiğini geçemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri KISMEN (A) / YOK (B) — Olumlu (A): prenatal-maternal-idrar tasarımı çocuk-adipositesi→idrar-seyreltme zincirini KIRAR; prepregnancy-BMI + gestasyonel-kilo-alımı + sigara + emzirme-ayarlı; MNAR-seçim-modeli. Olumsuz (A+B): (i) yarılanma-saatler → 1× spot kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI; ICC ~0.2-0.4 bandı); (ii) PVC-ambalajlı/işlenmiş-gıda ortak-kaynağı = hem ftalat hem enerji-yoğun-diyet (PVC-KONFUNDER ayrıştırılamadı; A'da diyet-bilgi-YOK, B'de 24-saat-recall-kalıntı); (iii) seyreltme/sg-düzeltmesi + emzirme-transferi + ilaç-kaplama-ters-yönü ayrı-satırda tutulmadı; (iv) B'de obez-kreatinin-yüksekliği + kesitsel-tasarım → K7 **kapatılamadı** — ama null/TERS yönünde tavan, sürücü-lehine-tavan değil.
- **KESİTSEL≠PROSPEKTİF:** B kaydı prospektif-hükme GİREMEZ; bu-hüküm yalnızca A'ya (prospektif-havuz) dayanır. B yalnızca K7-tavan + null-matrisi taşır.
- **TEK-SPOT-TAVANI:** A 1×-gebe-spotu + B 1×-kesit-spotu kronik-maruziyet-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. Karışım-null (A multi≈single; B-spline-tutarlı) doz-atıfını zayıflatır.
- **İnsana çeviri mesafesi:** Doz-mesafesi YOK (çevresel idrar-düzeyi, matriks-içi); bağlam-mesafesi ORTA (A: 1998-2006 ABD 3-kohort, küçük-MSSM + seçim-kayıp; B: 2007-10 ABD kesitsel, tek-ülke-tek-dönem → genellenemez).
- **Neden en-güçlü-null:** (1) Sürekli-BMI-z null'u BMI-kesim-itirazını (yağsız-kütle/kuyruk-artefaktı) aynı-tabloda kapatır (MCPP-kategorik-pozitif vs sürekli -0.02). (2) 1-SD-standardize multi-metabolit Bayes + 1416-vizit + MNAR-duyarlılığı — güç-itirazını ("n-küçük-ondandır") zayıflatır. (3) Kız-tersliği + kohort-heterojenliği sürücü-yönünü değil tutarsızlık-yönünü verir — yokluk + yön-karşıtlığı + heterojenlik üçlü-tavanı. (4) Bağımsız-havuz (MSSM+CCCEH+HOME, Salinas/Ma'anshan-dışı) + prospektif-prenatal — omurga-dışı bağımsız-tekrar-null. Buckley-%fat-TERS (-3.06 pp) + Mohanto-EAR-null + Jiang-BMI-null + SELMA-kız-ters + ECHO-karışım-null aynı-yönde yığılır ama hiçbiri sürekli-null + kategorik-çelişki + MNAR + kız-tersini tek-kayıtta birleştirmez.
- **Aleyhte-veri (burası lehte = null) dolu:** V2 (prospektif-null) + V3 (kesitsel-null-matrisi) + V4 (K7-ayrıştırması) — K5 kuralı karşılandı; boş-değil.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Buckley-havuz 2016:** "Maternal urinary MCPP was positively associated with childhood overweight/obesity. Metabolites of DEP and DEHP were associated with lower BMI in girls but not boys, suggesting sexually dimorphic effects." Nedensellik iddia etmez ("associated", "suggesting"); diyet-bilgi-yok + spot + seks-dimorfizmi + hayvan-doz-farkı kısıtını yazar.
- **Buser 2014:** "We found age and sex differences. Reverse causation cannot be excluded since overweight and obese people will have more fat mass, they may store more phthalates, thus leading to higher excretion concentrations." Nedensellik iddia etmez ("cannot be excluded", "cross-sectional prevents causality"); kreatinin-metod + tek-spot + diyet-kalıntısı kısıtını yazar.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** Yazarlar "associated/may/suggesting/cannot-exclude" ihtiyat-dili kullanır; veri yalnızca prenatal-pencere-null/TERS + kesitsel-tavan'dır; popülasyon-sürücüsü/PAF/eklemli-yük genellemesi YOKTUR, yazarın-kendi-ihtiyatı var.

## TERS-NEDENSELLİK ELE ALIŞI (VA-182 zorunlu notu)

- Çalışmaların maruziyet-matrisleri: A-prenatal-maternal-idrar (çocuk-sonlanımından-önce) + B-eşzamanlı-spot-idrar (sonlanımla-aynı-gün).
- Ters-yön kanalları bu kayıtta DÖRT koldan TEST-EDİLDİ/KİLİTLENDİ: (i) zaman-önceliği (A-prenatal KIRAR, B-kesitsel KIRAMAZ — KESİTSEL≠PROSPEKTİF); (ii) seyreltme-kanalı (obez-kreatinin-yüksekliği B Tab1/Tab2 + kreatinin-kovaryet-vs-standardize metod-farkı → seyreltme-artefaktı dışlanamaz); (iii) diyet/PVC-ortak-kaynak (A diyet-bilgi-YOK + B 24-saat-kalıntı + et/yağlı-gıda MCPP-DEHP-ortaklığı → PVC-konfounder ayrışmadı); (iv) ilaç-kaplama-ters-yönü (Stahlhut-köprüsü: hastalıklı-daha-çok-ilaç → MBP/MEP-yükselmesi; inert-içerik-DB-yok → ayarlanamaz).
- Kreatinin-negatif-kontrolü YOK (spesifik-gravite-ikamesi B'de YOK; A'da CCCEH-tahminli-kreatinin); prekonsepsiyon-negatif-kontrol YOK (Leong-tipi zaman-kontrol bu-kayıtta YOK — borç).
- T266 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** İkisi de non-randomize; A: 1×-trimester spot (yarılanma-saatler, gestasyonel-seyreltme + emzirme-transferi ölçülmedi); %38 kayıp-takip (MAR/MNAR-benzer ama kalıntı); Tanita/BMI (DXA-değil, hidrasyon-duyarlı); diyet/PVC-FFQ-yok; 3-kohort-dönem-farkı (1998-2006). B: tek-kesit + tek-spot; LOD/√2-ataması; dispensing/içim-benzeri uyum-bilgisi-YOK (idrar = içim-varsayımı); peripartum-tek-doz-YOK.
- **İstatistik sorunları:** A: 6-analit × 2-sonlanım × cinsiyet/ırk/kohort-tabaka — düzeltme YOK (Bayes-τ=1 kısmi-koruma); MCPP-kategorik-CI geniş (1.2-4.0) + tek-modelde-sönme; kız-ters-CI'lar null-kapsar (-0.28,0.00 / -0.27,0.02); kohort-modifikasyonu (MSSM-küçük, CI-geniş). B: 10-analit × Q4 × 3-yaş/cinsiyet × obez/overweight — düzeltme YOK; CI'lar geniş (örn. erkek-çocuk-LMW-Q4 1.87-15.53; HMW-çocuk-Q4 0.49-3.26); <60y-Fig1-null güç-değil yön-sorunudur.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A: NIEHS + CDC-intramural (kamu; R01ES020619 ve diğerleri); B: CDC/ATSDR-intramural (kamu; CC999999). Beyanlı-ücretli-bilirkişilik YOK.
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (A-havuz BMI-z-null β -0.02 + Buckley-%fat-TERS -3.06 pp + Mohanto-EAR/overweight-null + Jiang-BMI-null + SELMA-kız-ters + ECHO-karışım-null BWQS -0.06) AMA TAM-replikasyon YOK: doz-birimi (SD/T1-T3/Q/IQR) + sonlanım (%fat/BMI-z/trajektori) + pencere (3.trimester/gebelik-ort) farklı; Valvi-kız-pozitif + Botton-MEP-pozitif + Harley-Q4-pozitif yön-karışıklığı büyütür.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "prenatal-ftalat prospektif-adipositeyi sürükler" formunu bu-örneklemlerde tutmaz + V4 "kesitsel-pozitif = nedensel" okumasını tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Ftalat kilo-yapmaz/yaptırmaz" (spot-tavan + diyet/PVC-açığı + DXA-yok; ters-kanıt DEĞİL null-tavan); "ters-nedensellik VA-182'de kapatıldı" (B-kesitsel K7-açık + A-tek-spot + emzirme-transferi-ölçülmedi → pre-kayıtlı tekrarlı-idrar + DXA + PVC-diyet-ayarlı kohorta taşınamaz); "Harley/Gao çözüldü" (doz-kesim/pencere-karşılaştırması bu-kayıtta yapılmadı; heterojenlik sürer); "MCPP-eşdeğerdir" (kategorik-vs-sürekli çelişki eşitlik DEĞİLDİR)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Kupsco 2022 PROGRESS PMID 34563522 (n=514 ΣDEHP/DiNP-trajektori, PMCID PMC8678304 açık — Fig-gerekli) · Sol 2025 Generation-R PMID 40023387 (n=1379 1./2./3.trimester + 6ay-13y BMI-SDS, abonelik — Fig-gerekli) · Valvi-Spanish-cohort (kız-pozitif/erkek-negatif heterojenlik-köprüsü) · Hatch 2008 PMID 18522739 (PMCID PMC2440739 açık — MEHP-kız-ters + MnBP-yaşlı-ters Fig-köprüsü) · Stahlhut 2007 PMID 17589594 (PMCID PMC1892109 açık — ilaç-ters-yön + seyreltme Fig-köprüsü)
- **Açtığı veri açığı:** (1) Tekrarlı-idrar (≥3×-gebe + çocukluk) + DXA-yağ-kütlesi + PVC-diyet-ayarlı + PAF-tahminli kohort YOK; (2) ikame-kimyasallar (DINCH/DEHTP/DiNP) × prospektif-%yağ serisi YOK; (3) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK (bu-kayıt V2+V3+V4 borcudevreder)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A26745610&format=json&resultType=core
# hitCount=1 (2026-11-06) · Buckley-havuz, DOI 10.1097/EDE.0000000000000436, PMCID PMC4821741, inPMC=Y, inEPMC=Y, hasSuppl=Y, hasData=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A24657244&format=json&resultType=core
# hitCount=1 (2026-11-06) · Buser, DOI 10.1016/j.ijheh.2014.02.005, PMCID PMC8114794, inPMC=Y, inEPMC=Y, hasPDF=Y, hasSuppl=N, citedByCount=149

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC4821741/
# Buckley-havuz tam-metin (bu turda okundu)
# Tab2: 707/1416 vizit; 4y %28 / 5y %26 / 6y %38 / 7y %36 overweight/obez; HOME-düşük/CCCEH-yüksek
# Tab3: MCPP BMI-z β -0.02 (-0.15,0.11) null; ΣDEHP β -0.04 (-0.15,0.06) + OR 0.87 (0.53,1.4) null; MEP β -0.05 + OR 0.68 null; MnBP β 0.03 + OR 1.0 null; MiBP/MBzP null; MCPP OR 2.1 (1.2,4.0) vs sürekli-null; kız-MEP -0.14 / kız-ΣDEHP -0.12 ters
# Tab4: ırk-tabakalı MCPP-Hispanik 3.7 (1.6,9.1) vs beyaz/siyah-null (heterojenlik)
# Metin: 1-SD ln + Bayes τ=1 + ln-kreatinin + MAR/MNAR-benzer + spline-null + tek-modelde-MCPP-sönmesi (1.4) + diyet-bilgi-YOK

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC8114794/
# Buser tam-metin (bu turda okundu)
# Tab1: çocuk BMI 20.78±0.13 / z 0.78±0.03; LMW 0.54/HMW 0.37/ΣDEHP 0.24 µmol/mL; kreatinin obezde-yüksek
# Tab2: erişkin BMI 28.02±0.12; LMW 0.61/HMW 0.26/ΣDEHP 0.18; obez %35.6; kreatinin 110.97 vs 81.85
# Tab3: çocuk HMW-Q4 1.26 (0.49-3.26) null; ΣDEHP-Q4 1.09 (0.48-2.49) null; kız-LMW-Q4 1.31 null; MEHP-Q4 0.84 null
# Tab4: erişkin LMW-Q4 1.11 (0.77-1.59) null; erkek-ΣDEHP-Q4 1.34 (0.78-2.30) null; MEHP-Q4 0.84 null; MBzP-Q4 1.09 null
# Fig1: erkek ≥60y HMW/DEHP-pozitif, <60y DÜZ-null
# Metin: "Reverse causation cannot be excluded since overweight and obese people will have more fat mass, they may store more phthalates, thus leading to higher excretion concentrations." + cross-sectional-prevents-causality + tek-spot + kreatinin-metod-farkı
```

(End of file — T424 VA-182 K5, 2026-11-06)
