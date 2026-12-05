# VA-161 K5 — H4R-hedef-null-karşıtı + dermatit/artrit-endikasyonu + sistemik-doz-tavanı (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T445 VA-161 K5):** Tek görev — H4R-hedef-null-karşıtı (adipozit-H4R-YOK + H4-RKCT-YOK + sistemik-doz-tavanı) Figür düzeyinde tara, kayıt yaz.
> **Kurallar:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1/Fig 5/6-caption/Methods-eşik (PMC9913134 fullTextXML) + ClinicalTrials.gov API v2 JSON (registry + posted results) + Europe PMC REST sayaç/metadata düzeyindendir. Europe PMC `abstractText` alanları veri olarak KULLANILMADI (yalnızca hitCount/inPMC/inEPMC/isOpenAccess/hasSuppl/PMCID metadata okundu).
> ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu adversarial-null kayıt tezi DESTEKLEMEZ; teze karşı en güçlü Fig/registry-düzeyi adayları tarar ve üçünün de tezi yıkmadığını Fig/registry sayıyla gösterir. En güçlü Fig-düzeyi null + endikasyon-ayrıştırması: insan SC-adipoz GPCR-repertuvarı (açık erişim, Tablo 1 + Fig 5/6 + Methods-eşik) + dermatit/artrit/astım RKCT-registry havuzu (n=62 + 272 + 0 + 88 + 166 + 293) + sistemik-doz-tavanı (10–300 mg WITHDRAWN/TERMINATED + 3–50 mg doz-yanıtsızlık). Zhao 2019 / Werfel 2019 / Thurmond 2016 / Kollmeier 2018 / Frankel 2018 tam-metinsizdir (Fig-borcu, V4) — abstract sayıları bilerek ALINMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab/registry-sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Table 1 + §Results-metin + registry JSON + sayaçlar; abstracttan sayı alınmadı).
> **Aleyhte-veri notu (burası lehte):** Bu K5 adversarial kayıtta aleyhte-avı tezi yıkmak için kuruldu; VERİ doludur ve üç kol da null-yönündedir — yani aleyhte-iddia (H4 sürücüdür) bu örneklemde TUTULMADI, lehte-hüküm (H4 modülatör/null) korundu (hüküm bu-kayıt-içidir, deftere taşınmadı).

---

## ARAMA KÜNYESİ (T445 VA-161 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC fullTextXML + ClinicalTrials.gov API v2, 2019–2026
- **S_K5a (adipozit-H4R-YOK avı):** `EXT_ID:36766718` → **hitCount=1** (2026-11-06, `inPMC=Y`, `inEPMC=Y`, PMCID PMC9913134, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=Y`); `PMC9913134/fullTextXML` OKUNDU (bu tur; Table 1 + §Results-metin 3.1–3.3 + Fig 5/6-caption + Methods-eşik §2.4/§2.6; sayıların tamamı buradan). Supplement-zip (`cells-12-00377-s001.zip`, Table S1) AÇILMADI — borç olarak not edildi, sayı taşınmadı.
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36766718&format=json&resultType=core`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9913134/fullTextXML`
- **S_K5b (H4-RKCT-YOK + dermatit/artrit-endikasyon avı):** `TITLE_ABS:toreforant AND TITLE_ABS:(weight OR BMI OR obesity)` → **hitCount=0** (2026-11-06); `TITLE_ABS:JNJ-39758979 AND TITLE_ABS:(weight OR BMI OR obesity)` → **hitCount=0**; `TITLE_ABS:ZPL-389 AND TITLE_ABS:(weight OR BMI OR obesity)` → **hitCount=0**; `TITLE_ABS:("H4 receptor" OR "histamine H4") AND TITLE_ABS:(obesity OR "body weight") AND TITLE_ABS:(randomized OR trial)` → **hitCount=1** (tek isabet PMID 8510708 inhaled-heparin egzersiz-astımı, H4-ligand DEĞİL → dedicated H4 × obezite RKCT 0/1).
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:toreforant%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)&format=json&resultType=core`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:JNJ-39758979%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)&format=json&resultType=core`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:ZPL-389%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)&format=json&resultType=core`
- **S_K5c (sistemik-doz-tavanı avı):** ClinicalTrials.gov API v2 JSON OKUNDU (bu tur): NCT02295865 (psoriasis) + NCT01679951 (RA IIb) + NCT01480388 (JNJ RA WITHDRAWN) + NCT01497119 (JNJ AD TERMINATED) + NCT01823016 (astım) + NCT03517566 (ZEST posted results). `hasResults`: ZEST true (posted), diğer-beşi false (kilo-posting YOK).
  - Tekrar-üretim: `https://clinicaltrials.gov/api/v2/studies/NCT02295865` · `.../NCT01679951` · `.../NCT01480388` · `.../NCT01497119` · `.../NCT01823016` · `.../NCT03517566`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:31550180 → 1 (`inPMC=N`, `inEPMC=N`, kapalı-erişim → Fig-borcu) · EXT_ID:30414855 → 1 (`inPMC=N`, `inEPMC=N`, kapalı → Fig-borcu) · EXT_ID:8510708 → 1 (heparin-astım, H4-dışı yanlış-pozitif)
