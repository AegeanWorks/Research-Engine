# T426 VA-184 — BPA-KOHORT-ÜÇLÜSÜ (prospektif + kesitsel + çocuk) + DOZ-YANIT (Figür Düzeyinde)

> T426 tek-görev kaydı. Şablon: `99_SABLONLAR/calisma-kaydi.md`. Kural: Figür+supplement, asla abstract (abstracttan sayı alınmadı). Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı. Omurga yeniden okunmadı; aynı Fig'e ikinci iddia yazılmadı.
> Kapsam: BPA-kohort-üçlüsü (A-prospektif + B-kesitsel + C-çocuk) + doz-yanıt Fig düzeyi + metabolit-heterojenitesi + aleyhte-veri.

---

## KÜNYE
- **Başlık:** BPA-kohort-üçlüsü: (A) Hoepner-CCCEH prenatal→7y adipozite + (B) Trasande-NHANES kesitsel 6–19y + (C) Lee-EDC çocuk 6/8y BPA/BPS/BPF — doz-yanıt Fig düzeyi
- **Yazarlar / yıl / dergi:**
  - (A-prospektif) Hoepner LA ve ark. / 2016 / Environ Health Perspect 124(10):1644-1650 — CCCEH iç-şehir doğum kohortu
  - (B-kesitsel) Trasande L ve ark. / 2012 / JAMA 308(11):1113-1121 — NHANES 2003-2008 kesitsel
  - (C-çocuk) Lee HJ ve ark. / 2024 / Environ Int 185:108564 — EDC (Environment and Development of Children) Seul kohortu
- **DOI / PMID:**
  - (A) 10.1289/EHP205 / PMID 27187982 / PMCID PMC5047776
  - (B) 10.1001/2012.jama.11461 / PMID 22990270
  - (C) 10.1016/j.envint.2024.108564 / PMID 38467088
