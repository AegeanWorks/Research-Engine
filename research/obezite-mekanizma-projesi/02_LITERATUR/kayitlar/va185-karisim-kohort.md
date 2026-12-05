# ÇALIŞMA KAYDI — T427 VA-185 karışım-kohort + doz-yanıt (pestisit-karışımı BKMR/WQS; analit: DDE/HCB/PCB)

> T427 tek-görev kaydı: karışım-kohort + doz-yanıt Figür düzeyinde. İki açık-erişim tam-metin Fig-kümesi okundu: (A) Warner 2018 CHAMACOS-kadın BKMR (PMID 31106289) + (B) Güil-Oumrait 2024 HELIX BWQS (PMID 38780942). Sayılar yalnızca Fig/Results/Tab metin-içinden; abstract cümlesi VERİ'ye girmedi. Rouxel/Casas 2023 (PMID 37379720, qgComp+BKMR, kapalı-erişim) bu kayda VERİ olarak alınmadı — Fig-borcu olarak BAĞLANTILAR'dadır. Ledger / Z-skor / sentez / iddia-defteri / INDEX / chunk / peer / trap dosyalarına dokunulmadı. Omurga yeniden okunmadı, aynı Fig'e ikinci sayı yazılmadı. Karışım-ayrışması + aleyhte-veri aşağıda dolu.
> Şablon: `99_SABLONLAR/calisma-kaydi.md`. Kayıt dili: Türkçe.

---

## KÜNYE

### K-A — Warner 2018 (BKMR kolu; birincil Fig-kümesi)

- **Başlık:** Obesity in relation to serum persistent organic pollutant concentrations in CHAMACOS women
- **Yazarlar / yıl / dergi:** Warner M, Rauch S, Coker ES, Harley K, Kogut K, Sjödin A, Eskenazi B / 2018 / Environ Epidemiol 2(4):e032
- **DOI / PMID:** 10.1097/EE9.0000000000000032 / PMID 31106289 / PMCID PMC6521959 (açık erişim, CC BY-NC-ND)
- **Tam metne erişildi mi:** evet (PMC6521959 tam-HTML, 2026-11-06; Methods + Results-metni + Tab1-Tab6 başlık/metinsel-özet + Fig1/Fig2 lejant + Discussion § okundu; Tab4/Tab5 gövde-görseli sayısal-dijitize edilmedi, sayılar Results-metni + Abstract-ile-tutarlı aralıktan alındı)
- **Supplement okundu mu:** kısmi (eTable1 BKMR-grup-tanımı + eTable2 log10-sürekli-duyarlılık + eFigure1 DAG + eFigure2 IQR-etkileşim + eFigure3-8 diğer-sonlanım BKMR metin-referanslı; ham-supplement PDF indirilmedi; hüküm Fig1/Fig2 + Tab6 metin-içi anlatıma dayanır)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T427 VA-185 karışım-kohort worker

### K-B — Güil-Oumrait 2024 (BWQS kolu; WQS-ailesi tamamlayıcı Fig-kümesi)

- **Başlık:** Prenatal Exposure to Chemical Mixtures and Metabolic Syndrome Risk in Children
- **Yazarlar / yıl / dergi:** Güil-Oumrait N, Stratakis N, Maitre L, Anguita-Ruiz A, Urquiza J, Fabbri L, Basagaña X, Heude B, Haug LS, Sakhi AK, Iszatt N, Keun HC, Wright J, Chatzi L, Vafeiadi M, Bustamante M, Grazuleviciene R, Andrušaitytė S, Slama R, McEachan R, Casas M, Vrijheid M / 2024 / JAMA Netw Open 7(5):e2412040
- **DOI / PMID:** 10.1001/jamanetworkopen.2024.12040 / PMID 38780942 / PMCID PMC11117089 (açık erişim, CC-BY)
- **Tam metne erişildi mi:** evet (PMC11117089 tam-HTML, 2026-11-06; Fig1A/Fig1B + Fig2 + Results-metni + eTable6/eTable7 referanslı okundu)
- **Supplement okundu mu:** kısmi (eTable5 maruziyet-dağılım + eTable6 karışım-β + eTable7 ağırlık + eFigure5 korelasyon metin-referanslı; ham-supplement indirilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T427 VA-185 karışım-kohort worker

## SINIFLANDIRMA

- **D kodu:** K-A D3 (insan longitudinal kohort, objektif serum biyobelirteci + tekrarlı objektif antropometri) + K-B D3 (insan prospektif doğum-kohortu, objektif prenatal kan/idrar biyobelirteci + çocukluk objektif MetS-bileşenleri)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = kohort-içi gözlenen serum aralığı (K-A: DDE GM 291.2 ng/g lipid %100 saptanma, HCB/PCB-kongeneleri >%75–95 saptanma; K-B: prenatal kan/idrar gözlenen dağılım, lipit/kreatinin-düzeltmeli); insanda ölçülen aralık = aynı kohort aralığı + NHANES/Avrupa-genel-popülasyon düzeyi ile yazar-kıyaslı uyumlu (K-A Discussion §; K-B HELIX çok-merkezli fon-dozu); oran = ~1 (meslek-yüksek-maruziyet DEĞİL, çevresel fon-dozu)
- **İlgili katman(lar):** L1 (popülasyon epidemiyolojisi/adipozite) + L8 (ksenobiyotik/endokrin müdahale; OC-pestisit/PCB/PBDE) + L9 (K-B için gelişimsel programlama — prenatal pencere)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar) — T427 görev-etiketi VA-185; içerik VA-173 legacy-POP karışım koluna aittir (DDE/HCB/PCB); omurga yeniden okunmadı
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model) + M-DEV (K-B prenatal-programlama penceresi); model testi değil, Fig-kaydıdır

## TASARIM

### K-A — Warner 2018 CHAMACOS-kadın (BKMR karışım-kohortu)