- **Tam-metin erişimi:** `PMC9913134/fullTextXML` OKUNDU (bu tur) · Zhao/Werfel/Thurmond/Kollmeier/Frankel/Boyle kapalı-erişim (`inPMC=N`) → Fig-borcu, abstract-sayısı ALINMADI · Geri-çekilme: EXT_ID:36766718 + 31550180 + 30414855 kayıtlarında retraction bayrağı yok (core metadata düzeyi; tam retraction-DB taraması değil)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Profiling of G-Protein Coupled Receptors in Adipose Tissue and Differentiating Adipocytes Offers a Translational Resource for Obesity/Metabolic Research.
- **Yazarlar / yıl / dergi:** Al Mahri S, Okla M, Rashid M, Malik SS, Iqbal J, Al Ibrahim M, Dairi G, Mahmood A, Muthurangan M, Yaqinuddin A, Mohammad S / 2023 / Cells 12(3):377
- **DOI / PMID:** 10.3390/cells12030377 / 36766718 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC9913134, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=Y`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin XML; Table 1 + §Results-metin 3.1/3.2/3.3 + Fig 5/6/7-caption + Methods §2.4/§2.6 okundu; abstract-sayıları veri olarak kullanılmadı)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=Y` ama `cells-12-00377-s001.zip` / Table S1 bu turda açılmadı — borç)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T445 VA-161 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D4 (insan + fare doku-ekspresyon profili + registry-varlık taraması; randomizasyon yok, körleme yok, kilo-birincil kontrol kolu yok — kilo için nedensel tasarım değil, H4R-hedef-null-köprüsü)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = registry-havuzunda toreforant 3/10/30/60 mg QD + JNJ-39758979 100/300 mg QD (planlanan 10–300 mg) + ZPL-389 3/10/30/50 mg QD (POC 30 mg); insanda ölçülen aralık = aynı klinik dermatit/artrit/astım faz-2 dozları (etiket-dışı, deneysel) ; oran ≈ 1 kat (klinik-deneysel doz, klinik-popülasyon — obezite-maruziyeti DEĞİL)
- **İlgili katman(lar):** L-doku-ekspresyon (adipoz GPCR-repertuvarı) + L-klinik-güvenlilik (dermatit/artrit/astım faz-2 RKCT havuzu)
- **İlgili hipotez kartı/kartları:** H37 (H4-ligandı × vücut-ağırlığı ekseni; bu kayıt H37'ye veri eklemez — yalnızca "H4-hedef-null + endikasyon-ayrışması + doz-tavanı" girdi-satırı olarak bağlanabilir; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı; aday: dermatoloji/romatoloji/astım endikasyon-konfounder modeli — H4 programları obezite-dışıdır)

## TASARIM

- **Model sistemi:** (i) fare inguinal SC-WAT + interskapular BAT (C57BL/6 erkek, 10-hafta, n=5 fare, havuzlanmış RNA, 22–24 °C, %45 nem, 12sa aydınlık/karanlık) + 3T3-L1 pre/adiposit (Gün 0/2/7) — TaqMan Array Mouse GPCR Panel (352 non-vizüel GPCR, 15 housekeeping: Actb/B2m/Gapdh/Gusb/Hmbs/Hprt1/Ipo8/Pgk1/Polr2a/Ppia/Rplp2/Tbp/Tfrc/Ubc/Ywhaz); (ii) insan SC-adipoz RNA-seq re-analizi GSE152991 (MHL n=11 BMI 18,5–24,9 + MHO n=15 BMI 30–49,9 + MUO n=20 BMI 30–49,9; Fig 6-captionda sağlıklı-obez N=14 yazımı — 1-kayıt fark not edildi) + fare adiposit GSE142187 (normal-chow vs 20-hafta HFD); (iii) insan faz-2 RKCT-registry havuzu (paralel-grup, çift-kör, plasebo-kontrollü; aşağıda n/süre/doz)
- **n:** ekspresyon: fare-depo havuzu 5 fare (2 bağımsız tekrar ortalaması) + 3T3-L1 3 bağımsız tekrar + insan GSE152991 toplam 45 (11 + 15 + 20; Fig 6'da 11 + 14 + 20) ; registry: psoriasis 62 + RA-IIb 272 + JNJ-RA 0 (WITHDRAWN) + JNJ-AD 88 + astım 166 + ZEST 293 randomize / 291 tedavi-alan (72/37/36/73/73) ; **biyolojik replikat** fare-havuzu 2 tekrar / hücre 3 tekrar / insan 11–20 birey-grup / registry-hasta-düzeyi ; teknik replikat TaqMan-orta
- **Süre:** ekspresyon tek-kesit (fare 10-hafta + hücre Gün 0/2/7 + insan kesitsel) ; registry: psoriasis 12 hf + 4 hf izlem + JNJ-AD 6 hf + 4 hf izlem + RA-IIb 24 hf + 4 hf izlem + astım 24 hf + 4 hf izlem + ZEST 16 hf + 4 hf izlem
- **Maruziyet / müdahale:** ekspresyonda ilaç YOK (gözlemsel repertuvar) ; registry: toreforant 3/30/60 mg QD (psoriasis) + 3/10/30 mg QD (RA-IIb) + 30 mg QD (astım) + JNJ 100/300 mg QD 6 hf (AD; planlanan RA 10/30/100/300 mg) + ZPL 30 mg QD 8 hf (POC) + 3/10/30/50 mg QD 16 hf (ZEST); MTX-zemini (RA), İKS-zemini (astım), TCS/TCI-kurtarma (AD) — kilo-analizinde ayarlanmadı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ekspresyon: WAT-vs-BAT + Gün0-vs-Gün2/7 + MHL-vs-MHO/MUO + chow-vs-HFD (ilaç-kontrolü YOK) ; registry: plasebo-kontrollü paralel-kol (her çalışmada plasebo kolu var; kilo için antropometrik-kontrol YOKTUR)
- **Randomizasyon:** ekspresyon yok · registry var (1:1:1:1 / 2:1 / 3:1) · **Körleme:** ekspresyon yok / registry katılımcı + uygulayıcı çift-kör (kantitatif-IF körlemesi kilo için YOK — kilo-TEAE MedDRA-kodlamalı)
- **Birincil sonlanım (önceden belirlenmiş):** ekspresyon: GPCR-repertuvar tespiti (eşik-üstü/izi/absent) ; registry: PASI75 (psoriasis W12) / DAS28-CRP (RA W12) / preBD-FEV1-%öngörülen (astım W16) / IGA-yanıt (ZEST W16) / EASI (JNJ-AD) — kilo BİRİNCİL DEĞİL (JNJ-AD'de boy+kilo yalnızca vital-güvenlilik fizik-muayenesi)
- **Ölçüm yöntemi:** TaqMan qPCR (Ct-eşik: <30 eksprese / 30–33 iz / >33 absent; rölatif %: >%0,1 eksprese / %0,01–0,1 iz / <%0,01 absent) + CPM-normalize RNA-seq (GREIN; FDR-Benjamini-Hochberg Padj<0,05) + registry: IGA/EASI/PASI/DAS28/FEV1 + AE MedDRA v23.0 (%5 eşik) + vital/fizik (boy+kilo)
- **Kayıt (registry) no ve protokol uyumu:** NCT02295865 (COMPLETED 2016-03-11) + NCT01679951 (TERMINATED) + NCT01480388 (WITHDRAWN) + NCT01497119 (TERMINATED) + NCT01823016 (COMPLETED) + NCT03517566 (posted results; hasResults=true) — API v2'de doğrulandı, 2026-11-06 · (K9 — sonlanım kayması var mı?) birinciller registry ile uyumlu görünmektedir; outcome-switching denetimi bu tek-kayıtta hükme bağlanamaz

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil — GSE142187 regular-chow vs HFD; diyet-kompozisyonu bu kayda çıkarılmadı)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş (bu kayda çıkarılmadı)
- [ ] Sükroz/nişasta eşlenmiş (belirtilmedi)
- [ ] Termonötralite belirtilmiş (___ °C — barındırma 22–24 °C; termonötral DEĞİL)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş (12sa aydınlık/karanlık var; besleme-zamanı yok)
- [ ] Barındırma (tekli/çoklu) belirtilmiş (belirtilmedi)
- [ ] Her iki cinsiyet (hayır — erkek fare)

Hücre çalışması ise (§3.4):
- [x] Besiyemi glukozu Advanced-DMEM (mM bu kayda çıkarılmadı) · insülin 1 µM (farklılaşma-kokteyli + post-farklılaşma)
- [x] Serum tipi/konsantrasyonu %10 FBS
- [ ] O₂ gerilimi ___ % (belirtilmedi)
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı (bu kayıt ilaç-içermez; kokteyl: 0,25 µM deksametazon + 0,5 mM IBMX + 3 µM rosiglitazon + 1 µM insülin)
- [x] Hücre hattı + pasaj no 3T3-L1 (ATCC; pasaj-no bu kayda çıkarılmadı)
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil — bu kayıtta Oil Red O + adipojenik-marker mRNA/protein validasyonu Fig S1–S3; H4-fonksiyonel lipoliz/UCP1 YOKTUR)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Table/Results-caption/Methods-eşik + ClinicalTrials.gov JSON + Europe PMC sayaç/metadata; abstracttan sayı YOK*

### V1. Adipozit-H4R-YOK Fig-düzeyi (Al Mahri 2023 — fullTextXML Table 1 + §Results-metin + Fig 5/6-caption + Methods-eşik)

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Panel-büyüklüğü + eşik (K4-yerine) | — | 352 non-vizüel GPCR (TaqMan Array) + 356 non-vizüel (RNA-seq re-analiz) + 15 housekeeping; eşik: >%0,1 eksprese (Ct<30) / %0,01–0,1 iz (Ct 30–33) / <%0,01 absent (Ct>33) | — | — | — | Methods §2.4 + §2.6 |
| Fare WAT-repertuvarı (Fig 1A) | — | 292 saptanan (267 eşik-üstü + 25 iz + 60 absent) | — | — | — | Fig 1A-caption + §3.1-metin |
| Fare BAT-repertuvarı (Fig 1B) | — | 271 saptanan (196 eşik-üstü + 75 iz + 81 absent) | — | — | — | Fig 1B-caption + §3.1-metin |
| ★ **Hrh4 depo-kısıtlılığı (Tablo 1)** | BAT: absent (Only-in-WAT listesinde; BAT-sütununda YOK) | WAT: saptanan (Only-in-WAT 28-gen listesinde: Mrgprb3/Mrgpra1/Ffar3/Mrgpra3/Gpr12/Ltb4r2/Gpr119/Npy2r/Gpr6/Tacr1/Npy5r/Npbwr1/Oxgr1/Rgr/Grm4/Gpr83/**Hrh4**/Hcrtr2/Ptgdr/Gpr139/Glp2r/Npsr1/Cckar/Tacr3/Glp1r/Galr3/Grm6/Nmur1) | BAT-vs-WAT: BAT-absent / WAT-mevcut (depo-kısıtlı) | — | — | Tablo 1 |
| BAT-only listesi (karşı-çapa) | — | 7 gen: Lpar1/Tacr2/Adgrf3/Nmbr/Adgrb3/Mchr1/Drd2 (Hrh4 BU LİSTEDE YOK) | — | — | — | Tablo 1 |
| 3T3-L1 Gün0 / Gün2 / Gün7 (Fig 3A) | Gün0: 250 saptanan (214 üst + 36 iz + 102 absent) | Gün2: 234 (111 üst + 123 iz + 118 absent); Gün7: 231 (132 üst + 99 iz + 121 absent) | — | — | — | Fig 3A-caption + §3.2-metin |
| İnsan SC-adipoz repertuvarı (Fig 5A) | — | sağlıklı-insan 257 saptanan (172 üst + 85 iz + 99 absent); N=11 MHL (BMI 18,5–24,9) | — | — | — | Fig 5A-caption + §3.2-sonu-metin |
| ★ **İnsan-en-bol 9 (Fig 5B; HRH4 YOK)** | — | FZD4 / ADGRF5 / ADGRL2 / ADGRL4 / ADGRA2 / PTGER3 / CALCRL / NPY1R / LGR4 (HRH4 listede YOK) | — | — | — | Fig 5B-caption + §-metin |
| ★ **Obezitede-en-yukarı 7 (Fig 6; HRH4 YOK)** | MHL N=11 vs MHO N=14-15 vs MUO N=20 | CCR5 / C3AR1 / CCR1 / GPR183 / FPR3 / GPR132 / ADGRG4 (HRH4 listede YOK; FDR Padj<0,05) | — | — | — | Fig 6-caption + §-metin |
| ★ **Obezitede-en-aşağı 10 (Fig 6; HRH4 YOK)** | aynı | CALCRL / PROKR1 / GPR146 / LGR4 / ADGRL2 / ADGRB3 / GIPR / AGTR1 / AVPR1A / ADRB3 (HRH4 listede YOK) | — | — | — | Fig 6-caption + §-metin |
| Fare-HFD adiposit (Fig 7A) | chow (20-hf) | HFD (20-hf): profil olgun-3T3-L1'e benzer; çoğunluk-obezite-yönü insanla uyumlu; detay Table S1 (AÇILMADI — sayı taşınmadı) | — | — | — | Fig 7A-caption + §3.3-metin |

- **Dağılım ölçüsü:** Mean ± SEM (fare/hücre qPCR; SD'ye ÇEVRİLMEDİ) + CPM-normalize RNA-seq (GREIN) + FDR-Padj ← *SEM ise SD'ye çevir: SD = SEM × √n — bu kayıtta çeviri yapılmadı, orijinal ölçü aynen kodlandı*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) GPCR-mRNA rölatif-% + Ct-eşik + CPM-normalize-sayım (mutlak-kopya YOK); kilo/BMI-bazı bu V'de YOK (V2/V3 registry-bazı aşağıda) → H4R-hedef-hükmü ekspresyon-yokluğu + doz-tavanı köprüsüyle kurulur, tek-V'de kurulamaz
- **Doz–yanıt (K4):** YOKTUR (ekspresyon-ilaçsızdır; doz-eğrisi V3 registry-dozlarında)
- **Zaman seyri:** Gün0→2→7 farklılaşma-volkanı (Fig 4A; Hrh4 volkan-listesinde YOK) + insan kesitsel (MHL/MHO/MUO) + fare 20-hf HFD
- **Etki büyüklüğü (standardize):** hesaplanmadı (repertuvar-sayımı; HRH4-yokluğu etki-büyüklüğü DEĞİLDİR)
- **Dropout / kayıp veri:** fare-havuzu 5 fare (2 tekrar ortalaması) + hücre 3 tekrar + insan 45 (Fig 6'da 11+14+20=45; Methods MHO n=15 vs Fig N=14 → 1-kayıt fark not edildi); ITT/per-protocol uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1C Venn (WAT/BAT örtüşme) + Fig 2A-D en-bol-10 + Fig 3C Gün0/2/7 en-bol-10 (Hrh4/HRH4 hiçbir en-bol-10'da YOK) + Fig 4B-C en-aşağı/yukarı-10 (Hrh4 YOK) + Table S1 (supplement-zip AÇILMADI)

### V2. H4-RKCT-YOK + dermatit/artrit-endikasyonu meta/registry-düzeyi (Europe PMC sayaç + ClinicalTrials.gov API v2 JSON)

| Geçiş / Çalışma (n / doz / süre) | Kilo/BMI-satırı Fig/Tab düzeyi | Baz değer K8 | Kilo-deltası (mutlak) | CI/p | Kaynak |
|---|---|---|---|---|---|
| ★ **S-toreforant×kilo meta-sayaç** | hitCount=**0** (dedicated toreforant kilo-RKCT 0) | — | — | — | Europe PMC REST `TITLE_ABS:toreforant AND TITLE_ABS:(weight OR BMI OR obesity)` (2026-11-06) |
| ★ **S-JNJ×kilo meta-sayaç** | hitCount=**0** | — | — | — | Aynı `TITLE_ABS:JNJ-39758979 AND TITLE_ABS:(weight OR BMI OR obesity)` (2026-11-06) |
| ★ **S-ZPL×kilo meta-sayaç** | hitCount=**0** | — | — | — | Aynı `TITLE_ABS:ZPL-389 AND TITLE_ABS:(weight OR BMI OR obesity)` (2026-11-06) |
| ★ **S-H4×obezite×trial meta-sayaç** | hitCount=**1**, tek isabet PMID 8510708 inhaled-heparin egzersiz-astımı (H4-ligand DEĞİL) → dedicated H4 × obezite RKCT **0/1** | — | — | — | `TITLE_ABS:("H4 receptor" OR "histamine H4") AND TITLE_ABS:(obesity OR "body weight") AND TITLE_ABS:(randomized OR trial)` (2026-11-06) |
| Psoriasis NCT02295865 (n=62 ACTUAL; 3/30/60 mg QD; 12 hf + 4 hf izlem) | Birincil: PASI75 W12 (ağırlık-birincil DEĞİL); kilo-deltası registry'de YOK (`hasResults=false`) | Yok (kilo-bazı registry'de yayımlanmadı) | Bildirilmedi | Kilo için yok | API v2 JSON `overallStatus=COMPLETED`, `primaryCompletion=2016-03-11`, `outcomesModule.primaryOutcomes[0].measure=PASI75` |
| RA-IIb NCT01679951 (n=272 ACTUAL; plasebo vs 3/10/30 mg QD; 24 hf + 4 hf izlem) | Birincil: DAS28-CRP W12 (ağırlık-birincil DEĞİL); `whyStopped="lack of efficacy"`; `overallStatus=TERMINATED`; kilo-deltası YOK | Yok | Bildirilmedi | Kilo için yok | API v2 JSON (2026-11-06) |
| JNJ-RA NCT01480388 (n=0 ACTUAL; planlanan 10/30/100/300 mg QD 48 hf) | Birincil: DAS28-CRP W12 (ağırlık-birincil DEĞİL); `overallStatus=WITHDRAWN`; `whyStopped="2 cases of agranulocytosis in a different clinical trial"`; hasta alınmadan çekildi | Yok (sıfır-hasta) | Bildirilmedi (sıfır-maruziyet) | — | API v2 JSON (2026-11-06) |
| JNJ-AD NCT01497119 (n=88 ACTUAL; 100/300 mg QD; 6 hf + 4 hf izlem) | Birincil: güvenlilik + EASI (ağırlık-birincil DEĞİL); fizik-muayene "height and body weight" vital-güvenlilik olarak kayıtlı AMA sonuç-posting YOK (`hasResults=false`); `overallStatus=TERMINATED`; `whyStopped="2 cases of agranulocytosis"` | Yok (izlem-kilosu posting-değil) | Bildirilmedi | Kilo için yok | API v2 JSON `outcomesModule.primaryOutcomes` + `statusModule` (2026-11-06) |
| Astım NCT01823016 (n=166 ACTUAL; 30 mg QD; 24 hf + 4 hf izlem) | Birincil: preBD-FEV1-%öngörülen W16 (ağırlık-birincil DEĞİL); sekonder ACQ/postBD-FEV1/günlük-semptom/kurtarıcı-puf; dışlama BMI≥40; `overallStatus=COMPLETED`; `hasResults=false` | Yok | Bildirilmedi | Kilo için yok | API v2 JSON (2026-11-06) |
| ★ **ZEST NCT03517566 posted-results (n=293 randomize / 291 tedavi-alan: 72/37/36/73/73; 3/10/30/50 mg QD; 16 hf + 4 hf izlem)** | Birincil IGA-yanıtı W16 (ağırlık-birincil DEĞİL) + AE eşiği %5 (aşağıda) | Yaş 35,0 SD 11,87 + Cinsiyet K 125 / E 166 (kilo/BMI-bazı sonuç-tablosunda YOK) | Kilo-deltası YOK (ağırlık-sonlanımı tanımlı değil) | Kilo için yok (etkinlik CI/p yalnızca bağlam için aşağıda) | API v2 JSON `resultsSection` (2026-11-06; `hasResults=true`) |

