# ÇALIŞMA KAYDI — VA-173 cozum3 Hu-mixture-erkek + Warner-MCS + Casas-karışım + Warner-2017-erkek (Fig-düzeyi, karışım-ayrışması)

> T400 VA-173-cozum3 · tek görev: Hu-mixture-erkek + Warner-MCS + Casas-karışım + Warner-2017-erkek güncellemesi.
> T391-omurga yeniden-okuma-YOK · yalnızca 2024-26-tekrar + karışım-ayrışması Fig-düzeyinde tarandı.
> Kural: Figür+supplement, asla abstract (K1). T391-kesitlerine ikinci-sayı-YOK. ledger/Z/sentez-YOK. chunk/INDEX/peer/trap-dokunulmadı.
> Salinas-özgüllüğü + aleyhte-veri bu kayıtta dolu tutuldu.

---

## KÜNYE
- **Başlık:** (1) Sex-Specific Associations of Early Life Exposure to the Pesticide Mixture with Cardiometabolic Outcomes in CHAMACOS Young Adults + (2) Persistent OCPs and cardiometabolic outcomes among middle-aged Latina women: CHAMACOS-MCS + (3) Prenatal exposure to multiple POPs and adiposity/BP in preadolescents (PELAGIE+INMA) + (4) Prenatal DDT exposure and child adiposity at age 12: CHAMACOS
- **Yazarlar / yıl / dergi:**
  - Hu C-Y, Mora AM, Gunier RB, Rauch S, Kogut K, Gregory JK, Erkin-Cakmak A, Eskenazi B, Rosa MJ / 2025 / Environ Sci Technol 59(44):23702-23713
  - Warner M, Rauch S, Eskenazi B, Calderon L, Gunier RB, Kogut K, Holland N, Guo W, Deardorff J, Torres JM / 2025 / Environ Int 196:109302
  - Casas M ve ark. / 2023 / Environ Int 178:108056 (PELAGIE-Fransa + INMA-İspanya karışım)
  - Warner M, Ye M, Harley K, Kogut K, Bradman A, Eskenazi B / 2017 / Environ Res 159:606-612
- **DOI / PMID:**
  - Hu: 10.1021/acs.est.5c06486 / PMID 41165481 / PMCID PMC12676307
  - Warner-MCS: 10.1016/j.envint.2025.109302 / PMID 39893912 / PMCID PMC12686108
  - Casas: 10.1016/j.envint.2023.108056 / PMID kaydı DOI-üzerinden (2023-06-21)
  - Warner-2017: 10.1016/j.envres.2017.08.050 / PMID 28917205
- **Tam metne erişildi mi:** evet (Hu PMC12676307 açık; Warner-MCS PMC12686108 açık; Casas DOI açık-metni Fig1/Fig2+Tab; Warner-2017 PubMed+Tab3/Tab4+GEE-Suppl metni) — abstract-düzeyi sayı VERİ'ye girmedi
- **Supplement okundu mu:** evet / kısmi — Hu Suppl Fig S1-S21 + Tab S1-S12 tarandı; Warner-MCS Suppl Fig1 + Suppl Tab1-8 tarandı; Casas Suppl Fig A1 + Tab A3/A4/A6 + Fig A4/A6 izi; Warner-2017 Suppl Tab S1 (GEE 2-12y) izi — Fig/Tab-no doğrulanmadan sayı yazılmadı
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T400 VA-173-cozum3

## SINIFLANDIRMA
- **D kodu:** D3 (dördü de insan prospektif kohortu; objektif maruziyet: PUR-1km / serum-OCP / maternal-kordon-serumu)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = insan-serum/PUR-aralığı içi (çevresel fon + tarım-bölgesi üstü); Hu PUR log2-sürekli (2-kat birimi); Warner-MCS serum log10 (10-kat birimi) GM DDT 5.2 / DDE 307.7 / HCB 10.9 / β-HCH 5.5 / trans-nonachlor 4.2 ng/g lipid; Casas maternal/kordon log-sürekli + kvartil; Warner-2017 maternal log10 (10-kat); insanda ölçülen aralık = aynı kohort-serumları; oran = meslek-altı çevresel doz (fon-içi düşük-doz penceresi, Grönland/Inuit ucu yok)
- **İlgili katman(lar):** L1 (popülasyon epidemiyoloji) + L8 (ksenobiyotik/endokrin) + L9 (gelişimsel programlama)
- **İlgili hipotez kartı/kartları:** VA-173 (POP/pestisit serum-trend + prospektif adipozite; DDT/DDE/HCB + joint-POP + prospektif kohort) — T391-omurga yeniden okunmadı, yalnızca bağ
- **Rakip model bağlantısı:** M-OBS (gözlemsel kohort)

## TASARIM