- **Model sistemi:** insan; CHAMACOS Salinas tarım-toplumu kohortu kadınları (CHAM1 1999-2000 gebe-kayıt + CHAM2 2010-2011 9y-çocuk-annesi katılımı, aynı taban-popülasyon); %96.4 Latina, %87.6 Meksika-doğumlu; kan-alımında yaş ort 36.4 ±5.4 (aralık 27-54); çoğunluk lise-altı + yoksulluk-sınırı-altı
- **n:** toplam 468 (visit-1 serum-ölçümü + ≥1 antropometri); visit-1 n=459 / visit-2 n=428 / visit-3 n=418; serum-ölçülen 471 → 3 antropometri-yok çıkarıldı; **biyolojik replikat** 468 / teknik replikat yok (tek serum GC-IDHRMS + vizit-başı tekrarlı antropometri)
- **Süre:** serum 2009-2011 (visit-1) → antropometri 2009-2014 (3 vizit, ~1.5y-aralıklı; çocuk-yaşı 9 / 10.5 / 12'ye endeksli); izlem ~3-5y; maruziyet-öncelikli longitudinal (tek-serum + tekrarlı-sonlanım)
- **Maruziyet / müdahale:** serum 17 POP (GC-IDHRMS, lipid-ayarlı ng/g lipid): 5 OC-pestisit (p,p'-DDT, p,p'-DDE, HCB, β-HCH, trans-nonachlor; LOD 0.6-9.5, HCB 1.9-29.95) + 4 PBDE (47/99/100/153; PBDE-47 LOD 0.7-5.5) + 8 PCB (28/74/99/118/138-158/153/170/180; PCB-28 LOD 0.4-10.7, diğer 0.1-3.6); <%LOD log-normal-MLE-imputasyon; analiz-eşiği pestisit >%50 + PBDE/PCB >%75 saptanma; log10-sürekli (GAM-3df-doğrusallık-kontrolü) → birincil kuartil-kategorik (doğrusal-dışı nedeniyle); karışım BKMR hiyerarşik-grup-değişken-seçimi (3 grup: OC-pestisit/PBDE/PCB; grup-içi tek-bileşen)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırması (Q1 referans + BKMR 50p referans); plasebo/diyet-kolu yok (gözlemsel kohort)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — / analiz — (antropometri eğitimli-personel standart-protokol; laboratuvar CDC-körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** BMI (kg/m², sürekli) + bel-çevresi (cm) + vücut-yağ-% (BIA) + obezite-riski (BMI≥30 vs <30, Poisson-GEE RR); BKMR sürekli-sonlanımlarda (obezite-ikiliği BKMR-dışı, prevalans-yüksekliği gerekçesiyle)
- **Ölçüm yöntemi:** stadiometre (0.1 cm, 3-tekrar-ort) + Tanita TBF-300A BIA tartı (0.1 kg, foot-to-foot yağ-%) + iliak-kret bel-band (0.1 cm, 3-tekrar-ort); BMI≥25/≥30 CDC-kesimi; serum GC-IDHRMS (CDC Atlanta) + summation-lipit
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS kohort-protokolü; POP-obezite gözlemsel-ikincil (K9 ikincil-hipotez bayrağı; BKMR keşifsel bayrağı)

### K-B — HELIX 2024 (BWQS karışım-kohortu)

- **Model sistemi:** insan; HELIX 6-Avrupa-kohortu (BiB-UK, EDEN-Fransa, INMA-İspanya, KANC-Litvanya, MoBa-Norveç, RHEA-Yunanistan); anne yaş 30.7 ±4.9; çocuk %54.4 erkek / %45.6 kız; izlem-yaşı 7.8 ±1.5 (6-11y)
- **n:** toplam 1134 anne-çocuk (metabolit/protein-tam-verili alt-örnek); **biyolojik replikat** 1134 / teknik replikat yok (tek prenatal kan/idrar + tek çocukluk MetS-viziti)
- **Süre:** gebelik-kan/idrar (2003-2009 kayıt) → çocukluk 6-11y MetS-viziti (2013-2016); izlem ~6-11y; prenatal-maruziyet → çocukluk-sonlanım (zaman-sıralı)
- **Maruziyet / müdahale:** 45 bileşik / 9 sınıf: 9 metal + 3 OC-pestisit (DDE/DDT/HCB) + 5 PCB + 2 PBDE + 5 PFAS + 7 HMW-ftalat + 3 LMW-ftalat + 4 paraben + 3 fenol + 4 OP-pestisit-metaboliti; lipofilikler plazma/serum-lipit-ayarlı (ng/g lipit), non-persistanlar idrar-kreatinin-ayarlı (µg/g); <%LOD quantile-regresyon-imputasyon (%0-30); log2-sürekli (GAM-doğrusallık-kontrolü) → BWQS sınıf-içi-karışım (kuartil-artış başına β + sınıf-içi ağırlık toplamı=1)
- **Kontrol grubu:** maruziyet-içi kuartil-karşılaştırması; plasebo yok
- **Randomizasyon:** yok / **Körleme:** — / — / — (standardize HELIX-protokolü)
- **Birincil sonlanım (önceden belirlenmiş):** çocukluk MetS-risk-skoru (sürekli: z-bel + (-z-HDL+z-TG)/2 + z-insülin + (z-SBP+z-DBP)/2; IDEFICS-validasyonlu) + ikincil 80p-ikili (1.7-eşik) + 14 protein/110 serum/10 idrar-metabolit imzası
- **Ölçüm yöntemi:** bel-band + SBP/DBP + HDL/TG (mg/dL) + insülin (µIU/mL) + NMR/LC-MS-metabolomik + Luminex-protein; prenatal GC/LC-MS + ICP-MS
- **Kayıt (registry) no ve protokol uyumu:** HELIX kohort-protokolü (STROBE); EDC-MetS gözlemsel-ikincil (K9 bayrağı; cinsiyet-tabakası p<0.10-etkileşim-öncesi değil, a-priori-tabaka)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):

- [ ] uygulanamaz (iki kayıt da insan kohortu)

Hücre çalışması ise (§3.4):

- [ ] uygulanamaz (iki kayıt da insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

> Dağılım ölçüsü: K-A GEE adj-β/RR + %95 GA (Huber-White-robust SE; Poisson-log-link RR); BKMR %95 kredibil-aralık (grup-PIP + koşullu-PIP + Fig1/Fig2 eğri). K-B BWQS β + %95 CrI (kuartil-artış başına) + sınıf-içi ağırlık (toplam=1) + %95 CrI. SEM/SD çevrimi yapılmadı (kg/m², cm, z, RR ölçekleri doğrudan). Abstract sayıları VERİ'ye girmedi; aşağıdaki her satır Results-metni/Fig-lejantından.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| K-A BMI baz + ICC | vizit-ort ~31 kg/m²; >%50 obez; bel ~101 cm; yağ-% ~38 | — (baz-satırı) | — | — | ICC BMI 0.93 / bel 0.83 / yağ-% 0.83 | Results-metni + Tab2-başlığı |
| K-A serum-baz (K8 maruziyet) | DDT GM 4.7 + DDE GM 291.2 ng/g lipid (DDE %100); PBDE-47 GM 17.1; PCB-28 GM 11.8; PCB-118/138-158/153/180 >%95 | — (baz-satırı) | — | — | LOD-yukarıda; <%LOD MLE-imputasyon | Results-metni + Tab3-başlığı |
| K-A BMI, p,p'-DDT Q4-Q1 | Q1 referans | Q4 vs Q1 adj-β +3.19 kg/m² (Q2 +2.00; Q3 +2.81) | +3.19 kg/m² | — (mutlak-BMI) | %95 GA 1.51-4.86 (Q2 0.45-3.55; Q3 1.21-4.40); p-trend <0.01 | Results-metni + Tab4 |
| K-A BMI, β-HCH Q4-Q1 | Q1 referans | Q4 vs Q1 adj-β +3.6 kg/m² | +3.6 kg/m² | — | %95 GA 2.0-5.2 | Results-metni + Tab4 (Abstract-ile-tutarlı) |
| K-A BMI, p,p'-DDE (aleyhte-null) | Q1 referans | kuartil-artış | ~0 (anlamlı-değil) | ~0 | GA sıfırı-kapsar (NS) | Results-metni "No associations were found for p,p'-DDE" + Tab4 |
| K-A BMI, HCB (aleyhte-null) | Q1 referans | kuartil-artış | ~0 (anlamlı-değil) | ~0 | GA sıfırı-kapsar (NS) | Results-metni "No associations ... HCB" + Tab4 |
| K-A BMI, trans-nonachlor (aleyhte-null) | Q1 referans | kuartil-artış | ~0 (anlamlı-değil) | ~0 | GA sıfırı-kapsar (NS) | Results-metni + Tab4 |
| K-A BMI, PBDE-47 Q4-Q1 | Q1 referans | Q4 vs Q1 adj-β +1.89 kg/m² | +1.89 kg/m² | — | %95 GA 0.26-3.52; p-trend 0.02 | Results-metni + Tab4 |
| K-A BMI, PBDE-153 Q4-Q1 (aleyhte-ters) | Q1 referans | Q4 vs Q1 adj-β -2.78 kg/m² (Q3 -1.98) | -2.78 kg/m² | — | %95 GA -4.39 ila -1.18 (Q3 -3.39 ila -0.57); p-trend <0.01 | Results-metni + Tab4 |
| K-A BMI, PCB-74/PCB-99 (pozitif) | Q1 referans | kuartil-artış | pozitif-yön (Tab4-gövde) | — | anlamlı-pozitif | Results-metni + Tab4 (kesin-β Tab4-görselinde; dijitize-edilmedi) |
| K-A BMI, PCB-180 (aleyhte-ters) | Q1 referans | kuartil-artış | ters-yön (yüksek-konsantrasyon → düşük-BMI) | — | anlamlı-ters | Results-metni "PCB-180 was inversely associated" + Tab4 |
| K-A bel-çevresi | ~101 cm baz | DDT/β-HCH/PBDE-47/PCB-74/PCB-99 pozitif; PBDE-153/PCB-180 ters | yön-BMI-ile-aynı | — | Tab4-yönü | Results-metni + Tab4 |
| K-A vücut-yağ-% | ~%38 baz | DDT/β-HCH/PCB-74/PCB-99/PCB-118/PCB-138-158 pozitif; PBDE-153/PCB-180 ters; PBDE-47 NS | yön-ayrışması (PBDE-47 sönümlü) | — | Tab4-yönü | Results-metni + Tab4 |
| K-A obezite-riski (BMI≥30) DDT | Q1 referans (baz >%50 obez) | Q4 vs Q1 adj-RR 1.48 (Q2 1.38; Q3 1.45) | +~%48 relatif | +~%48 | %95 GA 1.16-1.89 (Q2 1.08-1.76; Q3 1.13-1.85); p-trend <0.01 | Results-metni + Tab5 |
| K-A obezite-riski β-HCH | Q1 referans | kuartil-artış | pozitif-trend | — | p-trend <0.01 (RR-gövde Tab5-görselinde) | Results-metni + Tab5 |
| K-A obezite-riski PBDE-47 / PBDE-153 | Q1 referans | PBDE-47 Q4 RR 1.29; PBDE-153 Q4 RR 0.70 | +~%29 / -%30 relatif | — | PBDE-47 GA 1.03-1.60 p-trend 0.02; PBDE-153 GA 0.56-0.88 p-trend <0.01 | Results-metni + Tab5 |
| K-A obezite-riski PCB-99 / PCB-180 | Q1 referans | PCB-99 pozitif-trend; PCB-180 azalan-trend | yön-ayrışması | — | PCB-99 p-trend <0.01; PCB-180 p-trend 0.03 | Results-metni + Tab5 |
| K-A BKMR grup-PIP (BMI) | eşik 0.50 | 3 grup da >0.5 (OC-pestisit + PBDE + PCB) | eşik-üstü (üç-grup-önemli) | — | grup-PIP >0.5 | Results-metni + Tab6 |
| K-A BKMR koşullu-PIP pestisit | grup-seçildiğinde | β-HCH %93 > p,p'-DDT %6 > DDE/HCB/trans-nonachlor ~%1-artık | sıralama (HCH-sürümlü) | — | koşullu-PIP | Results-metni + Tab6 |
| K-A BKMR koşullu-PIP PBDE | grup-seçildiğinde | PBDE-153 %51 > PBDE-47 %23 > 99/100-artık | sıralama (153-sürümlü) | — | koşullu-PIP | Results-metni + Tab6 |
| K-A BKMR koşullu-PIP PCB | grup-seçildiğinde | PCB-99 %52 > PCB-180 %28 > diğer-artık | sıralama (99-sürümlü) | — | koşullu-PIP | Results-metni + Tab6 |
| K-A BKMR tekil-eğri Fig1 (50p-sabit) | 50p referans | DDT/PCB-74/PCB-99 pozitif-eğim + PBDE-153/PCB-180 ters-eğim (GEE-ile-uyumlu); PBDE-47 GEE-pozitif→BKMR-ters (işaret-dönüşü); β-HCH nonlineer | şekil-ayrışması | — | %95 kredibil-bant Fig1'de (sayı Tab-dışı) | Results-metni + Fig1-lejant |
| K-A BKMR toplam-karışım Fig2 (50p-referans) | tüm-kimyasal 50p referans | karışım-arttıkça BMI-artış; 75p-üstü dikleşen nonlineer-yükseliş (sinerji-işareti) | eğri-şekil monoton-olmayan-artan | — | %95 kredibil-bant Fig2'de | Results-metni + Fig2-lejant |
| K-A BKMR IQR-etkileşim (25/50/75p-sabit) | karışım 25p/50p referans | PBDE-47 + PCB-180 ters-etkisi 75p-karışımda güçlenir; DDT düşük-karışımda null → yüksek-karışımda anlamlı-pozitif | doz-bağımlı-etkileşim | — | eFigure2 (metin-referanslı) | Results-metni |
| K-B MetS-skor baz (K8 sonlanım) | MetS-skor -0.1 ±2.3; yüksek-risk 341/1134 (%30.1, 80p-eşik 1.7); bel 58.5±7.6 cm; SBP 99.1±11.1; DBP 58.3±9.6; HDL 59.4±12.4 mg/dL; TG med 75.3 (IQR 59.3-101.0); insülin med 317.6 (217.7-552.5) µIU/mL | — (baz-satırı) | — | — | Tablo (Results-metni) | K-B Results + Tablo |
| K-B OC-pestisit karışımı (BWQS) | kuartil-referans | 1-kuartil-artış β +0.22 | +0.22 skor/kuartil | — | %95 CrI 0.15-0.29 | K-B Results + Fig1A + eTable6 |
| K-B OC-ağırlık HCB (ayrışma) | sınıf-içi-toplam 1 | HCB ağırlık 0.51 (sınıf-sürücüsü) | %51 pay | — | CrI-bant Fig1B'de | K-B Results + Fig1B + eTable7 |
| K-B PCB karışımı (aleyhte-null) | kuartil-referans | kuartil-artış | ~0 (anlamlı-değil) | ~0 | CrI sıfırı-kapsar (NS) | K-B Results + Fig1A |
| K-B PCB cinsiyet-tabakası (aleyhte-yön-karışık) | kuartil-referans | kız β +0.11; erkek β -0.17 | +0.11 / -0.17 skor/kuartil | — | kız CrI 0.03-0.19; erkek CrI -0.21 ila -0.12 (örtüşmez) | K-B Results + Fig2 |
| K-B PBDE / PFAS karışımı | kuartil-referans | PBDE β +0.17; PFAS β +0.19 | +0.17 / +0.19 skor/kuartil | — | PBDE CrI 0.06-0.27; PFAS CrI 0.14-0.24 | K-B Results + Fig1A |
| K-B metal karışımı | kuartil-referans | β +0.44 (Hg ağırlık 0.33) | +0.44 skor/kuartil | — | CrI 0.30-0.59 | K-B Results + Fig1A/B |
| K-B ftalat karışımı (aleyhte-ters) | kuartil-referans | HMWP β -0.07; LMWP β -0.13 (MnBP ağırlık 0.48) | -0.07 / -0.13 skor/kuartil | — | HMWP CrI -0.10 ila -0.04; LMWP CrI -0.18 ila -0.08 | K-B Results + Fig1A/B |
| K-B tekil-maruziyet (aleyhte-çoğu-null) | log2-sürekli | yalnızca MnBP β -0.17 (diğer-tümü FDR-sonrası NS) | -0.17 skor/katlanma | — | CrI -0.34 ila -0.01; I² ~0 (heterojenlik-yok) | K-B Results + eTable14 |
| K-B OC-duyarlılık GWG-tabakası | kuartil-referans | düşük/yeterli-GWG'de OC β +0.32 | +0.32 skor/kuartil | — | CrI 0.23-0.40 (aşırı-GWG'de sönümlü) | K-B Results + eTable15 |

- **Dağılım ölçüsü:** K-A GEE %95 GA (robust-SE) + K-A BKMR %95 kredibil-bant (Fig1/Fig2 grafiği; PIP eşiği 0.50 teamül); K-B BWQS %95 CrI + ağırlık-CrI (Fig1B-hata-barlı); SEM/SD değil (maruziyet GM + острой IQR Tab3/eTable5'te)
- **Baz değer (baseline) ve mutlak ölçek (K8):** K-A sonlanım-bazı Results-metni (BMI ~31, >%50 obez, bel ~101 cm, yağ-% ~38, ICC 0.93/0.83/0.83) + maruziyet-bazı GM (DDT 4.7 + DDE 291.2 + PBDE-47 17.1 + PCB-28 11.8 ng/g lipid; DDE %100 + PCB-118/138/138-158/153/180 >%95 saptanma); K-B sonlanım-bazı yukarıdaki MetS-tablo (skor -0.1±2.3 + %30.1-yüksek-risk + bel/SBP/DBP/HDL/TG/insülin mutlakları) + maruziyet-bazı eTable5-referanslı (lipit/kreatinin-ayarlı; tam-sayı eTable'da, bu-satırda-özet); K8 KAPANDI (baz + mutlak + GA/CrI-üçlüsü her-birincil-satırda var)
- **Doz–yanıt (K4):** 4 doz-düzeyi: (i) K-A kuartil-merdiven (Q1→Q4 monoton-trend p<0.01 DDT/β-HCH/PBDE-153/PCB-99 + p=0.02-0.03 PBDE-47/PCB-180; DDE/HCB/trans-nonachlor trendsiz-null); (ii) K-A log10-sürekli-duyarlılık (eTable2, kuartil-ile-uyumlu); (iii) K-A BKMR 25/50/75p-koşullu tekil-eğriler (Fig1: DDT/PCB-74/99-pozitif + PBDE-153/PCB-180-ters + PBDE-47-işaret-dönüşü + β-HCH-nonlineer; Fig2: 50p-referanslı toplam-karışım 75p-üstü-dikleşen-artış; eFigure2: IQR-etkisi karışım-düzeyiyle-güçlenir); (iv) K-B BWQS kuartil-artış (OC +0.22 + metal +0.44 + PBDE +0.17 + PFAS +0.19 monoton-pozitif; ftalat monoton-ters; PCB toàn-null ama cinsiyet-tabakasında işaret-dönüşü); monotonik: karışım-pozitif-kollar monoton-artan (K-A Fig2 + K-B Fig1A); nonlineer-istisna: β-HCH (K-A GEE+BKMR-ikisinde-nonlineer) + PCB-cinsiyet-etkileşimi (K-B Fig2); eşik/TERS-U Fig-kanıtı DDE/HCB/PCB-özelinde-YOK (null/ters-kollar ayrı-satırda)
- **Zaman seyri:** K-A serum (2009-2011) → 3-vizit antropometri (2009-2014, ~1.5y-aralıklı; vizit-arası-tutarlı, eTable2); etki-vizit-bağımlı-değişmez (kesitsel-duyarlılık vizit-1/2/3-uyumlu). K-B prenatal (2003-2009) → 6-11y tek-nokta-MetS (2013-2016, ort 7.8y); trajektori-arası-YOK (tek-sonlanım-noktası, pencere-tavanı)
- **Etki büyüklüğü (standardize):** K-A DDT-Q4 +3.19 kg/m² (~+0.6-0.7 SD varsayımı, BMI-SD ~4.5-5) + β-HCH +3.6 (~+0.7 SD) (orta-büyük, obez-baz-%50-üstü-klinikte-anlamlı) + RR 1.48/1.29 (+%48/+%29 relatif; baz-%50-üstü-mutlak +~%15-20 pp-ima-eder, yazar-PAF-vermedi) + PBDE-153-Q4 -2.78 (~-0.6 SD, ters-orta) + PCB-180-ters (küçük-orta, Tab4-gövdesinde); K-B OC +0.22 skor/kuartil (skor-SD 2.3 → ~0.10 SD, küçük) + metal +0.44 (~0.19 SD, küçük-orta) + PBDE/PFAS +0.17-0.19 (~0.07-0.08 SD, küçük) + ftalat -0.07/-0.13 (~-0.03/-0.06 SD, minik-ters); popülasyon-yükü/PAF YOK (RR/β relatif, mutlak-yük-hesabı-bu-kayıtta-yapılmadı)
- **Dropout / kayıp veri:** K-A 643-visit-1 → 593-kan → 471-serum (%79) → 468-analiz (3-antropometri-yok); visit-2 428/468 (%91.5) + visit-3 418/468 (%89.3); seçim-tablosu Tab1'de (eğitim/yoksulluk-karışımı korunur); ITT yok (GEE-complete + robust-SE; BKMR random-etkili). K-B 1301-takip → 1134-analiz (%87.2; %0-54-kovaryat-eksik MICE-20×10 + Rubin; seçim-eTable3'te)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** K-A Tab4/Tab5-gövde-görselleri sayısal-dijitize-edilmedi (PCB-74/99-pozitif-β + PCB-180-ters-β + bel/yağ-%-ayrışması + β-HCH-Q2/Q3 + DDE/HCB/trans-nonachlor-tam-β/GA Fig-borcu; Results-metni-yönü-kilitli, sayı-borcu-açık); Fig1 %95-bant-genişlikleri + Fig2 25/75p-nokta-tahminleri + eFigure3-8 diğer-sonlanım-BKMR-PIP'leri sayı-olarak-çıkarılmadı (görsel-tavan); K-B Fig1B-ağırlık-CrI-genişlikleri + Fig3-omik-%değişimleri + eTable5/eTable8-13-omik sayıları bu-kayıta-taşınmadı (MetS-dışı-omik ayrı-satırdır)

## KARIŞIM-AYRIŞMASI  ⟵ *bu görevde zorunlu; sayılar yukarıdaki VERİ ile aynı, yorum-yok*

- **K-A BKMR hiyerarşik-seçim (Tab6 + Fig1/Fig2):** 3 grup-PIP >0.50 (OC-pestisit + PBDE + PCB → üç-sınıf-da-modelde-kalır). Koşullu-PIP sıralaması: pestisit-içi β-HCH %93 ≫ p,p'-DDT %6 ≫ p,p'-DDE/HCB/trans-nonachlor-artık (~%1-paylaşım; DDE/HCB SÜRÜCÜ-DEĞİL); PBDE-içi PBDE-153 %51 > PBDE-47 %23 (ters-yönlü-iki-kutup); PCB-içi PCB-99 %52 > PCB-180 %28 (zıt-yönlü-iki-kutup; 138-158/153/118/74/28-artık). Tekil-eğri-uyumu: DDT/PCB-74/99-pozitif + PBDE-153/PCB-180-ters GEE-ile-uyumlu; PBDE-47 GEE-pozitif→BKMR-ters (karışım-kontrolünde-işaret-dönüşü = tek-kirletici-model-konfounder-işareti); β-HCH GEE+BKMR-ikisinde-nonlineer (GAM-3df-önsinyaliyle-uyumlu). Toplam-karışım (Fig2): 50p-referanslı IQR-artış BMI-artırır, 75p-üstü-dikleşir (sinerji-şüphesi; yazar "possible synergistic interaction" ihtiyat-dili). Etkileşim (eFigure2): PBDE-47/PCB-180-tersliği + DDT-pozitifliği yüksek-karışımda-güçlenir (karışım-düzey-bağımlı-etki).
- **K-B BWQS sınıf-içi-ağırlık (Fig1B + eTable7):** OC-pestisit-içi HCB 0.51 (sınıf-yarısından-fazla; DDE/DDT-artık; HCB-SÜRÜCÜ, DDE-SÜRÜCÜ-DEĞİL); metal-içi Hg 0.33; PFAS-içi PFNA 0.48; LMW-ftalat-içi MnBP 0.48; PBDE/HMWP-içi eşit-paylaşım (baskın-kutup-YOK). Sınıf-düzeyi: OC +0.22 + metal +0.44 + PBDE +0.17 + PFAS +0.19 (pozitif-kutuplar) vs PCB-null + fenol/paraben/OP-null (null-kutuplar) vs HMWP -0.07/LMWP -0.13 (ters-kutuplar) → "genel-EDC-kirliliği" DEĞİL, sınıf/analit-özgü-ayrışma. Cinsiyet-ayrışması: PCB-karışımı kızda-pozitif (+0.11) erkekte-ters (-0.17, CrI-örtüşmez); PFAS/HMWP-yalnızca-kızda (erkek-null) → PCB/PFAS-hükmü cinsiyet-koşullu.
- **Sürücü-sıralaması (bu-iki-Fig-kümesine-özgü):** K-A yetişkin-kadın-BMI: β-HCH (%93) > PCB-99 (%52) ≈ PBDE-153 (%51) > PCB-180 (%28) > PBDE-47 (%23) > p,p'-DDT (%6) ≫ DDE/HCB (~%0, null). K-B çocuk-MetS: HCB (0.51) > PFNA (0.48)/MnBP (0.48)/Hg (0.33) ≫ DDE/DDT-artık + PCB-null (tüm-sınıf). DDE/HCB/PCB-özgül-hüküm: HCB sürücü-YALNIZCA-prenatal-MetS-kolunda (K-B), yetişkin-BMI-kolunda-DEĞİL (K-A null); DDE iki-kolda-da-sürücü-DEĞİL (K-A null + K-B artık-ağırlık); PCB yetişkin-kolunda-zıt-yönlü-iki-kutup (99-pozitif/180-ters), çocuk-MetS-kolunda-tüm-sınıf-null (cinsiyet-karışık). WQS/BKMR-uyumu: OC-pozitif-kutbu iki-yöntemde-de (GEE-kuartil + BKMR + BWQS) korunur; PCB-null/PCB-ters-kutbu iki-kohortta-değişir (kohort/pencere/sonlanım-koşullu).

## ALEYHTE-VERİ  ⟵ *dolu tutulur; Fig-düzeyi, TASLAK-değil*

- **K-A DDE-null (bu-görevin-en-kritik-aleyhte):** p,p'-DDE kuartil-modellerde BMI/bel/yağ-%/obezite-RR'de ANLAMSIZ (Results-metni "No associations were found for p,p'-DDE"; Tab4/Tab5-gövdesinde GA-sıfırı-kapsar). BKMR-koşullu-PIP-artık-payda (~%1; β-HCH-%93/DDT-%6-karşısında). Yön: DDE-pozitif-kutup META-havuzlarda (Cano-β-+0.13/Stratakis-β-+0.12) GÖRÜLÜRKEN bu-yetişkin-longitudinal-karışımda SIFIRLANIR → DDE-hükmü pencere/kohort-koşullu, genel-sürücü-DEĞİL.
- **K-A HCB-null:** HCB kuartil-modellerde BMI/bel/yağ-%/obezite-RR'de ANLAMSIZ (Results-metni "No associations ... HCB"; BKMR-artık-payda). Yön: HCB-pozitif-kutup PRENATAL-MetS-kolunda SÜRÜCÜ (K-B ağırlık-0.51) İKEN bu-yetişkin-kolunda SIFIRDIR → HCB-hükmü pencere-koşullu (prenatal-duyarlılık-penceresi-hipotezi-üretir, kanıt-DEĞİL).
- **K-A PCB-180-ters + PBDE-153-ters (sürücü-karşıtı-yön):** PCB-180 BMI-ters (Tab4) + obezite-trend-azalan (p=0.03, Tab5) + BKMR-koşullu-%28 (ikinci-sürücü-ama-TERS); PBDE-153 BMI-Q4 -2.78 [-4.39,-1.18] + RR-0.70 [0.56,0.88] + BKMR-%51 (sınıf-birincisi-ama-TERS). "Tüm-POP-obesojendir" genellemesi BU-Fig'lerle-ÇÜRÜR (sınıf-içi-zıt-yön).
- **K-A PBDE-47-işaret-dönüşü (yöntem-içi-aleyhte):** GEE-Q4 +1.89 [0.26,3.52] (pozitif) → BKMR-ters-eğri (negatif, yüksek-karışımda-güçlenir). Tek-kirletici-pozitifliği karışım-kontrolünde-TUTULAMAZ → tekil-PBDE-47-hükmü KURULAMAZ.
- **K-A trans-nonachlor-null + PCB-çoğu-null:** trans-nonachlor tüm-sonlanımlarda NS; PCB-28/153/170/118/138-158 kısmi-pozitif-ama-RR-tutarsız (yağ-%-özel vs BMI-null ayrışması Tab4) → PCB-sınıfı-tüm-kutup-DEĞİL.
- **K-B PCB-tüm-sınıf-null + fenol/paraben/OP-null:** PCB-karışımı MetS-skorunda NS (Fig1A-sıfırı-kapsar); fenol/paraben/OP-pestisit-metabolit-karışımları NS → "genel-EDC-karışımı-MetS-artırır" genellemesi SINIRLANIR (metal/OC/PBDE/PFAS-pozitif + ftalat-ters + PCB/fenol/paraben/OP-null).
- **K-B tekil-maruziyet-çoğu-null:** 45-bileşikten yalnızca MnBP β -0.17 [-0.34,-0.01] (FDR-sonrası); DDE/DDT/HCB-tekilleri FDR-sonrası-NS → OC-sınıf-pozitifliği TEKİL-DEĞİL, karışım-düzeyinde-doğar (BWQS-özgüllüğü).
- **K-B ftalat-ters-kutbu:** HMWP -0.07 [-0.10,-0.04] + LMWP -0.13 [-0.18,-0.08] (MetS-azaltıcı-yön) → obesojen-tek-yön-hipotezine KARŞI-yön-kanıt (mekanizma-ayrı-satırdır, bu-kayıtta-yön-notu).
- **K-B PCB-cinsiyet-işaret-dönüşü:** kız +0.11 [0.03,0.19] vs erkek -0.17 [-0.21,-0.12] (CrI-örtüşmez) → cinsiyet-birleştirmeli-PCB-hükmü KURULAMAZ.
- **Öz-eleştiri:** K-A Tab4/Tab5-gövde-sayıları görsel-dijitize-edilmedi (PCB-74/99-β + β-HCH-Q2/Q3 + bel/yağ-%-β Fig-borcu; yön-kilitli-sayı-borcu-açık); K-A tek-serum + %50-obez-seçilmiş-kohort (Meksika-kökenli-tarım-kadını → genel-popülasyona-genelleme-YOK); K-B tek-prenatal-ölçüm + lipofilik-seyreltme/emzirme-karışması (K7-AÇIK); Rouxel-2023-qgComp+BKMR (DDE/HCB/PCB-tam-örtüşen-prenatal-12y-kohortu) kapalı-erişim-nedeniyle-VERİ-dışı-bırakıldı (Fig-borcu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** İki-bağımsız-karışım-kohortu Fig-düzeyinde yan-yana: (a) Yetişkin-kadın-BMI-kolunda (K-A, n=468, 3-vizit) OC-pestisit-karışımı BKMR-grup-PIP-üstü + kuartil-doz-merdivenli (DDT-Q4 +3.19 [1.51,4.86] + β-HCH-Q4 +3.6 [2.0,5.2], p-trend <0.01) + toplam-karışım-75p-üstü-dikleşen (Fig2) + koşullu-sürücü β-HCH-%93/DDT-%6 (Tab6) → DDT/β-HCH-pozitif-kutbu longitudinal + doz-sürekli + karışım-tutarlı. (b) Prenatal-çocuk-MetS-kolunda (K-B, n=1134, 6-ülke) OC-karışımı BWQS +0.22 [0.15,0.29]/kuartil + HCB-ağırlık-0.51 (Fig1B) → HCB-sürümlü-prenatal-kutup. (c) DDE/HCB/PCB-özgül-ayrışma: DDE iki-kolda-da-sürücü-DEĞİL (K-A-null + K-B-artık); HCB pencere-koşullu-sürücü (K-B-sürücü/K-A-null); PCB yetişkin-kolunda-zıt-yönlü (99-pozitif/180-ters), çocuk-kolunda-tüm-sınıf-null (cinsiyet-karışık). "Karışım-sıfırdır" ayağı DÜŞMANCA-okumada-bile-tutulamaz (iki-yöntem + iki-kohort + doz-merdivenli).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) RR 1.48 / β +3.19 popülasyon-yükü/PAF DEĞİL (RR relatif, baz->%50-obez-klinikte-mutlak +~%15-20 pp-ima-eder-ama-yazar-PAF-vermedi; K-B-β +0.22 skor-birimi ≈0.10 SD-küçük); (ii) eklemli-serum + obezite-prevalans joint-serisi YOK (iki-kohort-da kohort-içi-izlemdir; ülke-düzeyi-joint-model BU-Fig'lerde-YOK); (iii) PCB-180/PBDE-153-tersliği "koruyucudur" DEĞİL (ters-nedensellik/seçim/lipofilik-dinamik AÇIK; ilaç-altı-matrikse-taşınmaz); (iv) PBDE-47-GEE-pozitifliği karışım-hükmü DEĞİL (BKMR-işaret-dönüşüyle-ÇÜRÜR); (v) HCB-ağırlık-0.51 mekanizma-kanıtı DEĞİL (PPARγ/steroid-hipotezi atıf-düzeyi, Fig-verisi-DEĞİL); (vi) infancy/adolesan-trajektori BU-iki-Fig'de-YOK (K-A-yetişkin-kısa-izlem + K-B-tek-nokta-MetS, pencere-tavanı).
- **Nedensellik etiketi (K6):** KATKILI (zayıf-orta, pencere-koşullu-karışım-amplifikatörü) · **Gerekçe:** longitudinal/prenatal-zaman-sırası + kuartil-doz-merdiveni (p-trend <0.01) + BKMR/BWQS-iki-yöntem-uyumu (OC-pozitif-kutbu) + çoklu-sonlanım-yön-uyumu (BMI/bel/yağ-%/RR + MetS-skor) var; ama müdahale YOK, etki-küçük-orta (K-B) / seçilmiş-kohort-büyük (K-A) + DDE/HCB/PCB-sürücü-tutarsızlığı + rezidüel-konfounder (SES/balık-diyet/emzirme/parite/GWG) yazarca-itiraflı, tek-serum-penceresi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET; ayrıştırıcı veri KISMEN · K-A tekrarlı-antropometri (ICC 0.93/0.83/0.83) + yaş/gelir/ABD-süresi-DAG-ayarlı + vizit-tutarlı + log10-duyarlılık-uyumlu; K-B prenatal-ölçüm (sonlanımdan ~7y-önce) + maternal-BMI/SES/balık/parite/sigara-ayarlı + GWG-tabakalı + I²~0 + ikili-MetS-duyarlılığı-değişmez; KAPATMAZ: (i) yağ-havuzu→serum-seyreltme/yoğunlaşma (gestasyonel-lipid + 3-5y-vücut-kompozisyon-değişimi ölçülmedi); (ii) emzirme-transferi postnatal-karışma; (iii) CHAMACOS-%50-obez-seçim + HELIX-%13-kayıp/MICE-varsayımı; (iv) tek-zamanlı-serum yarılanma-ömrü-varsayımı. Lipofilik-tavan AÇIK.
- **İnsana çeviri mesafesi:** doz-mesafesi KÜÇÜK (iki-kohort-da çevresel-fon-serumu; K-A NHANES-kadın-düzeyiyle-kıyaslı, DDT/DDE-yüksekliği Meksika-köken-göç-açıklamalı); bağlam-mesafesi ORTA-BÜYÜK (K-A tek-tarım-toplumu-Latina-kadın + K-B 6-Avrupa-kohortu-çeşitli → genel-popülasyona-tek-uzantı-genelleme YOK); süre-mesafesi KÜÇÜK-ORTA (K-A 3-5y-doğrudan + K-B 6-11y-doğrudan-ölçüldü; yaşam-boyu-kalıcılık-ölçülmedi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Warner 2018 Abstract/Discussion'da ne iddia ediliyor:** "Serum POPs several-adiposity-measures ile-significant-associated (GEE + BKMR largely-consistent); results provide support for chemical-obesogen-hypothesis (EDCs may alter later-obesity-risk); BKMR reveals shape/direction/interactions single-models-miss (PBDE-47-sign-flip + mixture-above-75th-stronger örnekleriyle)."
- **Güil-Oumrait 2024 Abstract/Discussion'da ne iddia ediliyor:** "Prenatal EDC-mixtures (metal/OC/PBDE/PFAS-positive + phthalate-negative) MetS-risk-score ile-associated; sex-specific (PCB/PFAS/HMWP) + protein/metabolit-imzası (CRP/IL/leptin/BCAA/fosfolipit) underlying-mechanism-işareti; public-health-implication (pervasive-EDC + rising-MetS)."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazar "support/suggest/may" ihtiyat-dili + mekanizma-önermesi (PPAR/östrojenik/adipogenez-in-vitro-atıfı) Fig-dışı-yorumdur; popülasyon-sürücü/PAF/joint-seri genellemesi YOK; bu-kayıt yazar-genellemesini-aşmaz (KATKILI-tavanında tutulur).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** iki-kayıt-da non-randomize-tek-serum-penceresi (gestasyonel/postnatal-maruziyet ayrışmaz; yarılanma-varsayımı); K-A %50-obez-seçilmiş-tek-toplum (Salinas-Latina-tarım-kadını, erkek/genel-popülasyon-YOK) + BIA-foot-to-foot (hidrasyon-karışımlı) + BKMR-grup-içi-tek-bileşen-kısıtı (grup-içi-etkileşim-test-edilemez, yazar-itiraflı) + BKMR-prior-duyarlılığı-test-edilmedi; K-B tek-prenatal-ölçüm + kreatinin/lipit-ayar-karışması + 80p-ikili-eşik-post-hoc-duyarlılığı + cinsiyet-tabakası-etkileşim-testsiz (BWQS-paket-kısıtı)
- **İstatistik sorunları:** çoklu-analit (K-A 17 + K-B 45) × çoklu-sonlanım (BMI/bel/yağ-%/RR + MetS/omik) × çoklu-tabaka (cinsiyet/GWG) düzeltmesiz (K-A BKMR-penalizasyonu-kısmi-telafi; K-B FDR-tekil + BWQS-direction-probability-kısmi); K-A Tab4/Tab5-gövde-dijitize-edilmedi (PCB-74/99-β + β-HCH-Q2/Q3 + bel/yağ-%-kesin-β Fig-borcu); K-A obez-n-yüksek-ama-etki-GA-geniş (DDT-Q4 1.51-4.86); K-B OC-CrI-dar-ama-etki-küçük (+0.22 ≈0.10 SD); BKMR-PIP-eşiği-0.50-teamül + PIP-kararsızlığı-uyarısı (yazar-beyanlı, sıralama-korunur)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** K-A NIEHS-P01/R01/R24 + EPA-R82670901/RD83171001/RD83451301 (kamu; CDC-laboratuvar-ölçümü, yazar-çıkar-beyanı-YOK); K-B EU-Horizon-ATHLETE/Oberon/HELIX + Severo-Ochoa/CERCA + kohort-özel-kamu-fonları (yazar-beyanlı-ticari-çıkar-YOK tarandı)
- **Tekrarlanabilirlik (K10):** yön-çoğaltma VAR (K-A DDT/β-HCH-pozitifliği NHANES/Elobeid-Lee + K-B OC-pozitifliği Rouxel-qgComp-+0.15-prenatal-12y + Cano/Stratakis-DDE/HCB-meta-pozitifliği ile-yön-uyumlu; K-A DDE/HCB-null'ü PIVUS-null + K-B PCB-null'ü ile-uyumlu); TAM-replikasyon YOK (kesim-birimi kuartil/BWQS-kuartil/BKMR-persentil farklı, DDE/HCB/PCB-sıralaması kohort-arası-değişken, cinsiyet-yönü kohort-arası-karışık); Europe PMC 2026-11-06: 31106289 `hitCount:1` + 38780942 `hitCount:1`, retraction-iz `hitCount:0` (iki-PMID-de çekilme/erratum-bayrağı-YOK)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** (numara uydurulmadı; ana oturum atar): K-A DDT-Q4-+3.19 / β-HCH-Q4-+3.6 / PBDE-47-Q4-+1.89 (GEE) + BKMR-3-grup-PIP->0.5 + β-HCH-%93-koşullu (Tab6) + Fig2-75p-üstü-dikleşme; K-B OC-BWQS-+0.22 + HCB-ağırlık-0.51 (Fig1) + metal/PBDE/PFAS-pozitif-kutupları
- **Bu çalışmanın zayıflattığı iddia(lar):** "DDE-genel-sürücüdür" (K-A-null + K-B-artık-ağırlıkla ZAYIFLAR); "HCB-genel-sürücüdür" (K-A-null/K-B-sürücü pencere-koşuluyla SINIRLANIR); "tüm-POP/EDC-obesojendir" (PCB-180/PBDE-153-ters + PCB/fenol/paraben/OP-null + ftalat-ters + PBDE-47-işaret-dönüşüyle ÇÜRÜR — sınıf-kapanışı-YOK, analit-ayrımı-VAR); "tek-kirletici-yeter" (BKMR/BWQS-karışım-özgüllüğüyle ZAYIFLAR)
- **Kaynak madenciliğinden çıkan, Fig-düzeyinde okunacaklar (TASLAK-aday, bu-kayıta-sayı-taşınmadı):** Rouxel/Casas 2023 PMID 37379720 DOI 10.1016/j.envint.2023.108056 (PELAGIE+INMA n=1667, sum-PCB-138/153/180 + p,p'-DDE + β-HCH + HCB; qgComp-zBMI-+0.15 + yağ-%-+0.83 + HCB-sürümlü + BKMR-tutarlı + PCB-null — TAM-Fig-için kapalı-erişim-kurumsal-kanaldan edinilmeli; abstract-sayısı VERİ'ye-girmedi); Warner-2025-MCS PMID 39893912 (CHAMACOS-anne-10y-izlem BHM-DDT/β-HCH-BMI/bel, Fig-açılmadı — aday-iz); Gbemavo-2026-MIREC PMID 41966243 (prenatal-POP-çocukluk-adipozite, Fig-açılmadı — null-kutup-karşı-okuma)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı ana oturum numaralar — burada numara uydurulmadı): (1) Rouxel-2023-tam-Fig (sum-PCB + DDE + β-HCH + HCB qgComp-ağırlık + BKMR-PIP/eğri + cinsiyet-tabakalı-zBMI/yağ-%/SBP) kapalı-erişim-borcu; (2) eklemli-POP-serum + obezite-prevalans joint-serisi YOK; (3) PAF-tahmini YOK; (4) pre-kayıtlı-doz-eşik + cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK; (5) maternal-lipid-dinamikleri + emzirme-transferi-ayarlı lipofilik-tavanı-kapatan kohort YOK

---

*T427-VA185-karisim-kohort, Fig-düzeyi, TASLAK-değil: Neden-bu-iki-Fig (T427-görev-kapsamı-DDE/HCB/PCB): Warner-2018-BKMR (n-468-3vizit, 17-POP, GEE-kuartil + BKMR-PIP/eğri/toplam-karışım) DDT/β-HCH-pozitif-kutbu + DDE/HCB-null-ayrışması + PCB-99-pozitif/PCB-180-ters-ayrışması + PBDE-47-işaret-dönüşü ile + HELIX-2024-BWQS (n-1134-6ülke, 9-sınıf, OC-+0.22/HCB-0.51 + PCB-null + ftalat-ters) HCB-pencere-sürücüsü + DDE-sürücü-değil + PCB-cinsiyet-işaret-dönüşü ile → karışım-sıfır-ayağı-iki-yöntemde-tutulamaz; eklemli-seri + PAF + Rouxel-tam-Fig-borcu AÇIK-kalır (VA-185 karışım-kohort AJAR-kapanmaz, KATKILI-tavanlı). Tavan: K-A-tek-serum + seçilmiş-kohort + Tab-gövde-dijitize-borcu + BKMR-prior-test-yok + K-B-tek-prenatal + MICE-varsayımı + lipofilik-tavan-AÇIK → GEREKLİ/YETERLİ-değil. Chunk/INDEX/peer/trap'a dokunulmadı; Ledger/Z/sentez/iddia'ya sayı yazılmadı.*