- **Dağılım ölçüsü (SD/SEM/IQR):** Kilo için hiçbir registry'de yayımlanmadı (ZEST yaş SD 11,87 yalnızca bağlam içindir; SEM-çevirisi yapılmadı)
- **Doz–yanıt (K4):** Kilo için kurulamadı (etkinlikte de doz-yanıt YOK — V3'te)
- **Zaman seyri:** Kilo için yok
- **Dropout/ITT:** ZEST NOT-COMPLETED 32/21/15/34/32 = **134/293 (%45,7)**; sponsor-sonlandırma 11/5/6/14/12 = **48/293**; AE-bırakma 7/3/2/11/12; etkinlik-yokluğu-bırakma 3/2/1/1/4 (kilo-satırına bağlanmadı)
- **Figürden-okunan ek veriler:** ZEST `adverseEventsModule` (`frequencyThreshold=5`, `timeFrame=20 hf`): diğer-olay terimleri diyare/nazofarenjit/ÜSYE/baş-ağrısı/baş-dönmesi/uykusuzluk/astım/atopik-dermatit/influenza-benzeri/rinit (kilo/artmış-kilo/BMI/obezite PT'si LİSTEDE YOK); ciddi-olaylar GI-enfeksiyon/herpes-dermatit/peritonit/pnömoni/miskarriage-riski/atopik-dermatit (kilo-PT YOK); ölüm 0/291

### V3. Sistemik-doz-tavanı Fig/registry-düzeyi (aynı JSON + ZEST posted-etkinlik; abstract-sayısı YOK)

| Karşılaştırma | Sayı (registry/Fig düzeyi) | Kaynak |
|---|---|---|
| Toreforant test-üst-sınırı | Psoriasis 60 mg + RA-IIb 30 mg + astım 30 mg QD (24 hfe kadar); RA-IIb `TERMINATED lack of efficacy` (n=272) | NCT02295865 + NCT01679951 + NCT01823016 JSON |
| JNJ test-üst-sınırı | AD 300 mg QD 6 hf → `TERMINATED 2 agranulocytosis` (n=88); RA 10–300 mg planı → `WITHDRAWN` aynı-gerekçe (n=0, sıfır-maruziyet) | NCT01497119 + NCT01480388 JSON |
| ZPL test-üst-sınırı | POC 30 mg QD 8 hf → ZEST 3/10/30/50 mg QD 16 hf → sponsor-sonlandırma 48/293 + etkinlik-yokluğu-sonlandırma; geliştirme durduruldu (registry-durumu + posted-sonuç) | NCT03517566 JSON `resultsSection` |
| ★ **ZEST birincil IGA W16 (doz-yanıtsızlık)** | Plasebo %1,9 (−1,6–5,3) / 3 mg %3,3 (−4,3–10,9) / 10 mg %7,2 (−2,3–16,8) / 30 mg %0,8 (−2,0–3,7) / 50 mg %6,9 (0,6–13,2) — monotonik DEĞİL, en-yüksek-doz en-iyi DEĞİL | `outcomeMeasuresModule.PRIMARY` (LS-model, %95 CI) |
| ★ **ZEST sekonder EASI-%değişim W16 (plasebo-en-iyi)** | Plasebo −%55,0 (−66,9–−43,1) / 3 mg −%49,4 / 10 mg −%50,7 / 30 mg −%46,2 / 50 mg −%52,7 — plasebo tüm-dozlardan İYİ | `outcomeMeasuresModule.SECONDARY` (LS-mean, %95 CI) |
| ZEST zaman-eğrisi (W2→16) | EASI50 W16: %16,8 / %14,4 / %22,7 / %12,1 / %12,7; EASI75 W16: %9,7 / %7,1 / %12,9 / %3,1 / %9,3 — doz-sıralaması tutarsız | `outcomeMeasuresModule` W2/4/6/8/12/16 satırları |
| Sistemik-maruziyet tavanı-hükmü | Test-edilen-en-yüksek sistemik dozlar (300 mg JNJ / 60 mg toreforant / 50 mg ZPL) güvenlik (agranülositoz) veya etkinlik-yokluğu tavanına ÇARPTI; obezite-doz-aralığı hiç-açılmadı | V2+V3 registry-birlikteliği (yorum VERİDEN ÇIKARDIĞIMIZ'dadır) |

- **Dağılım ölçüsü:** IGA/EASI %95 CI (yukarıda); kilo-dağılımı YOK
- **Baz değer (K8):** kilo/BMI-bazı ZEST-sonuç-tablosunda YOK (yaş/cinsiyet bazı yukarıda yalnızca bağlam içindir) → mutlak-kg-farkı kurulamaz
- **Doz–yanıt (K4):** etkinlikte monotonik DEĞİL (IGA 1,9→3,3→7,2→0,8→6,9; EASI plasebo-en-iyi) → kilo-doz-eğrisi kurulamaz; tavan-hükmü "daha-yüksek-sistemik-doz denenemez/denenmedi" formundadır
- **Zaman seyri:** 16-hf + 4-hf izlem (kilo-özel eğri YOK)
- **Etki büyüklüğü (standardize):** hesaplanmadı (plasebo-kontrollü kilo-antropometrisi YOK)
- **Dropout / kayıp veri:** yukarıda V2'de (134/293 bırakma; ITT=FAS 72/37/36/73/73; AE-bırakma dozla-artar: 7/3/2/11/12)

### V4. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Zhao 2019 (PMID 31550180 / DOI 10.1152/ajpendo.00131.2019): `EXT_ID` hitCount=1, `inPMC=N`, `inEPMC=N`, kapalı-erişim; fare-scWAT knockdown + lokal-4MH + C3H10T1/2 mekanizması Fig-borcudur (UCP1/O2/gliserol/n/grup/doz Fig'leri görülmedi) — abstract UCP1/O2/EASI-benzeri sayıları bu kayda ALINMADI.
- Werfel 2019 POC (PMID 30414855): `inPMC=N`, `isOpenAccess=N`, kapalı; n=65×30 mg + 33 plasebo 8-hf EASI/SCORAD/kaşıntı Fig-borcudur — abstract −%50/−%27, −5,1, p=0,01 benzeri sayılar ALINMADI (yerine ZEST posted-registry kullanıldı).
- Thurmond 2016 RA-IIa/IIb (PMID 27422891) + Boyle 2019 biyobelirteç (21 randomize, 16/5; PMID 30739130, `inPMC=N`) + Kollmeier 2018 astım (PMID 30102965, `inPMC=N`) + Frankel 2018 psoriasis (PMID 30124726, `inPMC=N`) + Murata 2015 JNJ-AD (PMID 25491792) + Kollmeier 2014 pruritus (PMID 24817035): AE-Tablo kilo-PT satırları tam-metinsiz doğrulanamaz — abstract "iyi-tolere / vital-değişim-yok" cümleleri veri DEĞİLDİR, ALINMADI.
- Supplement-borcu: Al Mahri Table S1 (HFD-vs-insan uyum-detayı) zip-AÇILMADI; HPA/GTEx-transkript tam-tablo madenciliği yapılmadı (ICTRP/EU-CTIS taranmadı — veri-açığı).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V1) İnsan SC-adipoz GPCR-repertuvarında (257 saptanan; 172 üst + 85 iz + 99 absent) HRH4 ne en-bol-9'da (FZD4/ADGRF5/ADGRL2/ADGRL4/ADGRA2/PTGER3/CALCRL/NPY1R/LGR4), ne obezitede-en-yukarı-7'de (CCR5/C3AR1/CCR1/GPR183/FPR3/GPR132/ADGRG4), ne en-aşağı-10'da (CALCRL/PROKR1/GPR146/LGR4/ADGRL2/ADGRB3/GIPR/AGTR1/AVPR1A/ADRB3) vardır; farede Hrh4 BAT-absent/WAT-kısıtlıdır (Tablo 1). Yani H4R adipoz-hedef olarak ya absent/iz-sınıfında ya da obezite-modülasyon-dışıdır — fonksiyonel-sürücülük için ekspresyon-tabanı YOKTUR.
  - (V2) 2026-11-06 Europe PMC TITLE_ABS kesişimlerinde toreforant/JNJ/ZPL × kilo hitCount=0/0/0; H4 × obezite × trial 1-isabeti H4-dışıdır (heparin-astım) → dedicated H4 × obezite/ağırlık-birincil RKCT kayıt-düzeyinde 0'dır. Mevcut 6-çalışma havuzunda (62 + 272 + 0 + 88 + 166 + 293) hiçbir birincil ağırlık-birincil DEĞİLDİR (PASI75/DAS28/FEV1/IGA/EASI/güvenlilik); kilo-deltası (mutlak + CI/p) hiçbir registry-posting'de YOKTUR; ZEST ≥%5-AE + SAE listelerinde kilo-PT YOKTUR.
  - (V3) Test-edilen-en-yüksek sistemik dozlar tavana çarpmıştır: JNJ 300 mg → 2 agranülositoz → TERMINATED + RA-kolu WITHDRAWN (n=0); toreforant RA-IIb → TERMINATED lack-of-efficacy (n=272); ZEST 3→50 mg → monotonik-olmayan IGA (1,9/3,3/7,2/0,8/6,9) + plasebo-en-iyi EASI (−55,0 vs −49,4/−50,7/−46,2/−52,7) + %45,7 bırakma + sponsor-sonlandırma 48/293. Yani obezite-için-sistemik-doz-penceresi hiç-açılmadan kapanmıştır.
  - Üç adversarial kol birlikte: (i) adipozit-H4R ekspresyon-tabanı YOK, (ii) H4-RKCT kilo-kanıtı YOK, (iii) sistemik-doz-tavanı AŞILAMAZ formdadır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - HRH4'ün top-10-dışı-olması "adipositte H4R sıfırdır" DEMEK DEĞİLDİR (iz/absent-sınıfı + supplement-AÇILMADI + tek-hücre-çözünürlüğü YOK); yokluk-kanıtı değil, repertuvar-düzeyi yokluk-kaydıdır.
  - AE-tablosunda kilo-PT-YOKLUĞU "kilo etkisi sıfırdır" DEMEK DEĞİLDİR (K1; %5-eşik-altı + kısa-süre 6–8 hf AD + steroid/aktivite-konfounderı kaçırılmış olabilir).
  - IGA/EASI doz-yanıtsızlığı "H4 mekanizması etkisizdir" DEMEZ (dermatit-endikasyon-sonlanımıdır; kilo-mekanizması taşınamaz).
  - hitCount=0-sıfırları "H4 hedef-değildir" DEMEZ (kayıt-düzeyi varlık-taramasıdır; ICTRP/EU-CTIS + IPD-vital-listeleri taranmadı).
- **Nedensellik etiketi (K6):** GÖZLEMSSEL-REPERTUVAR (V1: ilaçsız ekspresyon-sayımı; karşılaştırma WAT/BAT + lean/obez, kör-antropometri YOK) / REGISTRY-POSTED-RKCT (V2/V3: randomize çift-kör dermatit/artrit/astım-sonlanımları nedenseldir, kilo-sorusuna TAŞINAMAZ) / META-SAYAÇ (V2: varlık-taraması, nedensellik testi değil) · **Gerekçe:** kilo-nedenselliği yalnızca plasebo-kontrollü seri-antropometrili tasarımdan gelir; bu sette kilo-birincil tasarım YOKTUR.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (V1 ilaçsız; V2/V3 kilo-sonlanımı YOK) / ayrıştırıcı-veri: dermatit/artrit/astım popülasyonlarında kilo hastalık-aktivitesi (EASI/SCORAD/DAS28/FEV1/ACQ) + eş-ilaçlarla (MTX/İKS/TCS-kurtarma) iki-yöne çekilebilir → ham kilo-farkı yorumlanamaz; kuramadığı şey kayıp-yönü değil alım-yönüdür.
- **İnsana çeviri mesafesi:** ekspresyon insan-verisidir ancak fonksiyonel-köprüsüz (lipoliz/UCP1-fonksiyonu YOK); registry insan-verisidir ancak endikasyon-mesafesi BÜYÜK (dermatit/artrit/astım ≠ obezite) + süre-mesafesi ORTA (6–24 hf) + doz-mesafesi KAPALI (tavan-üstü denenemez).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Al Mahri ve ark.: 292/271 fare-GPCR + 257 insan-GPCR repertuvarı + obezite/HFD-modülasyonu; "birkaç-yüksek-ekspresyonlu-yetkin GPCR translasyonel-kaynak olabilir" (kilo/H4-iddiası YOK). ZEST-sponsoru: etkinlik-yokluğu-sonlandırma (registry-gerekçesi; sonuç-iddiası YOK). JNJ-sponsoru: agranülositoz-nedenli TERMINATED/WITHDRAWN (güvenlilik-gerekçesi; kilo-iddiası YOK). Zhao/Werfel/Thurmond/Kollmeier/Frankel yazar-kapanışları bu kayda TAŞINMADI (tam-metin okunmadı, K1).
- **Veriyle uyumlu mu:** evet (repertuvar-sayıları Table 1/Fig 5/6 ile birebir; registry-durumları API `overallStatus`/`whyStopped` ile birebir; ZEST IGA/EASI AE-sayıları `resultsSection` ile birebir) · **Fark nerede:** "iyi-tolere / yeni-translasyonel-hedef" yazar-cümleleri VA-161 kanıtı sayılmadı (K1); hiperfaji/kilo-etkinlik çıkarımı yapılmadı.

## ENDİKASYON ELE ALIŞI (VA-161 zorunlu notu)

- Çalışmaların endikasyonu = atopik-dermatit (JNJ-AD + ZEST) + plak-psoriasis (NCT02295865) + romatoid-artrit (RA-IIb + JNJ-RA) + persistan-astım (NCT01823016); **kilo-diyet/obezite-endikasyonu YOK, obezite-dışı kilo-stratifikasyonu YOK.**
- Dermatit/artrit örtüşmesi bu kayıtta TEST-EDİLDİ: birinciller PASI75/DAS28/IGA/EASI/FEV1 (tümü ağırlık-dışı) + ilaç-tabakalı 5-kol ZEST-null (IGA monotonik-değil, EASI plasebo-en-iyi) + obezite-kovaryetli ayarlı-model YOK (kilo-kovaryeti ZEST-baseline'da YOK) + H4-ligand kilo-filtreli hitCount 0/0/0. Yani "dermatit/artrit-popülasyonunda gizli kilo-sinyali var" okuması bu tablolarda KİLİTLENEMEZ; V2 bu iskeletin nasıl TEST-EDİLECEĞİNİ gösterir: endikasyon-tabakası + ilaç-kolu + obezite-kovaryetli ayarlı-model + MedDRA-kilo-PT madenciliği — VA-161'in açık-borcu sürer.
- Negatif-kontrol VAR (ZEST-plasebo + RA/astım-plasebo kolları) — H4'e-özgüllük iddiası bu-kayıtta test-edildi ve tüm-kollar kilo-deltası-taşımaz bulundu (özgüllük-lehine-değil, genel-null-lehine).
- T244 omurgası yeniden okunmadı; H37 kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** ekspresyon-ilaçsızdır (fonksiyonel 4MH/antagonist-kurtarma/doz-yanıt/off-target-kontrolü YOK); fare-havuzu 5-fare + 2-tekrar (küçük-n) + 22–24 °C (soğuk-uyarımı-değil, termonötral-değil); insan kesitsel (nedensellik YOK) + MHO n-tutarsızlığı (15 vs 14) + supplement-AÇILMADI (Table S1-borcu) + tek-hücre-çözünürlüğü YOK (mast-hücresi-vs-adiposit ayrımı YOK); registry kısa-süreli (özellikle 6–8 hf AD) + eş-ilaç-serbestliği (MTX/İKS/TCS) + BMI≥40-dışlama (astım) + yanıt-oranı/posting-eksikliği (5/6 çalışmada `hasResults=false`); ZEST yüksek-plasebo-yanıtı + %45,7-bırakma (sağkalım-yanlılığı).
- **İstatistik sorunlar:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım) ekspresyon-FDR yalnızca RNA-seq'de (qPCR-çoklu-düzeltme beyanı bu kayda çıkarılmadı); kilo-TEAE için CI/p YOK; doz-katmanlı kilo-analizi YOK; ZEST IGA-CI'ları geniş ve örtüşük (örn. 10 mg −2,3–16,8); sayaç hitCount'lar küçük-sayıdır, filtre-duyarlılığı test-edilmedi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Al Mahri KAIMRC RC20/385 (kamu); registry-sponsorları Janssen/Ziarco/Novartis (endüstri); Ziarco/Innovate-UK (Werfel-POC); tam-metin fon-beyanı ekspresyon-makalesinde okundu, registry-fon-beyanı API'de sponsor-alanıyla sınırlıdır.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); insan-GPCR-repertuvarının bağımsız-tekrarı bu-kayıtta YOKTUR; sorgu-dizeleri + EXT_ID-URL'ler + API-v2-kayıtları yukarıda verbatim verildi (S_K5a/b/c + S_K5-D); tam-tekrar için ICTRP/EU-CTIS + IPD-vital-listeleri + Table-S1-açılımı veri-açığıdır.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine satır yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V1+V2+V3 Fig/registry-sayıları "sistemik-H4-ligandı obez-insanda plaseboya-üstün kilo-kaybı üretir" + "adipozit-H4R obezitede yüksek-eksprese-hedeftir" + "dermatit/artrit-RKCT'lerinde gizli kilo-birincil sinyal vardır" + "erken-terminasyon pozitif-sinyali gizledi" formlarını bu-örneklemde TUTMAZ — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "H4 kilo-yapmaz/yaptırmaz" (ortalama-kg/BMI-farkı YOK); "endikasyon-karışması VA-161'de kapatıldı" (prospektif kilo-kohortuna taşınamaz); "Zhao-tek-çalışma çürütüldü" (Zhao Fig-borcu; abstract-sayıları alınmadı — çürütme değil erteleme); "H4RKO-ağırlık çözüldü" (bu-kayıt KO-kolu içermez)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Zhao 2019 tam-metin (Fig 1–6 + supplement: n/grup, 4MH-doz/yol/süre, O2-mutlakları, UCP1-blot-kantitasyon, gliserol-mutlakları, knockdown-verimi; insan-örneği var mı bak) · Werfel 2019 tam-metin (Tablo 1 baz-BMI + AE-Tablo kilo-PT + vital-ek) · Thurmond 2016 tam-metin (Tablo 1 AE + vital-liste) · Kollmeier 2018 tam-metin (FEV1 + güvenlik) · ZEST CSR kilo/vital-ek-tabloları (varsa) · Table S1 (Al Mahri supplement-zip)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) insan primer-subkutan-adiposit/explant + selektif-H4-agonisti (4MH) ± selektif-antagonist (JNJ-7777120) + UCP1/PGC-1α ve gliserol/FFA-lipoliz ölçümü içeren tek bağımsız çalışma açığı sürer + endikasyon-düzeltmeli prospektif H4-kilo kohortu (reçete-öncesi-BMI + hastalık-aktivitesi + steroid-kovaryetli; 12–24 hf BMI/weight-deltası + DXA-alt-çalışması) + AE-tablolarında MedDRA "weight increased/decreased" satırı + ZEST-vital-ek-tabloları. Bu açık "tez yanlış" demek değil; "saldırı-yüzeyi burası" demek. Kapatılmadan H37-modülatör hükmü korunur.

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:36766718&format=json&resultType=core
# hitCount=1 (2026-11-06) · Al Mahri, DOI 10.3390/cells12030377, PMCID PMC9913134, inPMC=Y, isOpenAccess=Y, hasSuppl=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9913134/fullTextXML
# Al Mahri tam-metin (bu turda okundu)
# Methods §2.4: 352 GPCR + 15 housekeeping; eşik >0.1% eksprese (Ct<30) / 0.01-0.1% iz (30-33) / <0.01% absent (>33)
# Table 1: Only-in-WAT 28-gen (Hrh4 dahil) / Only-in-BAT 7-gen (Lpar1/Tacr2/Adgrf3/Nmbr/Adgrb3/Mchr1/Drd2; Hrh4 YOK)
# Fig 1A: WAT 292 (267 üst + 25 iz + 60 absent) / Fig 1B: BAT 271 (196 üst + 75 iz + 81 absent)
# Fig 5A: insan 257 (172 üst + 85 iz + 99 absent) N=11 MHL / Fig 5B en-bol-9 (FZD4/ADGRF5/ADGRL2/ADGRL4/ADGRA2/PTGER3/CALCRL/NPY1R/LGR4; HRH4 YOK)
# Fig 6 en-yukarı-7 (CCR5/C3AR1/CCR1/GPR183/FPR3/GPR132/ADGRG4; HRH4 YOK) + en-aşağı-10 (CALCRL/PROKR1/GPR146/LGR4/ADGRL2/ADGRB3/GIPR/AGTR1/AVPR1A/ADRB3; HRH4 YOK)
# Fig 3A: Gün0 250 (214+36+102) / Gün2 234 (111+123+118) / Gün7 231 (132+99+121)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:toreforant%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)&format=json&resultType=core
# hitCount=0 (2026-11-06) · dedicated toreforant kilo-RKCT 0

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:JNJ-39758979%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)&format=json&resultType=core
# hitCount=0 (2026-11-06)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:ZPL-389%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)&format=json&resultType=core
# hitCount=0 (2026-11-06)