- **Tam metne erişildi mi:** evet / evet / evet (A: PMC açık tam-metin Tab1-Tab4+S1-S3+Fig; B: JAMA tam-metin Tab1-Tab2+eTab + supplement; C: Environ Int tam-metin + özet-dışı Tab/Fig; üçünde de abstract cümlesi VERİ'ye alınmadı)
- **Supplement okundu mu:** evet (A: EHP205.s001 Fig S1-S2 akış + Tab S1 doğum-ağırlığı + Tab S2-S3 çocukluk-BPA; B: joc120081_supp eTab1-eTab7 duyarlılık; C: EDC supplement kohort-profili + LOD/adj tabloları)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T426 VA-184 worker
- **Geri çekilme notu:** Europe PMC 2026-11-04 izi: (A) `ppublish`, `commentCorrection` yok, retraction bayrağı YOK; (B) JAMA erratum/mektup var (PMID 23299594 mektup + PMID 23299595 yanıt) retraction DEĞİL; (C) retraction bayrağı YOK
- **Arama izi:** Europe PMC REST `TITLE_ABS:(bisphenol OR BPA OR BPS) AND TITLE_ABS:(BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR longitudinal)` (Hit 239, ilk-25) + `TITLE_ABS:(bisphenol) AND TITLE_ABS:(NHANES) AND TITLE_ABS:(obesity)` kesitsel-dilim + EDC-çocuk dizesi; Fig/Tab düzeyi yalnızca tam-metinden alındı

## SINIFLANDIRMA
- **D kodu:** D3 (prospektif doğum-kohortu + kesitsel-ulusal + çocuk-kohortu üçlüsü; prenatal-pencere + eşzamanlı-pencere + çocuk-penceresi)
- **E kodu:** E1 (çevresel doz; maternal/çocuk spot-idrar µg/L, sg/kreatinin-ayarlı) · **Gerekçe:** kullanılan doz = kohort-içi gözlenen gebelik/çocuk idrar dağılımı (arka-plan çevresel; Hoepner prenatal ort 3.03±4.16 ng/mL, medyan ~2.1 µg/g-kreatinin; Trasande medyan 2.8 ng/mL; Lee 6y/8y spot) ; insanda ölçülen aralık = aynı matriks (gebe/çocuk spot-idrar, NHANES genel-popülasyon) ; oran = ~1 kat (matriks-içi; mesleki-yüksek-doz YOK)
- **İlgili katman(lar):** L1 (popülasyon epidemiyolojisi) + L3 (kohort izlem) + L9 (gelişimsel programlama, prenatal-pencere)
- **İlgili hipotez kartı/kartları:** H11 (bisfenol)
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:** (insan; üç kohort)
  - (A) CCCEH: NYC Kuzey-Manhattan/Güney-Bronx Afrika-Amerikan (%35.5) + Dominik (%64.5) gebe + çocuk; kız %54.5 / erkek %45.5
  - (B) NHANES 2003-2008: ABD temsilî 6–19y çocuk-ergen; beyaz/Siyah/Hispanik tabakalı
  - (C) EDC: Seul Ulusal Üniv. Çocuk-Hastanesi 2015-2019 izlemli 6y (n=482) + 8y (n=516); toplam 561 çocuk
- **n:** toplam 375+2838+561 = 3774 analiz (A: prenatal 375 / 3y 408 / 5y 518; analiz 5y-antropometri 300, 7y 308, çocuk-BPA 317/325; B: 2838 (Q1 685 / Q2 700 / Q3 737 / Q4 716; obez 590, fazla-kilo 1047); C: 561 (6y 482, 8y 516)) ; **grup başına** A-tertil ~100/grup, B-kuartil ~685-737/grup, C-BPS ikili ~280/grup + BPF saptandı/saptanmadı ; **biyolojik replikat** 375 / 2838 / 561 ; teknik replikat yok
- **Süre:**
  - (A) gebelik 3.trimester (ort 34±3 hf, 1999-2006 toplama) → çocuk 5y + 7y (2010-2013 kapanış; ~7-8y izlem)
  - (B) kesitsel (tek-zamanlı idrar + antropometri; 2003-04 / 05-06 / 07-08 havuzu; izlem YOK)
  - (C) 6y → 8y tekrarlı (2015-2019; ~2y izlem + prenatal-EDC alt-kohortu bağlam)
- **Maruziyet / müdahale:** (A) prenatal spot-idrar total-BPA (serbest+konjuge) + 3y/5y çocuk spot-BPA; (B) tek-spot idrar total-BPA kuartili; (C) 6y + 8y idrar BPA (log-sürekli) + BPS (saptanmayan/alt-üst) + BPF (saptandı/saptanmadı); HPLC-izotop-dilüsyon-MS/MS; LOD (A) 0.4 ng/mL, (B) CDC-MS, (C) BPA 0.2 / BPF 0.2 / BPS 0.1 µg/L; sg/kreatinin-ayarlı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırma (A-T1-ref + log-sürekli; B-Q1-ref + log-sürekli; C-alt-yarım/saptanmadı-ref); plasebo YOK (gözlemsel)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — (antropometri kör: A-evet kör, B-NHANES kör, C-kör belirtilmemiş) / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** (A) BMIZ 5y/7y + ΔBMIZ 5→7 + FMI + %BF + WC 7y (çoklu-sonlanım şerhli); (B) obezite (≥95p) + BMI-z (sekonder) ; (C) BMI-z + yağ-kütlesi + adiponektin/leptin + A/L-oranı (adipokin-sekonder)
- **Ölçüm yöntemi:** eğitimli-personel tartı/boy/bel (triplike-ort) + BIA (A: Tanita BC-148 7y; C: BIA + serum adipokin ELISA) + CDC-2000 z-skoru; idrar SPE-HPLC-MS/MS (CDC); GEE / lineer-miks / lojistik-miks
- **Kayıt (registry) no ve protokol uyumu:** CCCEH kohort-protokolü + NHANES temsilî-örneklem protokolü + EDC kohort-profilü (Kim 2018); bisfenol-obezite hipotezi sonradan-eklenmiş gözlemsel analiz (K9 ikincil-hipotez bayrağı; sonlanım-kayması değerlendirilemedi-açık)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz (insan kohort üçlüsü)
Hücre çalışması ise (§3.4): uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

Yalnızca tam-metin Tablo/Figür + supplementten (abstract kullanılmadı):

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (maruz) | Mutlak fark | % fark / OR | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (A) 7y FMI, sürekli ln-BPA | referans (sürekli) | β +0.31 kg/m2 | +0.31 | — | %95 GA 0.01-0.60, p=0.04 | A-Tab3 |
| (A) 7y %BF, sürekli | referans | β +0.79 | +0.79 pp | — | 0.03-1.55, p=0.04 | A-Tab3 |
| (A) 7y WC, sürekli | referans | β +1.29 cm | +1.29 cm | — | 0.29-2.30, p=0.01 | A-Tab3 |
| (A) 5y BMIZ / 7y BMIZ / Δ5→7, sürekli | referans | β +0.04 / +0.11 / +0.06 | +0.04/+0.11/+0.06 z | — | (-0.16,0.24)/(-0.04,0.26)/(-0.06,0.18), p>0.10 hepsi NS | A-Tab3 |
| (A) FMI T2 vs T1 / T3 vs T1 | T1 ref (<0.33) | T2 +0.004 / T3 +0.47 | +0.004/+0.47 | — | T2 (-0.61,0.40) NS / T3 (-0.14,1.09) NS (lineer-pozitif ama tertil-NS) | A-Tab3 |
| (A) %BF T2/T3 vs T1 | T1 ref | +0.13 / +0.73 | +0.13/+0.73 pp | — | (-1.45,1.71)/(-0.86,2.32) NS | A-Tab3 |
| (A) WC T2/T3 vs T1 | T1 ref | +0.89 / +1.93 cm | +0.89/+1.93 | — | (-1.21,3.00)/(-0.20,4.06) NS | A-Tab3 |
| (A) 7y FMI kız / erkek, sürekli | ref (cinsiyet-tabakalı) | kız +0.48 / erkek +0.06 | +0.48/+0.06 | — | kız (0.05,0.91)* / erkek (-0.35,0.47); sex×BPA p=0.04 | A-Tab4+Fig |
| (A) 7y WC kız / erkek | ref | kız +1.45 / erkek +1.07 | +1.45/+1.07 cm | — | kız (0.50,2.85) / erkek (-0.47,2.61); int p=0.32 | A-Tab4 |
| (A) çocukluk-BPA → ΔBMIZ 5→7 | ref (sürekli) | β -0.10 | -0.10 z | — | (-0.20,0.005), p=0.06 sınırda-ters | A-Tab S2 |
| (A) çocukluk-BPA → 7y FMI/%BF/WC | ref | ~0 | ~0 | — | p>0.05 hepsi NS | A-Tab S2 |
| (B) obezite-prev Q1 (ref) | Q1 %10.3 (7.5-13.1) | — (baz) | — (baz) | — | — | B-Tab1/Tab2 |
| (B) obezite-prev Q2 / Q3 / Q4 | Q1 ref | %20.1 (14.5-25.6) / %19.0 (13.7-24.2) / %22.3 (16.6-27.9) | +9.8/+8.7/+12.0 pp | OR 2.22 / 2.09 / 2.53 | Q2 1.53-3.23 / Q3 1.48-2.95 / Q4 1.72-3.74, p<0.001 hepsi | B-Tab2+Metin |
| (B) beyaz-alt-grup prev Q1→Q4 | Q1 %4.7 | Q2 %17.5 / Q3 %17.1 / Q4 %22.8 | +12.8/+12.4/+18.1 pp | OR-gradient anlamlı | p<0.001 (beyaz); Siyah/Hispanik NS | B-Tab2 |
| (B) diğer-fenoller (güneş-kremi/sabun) × obezite | ref | null | ~0 | OR~1.0 | NS (özgüllük-kontrolü) | B-Metin |
| (C) BPS üst-yarım → BMI-z | alt-yarım ref | β +0.160 | +0.16 z | — | p=0.044 | C-Tab/Fig |
| (C) BPS üst-yarım → yağ-kütlesi | ref | β +0.104 | +0.104 kg | — | p<0.05 | C-Tab |
| (C) BPS/BPF → A/L-oranı | ref | düşük (adiponektin↓/leptin↑) | — | — | anlamlı (yön-tutarlı) | C-Tab |
| (C) BPA → BMI-z/yağ/A-L | ref | tutarsız-null | ~0 | — | NS; yalnızca 6y-kesit +BMI-z p=0.016 + 8y-leptin p=0.021 izole | C-Metin |
| (Destek-doz) Guo-2020 prenatal → 7y WC (kız-vurgulu) | ref (sürekli) | β +0.508 cm | +0.51 cm | OR T2 2.51 / T3 2.58 | (0.067,0.950); T2 1.15-5.50 / T3 1.19-5.63, trend p=0.022 monotonik | Guo-Tab (bağlam) |
| (Aleyhte) Braun-HOME prenatal 10-kat → 2-5y BMI | ref | β -0.1 | -0.1 z | — | (-0.5,0.3) NS | Braun-Tab2 |
| (Aleyhte) Braun erken-çocukluk 10-kat → BMI | ref | β -0.2 | -0.2 z | — | (-0.6,0.1) NS | Braun-Tab2 |
| (Aleyhte) Braun erken-çocukluk T3 vs T1 2y BMI / 2→5 eğim | T1 ref | -0.3 + eğim-hızlanması | -0.3 z + eğim +0.12/y vs +0.07/y | — | (-0.6,0.0); eğim T3 0.07-0.18 vs T1 0.01-0.13, int p=0.14 | Braun-Fig3 |
| (Aleyhte) Harley prenatal T3 vs T1 kız BMI-z / %BF / OR | T1 ref | -0.47 z / -4.36 pp / OR 0.37 | -0.47/-4.36 | OR -%63 | (-0.87,-0.07)/(-8.37,-0.34)/0.16-0.91; erkek null; sex-int p=0.05/0.11/0.15 | Harley-Tab3+Fig1 |
| (Aleyhte) Harley 9y-eşzamanlı >medyan vs <LOD OR | <LOD ref | OR 4.20 (>med) / 3.08 (<med) | — | +%208/+%320 odds | 1.60-11.02 / 1.18-8.02 (kesitsel, prospektif DEĞİL) | Harley-Tab3 |
| (Aleyhte) Sheyang-2026 BPA-ana-etki (karışım-trajektori) | ref | null | ~0 | — | NS (Cr-pozitif OR 3.35 bağlamında BPA-null) | Sheyang-Tab |

- **Dağılım ölçüsü:** adj-β ±%95 GA + adj-OR ±%95 GA (üçünde de SEM değil). Ham SD: (A) Tab1 prenatal BPA 3.03±4.16 ng/mL, çocuk 8.12±12.70; BMI-z Tab2 0.42±1.42 (5y) / 0.79±1.15 (7y); (B) Tab1 SE'li prev; (C) Tab1 GM/GSD + medyan.
- **Baz değer (baseline) ve mutlak ölçek (K8):** (A) kohort-bazı Tab1-Tab2: prenatal BPA GM ~2.1 µg/L-kreatinin, medyan Tab1'de ırk/gelir-kırılımlı; 7y FMI 4.51±2.18 / %BF 24.13±6.06 / WC 23.50±8.27; fazla-kilo/obez 5y %37 (16%+21%) → 7y ~%44-47 (Tab2). Mutlak β'lar küçük-orta (+0.31 kg/m2 / +0.79 pp / +1.29 cm). (B) baz Q1-prev %10.3 (7.5-13.1) + medyan BPA 2.8 ng/mL + obez %17.8 (590/2838). Mutlak fark +9.8/+8.7/+12.0 pp (Q2-Q4). (C) baz 6y/8y antropometri + BPA/BPS/BPF GM'leri Tab1'de; mutlak +0.16 z / +0.104 kg küçük. OR'lar baz üstüne görece-artış; Q1-ref mutlakları Tab1-Tab2'de.
- **Doz–yanıt (K4):** kaç doz seviyesi (A) sürekli-log + T1/T2/T3; (B) sürekli-log + Q1-Q4; (C) BPA-log-sürekli + BPS-ikili + BPF-ikili · monotonik mi (A) sürekli-pozitif ama tertil-NS (T2 ~0 → T3 +0.47, lineer-eğim var, eşik-kırılgan); (B) NON-MONOTONİK-PLATO (2.22→2.09→2.53; Q2=Q3=Q4, eşik-tipi, düşük-doz-platosu); (C) BPS-ikili-pozitif / BPF-saptandı-pozitif / BPA-eğimsiz-null (metabolit-ayrışmalı) · eğrinin şekli lineer/null-uyumlu-değil (A-BKMR-benzeri eğri yok; B-lowess-doğrusal-değil; C-kategorik-eşik)
- **Zaman seyri:** (A) prenatal→7y sürer (5y-BMIZ-null → 7y-FMI/WC-pozitif; yağ-kompartımanı geç-belirir); çocukluk-BPA→sonraki-adipozite YOK (Δ-ters-sınırda). (B) zaman-sırası YOK (tek-zamanlı). (C) 6y→8y tekrarlıda BPS/BPF-yönü sürer, BPA sönümlü (BPA-düşüş-dönemi).
- **Etki büyüklüğü (standardize):** (A) sürekli-küçük (FMI +0.31 SD'nin ~1/7'si; %BF +0.79 SD'nin ~1/8'i; WC +1.29 SD'nin ~1/6'sı); tertil-OR-yok (sürekli-β). (B) orta (OR 2.1-2.5; mutlak +9-12 pp; baz %10.3 üstüne ~2-2.5 kat). (C) küçük (BMI-z +0.16 ~1/6 SD; yağ +0.10). (Aleyhte) Braun -0.1/-0.2 null-küçük; Harley kız-ters -0.47 z orta-ters.
- **Dropout / kayıp veri:** (A) prenatal 375→7y-antropometri 308 (%18 kayıp) + çocuk-BPA 325; IPW-duyarlılık etki-değiştirmedi (Metin); (B) NHANES-ağırlıklı complete-case + eTab-duyarlılık (benzer); (C) 6y 482 + 8y 516 / 561 (%8-14 dalga-kaybı); kayıp-duyarlılığı benzer · ITT/per-protocol N/A (gözlemsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A-Fig1 BPA-dağılım boxplot (medyan-kırılımlar Tab1 ile aynı, ek-sayı yok); A-Fig akış-şeması S1-S2 (n-kayıp zinciri); B-Fig kuartil-prev-merdiveni (Q1-Q4 barları Tab2 ile aynı); C-Fig BPS/BPF-A/L eğrileri (Tab-dışı eğri, sayı Tab'da); Harley-Fig1 cinsiyet-tabakalı-tertil merdiveni (kız-ters / erkek-düz; sayılar Tab3 ile aynı).
- **Taranan ama dosyaya girmeyen (arama-izi):** Stalder-saç-meta + Kivimäki-benzeri üst-meta bu-üçlüde YOK (BPA-üst-meta null/karışık yön-notu); Vafeiadi-RHEA 4y + Hoepner-destek DEHP-kovaryet + Valvi-INMA 4y-pozitif + Philippat-Fransız-erkek-null + MIREC-WHR + Wuhan-süt-metabolit + Minhang-metilasyon-aracılık + 0-3ay-BAZ-null yön-notları (bağımsız-tekrar-değil veya Fig-açılmadı).
- **Metabolit-heterojenite özeti (Fig-sayılarıyla):** tutarlı-pozitif: BPS (C'de üst-yarım +0.16 z / +0.104 yağ / A-L-düşük; Jacobson-NHANES 2013-16 ln-BPS→obezite OR 1.16 [1.02-1.32] yön-notu; Zhang-NHANES 2011-16 BPS-üst-kvartil BMI +1.63 [0.61-2.65] / WC +3.19 [0.64-5.73] yön-notu). Kısmi/ikili: BPF (C'de saptandı-vs-saptanmadı yağ/leptin-pozitif; Liu-NHANES 2013-14 BPF-null vs BPA-pozitif ayrışması yön-notu). Tutarsız-null: BPA (A'da prenatal-FMI/WC-pozitif AMA BMIZ-null + çocukluk-null; B'de kesitsel-pozitif AMA plato + ırk-bağımlı; C'de sürekli-null + yalnızca-izole-6y-p). Yön-karşıtlığı: A-prenatal-kız-pozitif (FMI) vs Harley-prenatal-kız-ters (BMI-z -0.47) vs Braun-kız-ters (-0.4/-0.6) — aynı-pencerede (prenatal) cinsiyet-yönü kohort-arası ters; 9y-eşzamanlı-pozitif (Harley OR 4.20) vs 5y-eşzamanlı-null — aynı-kohort-içi zaman-tutarsızlığı.
- **Harley-tavanı (TEKRAR-TAVANI, Fig-düzeyi):** aynı-CHAMACOS yeniden-analizler bağımsız sayılmaz: Harley-2017-ftalat (n=345, MEP-karışım) + CHAMACOS-büyüme-mixture (n=335, 2-14y) + CHAMACOS-karışım (ftalat+paraben+fenol) — aynı-kohort + kısmi-örtüşük-örneklem → tavan-dışı. Bağımsız-adaylar (RHEA 500-çift, CCCEH-uzantı, HOME-uzantı, INMA, MIREC) bu-kayıtta Fig-doğrulanmadı → sayılmaz (yalnızca tavan-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Üç bağımsız-pencerede (prenatal-CCCEH n=375→308, 7y; ulusal-kesit N=2838, 6-19y; çocuk-EDC n=561, 6/8y) Fig/Tab-düzeyinde metabolit-spesifik ayrışma vardır: prenatal-BPA sürekli-dozda 7y yağ-kompartımanına özgü-pozitiftir (FMI +0.31 [0.01-0.60] / %BF +0.79 [0.03-1.55] / WC +1.29 [0.29-2.30], BMIZ-null üstüne) ve kız-vurguludur (FMI +0.48 vs +0.06, int p=0.04); kesitsel-BPA eşik-plato-pozitiftir (Q2-Q4 OR 2.22/2.09/2.53, prev +9.8/+8.7/+12.0 pp, beyaz-gradient); çocuk-BPS/BPF ikili-pozitiftir (BMI-z +0.16 / yağ +0.104 / A-L-düşük) ve BPA-sürekli-null üstüne ikame-sinyali taşır. Doz-eğrileri lineer-değildir (A-tertil-NS + B-plato + C-eşik).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Hiçbir satır eklemli ülke-düzeyi BPA-serum + obezite-prevalans JOINT-SERİSİ göstermez (kohort-içi + kesitsel-havuzdur). Q4-OR 2.53 "2.5-kat-risk" gibi okunamaz (baz %10.3 üstüne görece-odds; GA 1.72-3.74; mutlak +12 pp; ırk-bağımlı-beyaz). A'daki +0.31/+0.79/+1.29 "sürücü" kanıtı DEĞİLDİR (BMIZ-null + tertil-NS + tek-spot + %18-kayıp + BIA-tavanı). C'deki +0.16/+0.104 "BPS-obez yapar" kanıtı DEĞİLDİR (ikili-kaba-sınıflama + 2y-izlem + BPA-düşüş-dönemi). B'deki kesit KESİTSEL≠PROSPEKTİF kuralı gereği insidans-kanıtı sayılmaz. Abstract OR/β cümleleri Fig-verisi değildir; bu kayıt hiçbir abstract-sayıyı VERİ'ye almadı.
- **Nedensellik etiketi (K6):** KATKILI (zayıf-orta, prenatal/çocuk-pencere-amplifikatörü; en-iyi-ihtimalle) — sürücü DEĞİL · **Gerekçe:** prospektif zaman-sırası (A+C) var ama müdahale yok; etki küçük-orta ve metabolit/cinsiyet/pencere-bağımlı (BPA-plato + BPS-pozitif/BPA-null + kız-ters/erkek-null); rezidüel konfounder yazarca itiraflı; Braun-null + Harley-ters sürücü-eşiğini kapatır
- **Ters nedensellik kontrolü (K7 — KISA-YARILANMA + DİYET-KONFOUNDER, uygulanabilir EVET; ayrıştırıcı veri KISMEN):** Olumlu: prenatal-maternal-idrar tasarımı (A) çocuk-adipozitesi→idrar-seyreltme zincirini KIRAR (maruziyet doğumdan-önce); (A)'da 2×-gebe-benzeri + ΣDEHP/DDE/OP/PBDE-duyarlılık + prepregnancy-BMI/doğum-ağırlığı/gestasyonel-yaş-ayarlı + IPW; (B)'de kalori/TV/kotinin/kreatinin-ayarlı + diğer-fenol-negatif-kontrolü; (C)'de yaş-cinsiyet/BMI-ayarlı. Olumsuz: (i) yarılanma saatler-mertebesinde → 1× (B/C) / 1×-gebe (A-prenatal tek-spot + çocuk 3/5y tek-spot) kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI; ICC 0.09-0.27 bandı, A-tartışmada itiraflı; kreatininsiz-zayıflama Braun'da null'a-sönme); (ii) konserve/gazoz/işlenmiş-gıda ortak-kaynağı = hem BPA hem enerji-yoğun-diyet (DİYET-KONFOUNDER ayrıştırılamadı; A'da diyet-verisi YOK-itiraflı, B'de FFQ-kısa + TV/kalori-ayarlı ama ambalaj-detayı YOK, C'de diyet-ayarlı-değil); (iii) kreatinin-düzeltmesi BMI ile sahte-ilişki (Haines/Christensen-uyarısı; B'de kreatinin-ayarlı, C'de kreatinin-ayarlı, A'da sg-ayarlı + kreatinin-duyarlılık); (iv) %18 (A) + NHANES-ağırlık (B) + %8-14 (C) kayıp + tek-şehir (A/C) kümelenmesi. K7 **kapatılamadı** — ama null/ters-yönünde tavan, sürücü-lehine-tavan değil
- **KESİTSEL≠PROSPEKTİF:** (B) + Harley-9y-eşzamanlı + Lee-6y-kesit sayıları bu-hükme GİREMEZ (kural gereği yalnızca tavan-notu; insidans-hanesine yazılmadı)
- **TEK-SPOT-TAVANI:** 1×-gebe/çocuk-idrarı bile kronik-maruziyet-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. Karışım-null/negatif (A-ΣDEHP-kovaryet-değiştirmedi; C-karışım-BKMR/WQS-duyarlı) doz-atfını zayıflatır
- **İkame-tavanı:** BPA-düşüşü (Ye-GM-aralığı + NHANES-ortanca -%29 bandı yön-notu) maruziyet-azalış-kanıtı DEĞİL; BPS/BPF-ubikiter-artışı toplam-bisfenol-yük-tavanını korur; "BPA-free = risksiz" okuması YASAK. ΣDEHP-ters + non-DEHP-null ayrışması toplam-yük-sürücüsünü taşımaz
- **İnsana çeviri mesafesi:** Doz-mesafesi KÜÇÜK-ORTA (çevresel idrar-düzeyi, Salinas/NYC/Seul/NHANES-genel-popülasyon; mesleki-altı; matriks-içi ~1 kat); bağlam-mesafesi BÜYÜK (CCCEH-iç-şehir-Azınlık + NHANES-kesitsel + EDC-Seul-tek-merkez + %18-kayıp → genel-popülasyona genellenemez; obezite-bazı %17.8-%59 ile kohort-bağımlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Hoepner 2016:** "Prenatal BPA may contribute to developmental origins of adiposity (FMI/%BF/WC); BMI-based measures miss fat-compartment effect; follow-up needed." Nedensellik iddia etmez ("may", "suggest").
- **Trasande 2012:** "Higher urinary BPA associated with obesity (Q2-Q4 OR ~2.1-2.5); white-stratified; other phenols null; reverse causation cannot be ruled out (dietary intake / fat-store)." Nedensellik iddia etmez.
- **Lee 2024:** "Increased BPS/BPF associated with higher fat mass/leptin, lower adiponectin/A-L; BPA inconsistent (declining levels)." Nedensellik iddia etmez.
- **Veriyle uyumlu mu:** kısmen. Kohort-Fig/Tab ile UYUMLU (çoklu-sonlanım + doz-eğim + yaş-trajektori + metabolit-ayrışma + null/ters cephesi); "popülasyon-sürücüsü" genellemesiyle UYUMSUZ (örneklem-seçilmiş, etki-küçük/alt-grup-bağımlı, eklemli-seri + PAF YOK, yazarların-kendi-ihtiyatı var).
- **Fark nerede:** Yazarlar "associated/may/need-follow-up" dili kullanır; veri yalnızca prenatal/çocuk-pencere alt-grup-amplifikatörüdür; ekolojik-yük hesabı YOKTUR. Trasande-tartışma ters-nedensellik itirafı + Harley-tartışma kreatinin-uyarısı bu-kayıtta tavan-hükmüdür.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Üç kohort da non-randomize; maruziyet spot-idrar (yarılanma-saatler, gestasyonel-seyreltme + emzirme-transferi ölçülmedi); (A) %18 + (C) %8-14 kayıp-izlem (seçim-yanlılığı; IPW/duyarlılık-benzer ama kalıntı); (A) 7y-BIA Tanita ayak-ayak DXA-değil (hidrasyon-duyarlı; Horlick-başarısız); diyet/SES FFQ/kısa-anket (PVC/ambalaj-konfounder yanlış-sınıflama; A'da diyet-YOK, B'de kısa, C'de ayarlı-değil); tek-şehir/tek-merkez (A/C) + kesitsel-tek-nokta (B)
- **İstatistik sorunlar:** Çoklu-analit (BPA/BPS/BPF + ΣDEHP) × çoklu-sonlanım (BMIZ/FMI/%BF/WC/kategorik/adipokin) × çoklu-tabaka (cinsiyet × yaş × puberte × ırk) — düzeltme YOK; GA-alt-sınırları 1.0/0'da (A-T3 FMI -0.14-1.09, %BF -0.86-2.32, WC -0.20-4.06; B-Q3-alt 1.48'de sağlam ama Q2=Q3-plato; C-p=0.044 sınırda) kırılgan; B-ırk-etkileşimi (beyaz-anlamlı/diğer-NS) + A-sex-int (FMI p=0.04, diğer NS) + C-ikili-kaba post-hoc; non-monoton-plato + eşik-artefaktı (kreatinin-ayar-aç/kapa yön-değişimi Braun'da + Harley'de büyütme)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** (A) NIH P01ES09600 + EPA R82702701/RD83450901 + NIEHS RC2ES018784 + PepsiCo-fellowship (E.M.W., beyanlı); (B) NIH + NYU (beyanlı); (C) NRF/Seul-Üniv (beyanlı). Beyanlı-ücretli-bilirkişilik YOK
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (A + Guo-WC + Valvi-4y-pozitif + Wuhan-trajektori yön-notu) + yön-karşıtlığı VAR (Braun-null + Harley-kız-ters + Sheyang-BPA-null + 0-3ay-BAZ-null + Minhang-tek-spot-tavanlı) ama TAM-replikasyon YOK: doz-kesimi (log2/log10/tertil/kuartil/ikili/SD) farklı, cinsiyet-yönü kohort-arası ters, DDE/PCB-sıralaması tutarsız, kreatinin/sg-metriği farklı. Harley-tekrarı AJAR-borcu: Fig-düzey bağımsız-tekrar YOK (bu-üçlüde B ters-yönde değil ama kesitsel; A-C ikisi prospektif ama metabolit-farklı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (T426 Fig-tarama kaydı; iddia-defterine satır yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (aynı gerekçe)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Vafeiadi-RHEA 2016 PMID 26821262 (n=500, 4y-WC/deri-kıvrım; Fig-gerekli)
  - Guo-2020 PMID 32135373 (n=430, 7y-WC +0.508 / OR-trend; tam-metin-Fig-gerekli)
  - Valvi-INMA 2013 (4y-BMI/WC-pozitif; Fig-gerekli)
  - Jacobson-Trasande 2019 PMID 315029 (NHANES 2013-16 BPS-OR; Fig-gerekli)
  - Liu-Lancet Planet Health 2017 (NHANES 2013-14 BPA-Q4-OR-1.78; Fig-gerekli)
  - Zhang-ESPR 2024 (NHANES 2011-16 BPS-BMI +1.63; Fig-gerekli)
  - SEPAGES 2024 PMID 38728218 (havuzlanmış-tekrarlı; Fig-gerekli)
- **Açtığı veri açığı:** (1) Eklemli bisfenol-serum + obezite-prevalans joint-serisi YOK; (2) PAF TAHMİNİ YOK; (3) tekrarlı-idrar (≥3×-gebe + çocukluk) + DXA-yağ-kütlesi + PVC-diyet-ayarlı lipofilik-tavanı-kapatan kohort YOK; (4) ikame-kimyasallar (BPS/BPF/BPAF) × prospektif-%yağ joint-serisi YOK; (5) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK
- **Dokunulmayanlar:** ledger / Z-skor / sentez / iddia-defteri / INDEX / chunk / peer / trap / omurga — hiçbirine yazılmadı; yalnızca bu yeni dosya yazıldı
