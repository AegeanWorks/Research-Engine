# VA-183 Metal-Kohort (Pb/Cd/Hg) × Doz-Yanıt — Figür Düzeyi Tara (T425)

> Görev: T425 VA-183 metal-kohortu (Pb/Cd/Hg) + doz-yanıt Figür düzeyinde tara.
> Kural: abstract yasak (hiçbir sayı abstract/Discussion cümlesinden alınmadı); ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı (toplama-only).
> Şablon: `99_SABLONLAR/calisma-kaydi.md` iskeleti; çok-kohortlu tarama uyarlaması (VA-182/VA-183 prospektif-bağ formatı).

---

## KÜNYE
- **Başlık:** VA-183 metal-kohort taraması — Pb/Cd/Hg × adipozite doz-yanıt (Fig/Tab only)
- **Yazarlar / yıl / dergi:**
  1. Smith AR, Lin P-ID, Rifas-Shiman SL, Wright RO, Coull B, Hivert M-F, Hubbard A, Oken E, Cardenas A / 2023 / Epidemiology 34(1):80–89
  2. Shin MW, Kim H-B, Kwon A, Park MJ, Kim S-H / 2024 / Toxics 12(3):175
  3. Li T, Yu L, Yang Z, Shen P, Lin H, Shui L, Tang M, Jin M, Chen K, Wang J / 2022 / Nutrients 14(19):4038
- **DOI / PMID:**
  1. DOI 10.1097/EDE.0000000000001560 / PMID 36455248 / PMCID PMC9720697
  2. DOI 10.3390/toxics12030175 / PMID 38535908 / PMCID PMC10974096
  3. DOI 10.3390/nu14194038 / PMID 36235691 / PMCID PMC9571327