GET https://clinicaltrials.gov/api/v2/studies/NCT02295865
# Psoriasis: COMPLETED 2016-03-11, 62 ACTUAL, 3/30/60 mg QD 12hf, primary PASI75 W12 (kilo-birincil değil), hasResults=false

GET https://clinicaltrials.gov/api/v2/studies/NCT01679951
# RA-IIb: TERMINATED lack of efficacy, 272 ACTUAL, 3/10/30 mg QD 24hf, primary DAS28-CRP W12, hasResults=false

GET https://clinicaltrials.gov/api/v2/studies/NCT01480388
# JNJ-RA: WITHDRAWN "2 cases agranulocytosis in different trial", 0 ACTUAL, planlanan 10/30/100/300 mg, primary DAS28-CRP W12

GET https://clinicaltrials.gov/api/v2/studies/NCT01497119
# JNJ-AD: TERMINATED "2 cases agranulocytosis", 88 ACTUAL, 100/300 mg QD 6hf, primary safety+EASI, vital "height and body weight", hasResults=false

GET https://clinicaltrials.gov/api/v2/studies/NCT01823016
# Astım: COMPLETED, 166 ACTUAL, 30 mg QD 24hf, primary preBD-FEV1 W16, BMI>=40 dışlama, hasResults=false

GET https://clinicaltrials.gov/api/v2/studies/NCT03517566
# ZEST: 293 randomized / 291 treated (72/37/36/73/73); primary IGA W16 1.9% (-1.6-5.3) / 3.3% (-4.3-10.9) / 7.2% (-2.3-16.8) / 0.8% (-2.0-3.7) / 6.9% (0.6-13.2)
# Secondary EASI-%change W16 -55.0 (-66.9--43.1) / -49.4 / -50.7 / -46.2 / -52.7 (plasebo-en-iyi)
# Dropout NOT-COMPLETED 32/21/15/34/32=134/293; sponsor-terminated 48/293; AE>=5% listede kilo-PT YOK; SAE listede kilo-PT YOK
# Baseline yaş 35.0 SD 11.87, K125/E166 (kilo-bazı YOK)
```

(End of file — T445 VA-161 K5, 2026-11-06)