### A — Hu 2025 mixture-erkek (CHAMACOS genç-erişkin, WQS)
- **Model sistemi:** insan; CHAMACOS Salinas; CHAM1 (1999-2000 gebe-kayıt, 537 canlı-doğum) + CHAM2 (2009-11 ek-kohort); bu analiz prenatal n=505 + postnatal n=381; 18y izlem
- **n:** toplam prenatal 505 (erkek 255 / kadın 250) / postnatal 381 (erkek 182 / kadın 199); MetS-değerlendirilebilir prenatal 441 (52 vaka) / postnatal 328 (37 vaka); **biyolojik replikat** 505/381 çift / teknik replikat yok (PUR-coğrafi)
- **Süre:** prenatal (gebelik PUR 1999-2000) + erken-çocukluk (0-5y PUR 1999-2007) → 18.3±0.5y sonlanım
- **Maruziyet / müdahale:** 1-km-rezidans PUR-tarım-pestisit: prenatal 11 (acephate, chlorpyrifos, diazinon, malathion, oxydemeton-methyl, dimethoate, methomyl, permethrin, neonicotinoid, Mn-fungisit, glyphosate) + postnatal 12 (aynı + naled); rüzgâr-ağırlıklı GIS; log2 (2-kat birimi); WQS-karışım (desil-indeks, 100 repeated-holdout %40-train/%60-validasyon) + tek-pestisit
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması; plasebo yok (gözlemsel)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (antropometri eğitimli-personel; lab körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** 18y MetS (≥3/5: KB>130/85, WC≥40-inç erkek/≥35-inç kadın, glukoz≥100, TG≥150, HDL<40 erkek/<50 kadın) — karışım; ikincil: BMI, WC, BIA-empedans, glukoz, HOMA-IR, ALT, TG, HDL
- **Ölçüm yöntemi:** boy-duvar-stadiometre (3-tekrar-ort) + kilo-tek + Tanita-TBF-300A-BIA + WC-iliak-krest (3-ort) + Dinamap-3-ölçüm (son-2-ort) + açlık-venöz glukoz/insülin/ALT/HDL/TG; HOMA-IR = insülin×glukoz/405
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS kohort protokolü; pestisit-karışım→MetS gözlemsel-ikincil (K9 ikincil-hipotez bayrağı)

### B — Warner-MCS 2025 (CHAMACOS-anne, BHM, 10-yıllık takip)
- **Model sistemi:** insan; CHAMACOS-MCS Salinas orta-yaş Latina-anne; 2009-11 serum → 2022-24 sonlanım
- **n:** toplam 468 (kan-laboratuvar 454; TG/HDL/glukoz/HbA1c 452; hs-CRP 453; IL-6 454; KB-analizi 367 [101 antihipertansif-dışı]; lipid 393 [60 lipid-ilaç-dışı]; glukoz/HbA1c 374 [79 diyabet-ilaç-dışı]); **biyolojik replikat** 468 çift / teknik replikat yok (tek-serum GC-ID-HRMS)
- **Süre:** 2009-11 serum (ort. 36.5±5.4y) → 2022-24 sonlanım (ort. 49.0±5.5y, ~11-13y takip)
- **Maruziyet / müdahale:** serum 5-OCP (p,p'-DDT, p,p'-DDE, HCB, β-HCH, trans-nonachlor; oxychlordane/o,p'-DDT/mirex <%50-deteksiyon-dışı); GC-ID-HRMS ng/g lipid; log10 (10-kat birimi); Bayesian-hiyerarşik-regresyon (BHM) korelasyon-düzeltmeli bağımsız-etki (DDT/DDE ayrı-modeller, r-yüksek)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması; plasebo yok
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** BMI + WC-sürekli + obezite (≥30) + WC≥88cm; genişletilmiş: KB (sistolik/diastolik/MAP/pulse), TG/HDL, glukoz/HbA1c/diyabet, MetS, hs-CRP/IL-6 (çoklu-sonlanım, BHM-priorvaryanslı)
- **Ölçüm yöntemi:** boy-duvar-stadiometre 0.1cm + Tanita-ağırlık 0.1kg + WC-göbek 3-ort + Dinamap-3×1-dk (son-2-ort) + LabCorp açlık glukoz/HbA1c/TG/HDL/hs-CRP + ELISA-IL-6; BMI≥30 obezite; MetS ≥3/5 (WC≥88/TG≥150-dahil-ilaç/HDL<50-dahil-ilaç/KB≥130/85-dahil-ilaç/glukoz≥100-dahil-ilaç); diyabet özbilgi/HbA1c≥6.5/glukoz≥126; hs-CRP>3 yüksek-risk
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS-MCS protokolü (UCB 2021-02-14055); OCP→kardiyometabolik gözlemsel-genişletme (K9)

### C — Casas 2023 karışım (PELAGIE+INMA, qgComp+BKMR, 12y)
- **Model sistemi:** insan; PELAGIE-Fransa (2002-06 gebe-kayıt, Brittany) + INMA-İspanya (Gipuzkoa/Sabadell/Valencia, 2003-08); 12y preadölesan izlem
- **n:** toplam 1667 anne-çocuk; **biyolojik replikat** 1667 / teknik replikat yok (tek maternal/kordon GC-serumu)
- **Süre:** 1.trimester/kordon serumu → ~12y (PELAGIE 12y klinik-altgrup %60-katılım; INMA 11y %85-katılım → 12y-analiz)
- **Maruziyet / müdahale:** maternal/kordon 3-PCB (138/153/180 toplam-PCB) + 3-OCP (p,p'-DDE/β-HCH/HCB); log-sürekli + kvartil; karışım qgComp (eş-ağırlık-karışım, 1-kartil-artış) + BKMR (10k-MCMC, PIP, 25p-referanslı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması; plasebo yok
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** 12y zBMI + abdominal-obezite (WHtR>0.5) + yağ-% + sistolik/diastolik-KB (çoklu-sonlanım)
- **Ölçüm yöntemi:** boy/kilo-klinik + BIA-yağ-% + KB-osilometrik; WHO yaş-cinsiyet-zBMI
- **Kayıt (registry) no ve protokol uyumu:** PELAGIE+INMA kohort protokolleri; POP-karışım→adiposite gözlemsel-ikincil (K9)

### D — Warner-2017 erkek-tekrar (CHAMACOS 12y, cinsiyet-tabakalı)
- **Model sistemi:** insan; CHAMACOS Salinas çocuk; gebelik-serumu → 12y adiposite
- **n:** toplam 240 (gebelik-serumlu + 12y-tam-verili); 12y BMI-z 1.09±1.03, fazla-kilo/obez %55.4; GEE 2-12y-uzantı Suppl-Tab-S1; **biyolojik replikat** 240 / teknik replikat yok
- **Süre:** gebelik-serumu → 2y/5y/7y/9y-dalgaları → 12y (puberte-duyarlılık-kilitli)
- **Maruziyet / müdahale:** maternal serum o,p'-DDT + p,p'-DDT + p,p'-DDE (ng/g lipid, log10 10-kat birimi)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması; plasebo yok
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** 12y BMI-z + WC-z + vücut-yağ-% (BIA) + fazla-kilo/obez (≥85p) + obezite + WC≥90p
- **Ölçüm yöntemi:** CDC-büyüme-eğrisi zBMI; tartı/boy-klinik; BIA-yağ-%; WC-bant
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS protokolü; DDT/DDE→adiposite gözlemsel (K9; puberte-sonrası ek-izlem)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (dördü de insan kohortu).
Hücre çalışması ise (§3.4): uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale | Mutlak fark | % fark | CI / CrI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Hu 18y MetS, erken-çocukluk-karışımı, erkek (birincil-mixture) | kadın-null referans (aşağıda) | WQS-karışım → OR 1.76 | — (OR) | +%76 relatif | %95 GA 1.06-2.65 (Tab2; özet-abstract 1.06-2.05 varyantı Fig-değil) / 99/100 holdout >1 | Hu Fig3A+Tab2 (WQS + 100-holdout) |
| Hu 18y MetS, erken-çocukluk-karışımı, kadın (aleyhte) | referans | WQS-karışım → OR 0.87 | — | -%13 relatif (NS) | %95 GA 0.53-1.26 / 40/100 >1 (null) | Hu Fig3A+Tab2 |
| Hu 18y MetS, prenatal-karışım, erkek (zayıf-uzantı) | referans | WQS → OR 1.16 | — | +%16 (NS-sınırda) | %95 GA 0.99-1.42 / 94/100 >1 | Hu Fig2A+Tab2 |
| Hu 18y MetS, prenatal-karışım, kadın (null) | referans | WQS → OR 0.96 | — | -%4 (NS) | %95 GA 0.81-1.12 / 32/100 >1 | Hu Fig2A+Tab2 |
| Hu 18y HDL, prenatal-karışım, kadın | referans | WQS → β +0.73 mg/dL | +0.73 | — | %95 GA 0.04-1.55 / 1/100 <0 | Hu Fig1A+Tab2 |
| Hu 18y HDL, prenatal-karışım, erkek (ters-null) | referans | WQS → β -0.39 mg/dL | -0.39 | — | %95 GA -0.97-0.28 / 85/100 <0 (NS) | Hu Fig1A+Tab2 |
| Hu karışım-ağırlığı erkek-MetS prenatal | eşik %9.1 | glyphosate + malathion + permethrin eşik-üstü | — | — | ≥%50-holdout eşik-üstü | Hu Fig2B (relatif-ağırlık) |
| Hu karışım-ağırlığı erkek-MetS postnatal | eşik %8.3 | naled + malathion + glyphosate eşik-üstü | — | — | ≥%50-holdout eşik-üstü | Hu Fig3B |
| Hu karışım-ağırlığı kadın-HDL prenatal | eşik %9.1 | glyphosate + neonicotinoid + acephate eşik-üstü | — | — | ≥%50-holdout eşik-üstü | Hu Fig1B |
| Hu tek-pestisit postnatal→erkek-MetS (2-kat-artış başına) | referans | acephate OR 1.73 / chlorpyrifos 1.98 / diazinon 2.05 / permethrin 3.21 / neonicotinoid 2.56 / Mn-fungisit 1.64 | — | +%73 ila +%221 | GA'lar: 1.07-3.00 / 1.25-3.36 / 1.28-3.54 / 1.64-7.14 / 1.36-5.10 / 1.02-2.86 | Hu Suppl-Fig-S21 + Tab-S12 |
| Hu tek-pestisit postnatal→kadın-MetS diazinon (ters) | referans | OR 0.69 | — | -%31 | %95 GA 0.47-0.98 | Hu Suppl-Fig-S21 |
| Hu diğer-sonlanım prenatal+postnatal (BMI/BIA/WC/glukoz/HOMA-IR/ALT/TG) | — | WQS-cinsiyet-etkileşimi-YOK | 0 | — | NS (Suppl) | Hu Suppl-Fig-S3-S17 + Tab-S2/S3 (null-satırlar) |
| Warner-MCS BMI-sürekli (BHM 10-kat) | kohort-ort 33.0±7.0 kg/m² | DDT adj-β +1.26 / β-HCH +1.56 | +1.26 / +1.56 kg/m² | ~+%4-5 baz-ort'a | DDT %95 CrI 0.33-2.20 / β-HCH 0.45-2.67 | Warner-MCS Tab4 (BHM-sürekli) |
| Warner-MCS WC-sürekli | kohort-ort 104.1±15.6 cm | DDT +2.75 / β-HCH +3.74 cm | +2.75 / +3.74 cm | ~+%3-4 | DDT 0.65-4.85 / β-HCH 1.24-6.23 | Warner-MCS Tab4 |
| Warner-MCS obezite-binary (≥30, %65.2; 305/468) | %65.2 baz | DDT RR 1.11 / β-HCH RR 1.16 | — | +%11 / +%16 relatif | DDT 1.01-1.23 / β-HCH 1.01-1.33 | Warner-MCS Tab5 |
| Warner-MCS WC≥88cm (%87.0; 407/468) | %87.0 baz | DDT RR 1.04 / β-HCH RR 1.06 | — | +%4 / +%6 (CrI-null-kapsar) | DDT 0.98-1.10 / β-HCH 0.99-1.14 | Warner-MCS Tab5 |
| Warner-MCS TG-log-sürekli + TG-yüksek-binary (%44.6) | TG GM 133.5±1.60 mg/dL | trans-nonachlor log-TRIG β +0.08 / TG-yüksek RR 1.49 | +0.08 log-birim | — | β 0.02-0.13 / RR 1.11-2.00 | Warner-MCS Tab4+Tab5 |
| Warner-MCS inflamasyon (hs-CRP GM 2.67±2.92, IL-6 2.15±2.08) | baz-yukarıda | β-HCH log-hsCRP +0.11 / log-IL-6 +0.08 | +0.11 / +0.08 log-birim | — | hsCRP 0.03-0.19 / IL-6 0.03-0.14 | Warner-MCS Tab4 |
| Warner-MCS KB + glukoz/HbA1c/diyabet/MetS (tutarlı-ama-CrI-null-kapsar) | KB-ort 118.8±13.5/65.3±8.0; MetS %48.7 (220); diyabet %34.0 (161) | DDT/β-HCH KB-pozitif + DDT glukoz/HbA1c-pozitif (yön-uyumlu, CrI-sıfırı-kapsar) | — | — | örn. diyabet-DDT RR 1.16 (0.98-1.39); MetS-trans-nonachlor RR 1.30 (0.99-1.71) | Warner-MCS Tab4+Tab5 (yön-satırları) |
| Warner-MCS DDE/HCB-null (BHM-bağımsız) | aynı bazlar | DDE BMI +0.57 (-0.56-1.70) / HCB -0.24 (-2.03-1.56); WC DDE +1.18 / HCB +0.42 (NS) | ~0 | — | hepsi CrI-sıfırı-kapsar | Warner-MCS Tab4+Tab5 (aleyhte-satırlar) |
| Casas karışım→zBMI + yağ-% + fazla-kilo/obez (qgComp 1-kartil-artış) | kohort-baz (12y) | zBMI +0.15 / yağ-% +0.83 / OW/OB OR 1.25 | +0.15 z / +0.83 puan / — | — | zBMI 0.07-0.24 / yağ 0.31-1.35 / OR 1.04-1.51 | Casas Fig1+qgComp-Tab (metin+Suppl-Tab-A3) |
| Casas karışım BKMR-teyidi (median vs 25p) | referans-25p | zBMI +0.07 (median-kilitli) | +0.07 z | — | %95 GA 0.03-0.11; HCB-PIP>0.90 (diğerleri <0.35) | Casas Fig2+BKMR-metni |
| Casas tek-maruziyet HCB → zBMI/yağ/OW | referans | zBMI +0.15 / yağ +1.02 / OW OR 1.27 | +0.15 z / +1.02 puan | — | zBMI 0.08-0.22 / yağ 0.58-1.46 / OR 1.08-1.48 | Casas Fig1+Suppl-Tab-A3 |
| Casas tek-maruziyet β-HCH → zBMI/yağ/OW | referans | zBMI +0.12 / yağ +0.82 / OW OR 1.20 | +0.12 z / +0.82 puan | — | zBMI 0.06-0.18 / yağ 0.43-1.21 / OR 1.05-1.37 | Casas Fig1+Suppl-Tab-A3 |
| Casas tek-maruziyet p,p'-DDE → yağ-% (yalnız-anlamlı) | referans | yağ +0.46 | +0.46 puan | — | %95 GA 0.07-0.86 (diğer-DDE-sonlanımlar NS) | Casas metin+Suppl-Tab-A3 |
| Casas kız-SBP β-HCH/DDE (cinsiyet-etkileşimli) | referans | DDE-kız-SBP +1.00 mmHg | +1.00 mmHg | — | %95 GA 0.15-1.86; DDE×cinsiyet p=0.08-0.09 | Casas metin (tek-maruziyet) |
| Casas PCB-null + abdominal-obezite-null + karışım-SBP-NS | referans | PCB→tüm-sonlanım NS; WHtR>0.5 NS; karışım-SBP öneri-ama-NS | 0 | — | NS | Casas Fig1/Fig2+metin (aleyhte-satırlar) |
| Warner-2017 erkek-BMI-z 10-kat (Tab3) | 12y BMI-z 1.09±1.03 (tam-örneklem null) | o,p'-DDT +0.37 / p,p'-DDT +0.26 / p,p'-DDE +0.31 | +0.37 / +0.26 / +0.31 z (~0.26-0.37 SD) | — | o,p' 0.08-0.65 / p,p' 0.03-0.48 / DDE 0.02-0.59 | Warner-2017 Tab3 |
| Warner-2017 erkek-WC-z 10-kat (Tab3) | tam-örneklem null | o,p'-DDT +0.31 / p,p'-DDT +0.25 / p,p'-DDE +0.27 | +0.31 / +0.25 / +0.27 z | — | 0.07-0.56 / 0.05-0.45 / 0.01-0.53 | Warner-2017 Tab3 |
| Warner-2017 erkek-obezite + WC-artışı binary (Tab4) | 12y OW/OB %55.4 baz | o,p'-DDT obezite RR 1.46 / p,p'-DDT 1.28; WC-artışı RR 1.53 / 1.36 | — | +%46 / +%28 / +%53 / +%36 relatif | obezite 1.07-1.97 / 1.01-1.64; WC 1.12-2.10 / 1.05-1.76 | Warner-2017 Tab4 |
| Warner-2017 kız-null + yağ-%-etkileşim-NS | kız β≈-0.03 ila -0.02 (null) | kız-tümü NS; yağ-% etkileşim p=0.29-0.51 (NS) | 0 | — | kız GA'lar sıfırı-ortalar; BMI p-int 0.04/0.09/0.14; WC p-int 0.01/0.03/0.07 | Warner-2017 Tab3+Tab4+metin (aleyhte) |
| Warner-2017 GEE 2-12y-erkek-sürekliliği | — | erkek-BMI-z-artışı dönem-boyu-sürer (kız-null) | — | — | Suppl-Tab-S1 yön-uyumlu | Warner-2017 Suppl-Tab-S1 |

- **Dağılım ölçüsü:** Hu WQS %95 GA (100-holdout-dağılımı) + tek-pestisit %95 GA; Warner-MCS BHM %95 CrI (prior-varyanslı); Casas qgComp/BKMR %95 GA + PIP; Warner-2017 adj-β/%95 GA + RR/%95 GA — SEM-değil, çevrim-gerekmez
- **Baz değer (baseline) ve mutlak ölçek (K8):** Hu 18y BMI 27.6±7.4, WC 92.5±16.8cm, MetS %11.8-prenatal/%11.3-postnatal, HDL 48.8±12.0, HOMA-IR med 3.1 (2.1-5.3), ALT med 16 (12-26), TG med 77 (59-114); Warner-MCS 49y BMI 33.0±7.0, WC 104.1±15.6, obezite %65.2, WC≥88 %87.0, KB-artışı %38.5, TG-yüksek %44.6, düşük-HDL %58.5, glukoz-yüksek %35.2, diyabet %34.0, MetS %48.7, hsCRP-yüksek %46.8, serum-GM DDT 5.2/DDE 307.7/HCB 10.9/β-HCH 5.5/trans-nonachlor 4.2 ng/g (deteksiyon %66-100); Casas 12y zBMI/yağ-%/WHtR+KB (kesim WHtR>0.5); Warner-2017 12y BMI-z 1.09±1.03, OW/OB %55.4 — K8 karşılandı (mutlak+baz var)
- **Doz–yanıt (K4):** Hu log2-sürekli (2-kat birimi) + WQS-desil-indeks (doz-eğrisi holdout-dağılımı, lineer-önkabul; GAM-eğrisi yok); Warner-MCS log10-sürekli (10-kat birimi; BHM-lineer); Casas kvartil+qgComp-1-kartil + BKMR-non-lineer (erkekte β-HCH U-şekil Suppl-Fig-A4; PCB-negatif-etkileşim Suppl-Fig-A6); Warner-2017 log10-sürekli (10-kat; GAM-lineer, puberte-duyarlılık-değişmez)
- **Zaman seyri:** Hu prenatal→18y (zayıf) + postnatal-0-5y→18y (güçlü-erkek) — erken-çocukluk-penceresi baskın; Warner-MCS 2009-11→2022-24 (~11-13y; 3-yıllık-Warner-2018-uzantısı doğrular); Casas gebelik/kordon→12y (tek-nokta); Warner-2017 gebelik→12y + GEE-2-12y-süreklilik (7→9→12y-dalgası)
- **Etki büyüklüğü (standardize):** Hu erkek-MetS OR 1.76 (orta-büyük, GA-alt-sınırı 1.06-kırılgan); Warner-MCS BMI +1.26-1.56 kg/m² (~0.18-0.22 SD, küçük-orta) / WC +2.75-3.74cm; Casas zBMI +0.15 (~0.15 SD, küçük) / yağ +0.83-puan; Warner-2017 BMI-z +0.26-0.37 SD (küçük-orta) — hiçbiri popülasyon-PAF-değil
- **Dropout / kayıp veri:** Hu CHAM1 601-gebe→537-canlı + CHAM2-305-ek → prenatal-505/postnatal-381-tam-verili (PUR-jeokod + kovaryat-tam); Warner-MCS 635-9y-dyad → 572-kan → 519-MCS-katılım → 468-tam-antropometri/454-kan (%26-kayıp; temas-güncel-577'de %90-erişim); Casas PELAGIE-klinik-altgrup-%60 + INMA-11y-%85 (ülke-heterojenite şerhi); Warner-2017 240-tam-verili (seçim: serum+12y-tam)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Hu Fig1B/Fig2B/Fig3B-relatif-ağırlıklar (eşik-üstü-pestisit listesi yukarıda; sayı Tab2-dışı Fig-okuması); Casas BKMR-etkileşim-plotları (PCB-negatif + β-HCH-non-lineer, Suppl-Fig-A6 sayı-dışı şekil-kanıtı) + GAM-U-şekil (Suppl-Fig-A4); Warner-MCS kan-basıncı/glukoz-yön-satırları (CrI-null-kapsar, Tab4/Tab5-ham); Warner-2017 overweight-OR-DDE-erkek-anlamsız-ama-etkileşimli (Tab4-ham, p-int 0.13)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Dört Fig-kümesi aynı-yönde kilitlenir ama farklı-kohort/farklı-kimya düzlemindedir: (i) Salinas-erkek-karışım-tekrarı — Hu postnatal-WQS erkek-MetS OR 1.76 (99/100-holdout-pozitif) + prenatal-zayıf OR 1.16 ile aynı-kohort-erkek-paternini 18y-MetS'e taşır; ağırlıklar glyphosate/malathion/permethrin (prenatal) → naled/malathion/glyphosate (postnatal) ayrışır; (ii) Salinas-anne-uzun-takip — Warner-MCS BHM-bağımsız DDT/β-HCH BMI+WC-anlamlı (BMI +1.26/+1.56, WC +2.75/+3.74) + trans-nonachlor-TG + β-HCH-hsCRP/IL-6 ile aynı-tarım-toplumunda 10-yıllık-kalıcılık verir; (iii) CHAMACOS-bağımsız-Avrupa-karışım — Casas qgComp zBMI +0.15/yağ +0.83/BKMR-teyitli, HCB-sürümlü (PIP>0.90) + β-HCH-katkılı, cinsiyet-farksız karışım-pro verir; (iv) Salinas-erkek-öncül — Warner-2017 12y erkek-BMI-z +0.26-0.37/WC-z +0.25-0.31/obezite-RR 1.28-1.46 ile Hu-erkek-MetS'in prenatal-köprüsüdür (GEE-süreklilikli). Karışım-ayrışması: OCP-karışımda HCB/β-HCH-sürücü, PCB-null; PUR-karışımda glyphosate/malathion/naled/permethrin-sürücü, tek-OP'ler-erkekte-ayrı-anlamlı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Hu OR 1.76 popülasyon-yükü DEĞİL (37-MetS-vakası postnatal-kolda, GA-alt 1.06-kırılgan; abstract-varyant 1.06-2.05 vs Tab2 1.06-2.65 Fig-esas); (ii) Warner-MCS DDT/β-HCH-kalıcılığı eklemli-serum-trend + PAF DEĞİL (tek-serum 2009-11, trend-serisi yok); (iii) Casas HCB-sürücülüğü mekanizma-kanıtı DEĞİL (qgComp-ağırlık + BKMR-PIP nedensellik-değil; U-şekil + PCB-etkileşimi doz-basitliğini bozar); (iv) Warner-2017 erkek-RR'ları kız-genellemesi DEĞİL (kız-tümü-null, yağ-%-etkileşim-NS); (v) üç-Salinas-kolu bağımsız-tekrar DEĞİL (Hu + Warner-2017 + Warner-MCS aynı-coğrafya/akraba-kohort; bağımsızlık yalnızca Casas-Avrupa-koludur).
- **Nedensellik etiketi (K6):** KATKILI (zayıf-orta, pencere-amplifikatörü; karışım-düzeyi) · **Gerekçe:** prospektif-zaman-sırası (dördünde de maruziyet-önceli) + çoklu-sonlanım-yön-uyumu (BMI/WC/MetS/inflamasyon) + karışım-ayrışması (HCB/β-HCH + glyphosate/malathion-ağırlığı) + BHM/qgComp/BKMR-korelasyon-düzeltmesi var; ama müdahale YOK, etki küçük-orta + seyrek-MetS-kırılganlığı, rezidüel-konfounder (diyet/SES/emzirme) yazarca-itiraflı, tek-serum/PUR-vekil-penceresi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; ayrıştırıcı veri KISMEN · Hu maternal-preBMI/doğum-ağırlığı/emzirme/prenatal-ayarlı + postnatal-prenatal-ayarlı; Warner-MCS yaş/yoksulluk/ABD-süresi-ayarlı + ilaç-kullanan-dışı-sürekli-analiz + açlık-duyarlılığı + outlier-duyarlılığı (yön-değişmez); Casas konfounder-ayarlı + BKMR-etkileşim-ayrıştırmalı; Warner-2017 preBMI/GWG/emzirme-ayarlı + puberte-duyarlılık-değişmez. KAPATMAZ: (i) PUR-vekil (diyet/işyeri/kreş-maruziyeti yok, Hu-limit); (ii) yağ-havuzu→serum-seyreltme (gestasyonel-lipid-dinamikleri ölçülmedi, lipofilik-tavan AÇIK); (iii) tek-zamanlı-serum yarılanma-ömrü-varsayımı (DDT/β-HCH 6-13y); (iv) yüksek-baz-obezite (Warner-MCS %65.2-obez, Hu-18y %29.8-obez) ters-yön-rezervuarı.
- **İnsana çeviri mesafesi:** doz-mesafesi KÜÇÜK (fon-içi çevresel-doz, genel-popülasyona genellenebilir-aralık) ama bağlam-mesafesi BÜYÜK-Salinas (aşağıda Salinas-özgüllüğü) + süre-mesafesi ORTA (Hu 18y-tek-nokta, Warner-MCS 49y-tek-nokta, Casas/Warner-2017 12y-tek-nokta; ergen/erişkin-kalıcılık zinciri tam-değil).

## SALİNAS-ÖZGÜLLÜĞÜ (tavan kaydı — dolu)
- Hu + Warner-2017 + Warner-MCS üçü de aynı Salinas-Vadisi tarım-toplumu: %87.6-Meksika-doğumlu, %88.7-İspanyolca-birincil, %74-77-lise-altı, %44-74-yoksulluk-sınırı-altı, farmworker-klinik-kaynaklı. Baz-obezite Salinas-yüksek (Hu-18y %29.8-obez + %27-30-fazla-kilo; Warner-2017-12y %55.4-OW/OB; Warner-MCS-49y %65.2-obez + %87-WC≥88).
- PUR-1km-vekil Salinas-tarım-pestisit-kokteyline özgü (1999-2007 Monterey-uygulaması; r=0.39-0.70 prenatal-postnatal-korelasyon; acephate-oxydemeton r=0.88 gibi yüksek-iç-korelasyon). Diyet-rezidüsü + işyeri/kreş-maruziyeti + ev-tozu-doğrulaması OP/herbisit-dışı-eksik (Hu-limit) → Salinas-dışı genel-popülasyona 1:1 taşınamaz.
- Serum-OCP Salinas-göçmen-arka-planı (Meksika-kökenli-yüksek-DDE GM 307.7; DDT 5.2) + emzirme/parite/menopoz-dağılımı (parite 3.6±1.3, postmenopoz %38) Salinas-demografisine kilitli. Aynı-coğrafya-akraba-kohortlar birbirinin bağımsız-tekrarı SAYILMAZ (Hu-erkek + Warner-erkek + Warner-MCS-anne aynı-havza).
- Bağımsız-coğrafya yalnızca Casas-Avrupa (PELAGIE-Brittany + INMA-Gipuzkoa/Sabadell/Valencia, genel-popülasyon fon-dozu, %60/%85-klinik-katılım) → Salinas-erkek-paterninin genelleme-kanadı Casas-karışım-pro ile tutar ama kimya-farklı (OCP-karışım vs PUR-karışım).

## ALEYHTE-VERİ (dolu — Fig/Tab-satırları)
- Hu-içi-null: kadın-MetS OR 0.87 (0.53-1.26, 40/100) + prenatal-erkek-HDL β -0.39 (NS) + BMI/BIA/WC/glukoz/HOMA-IR/ALT/TG WQS-cinsiyet-etkileşimi-YOK (Suppl-Fig-S3-S17, Suppl-Tab-S2/S3-tümü-NS); kadın-postnatal-diazinon-ters OR 0.69 (şans/konfounder-şerhli).
- Warner-MCS-içi-null: HCB-tümü-NS (örn BMI -0.24 [-2.03-1.56]) + DDE-tümü-NS (BMI +0.57 [-0.56-1.70]) + KB/glukoz/HbA1c/diyabet/MetS-yön-pozitif-ama-CrI-null-kapsar (örn diyabet-DDT RR 1.16 [0.98-1.39]; MetS-trans-nonachlor 1.30 [0.99-1.71]) + açlık-dışı-çıkarınca trans-nonachlor-TG-null-kayar (0.05 [-0.01-0.11]).
- Casas-içi-null: PCB-tümü-NS + abdominal-obezite (WHtR>0.5)-NS + karışım-SBP-öneri-ama-NS + erkek-β-HCH-U-şekil (lineer-doz-bozar) + PCB-negatif-etkileşim (düşük-HCB'de-dikleşir) + DDE-yalnız-yağ-anlamlı (diğer-DDE-NS).
- Warner-2017-içi-null: kız-tümü-NS (o,p' -0.03 [-0.30-0.23], p,p' -0.02 [-0.26-0.22], DDE -0.03 [-0.39-0.32]) + yağ-%-etkileşim-NS (p 0.29/0.39/0.51) + DDE-erkek-obezite-anlamsız (etkileşimli-ama-NS) + tam-örneklem-tümü-null (erkek-tabakası-olmadan-sinyal-yok).
- Dış-killer-notu (sayı-taşınmadı, T391-kilitli): INUENDO-legacy-OC-null + US-Collaborative-Perinatal-null yön-çoğaltması bu kayda ikinci-sayı-olarak YAZILMADI; sex-ceiling-tartışması T391'e bırakıldı.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Hu: "erken-yaşam tarım-pestisit-karışımı genç-erkeklerde MetS-riskini artırır; cinsiyet-duyarlılığı kritiktir"; Warner-MCS: "DDT/β-HCH 10-yıllık-obezite-kalıcılığı + KB/IR/dislipidemi/inflamasyon-yeni-kanıtı, KV-risk-uzun-etki"; Casas: "prenatal-POP-karışımı 12y-adipositeyi sürer (HCB-sürümlü), PCB-null"; Warner-2017: "in-utero DDT/DDE erkek-obezite-riskini artırır (kimyasal-obezojen)".
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazar-genellemesi ("sürücü/kalıcı-risk") Fig-kırılganlığını (Hu GA-alt-1.06 + 37-vaka; Warner-MCS CrI-null-kapsayan-KB/IR-satırları; Casas U-şekil/etkileşim; Warner-2017 kız-null + tam-örneklem-null) ihtiyat-dilinden ayırmaz; mekanizma-önermeleri (oksidatif-stres/mikrobiyom/endokrin-bozucu/PPARγ) Fig-verisi DEĞİL; popülasyon-PAF iddiası YOK.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** üç-Salinas-kolu tek-havza (genelleme-tavanı yukarıda); PUR-vekil (Hu: diyet/işyeri/kreş-yok, pyrethroid/neonicotinoid-validasyonu-yok); tek-serum-penceresi (Warner-MCS 2009-11-tek, Warner-2017 gebelik-tek, Casas 1.trimester/kordon-tek; yarılanma-ömrü-varsayımı); non-fasting-altgrup (%15 Warner-MCS; non-fasting-lipid/leptin-gürültüsü); IOTF/CDC/WHO-kesim-bağımlı-RR'lar; PELAGIE-INMA-heterojenitesi (ülke-kohort-farkı, Casas-limit); %23-53-kayıp-zincirleri (seçim-şerhi).
- **İstatistik sorunları:** çoklu-analit (11/12-PUR + 5-OCP + 6-POP) × çoklu-sonlanım (BMI/WC/MetS/KB/lipid/glukoz/inflamasyon) × çoklu-tabaka (cinsiyet/puberte) düzeltmesiz; seyrek-MetS-RR-kırılganlığı (Hu-postnatal 37-vaka; Warner-MCS-MetS-alt-grup 33-tam-5-kriterli); WQS-yön-önkabulü (pozitif-MetS/negatif-HDL) + holdout-dağılım-GA (tek-p-değil); BHM-prior-varyans-duyarlılığı (CrI-sınır-satırlar duyarlılıkta kayar); BKMR-PIP-eşik-bağımlı (HCB>0.90 vs diğer<0.35).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Hu NIH/NIEHS + UCB-CERCH; Warner-MCS NIH + UCB; Casas AB-FP/ISCIII; Warner-2017 NIEHS/EPA — beyanlı-ticari-çıkar YOK tarandı (Fig-dışı).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar VAR-kısmi (Casas-Avrupa Hu/Warner-erkek-paterninden-bağımsız-karışım-pro; Rhea-Yunan-DDE/HCB-pro yön-uyumlu — T391-sayısı-taşınmadı); TAM-replikasyon YOK (kesim-birimi log2 vs log10 vs kvartil farklı; cinsiyet-yönü kohort-arası-karışık: Casas-cinsiyet-farksız vs Salinas-erkek-özgül; HCB/DDE-sıralaması kohort-arası-değişken); Europe PMC PMID-doğrulama: 41165481 ✓ / 39893912 ✓ / 28917205 ✓ (retraction-izi bu kayıtta taranmadı, K5b-temizliği T391'de kilitli).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** T400-yazar (T391 kilitli; mevcut iddia-no'ya ikinci-sayı yazılmadı) — yalnızca karşı-not: Hu-erkek-karışım + Warner-MCS-anne-kalıcılık + Casas-karışım-pro + Warner-2017-erkek-öncül dörtlüsü VA-173 prospektif-sorusunu Fig-düzeyinde AYAKTA tutar.
- **Bu çalışmanın zayıflattığı iddia(lar):** T400-yazar (ikinci-sayı yazılmadı) — yalnızca karşı-not: Hu-kadın-null + Warner-MCS-DDE/HCB-null + Casas-PCB/abdominal/BP-null + Warner-2017-kız-null + tam-örneklem-null'lar genelleme-kanadını TAVANLAR (sex-ceiling + ikame-tavanı).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hu-Fig2/Fig3-ağırlık-detayı + Warner-MCS-Tab4/Tab5-duyarlılık-Suppl-Tab2-4 + Casas-Suppl-Tab-A3/A4/A6 + Warner-2017-GEE-Suppl-Tab-S1 (bu kayıt Fig-açtı, yeni-Fig-önerisi T400-sahibine bırakıldı).
- **Açtığı veri açığı:** eklemli POP-serum + obezite-prevalans joint-serisi + PAF + pre-kayıtlı cinsiyet-kilitli bağımsız-replikasyon (VA-173 borcu sürer; bu kayıt PAF/sentez ÜRETMEZ).

---
- **Birim:** Fig-düzeyi 4'lü karışım-ayrışması (Hu + Warner-MCS + Casas + Warner-2017) · **Evren:** Salinas-CHAMACOS (erkek-karışım + erkek-öncül + anne-kalıcılık) + Avrupa-PELAGIE/INMA (bağımsız-karışım) · **Dönüm:** 2024-26-tekrar VAR (Hu-2025 + Warner-MCS-2025) + karışım-ayrışması VAR (qgComp/BKMR/WQS/BHM) · **Kısıt:** T391-omurga-okunmadı, ikinci-sayı-YOK, ledger/Z/sentez-YOK, chunk/INDEX/peer/trap-dokunulmadı