- **Tam metne erişildi mi:** evet (3/3 PMC açık-erişim HTML+PDF; sayılar Fig/Tab/GAM-plot'tan)
- **Supplement okundu mu:** evet (Smith eAppendix eTablo1-7 eFig1-5 içerik listesi + ağırlık figleri; Shin Tablo S1-S2 LOD/GM karşılaştırma; Li Tablo S1 HEI bileşeni + Tablo S2-S3 duyarlılık + Fig1-5)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T425 VA-183 metal-kohort işçisi
- **Arama bağlamı:** Europe PMC/PubMed metal×obezite taramasından Fig-düzeyi açılabilen 3 kohort/survey seçildi; JECS-2025 (PMID 40915477, n=93782), Zhang-2025 Project Viva midlife (PMID 40859323), Wu-2026 okul-çağı longitudinal (PMID 42734885), Gardner-2013 Bangladeş, Rhea-2019, MIREC-2019, ALSPAC-2026 yalnızca **okunacak aday** listesine yazıldı (tam-metni bu kayıtta açılmadığı için sayı alınmadı).

## SINIFLANDIRMA
- **D kodu:** Smith D3 (insan prospektif kohort, objektif maruziyet biyobelirteci + DXA/antropometri); Shin D-kesitsel (objektif idrar biyobelirteci + eşzamanlı antropometri — GUIDELINE D3 prospektif kriterini karşılamaz, nedensellik yok); Li D-kesitsel (objektif kan biyobelirteci + eşzamanlı BMI/WC — aynı not). Kesitsel≠prospektif kuralı uygulandı.
- **E kodu:** E1 (üçünde de) · **Gerekçe:** kullanılan doz = kohort-içi kuartil / log2-kat / IQR artışı (gözlenen iç maruziyet); insanda ölçülen aralık = aynı kohortun kan/idrar/RBC dağılımı; oran = 1 kat (dış doz yok, iç-doz karşılaştırması).
- **İlgili katman(lar):** L8 (ksenobiyotik nükleer-reseptör/oksidatif mekanizma adaylığı), L9 (Smith prenatal programlama penceresi), L5 (adiposit/DXA yağ-kütle sonlanımı), L1 (organizma BMI/WC enerji-deposu çıktısı)
- **İlgili hipotez kartı/kartları:** VA-183 metal kolu (kart no açılmadı; bu kayıttan kart/ledger güncellemesi yapılmadı)
- **Rakip model bağlantısı:** M-OBS (birincil), M-DEV (Smith prenatal penceresi için)

## TASARIM
- **Model sistemi:**
  1. Smith-Project Viva: ABD Boston prebirth kohort, gebe (ort. yaş 33, %74 beyaz, %72 üniversite) + çocuk 3.3y/8.0y/13y izlem; erkek %53.
  2. Shin-KoNEHS: Kore ulusal survey kesiti, 3–5y (n=571) + 6–11y (n=887); erkek %51.6.
  3. Li-NHANES: ABD 2007–2018 kesiti, ≥20y erişkin (n=15959, ort. yaş 45.7, kadın %47.3).
- **n:** toplam Smith 999 (metali olan; sonlanıma göre 511–882); Shin 1458; Li 15959 (periferik obez 5799, abdominal obez ~8520) · **biyolojik replikat** insan-teki (teknik replikat ICP-MS QC havuzu, n değil) / teknik replikat —
- **Süre:** Smith prenatal (ort. 10. gebelik hf) → 13y (erken-çocukluk 3.3y, mid 8.0y, ergen 13y); Shin kesitsel an (2015–2017); Li kesitsel havuz (2007–2018).
- **Maruziyet / müdahale:** Smith ilk-trimester RBC 6 non-esansiyel (As,Ba,Cd,Cs,Pb,Hg) + 4 esansiyel (Mg,Mn,Se,Zn), log2, ICP-MS + DMA-80; Shin sabah açlık idrar Hg (DMA-80, LOD 0.1 µg/L) + Cd (GFAAS, LOD 0.05 µg/L), CAS-seyreltme düzeltmeli kuartil + log2-GAM; Li tam-kan Pb/Cd/Hg (ICP-DRC-MS, LOD/√2), log10 + kuartil + IQR-sürekli.
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi referans (Q1 / 1-kuartil artış / 2-kat artış); randomizasyon yok.
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (DXA tek okuyucu; körlük Fig'de belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** Smith BMI z + SS+TR + WC + DXA total/trunk yağ-indeksi; Shin boy-z + BMI-z + bodurluk (boy-z<−1.0) + fazla-kilo/obezite (≥85p); Li periferik obezite (BMI≥30) + abdominal obezite (WC erkek≥102/kadın≥88).
- **Ölçüm yöntemi:** Smith stadiometre+terazi+ Holtain kaliper + Hoechstmass bant + Hologic DXA; Shin stadiometre+terazi + 2017 Kore büyüme eğrisi LMS z; Li MEC standart boy/kilo/WC.
- **Kayıt (registry) no ve protokol uyumu:** (K9 — kohort protokolü Fig'de registry olarak verilmedi; sonlanım kayması hükmü verilmedi; alt-grup cinsiyet analizleri hipotez-üretici sayıldı)

### Tasarım kontrol listesi
- Hayvan çalışması değil (§3.3 uygulanamaz).
- Hücre çalışması değil (§3.4 uygulanamaz).
- İnsan kohortu ek kontrolleri: Smith konfounder DAG (maternal yaş, pre-BMI, ırk/etnisite, eğitim, gelir, sigara, parite, çocuk cinsiyeti); Shin yaş+gelir+ETS+et/süt/tahıl+yürüyüş; Li yaş+cinsiyet+etnisite+eğitim+gelir+evlilik+sigara+alkol+aktivite+diyabet+KVH. Diyet/balık-SES artığı üçünde de kalır.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| # | Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|
| S1 | Smith mid-çocukluk BMI z (non-esansiyel karışım 1-kuartil artış) | baz 0.56 ± 1.2 (n=745) | +1 kuartil | +0.24 z | — | %95 CI 0.07,0.41 | Tablo3 + Fig1A |
| S2 | Smith mid-çocukluk DXA total-yağ indeksi (non-esansiyel 1-kuartil) | baz 4.4 ± 2.0 kg/m2 (n=599) | +1 kuartil | +0.07 kg/m2 | +1.6% | 0.01,0.12 | Tablo3 + Fig1A |
| S3 | Smith mid-çocukluk DXA trunk-yağ indeksi (non-esansiyel 1-kuartil) | baz 1.5 ± 0.89 kg/m2 (n=599) | +1 kuartil | +0.12 kg/m2 | +8.0% | 0.02,0.22 | Tablo3 + Fig1A |
| S4 | Smith erken-ergen BMI z (non-esansiyel 1-kuartil) | baz 0.53 ± 1.2 (n=716) | +1 kuartil | +0.19 z | — | 0.02,0.37 | Tablo3 + Fig1A |
| S5 | Smith erken-ergen total-yağ (Cd 2-kat artış, tekil-metal) | baz 6.4 ± 3.2 kg/m2 (n=511) | 2×Cd | +0.25 kg/m2 | +3.9% | 0.02,0.48 | Fig2A + eTablo6 |
| S6 | Smith mid-çocukluk BMI z (Cs 2-kat artış, tekil-metal) | baz 0.56 ± 1.2 (n=745) | 2×Cs | +0.18 z | — | 0.02,0.35 | Fig2B + eTablo6 |
| K1 | Shin 6–11y erkek BMI z (Cd Q4 vs Q1, CAS-kuartil) | Q1 ref (n=887 dilimi) | Q4 | +0.477 z | — | 0.099,0.855; p-trend 0.012 | Tablo2 |
| K2 | Shin 6–11y erkek fazla-kilo/obezite (Cd Q4 vs Q1) | Q1 ref | Q4 OR 2.44 | — | — | %95 CI 1.19,5.00; p-trend 0.009 | Tablo3 + Fig2B-GAM |
| K3 | Shin 3–5y erkek boy-z (Hg Q4 vs Q1) | Q1 ref (n=571 dilimi) | Q4 | −0.799 z | — | −1.124,−0.475; p-trend <0.001 | Tablo2 |
| K4 | Shin 3–5y erkek BMI z (Cd Q4 vs Q1, ters yön) | Q1 ref | Q4 | −0.676 z | — | −1.236,−0.116; p-trend 0.064 | Tablo2 + Fig2B-GAM |
| N1 | Li periferik obezite Pb Q4 vs Q1 (Model3) | Q1 ref (n=15959) | Q4 OR 0.48 | — | −52% odds | 0.40,0.57; p-trend 0.013 | Tablo2 |
| N2 | Li periferik obezite Cd Q4 vs Q1 (Model3) | Q1 ref | Q4 OR 0.47 | — | −53% odds | 0.39,0.57; p-trend <0.001 | Tablo2 + Fig4 |
| N3 | Li periferik obezite Hg Q4 vs Q1 (Model3) | Q1 ref | Q4 OR 0.57 | — | −43% odds | 0.49,0.67; p-trend <0.001 | Tablo2 |
| N4 | Li abdominal obezite Pb/Cd/Hg Q4 vs Q1 (Model3) | Q1 ref | Q4 OR 0.55/0.50/0.56 | — | −45/−50/−44% odds | Pb 0.46,0.65; Cd 0.42,0.60; Hg 0.49,0.65 | Tablo2 |

- **Dağılım ölçüsü:** Smith SD (Tablo1-2, eTablo2-4); Shin SE/GM-%95CI + CAS-kuartil (Tablo1-3); Li SD/GM-GSD + survey-ağırlıklı OR-%95CI (Tablo1-2). SEM değil; SEM→SD çevirisi gerekmedi.
- **Baz değer (baseline) ve mutlak ölçek (K8):** Smith Tablo2 (BMI-z 0.79±1.0→0.56±1.2→0.53±1.2; total-yağ 4.4±2.0→6.4±3.2; trunk 1.5±0.89→2.4±1.5; WC 52±3.7→60±8.5→73±12; SS+TR 17±4.4→20±10→28±14); Shin Tablo1 (BMI 16.1→18.3; BMI-z 0.17→0.36; fazla-kilo %22.2→%29.2; bodurluk %6.9→%3.8; GM Hg 0.472/Cd 0.11 µg/L); Li Tablo1 (BMI 28.63±6.51; WC 98.21±16.08; GM Cd 0.32/Pb 1.06/Hg 0.92; HEI 53.97±13.62). Göreli OR'lar tek başına okunmadı, mutlak bazla birlikte taşındı.
- **Doz–yanıt (K4):** Smith 4-kuartil quantile-g-comp (lineer 1-kuartil artış varsayımı) + log2-sürekli tekil-metal (2-kat); monotonik varsayıldı, eğri şekli Fig1'de kuartil-lineer. Shin 4-kuartil + log2-GAM penalize-spline (Fig1 Hg-bodurluk p=0.001 lineer-artan; Fig2 Cd-fazla-kilo 6–11y erkek monotonik-artan, 3–5y erkek ters/U). Li 4-kuartil monotonik-azalan (Pb 1.00→0.83→0.62→0.48; Cd 1.00→0.85→0.70→0.47; Hg 1.00→0.93→0.88→0.57) + IQR-sürekli (Pb 0.89, Cd 0.91, Hg 0.85) lineer.
- **Zaman seyri:** Smith prenatal→3y/8y/13y (en güçlü mid-çocukluk + erken-ergen; erken-çocukluk BMI null); Shin/Li kesitsel (zaman seyri yok).
- **Etki büyüklüğü (standardize):** Smith mid BMI +0.24 z (~0.2 SD), total-yağ +0.07 (~0.035 SD), trunk +0.12 (~0.13 SD); erken-ergen BMI +0.19 z (~0.16 SD); Cd-yağ +0.25 (~0.08 SD); Cs-BMI +0.18 z. Shin 6–11y erkek Cd-BMI +0.477 z (~0.4 SD klinik-anlamlı sınırda), OR 2.44; Hg-boy −0.799 z (~0.7 SD). Li Q4 OR'lar 0.47–0.57 (güçlü ters, kesitsel).
- **Dropout / kayıp veri:** Smith 2100→1407 metalli→1390 tam-metal→999 ≥1 sonlanımlı; visit-bazı n 511–882 (complete-case 348–385 duyarlılık benzer, hassasiyet düşük); Shin/Li survey-ağırlıklı, kayıp akış Fig1'de (Li 59842→15959).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Smith Fig1-2 bootstrap-CI barları Tablo3/eTablo6 ile birebir; ağırlık-oranları eFig4-5'te (Cd mid-total-yağı, Cs mid-BMI'yi sürüklüyor); Shin Fig1-2 GAM eğrileri Tablo2-3 kuartilleriyle tutarlı (Hg-bodurluk GAM p=0.001, kuartil p-trend 0.090 ayrışması not edildi); Li Fig4 alt-grup + Fig5 HEI×metal etkileşimi Tablo2'yi destekler.
- **Supplement bayrağı özeti:** Smith eTablo1 LOD/frekans, eFig2 korelasyon, eFig3 complete-case, eFig4-5 ağırlık; Shin S1 LOD/saptanma (Hg %98.4/Cd %91.5) + S2 ülke-karşılaştırma (Kore 2–3× yüksek); Li S1 HEI-13 bileşen, S2-S3 diyabet/KVH-hariç + 2003–2018 duyarlılık (sonuç değişmedi).
- **joint-count (EKLEMLİ, metal + doz-yanıt + adipozite Fig/Tab'da birlikte):** 14 / 14 satır (yukarıdaki matriks; abstracttan sıfır sayı).

### Aleyhte-veri matriksi (K5 — dolu, Fig/Tab kaynaklı)

| # | Aleyhte satır (Pb/Cd/Hg "artırır"ı zayıflatan) | Sayı (Fig/Tab) | Kaynak |
|---|---|---|---|
| A1 | Smith tekil Pb/Hg/As/Ba → tüm zamanlarda BMI/yağ null (eTablo6) | β≈0, CI sıfırı kapsar | Fig2-dışı eTablo6 |
| A2 | Smith esansiyel karışım → erken-ergen total −0.11 (−0.17,−0.04), trunk −0.13 (−0.21,−0.05), BMI −0.16 (−0.28,−0.04) | ters-karışım | Tablo3 Fig1B |
| A3 | Smith non-esansiyel → erken-çocukluk BMI +0.08 (−0.05,0.20) null | null | Tablo3 |
| A4 | Smith kız-stratumu → non-esansiyel/esansiyel tüm sonlanımlar null/ters-imprecise (erkekte var, kızda yok) | heterojenite | eTablo5 eTablo7 |
| A5 | Shin 3–5y erkek Cd-BMI Q4 −0.676 (ters), Hg-BMI null; kız/6–11y Hg-fazla-kilo null (OR 1.13–1.73, p-trend 0.098–0.954) | ters+null | Tablo2 Tablo3 |
| A6 | Shin Cd-bodurluk tüm strata null (OR 0.17–4.19, p-trend 0.175–0.946) | null | Tablo3 Fig1B |
| A7 | Li Pb/Cd/Hg → periferik+abdominal obezite monotonik-ters (Q4 OR 0.47–0.57, IQR 0.85–0.91) | güçlü-ters | Tablo2 Fig4 |
| A8 | Li duyarlılık: diyabet/KVH-hariç + 2003–2018 havuzu aynı ters yön | tekrar-ters | Tablo S2-S3 |
| A9 | Tam-metni-açılmayan bağlam adayları sayı-dışı: JECS-2025 log2-Hg obezite −%3/kuartil-karışım −0.024 z (zayıf-ters), Rhea-Cd ağırlık-trajektori −0.17, Gardner-Cd −0.57 kg, MIREC-Pb cinsiyet-heterojen null, ALSPAC-Pb BMI null — Fig doğrulanmadığı için matrikse girmedi, okunacak listesinde | arandı-sayı-alınmadı | BAĞLANTILAR aday listesi |

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Prenatal non-esansiyel karışım (Pb/Cd/Hg dahil 6'lı) mid-çocukluk ve erken-ergende DXA-yağ + BMI-z'yi küçük-orta büyütüyor (S1–S6); tekil-sürücüler Cd (yağ) ve Cs (BMI), Pb/Hg tekil-null. Okul-çağı Kore kesitinde 6–11y erkeklerde Cd kuartil doz-yanıtı pozitif (K1–K2, OR 2.44), ama 3–5y erkeklerde aynı Cd ters (K4) ve Hg boyu kısaltıyor (K3). Erişkin NHANES'te Pb/Cd/Hg kuartilleri obezite odds'unu monotonik ~%50 düşürüyor (N1–N4).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Karışım-β tek-metal nedenselliği değildir (quantile-g-comp 1-kuartil eş-artış varsayımı; ağırlıklar eFig5'te Cd/Cs'a yığılır, Pb/Hg payı düşük). Kesitsel ters-ilişkiler (Li/Shin-kesit) "metal korur" kanıtı değildir; renal Seyreltme/CAS, diyet-balık konfounderı, sigara ve ters-nedensellik (obez→seyreltik idrar/kan, düşük balık) ayrışmadı. Cinsiyet×yaş etkileşimleri (Shin erkek-spesifik, Smith erkek-ağırlıklı) FDR'siz çoklu-test yükü taşır.
- **Nedensellik etiketi (K6):** Smith KATKILI adayı (prospektif zaman-sırası + DXA + karışım, ama konfounder artığı + Pb/Hg tekil-null → YETERLİ/GEREKLİ değil); Shin/Li KORELE (kesitsel, K7 ayrışmadı). Etiketler Fig-düzeyi sayıya dayanır, abstract iddiasına değil.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — Smith prenatal→çocuk zaman-sırası tersi zayıflatır ama maternal diyet/SES/sigara artığı kalır; Shin/Li eşzamanlı biyobelirteç×eşzamanlı BMI'da ters-nedensellik dışlanamaz (ayrıştırıcı MR/negatif-kontrol/washout Fig'de yok).
- **İnsana çeviri mesafesi:** Smith E1 (iç-maruziyet, düşük Boston Pb/Cd, NHANES-benzeri medyan) → 13y DXA; genellenebilirlik sınırlı (%74 beyaz, yüksek eğitim/gelir). Shin Kore-yüksek Hg/Cd (2–3× Batı) → Batı'ya taşınmaz. Li ABD-erişkin kan-düzeyi → çocuk/prenatal pencereye taşınmaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI — kural gereği abstract cümlesi bu kayda veri/iddia olarak alınmadı. Yalnızca Fig/Tab sayıları yukarıda; yazar yorumu skorlanmadı.
- **Veriyle uyumlu mu:** değerlendirilemez (yazar metni açılmadı) · **Fark nerede:** Fig/Tab verisi ≠ yazar cümlesi; uyum hükmü Fig-dışı metne dayanarak verilmedi.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Tek-spot/tek-kan metal yarı-ömür sorunu (Cd uzun, Hg/Pb kısa-orta; tek RBC/kan/idrar kronik yükü yaklaşıksar); Smith 1-trimester tek-ölçüm, Shin/Li tek-ölçüm-kesit. (2) CAS/kreatinin ve idrar-seyreltme düzeltmesi obeziteden etkilenir (Shin CAS yaş+cinsiyet+BMI ile predikte — BMI'yi hem düzeltmede hem sonlanımda kullanma riski). (3) Karışım-içi korelasyon + diyet (balık/pirinç) konfounderı; Smith balık-diyet duyarlılığı kısmi, Shin tahıl/et/süt kaba-FFQ, Li HEI×metal etkileşimi kesitsel. (4) DXA/BMI-z farklı yapıları ölçer (yağ vs boy-ağırlık bileşimi); Hg-boy kısalığı BMI-z'yi mekanik yükseltir.
- **İstatistik sorunlar:** çoklu sonlanım (5 sonlanım×3 zaman) + cinsiyet-stratumu; Smith multiple-testing düzeltmesiz, eTablo7 etkileşim p'leri şişkin; Shin Q4 OR CI'ları geniş (Hg-bodurluk 0.86–22.55); Li survey-ağırlığı doğru ama kesitsel p-trend nedensellik değildir. Complete-case (Smith 348) güç kaybı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Fig'de COI beyanı taranmadı (bu kayıt için bakılmadı; veri geçersizlik gerekçesi yapılmadı).
- **Tekrarlanabilirlik (K10):** bağımsız Fig-düzeyi tekrar: Smith non-esansiyel→adipozite pozitifine karşı JECS-2025 zayıf-ters + Rhea/Gardner ters + MIREC/ALSPAC null (yön-tutarsız, Fig-doğrulamasız bağlam); Shin 6–11y erkek Cd-pozitifi bağımsız Fig-tekrarı yok; Li ters-ilişkisi NHANES-içi S2-S3'te tekrar-tutarlı ama bağımsız kohort Fig-tekrarı bu kayıtta doğrulanmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (TASLAK değil, Fig-verili tarama; ama iddia-defteri/ledger güncellemesi yasak → bu satır boş bırakıldı, karta işlenmedi).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (aynı yasak; ancak A5–A9 ters/null Fig-satırları "Pb/Cd/Hg tek başına obeziteyi artırır" genellemesini Fig-düzeyinde zorlar — hüküm karta işlenmedi).
- **Kaynak madenciliğinden çıkan, okunacak makaleler (Fig açılacak sıra):** JECS-2025 PMID 40915477 (n=93782 prenatal Pb/Cd/Hg/Mn→0–4y zBMI/GEE+LCGA+quantile-g-comp); Zhang-2025 Project Viva midlife PMID 40859323 (erken-gebelik RBC 11 metal→50y DXA/BMI+BKMR); Wu-2026 okul-çağı PMID 42734885 (n=1211 idrar Pb/Cd/As→BMI/BF%/WC, BKMR+LMM); Gardner-2013 PMID 23676282 (n=1505 As/Cd/Pb→5y ağırlık/boy); Rhea-2019 (prenatal Cd→ağırlık-trajektori); MIREC PMID 31541908 (çocuk kan-metali→BMI-z); ALSPAC-2026 preprint PPR1164571/Wellcome (prenatal Pb→4–61ay z).
- **Açtığı veri açığı:** Pb/Hg tekil prenatal doz-yanıt Fig'i yok (Smith'te null, JECS Fig'i açılmadı); Hg-inorganik vs metil-Hg ayrımlı (idrar vs kan) doz-yanıt kohortu yok; 3–5y→6–11y yön-değişiminin (Shin K2 vs K4) longitudinal Fig-tekrarı yok.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı (toplama-only). Abstract/Discussion cümlesi veri sayılmadı; tüm sayılar Fig/Tab/GAM-plot + supplement bayrağından.*
