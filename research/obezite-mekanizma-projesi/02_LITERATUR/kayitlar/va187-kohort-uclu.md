# T429 VA-187 — FR-KOHORT-ÜÇLÜSÜ (PBDE/OPFR) + DOZ-YANIT (Figür Düzeyinde)

> T429 tek-görev kaydı. Şablon: `99_SABLONLAR/calisma-kaydi.md`. Kural: Figür+supplement, asla abstract (abstracttan sayı alınmadı, abstract cümlesi VERİ'ye girmedi). Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı. Omurga yeniden okunmadı; aynı Fig'e ikinci iddia yazılmadı.
> Kapsam: FR (flame retardant)-kohort-üçlüsü (A-prospektif + B-kesitsel + C-çocuk-tekrarlı) + doz-yanıt Fig düzeyi + metabolit-heterojenitesi + aleyhte-veri.
> Analit: PBDE (BDE-47/99/100/153, Σ4PBDE) + OPFR (BCIPP/BCEP/BDCPP/DBUP/DPHP).

---

## KÜNYE
- **Başlık:** FR-kohort-üçlüsü: (A) Erkin-Cakmak-CHAMACOS prenatal/çocukluk-PBDE→7y adipozite + (B) Li-NHANES 2017-18 OPFR-idrar→obezite/BMI + (C) Kupsco-CCCEH kord-PBDE→5-14y BMIz — doz-yanıt Fig düzeyi
- **Yazarlar / yıl / dergi:**
  - (A-prospektif) Erkin-Cakmak A ve ark. / 2015 / Environ Health Perspect 123(6):636-642 — CHAMACOS Salinas doğum kohortu
  - (B-kesitsel) Li H ve ark. / 2024 / Metabolites 14(2):124 — NHANES 2017-2018 yetişkin kesiti
  - (C-çocuk) Kupsco A ve ark. / 2022 / Environ Health 21:82 — CCCEH New York iç-şehir doğum kohortu
- **DOI / PMID:**
  - (A) 10.1289/ehp.1408417 / PMID 25738596 / PMCID PMC4455588
  - (B) 10.3390/metabo14020124 / PMID 38393016 / PMCID PMC10890692
  - (C) 10.1186/s12940-022-00893-5 / PMID 36076289 / PMCID PMC9454187
- **Tam metne erişildi mi:** evet / evet / evet (A: PMC tam-metin Tab1-Tab2+Fig1-Fig2+S1-S6; B: PMC tam-metin Tab1-Tab4+Fig1-Fig3+S1-S2; C: PMC tam-metin Tab3-Tab5+Fig+S1-S7; üçünde de abstract cümlesi VERİ'ye alınmadı)
- **Supplement okundu mu:** evet (A: Tab S1 izlem-obezite-trendi + S2 kongener-GM + S3 korelasyon + S4 maternal-null + S5 cinsiyet-WC + S6 yaş-dalga; B: Tab S1-S2 kuartil-dağılım + Fig S1 GAM-eğrisi; C: Tab S1 kayıp + S2-S7 duyarlılık/trajektori + Fig S2-S3 büyüme-eğrisi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T429 VA-187 worker
- **Geri çekilme notu:** Europe PMC 2026-11-06 izi: (A) `ppublish`, correction PMC4829980 (A68 erratum, sonuç-değiştirmez), retraction YOK; (B) YOK; (C) YOK
- **Arama izi:** Europe PMC REST `TITLE_ABS:(PBDE AND obesity AND cohort)` (Hit 9, ilk-25) + `TITLE_ABS:(OPFR AND obesity)` (Hit 12) + `TITLE_ABS:(organophosphate flame retardant AND BMI)` (Hit 3); Fig/Tab düzeyi yalnızca tam-metinden alındı

## SINIFLANDIRMA
- **D kodu:** D3 (prospektif doğum-kohortu + kesitsel-ulusal + çocuk-tekrarlı-boyuna üçlüsü; prenatal-pencere + eşzamanlı-pencere + 5-14y-penceresi)
- **E kodu:** E1 (çevresel doz; maternal/çocuk serum ng/g-lipid + yetişkin/kordon spot-idrar/plazma ng/mL, lipid/kreatinin-ayarlı) · **Gerekçe:** kullanılan doz = kohort-içi gözlenen çevresel dağılım (A-maternal Σ4PBDE GM 25.35 + çocuk 83.03 ng/g; B-idrar BCEP-GM 1.046 / DPHP 0.764 / BCIPP 0.335 ng/mL; C-kordon 80p eşik BDE-47 78.6 / Σ 112 ng/mL) ; insanda ölçülen aralık = aynı matriks (gebe/çocuk serumu, NHANES genel-popülasyon idrarı, kordon plazması) ; oran = ~1 kat (matriks-içi; mesleki-yüksek-doz YOK)
- **İlgili katman(lar):** L1 (popülasyon epidemiyolojisi) + L3 (kohort izlem) + L9 (gelişimsel programlama, prenatal-pencere) + L8 (ksenobiyotik/endokrin müdahale)
- **İlgili hipotez kartı/kartları:** H-OBS-FR (alev-geciktirici; kart-no bu kayda yazılmadı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel çevresel model)

## TASARIM
- **Model sistemi:** (insan; üç kohort)
  - (A) CHAMACOS: Salinas-Vadisi düşük-gelirli Latina gebe (1999-2000 kayıt) + çocuk; erkek %44.2 / kız %55.8
  - (B) NHANES 2017-2018: ABD temsilî ≥18y yetişkin; erkek %49.2 / kadın %50.8; Meksika %15.4 / Hispanik %9.2 / Beyaz %33.7 / Siyah %22.3
  - (C) CCCEH: NYC Kuzey-Manhattan/Güney-Bronx Afrika-Amerikan + Dominik gebe + çocuk (1998-2006 kordon); tam-analiz 289 çift
- **n:** toplam 224+1334+289 = 1847 analiz (A: prenatal 224 / çocuk-7y 216 / GEE 224 ort-3.8-ölçüm; B: 1334 [kuartil ~333/grup]; C: 289 [541 BMI-havuzundan kordon-tam]) ; **grup başına** A-sürekli-log10 + kuintil, B-log2-sürekli + kuartil, C-80p-ikili (yüksek ~58 / düşük ~231) ; **biyolojik replikat** 224 / 1334 / 289 ; teknik replikat yok
- **Süre:**
  - (A) gebelik (26.7±2.6 hf + doğum) → 2y/3.5y/5y/7y (7.1±0.3y sonlanım; ~7y izlem)
  - (B) kesitsel (tek-zamanlı idrar + antropometri; 2017-18 havuzu; izlem YOK)
  - (C) kordon → 5-14y tekrarlı (ort ~7-9 ölçüm/çocuk; ~9y izlem)
- **Maruziyet / müdahale:** (A) maternal + 7y-çocuk serum 10-PBDE (BDE-17/28/47/66/85/99/100/153/154/183), birincil Σ4PBDE (47/99/100/153, deteksiyon ≥%90); GC-izotop-IDHRMS; LOD BDE-47 0.3-2.6 / diğer 0.2-0.7 ng/g; lipid-ayarlı + log10; (B) spot-idrar 5-OPFR (BCIPP/BCEP/BDCPP/DBUP/DPHP; TBBA %93.8 <LOD-dışı); HPLC-MS/MS; LOD 0.1 ng/mL; kreatinin-kovaryet + log2; (C) kordon plazma BDE-47/99/100/153 + ΣPBDE; GC-MS; 80p-ikili (BDE-47 78.6 / 99 16.8 / 100 10.5 / 153 8.67 / Σ 112 ng/mL) + sürekli + qg-comp-karışım
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** maruziyet-içi doz-karşılaştırma (A-log10-sürekli + kuintil + düşük-ref; B-log2-sürekli + kuartil Q1-ref + GAM; C-düşük-80p-ref + 25p-mixture-ref); plasebo YOK (gözlemsel)
- **Randomizasyon:** yok / **Körleme:** katılımcı — / uygulayıcı — (antropometri kör: A-eğitimli-personel triplike, B-NHANES protokol, C-klinik kör protokol) / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** (A) 7y BMIz + bel-z + fazla-kilo (≥85p) / obez (≥95p) + GEE 2-7y tekrarlı; (B) BMI-sürekli + obezite (≥30) + TG/TC/HDL/LDL-sekonder; (C) 5-14y ortalama-BMIz + BMIz-trajektori (yaş + yaş²-etkileşim) + sex/etnisite-tabaka (çoklu-sonlanım şerhli)
- **Ölçüm yöntemi:** tartı/stadiyometre/bel (triplike-ort) + CDC-2000 z-skoru + BIA-yok (A/C antropometri; B NHANES) ; serum SPE-GC-HRMS (CDC) + idrar enzim-hidroliz-SPE-HPLC-MS/MS (CDC) ; lineer/lojistik-miks + GEE-robust + GAM-smooth + qg-comp/BKMR-benzeri
- **Kayıt (registry) no ve protokol uyumu:** CHAMACOS kohort-protokolü + NHANES temsilî-örneklem protokolü + CCCEH kohort-protokolü; FR-obezite hipotezi sonradan-eklenmiş gözlemsel analiz (K9 ikincil-hipotez bayrağı; sonlanım-kayması değerlendirilemedi-açık)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanmaz (insan kohort üçlüsü)
Hücre çalışması ise (§3.4): uygulanmaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

Yalnızca tam-metin Tablo/Figür+supplementten (abstract kullanılmadı):

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (maruz) | Mutlak fark | % fark / OR | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (A) 7y BMIz, maternal Σ4PBDE 10-kat (overall) | referans (sürekli) | β -0.08 | -0.08 z | — | %95 GA -0.41,0.25, NS | A-Suppl-Tab-S4 |
| (A) 7y BMIz kız / erkek, maternal Σ4PBDE | ref (cinsiyet-tabakalı) | kız -0.41 / erkek +0.26 | -0.41/+0.26 z | — | kız -0.87,-0.05* / erkek -0.19,0.72; int p=0.04 | A-Fig1A |
| (A) 3.5y BMIz kız / erkek, maternal BDE-153 | ref | kız -0.64 / erkek +0.99 | -0.64/+0.99 z | — | kız -1.23,-0.06 / erkek 0.32,1.66; int p<0.01 | A-Suppl-Tab-S6 |
| (A) 7y BMIz / bel-z, çocuk Σ4PBDE 10-kat | referans | β -0.44 / -0.35 | -0.44 z / -0.35 z | — | -0.83,-0.06 / -0.66,-0.04, p<0.05 | A-Tab2-adj |
| (A) 7y fazla-kilo OR, çocuk Σ4PBDE | ref | OR 0.36 | — | -%64 odds | 0.14-0.94, p<0.05 | A-Tab2-adj |
| (A) 7y BMIz / bel-z, çocuk BDE-153 10-kat | referans | β -1.15 / -0.95 | -1.15 z / -0.95 z | — | -1.53,-0.77 / -1.26,-0.64, p<0.05 | A-Tab2-adj |
| (A) 7y BMIz kuintil BDE-153 Q1→Q5 | Q1 ref | monoton-azalış | — | — | Fig-eğrisi (sayı Tab2 ile aynı, ek-sayı yok) | A-Fig2 |
| (A) 7y BMIz çocuk BDE-47 / 99 / 100 | referans | β -0.25 / -0.26 / -0.31 | -0.25/-0.26/-0.31 z | — | -0.61,0.11 / -0.59,0.07 / -0.68,0.06, NS | A-Tab2-adj (aleyhte) |
| (B) BMI, log2-BCEP / log2-BDCPP (full) | referans | β +0.27 / +0.56 | +0.27 / +0.56 kg/m2 | — | 0.02-0.52 p=0.0338 / 0.25-0.87 p=0.0004 | B-Tab3-Model2 |
| (B) obezite OR, log2-BCEP / BDCPP (full) | ref | OR 1.10 / 1.19 | — | +%10 / +%19 odds | 1.02-1.18 p=0.0096 / 1.09-1.30 p=0.0001 | B-Tab4-Model2 |
| (B) BMI BCIPP / DBUP / DPHP (full-null) | referans | β +0.17 / +0.07 / -0.08 | +0.17/+0.07/-0.08 | — | -0.15,0.49 / -0.28,0.41 / -0.40,0.24, NS | B-Tab3-Model2 (aleyhte) |
| (B) obezite BCIPP / DBUP / DPHP (full-null) | ref | OR 1.02 / 1.04 / — | — | +%2/+%4 | 0.93-1.11 / 0.95-1.14, NS (DPHP Model1 1.09 anlamlı→full-sönme) | B-Tab4-Model2 (aleyhte) |
| (B) TG, log2-DPHP | referans | β -7.41 mg/dL | -7.41 | — | -12.13,-2.68 p=0.0022 (ters-lipid) | B-Metin-Tab5 |
| (B) GAM BCEP / BDCPP → obezite eğrisi | — | non-lineer | — | — | Fig S1 eğri (Tab-dışı-eşik, sayı Tab3/Tab4 ile aynı) | B-Fig-S1 |
| (B) maruziyet GM | — | BCEP 1.046 / DPHP 0.764 / BCIPP 0.335 / BDCPP 0.136 / DBUP 0.132 ng/mL | — | — | %95 GA Tab2'de; kreatinin medyan 118 mg/dL | B-Tab2+Fig2 |
| (C) ort-BMIz 5-14y, high-vs-low Model2 | düşük-80p ref | BDE-47 -0.24 / 99 -0.06 / 100 -0.10 / 153 -0.13 / Σ -0.20 | -0.24/-0.06/-0.10/-0.13/-0.20 z | — | -0.55,0.07 / -0.37,0.26 / -0.42,0.21 / -0.47,0.22 / -0.52,0.11, hepsi NS | C-Tab3-Model2 |
| (C) ort-BMIz Model1-minimal (kırılgan) | ref | -0.38 / -0.29 / -0.22 / -0.35 / -0.35 | -0.38/-0.29/-0.22/-0.35/-0.35 | — | -0.69,-0.06 / -0.61,0.02 / -0.54,0.10 / -0.67,-0.03 / -0.67,-0.03, **/* | C-Tab3-Model1 |
| (C) karışım qg-comp toplam-etki | 25p ref | psi -0.09 | -0.09 z | — | -0.25,0.07 p=0.27 NS | C-Metin |
| (C) trajektori BDE-100×yaş (BMI-çıplak) | ref | β -0.42 | -0.42 | — | -0.82,-0.03 p=0.03 izole (BMIz'de -0.10 p=0.07 sınırda) | C-Suppl-Tab-S5 (aleyhte-izole) |
| (C) sex / etnisite-etkileşim | ref | ~0 | ~0 | — | int p 0.14-0.73 hepsi NS | C-Tab5 |
| (Destek-maruziyet) A-GM maternal/çocuk Σ4PBDE | — | 25.35 (22.42,28.65) / 83.03 (74.80,92.17) ng/g | — | — | korelasyon maternal-çocuk r=0.27; BDE-47-baskın | A-Tab1+Metin |
| (Destek-maruziyet) A-obezite-bazı 2y→7y | — | %16.4 → %29.1 → %33.0 → %34.4 obez | +18.0 pp 2→7y | — | n 207/203/209/221; +fazla-kilo %18.6 (7y) | A-Suppl-Tab-S1 |
| (Destek-maruziyet) B-baz BMI 29.42±7.88 + C-kordon-80p | — | B-obez-tavanı + C-eşik listesi yukarıda | — | — | B-Tab1 + C-Tab3-notu | B-Tab1 / C-Tab3 |

- **Dağılım ölçüsü:** adj-β ±%95 GA + adj-OR ±%95 GA (üçünde de SEM değil). Ham SD: (A) Tab1 maternal/çocuk-GM ±GA + 7y-obez %34.4; (B) Tab1 yaş 45.19±17.59 + BMI 29.42±7.88 + GM ±GA; (C) Tab3 beta ±GA + mixture-psi ±GA.
- **Baz değer (baseline) ve mutlak ölçek (K8):** (A) baz Tab1 + S1: maternal-GM 25.35 / çocuk-GM 83.03 ng/g; 7y-obez %34.4 + fazla-kilo %18.6; mutlak β'lar küçük-ters (Σ -0.44 z ~1/3 SD; BDE-153 -1.15 z ~1 SD). (B) baz Tab1-Tab2: BMI 29.42±7.88 + kreatinin 118 mg/dL + GM'ler yukarıda; mutlak +0.27/+0.56 kg/m2 küçük (bazın ~1/30-1/14'ü); OR'lar baz-obezite üstüne görece (+%10/+%19). (C) baz 289-çift + 541-havuz: kordon-80p eşikler yukarıda; mutlak -0.06/-0.24 z sıfır-küçük (GA-sıfırı-kapsar). OR/β'lar baz üstüne görece; Q1/düşük-ref mutlakları Tab1-Tab2'de.
- **Doz–yanıt (K4):** kaç doz seviyesi (A) log10-sürekli + kuintil (Fig2); (B) log2-sürekli + kuartil + GAM-smooth; (C) 80p-ikili + sürekli + qg-comp-kartil + yaş-etkileşim · monotonik mi (A) BDE-153-MONOTONİK-AZALIŞ (Q1→Q5 merdiven, Fig2) + maternal-SEX-SPLIT (kız-negatif/erkek-pozitif, lineer-değil); (B) NON-LİNEER (GAM Fig S1 eğri; BCEP/BDCPP-artan ama plato-eşikli, BCIPP/DBUP/DPHP-düz-null); (C) DOZ-YOK (yüksek-düşük farkı ~0, mixture-psi -0.09 NS, trajektori-eğim ~0) · eğrinin şekli lineer-değil (A-azalan-merdiven + B-ters-U/plato-eşik + C-düz-null)
- **Zaman seyri:** (A) prenatal→7y sürer (maternal-sex-split 2y'den-7y'ye GEE-süreklilik Fig1B; çocuk-eşzamanlı-ters 7y-tek-nokta); (B) zaman-sırası YOK (tek-zamanlı). (C) kordon→5-14y sürer (fark 5y'de ~-0.2→14y'de ~-0.2 sabit; yaş-etkileşim ~0, BDE-100-BMI-izole-hariç).
- **Etki büyüklüğü (standardize):** (A) maternal-sex-split küçük-orta (kız -0.41 ~1/3 SD / erkek +0.26 ~1/4 SD); çocuk-BDE-153 büyük-ters (-1.15 ~1 SD; Σ -0.44 ~1/3 SD). (B) küçük (BMI +0.27/+0.56 ~1/30-1/14 SD; OR 1.10/1.19 baz üstüne +%10/+%19). (C) sıfır-küçük (yüksek-düşük -0.06/-0.24 ~1/15-1/5 SD; GA-sıfırı-kapsar; mixture -0.09 NS). (Aleyhte) maternal-overall -0.08 + BDE-47/99/100-null + C-tümü-null küçük-sıfır.
- **Dropout / kayıp veri:** (A) 601-gebe→531-canlı→224-analiz (%58-kayıp; IPW-duyarlılık-benzer; kız/ağır-düşük-doğum seçim-farkı Metin'de) + 7y-çocuk-serum 216; (B) 9254→1767→1334 (%86-eleme; idrar-eksik 6466 + <18/gebe-dışı + kovaryet-tam; ağırlıklı-duyarlılık-benzer); (C) 541-BMI-havuzu→289-kordon-tam (%47-kayıp; IPW + çoklu-atama-10-imputasyon-benzer) · ITT/per-protocol N/A (gözlemsel).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A-Fig1A/B sex-split-nokta/GA (sayılar Suppl-Tab-S4/S5 ile aynı, ek-sayı yok); A-Fig2 kuintil-merdiveni (sayılar Tab2 ile aynı); B-Fig2 idrar-dağılım + Fig3 korelasyon (r DPHP-BDCPP 0.579; sayılar Tab2 ile aynı); B-Fig-S1 GAM-eğrisi (Tab-dışı-eşik, sayı Tab3/Tab4'te); C-Fig-S2/S3 trajektori-eğrileri (yüksek-mavi/düşük-kırmızı; sayılar Tab4/S5 ile aynı).
- **Taranan ama dosyaya girmeyen (arama-izi):** Vuong-HOME-2016 prenatal-PBDE→8y-BMI (n=318; Fig-açılmadı, yön-notu); Hoffman-PIN3 laktasyon-PBDE→erken-çocukluk (yön-notu); Chen-2022 prenatal-düşük-doz→6y-adiposite + Guo-2020 kordon→7y (kapalı-tam-metin, sayı VERİ sayılmadı); Xu-2025 genç-erkek-OPFR (PMC12538333, Fig-açılmadı, yön-notu); Shi-2026 OPFR-meta (yön-notu, Fig-gerekli).
- **Metabolit-heterojenite özeti (Fig-sayılarıyla):** tutarlı-ters: BDE-153-çocuk (A'da -1.15 [-1.53,-0.77] / -0.95 WC + Q1-Q5-monoton + C'de Model1 -0.35 anlamlı→Model2 -0.13 sönme, yön-tutarlı-negatif). Kısmi/null: BDE-47/99/100-çocuk (A'da -0.25/-0.26/-0.31 hepsi-NS + C'de -0.24/-0.06/-0.10 hepsi-NS, BDE-153'ten-ayrışır). Cinsiyet-ayrışması: maternal-prenatal (A'da kız -0.41 [-0.87,-0.05] vs erkek +0.26 [-0.19,0.72] int p=0.04; 3.5y-BDE-153 kız -0.64 vs erkek +0.99 int p<0.01) vs kordon (C'de sex-int p 0.38-0.47 hepsi-NS) — aynı-pencere (prenatal) kohort-arası-ters. OPFR-pozitif: BCEP (+0.27 / OR 1.10) + BDCPP (+0.56 / OR 1.19) vs OPFR-null: BCIPP (+0.17 NS / OR 1.02 NS) + DBUP (+0.07 NS / OR 1.04 NS) + DPHP (BMI -0.08 NS / obezite-full-null, AMA TG -7.41 ters) — sınıf-içi-ayrışma. Yön-karşıtlığı: A-çocuk-ters (-1.15) vs B-yetişkin-pozitif (+0.56) vs C-kordon-null (-0.20) — aynı-analit-ailesi (FR) pencere/mat risks-arası-ters; PBDE-ters + OPFR-pozitif ikame-sinyali-taşır (PBDE-yasağı→OPFR-ikamesi-tavanı).
- **CHAMACOS-tavanı (TEKRAR-TAVANI, Fig-düzeyi):** aynı-CHAMACOS yeniden-analizler bağımsız sayılmaz: Warner-2013-7y (n=270, DDT/DDE-null-trend) + Warner-2014-9y (n=261, erkek-pozitif) + Hu-2025-mixture-erkek-MetS (n=505/381) — aynı-kohort + kısmi-örtüşük-örneklem → tavan-dışı. Bağımsız-adaylar (HOME-Vuong, PIN3-Hoffman, INMA-Valvi, MIREC-Gbemavo) bu-kayıtta Fig-doğrulanmadı → sayılmaz (yalnızca tavan-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Üç bağımsız-pencerede (CHAMACOS-prenatal/çocuk n=224/216, 7y; NHANES-yetişkin N=1334, 2017-18; CCCEH-kordon n=289, 5→14y) Fig/Tab-düzeyinde metabolit-spesifik ayrışma vardır: çocuk-PBDE SÜREKLİ-TERS'tir (BDE-153 -1.15 [-1.53,-0.77] / Σ -0.44 [-0.83,-0.06] + Q1-Q5-monoton-azalış, BDE-47/99/100-null üstüne); maternal-PBDE SEX-SPLIT'tir (kız -0.41 [-0.87,-0.05] / erkek +0.26 [-0.19,0.72] int p=0.04, overall -0.08 NS üstüne); yetişkin-OPFR EŞİK-POZİTİF'tir (BCEP +0.27 [0.02-0.52] / OR 1.10 [1.02-1.18] + BDCPP +0.56 [0.25-0.87] / OR 1.19 [1.09-1.30], GAM-non-lineer, BCIPP/DBUP/DPHP-null üstüne); kordon-PBDE SÜREKLİ-NULL'dur (yüksek-düşük -0.06/-0.24 hepsi-NS + mixture -0.09 p=0.27 + sex-int-NS). Doz-eğrileri lineer-değildir (A-azalan-merdiven + B-eşik-plato + C-düz-null).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Hiçbir satır eklemli ülke-düzeyi FR-serum + obezite-prevalans JOINT-SERİSİ göstermez (kohort-içi + kesitsel-havuzdur). BDCPP-OR 1.19 "risks-artışı" gibi okunamaz (baz-BMI 29.42±7.88 üstüne görece-odds; GA 1.09-1.30; mutlak +0.56 kg/m2 küçük; tek-spot + GA-alt-sınırı + non-lineer). A'daki -1.15/-0.44 "PBDE-korur" kanıtı DEĞİLDİR (eşzamanlı-çocuk-serumu + lipofilik-sekestrasyon + %58-kayıp + BIA-yok). C'deki -0.20/-0.09 "risksiz" kanıtı DEĞİLDİR (tek-kordon + 80p-kaba-kesim + Model1→Model2-sönme + %47-kayıp). B'deki kesit KESİTSEL≠PROSPEKTİF kuralı gereği insidans-kanıtı sayılmaz. Abstract OR/β cümleleri Fig-verisi değildir; bu kayıt hiçbir abstract-sayıyı VERİ'ye almadı.
- **Nedensellik etiketi (K6):** KATKILI-DEĞİL / KURULAMAZ (FR-için-null-ağırlıklı + ters/pozitif-ayrışık; en-iyi-ihtimalle PENCERE-SINIRLI) — sürücü DEĞİL · **Gerekçe:** prospektif zaman-sırası (A+C) var ama etki yönü pencere-bağımlı-ters (prenatal-sex-split / çocuk-ters / kordon-null / yetişkin-pozitif); müdahale yok; rezidüel konfounder yazarca-itiraflı; Kupsco-null + Erkin-maternal-overall-null + Li-3-null sürücü-eşiğini kapatır
- **Ters nedensellik kontrolü (K7 — LİPOFİLİK-SEKESTRASYON + KISA-YARILANMA + DİYET/KOZMETİK, uygulanabilir EVET; ayrıştırıcı veri KISMEN):** Olumlu: (A) prenatal-maternal-serum tasarımı (çocuk-adipositesi→maternal-seyreltme zincirini KIRAR) + 2×-gebe-benzeri + DDT/DDE-kovaryet + prepregnancy-BMI/doğum-ağırlığı/emzirme/diyet-aktivite-ayarlı + GEE-süreklilik + IPW; (B) yaş/cinsiyet/ırk/sigara/PIR/kreatinin-ayarlı + karışım-korelasyon + HDL-mediation-benzeri + GAM-non-lineer; (C) kordon-maruziyet→ileriye-trajektori (5-14y) + parite/SES/etnisite-ayarlı + 10-imputasyon + IPW + lipid-ayar-duyarlılık-benzer. Olumsuz: (i) PBDE yarılanma-yıllar (6-12y) → yağ-havuzu→serum-seyreltme (obez-çocukta-düşük-serum, TERS-YÖN-REZERVUARI; A-tartışmada itiraflı; C-tartışmada lipofilik-tavan); OPFR yarılanma-saatler-günler → 1×-spot (B) / 1×-kordon (C) kronik-maruziyeti temsil-ETMEZ (TEK-SPOT-TAVANI; ICC PBDE 0.27-kötü, OPFR ICC-yok, yazar-itiraflı); (ii) toz/mobilya/diyet + kozmetik/temizlik ortak-kaynağı = hem FR hem SES/diyet (KOZMETİK/SES-KONFOUNDER ayrıştırılamadı; A'da SES-PBDE-gradienti Tab1'de, B'de ürün-detayı YOK, C'de site-SES-gradienti); (iii) lipid/kreatinin-düzeltmesi BMI ile sahte-ilişki (A'da lipid-ayar + wet-weight-duyarlılık-benzer ama kırılgan; B'de kreatinin-kovaryet + seyreltme-uyarısı; C'de lipid-ayar-duyarlılık-benzer); (iv) %58 (A) + %86-eleme (B) + %47 (C) kayıp + tek-şehir/tek-ülke (A/C) + tek-zaman (B) kümelenmesi. K7 **kapatılamadı** — ama null/ters-yönünde tavan, sürücü-lehine-tavan değil
- **KESİTSEL≠PROSPEKTİF:** (B) + A-çocuk-eşzamanlı sayıları bu-hükme GİREMEZ (kural gereği yalnızca tavan-notu; insidans-hanesine yazılmadı)
- **TEK-SPOT-TAVANI:** 1×-idrar (B) / 1×-kordon (C) / 1×-gebe+1×-çocuk (A) bile kronik-maruziyet-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. Karışım-null (C-qg-comp -0.09 NS; A-BDE-korelasyon r>0.90-kolineer) doz-atfını zayıflatır
- **İkame-tavanı:** PBDE-yasağı (2004-penta-karışım) maruziyet-azalış-kanıtı DEĞİL; OPFR-ubikiter-artışı toplam-FR-yük-tavanını korur; "PBDE-free = risksiz" okuması YASAK. BDE-153-kalıcılık + BCEP/BDCPP-pozitifliği toplam-yük-sürücüsünü taşımaz
- **İnsana çeviri mesafesi:** Doz-mesafesi KÜÇÜK (çevresel serum/idrar-düzeyi, Salinas/NYC/NHANES-genel-popülasyon; mesleki-altı; matriks-içi ~1 kat); bağlam-mesafesi BÜYÜK (Salinas-düşük-gelirli-Latina + NHANES-kesitsel + CCCEH-iç-şehir-Azınlık + %47-58-kayıp → genel-popülasyona genellenemez; obez-bazı %34-%100 kohort-bağımlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Erkin-Cakmak 2015:** "Maternal PBDE sex-specific (boys-positive/girls-negative); child BDE-153 inverse; reverse causality possible (fat-dilution); puberty-follow-up needed." Nedensellik iddia etmez.
- **Li 2024:** "BCEP/BDCPP associated with obesity/BMI; DPHP inversely with TG; non-linear; prospective needed." Nedensellik iddia etmez ("might contribute", kesitsel-itiraflı).
- **Kupsco 2022:** "Cord PBDEs not associated with overall/trajectory BMIz; no sex/ethnicity-modification; experimental-null vs human-mixed." Nedensellik iddia etmez ("no evidence", "mixed").
- **Veriyle uyumlu mu:** kısmen. Kohort-Fig/Tab ile UYUMLU (çoklu-sonlanım + doz-eğim + yaş-trajektori + metabolit-ayrışma + null/ters cephesi); "popülasyon-sürücüsü" genellemesiyle UYUMSUZ (örneklem-seçilmiş, etki-küçük/alt-grup-bağımlı/ters-yönlü, eklemli-seri + PAF YOK, yazarların-kendi-ihtiyatı var).
- **Fark nerede:** Yazarlar "associated/may/need-follow-up" dili kullanır; veri yalnızca pencere-özgü-alt-grup-sinyalidir (prenatal-sex-split / çocuk-ters / kordon-null / yetişkin-eşik-pozitif); ekolojik-yük hesabı YOKTUR. Erkin-tartışma ters-nedensellik-itirafı + Li-tartışma statik-örnek-itirafı + Kupsco-tartışma deneysel-insan-uyumsuzluğu bu-kayıtta tavan-hükmüdür.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Üç kohort da non-randomize; maruziyet tek-pencere (A: 1×-gebe + 1×-7y; B: 1×-spot-idrar; C: 1×-kordon; yarılanma-uyumsuzluğu: PBDE-yıllar vs OPFR-saatler); gestasyonel-seyreltme + emzirme-transferi kısmi-ölçülü; (A) %58 + (B) %86-eleme + (C) %47 kayıp-izlem (seçim-yanlılığı; IPW/imputasyon-benzer ama kalıntı); diyet/toz/kozmetik FFQ/kısa-anket (PVC/ambalaj/ürün-konfounder yanlış-sınıflama); tek-şehir/tek-merkez (A/C) + kesitsel-tek-nokta (B)
- **İstatistik sorunlar:** Çoklu-analit (4-PBDE + 5-OPFR + Σ/karışım) × çoklu-sonlanım (BMIz/WC/kategorik/TG/adipozite-trajektori) × çoklu-tabaka (cinsiyet × yaş × etnisite × ırk) — düzeltme YOK; GA-alt-sınırları 0/1'de (A-erkek -0.19,0.72-kapsar + C-tümü-sıfırı-kapsar + B-BCEP-alt 0.02/1.02'de kırılgan); non-monoton-plato + eşik-artefaktı (lipid/kreatinin-ayar-aç/kapa yön-değişimi; Model1→Model2-sönme C'de + DPHP-Model1→Model2-sönme B'de); qg-comp-prior-duyarlı + GAM-eşik-bağımlı; post-hoc sex-split (A, int p=0.04 sınırda) + izole BDE-100×yaş (C, p=0.03 tek-satır)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** (A) NIEHS/EPA + CDC-laboratuvar (beyanlı); (B) MEE/Nanjing-NSF (beyanlı); (C) NIEHS P30/R01/K99 (beyanlı). Beyanlı-ücretli-bilirkişilik YOK
- **Tekrarlanabilirlik (K10):** TAM-replikasyon YOK: doz-kesimi (log10/log2/80p/kuintil/kuartil) farklı, cinsiyet-yönü kohort-arası ters (A-kız-ters/erkek-pozitif vs C-sex-null vs B-yetişkin-pozitif), PBDE/OPFR-sıralaması tutarsız, lipid/kreatinin-metriği farklı. Yön-çoğaltma KISMEN (Vuong-HOME-null + Hoffman-laktasyon + Guo/Çin-pozitif vs Kupsco-null aynı-pencere-ters; Han/Hu-Çin-okul vs Li-NHANES yön-notu). Fig-düzey bağımsız-tekrar YOK (bu-üçlüde PBDE ters-yönde-değil-null-ağırlıklı + OPFR tek-pozitif-cep kesitsel; C-pozitif-cep YOK, B-pozitif-cep tek-kesit)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (T429 Fig-tarama kaydı; iddia-defterine satır yazılmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (aynı gerekçe)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Vuong-HOME 2016 PMID 27285825 (n=318, prenatal-PBDE→8y-BMI; tam-metin-Fig-gerekli)
  - Hoffman-PIN3 2016 PMID 27153456 (laktasyon-PBDE→erken-çocukluk; Fig-gerekli)
  - Guo-2020 PMID 32684521 (kordon-PBDE→7y; kapalı-tam-metin-Fig-gerekli)
  - Chen-2022 PMID 35595104 (düşük-doz-prenatal→6y; Fig-gerekli)
  - Xu-2025 PMID 41127832 (genç-erkek-OPFR-obezite; PMC12538333 Fig-gerekli)
  - Shi-2026 PMID 41874589 (2.nesil-FR-meta; Fig-gerekli)
  - Agay-Shay-INMA 2015 PMID 25956007 (multi-pollutant prenatal→7y; Fig-gerekli)
- **Açtığı veri açığı:** (1) Eklemli FR-serum + obezite-prevalans joint-serisi YOK; (2) PAF TAHMİNİ YOK; (3) tekrarlı-idrar (≥3×-gebe + çocukluk) + DXA-yağ-kütlesi + toz/diyet-ayarlı lipofilik-tavanı-kapatan kohort YOK; (4) ikame-kimyasallar (PBDE→OPFR geçişi) × prospektif-%yağ joint-serisi YOK; (5) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK
- **Dokunulmayanlar:** ledger / Z-skoru / sentez / iddia-defteri / INDEX / chunk / peer / trap / omurga — hiçbirine yazılmadı; yalnızca bu yeni dosya yazıldı
