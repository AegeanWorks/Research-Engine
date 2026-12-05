# ÇALIŞMA KAYDI — Seethaler 2026, bazal-mikrobiyom/metabolom → 1-yıllık-yaşam-tarzı kilo-kaybını-öngörme

> Kural K1: VERİ bölümü Fig 1–9 + Fig S1–S5 + Supplementary Excel File atıflarıyla dolduruldu (Fig + supplement okundu; mutlak-kg-tablosu Excel'de, ana-metinde volcano/padj + öngörü-R2/AUC olarak).
> Sorgu damgası: 2026-11-04 · Europe PMC REST: TITLE_ABS:("fecal transplant" OR FMT OR microbiota) AND TITLE_ABS:(obesity OR "weight gain" OR BMI) AND TITLE_ABS:(prospective OR cohort OR trial)

---

## KÜNYE
- **Başlık:** Baseline gut microbiome and metabolome profiles predict weight loss after a structured lifestyle intervention.
- **Yazarlar / yıl / dergi:** Seethaler B, Basrai M, Delzenne NM, Walter J, Nguyen NK, Bischoff SC / 2026 / Microbiome 14:207
- **DOI / PMID:** 10.1186/s40168-026-02501-x / PMID 42668355 (PMCID PMC13525661; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y, inPMC=Y)
- **Tam metne erişildi mi:** evet (PMC13525661; Fig 1–9 + Metot/İstatistik okundu)
- **Supplement okundu mu:** evet (Supplementary Excel File klinik/metabolomik/mikrobiyom ham-tabloları + Fig S1 alfa/beta-duyarlılık + Fig S2 oranlar + Fig S3 12M-ağı + Fig S4 yanıt-veren-bazal-mikrobiyom-null + Fig S5 doğruluk/duyarlılık + MOESM4 video-özet atıfları alındı; mutlak-sayılar Excel'de)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va166 (literatür alt-oturumu)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — prospektif tek-kollu yapılandırılmış-yaşam-tarzı kohortu (randomizasyon yok; kilo klinik-tartıyla objektif; diyet standart-program + haftalık-izlem) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = program-diyeti (0–3 ay ~850 kcal/gün formül + 3–6 ay ~1000 kcal/gün geçiş + 6–12 ay ≤2000 kcal/gün dengeli) + egzersiz/davranışsal-tıp ; insanda ölçülen aralık = aynı (klinik-obezite-program aralığı) ; oran = ~1 kat. NOT: E1 program-maruziyetine aittir; mikrobiyom-öngörücüler gözlemseldir.
- **İlgili katman(lar):** L1 (fenotip: BMI/vücut-yağ/bel/lipid/CRP) + L7 (mikrobiyota: 16S + SCFA + bariyer LBP/zonulin) + metabolom (serum amino-asit/fosfolipid/sfingomyelin)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar — VA-166 mikrobiyota-zaman-kapısı adayı; prospektif-yön testi)
- **Rakip model bağlantısı:** M-MB (test edilen: bazal-mikrobiyom/metabolom → kilo-kaybı-yanıtını-öngörür) + M-EBM (alternatif: uyum/enerji-açığı açıklaması — katılım-oranı ile dışlanmaya çalışıldı)

## TASARIM
- **Model sistemi:** insan popülasyonu; BMI ≥30 yetişkin-obezite, yaş 18–65; analiz-kohortu n=50, ort yaş 46±9.6, ort BMI 42±7.0 kg/m2; tek-merkez Hohenheim-beslenme-tıbbı
- **n:** toplam 50 (0/6/12 ay örnekleme); analiz-noktaları klinik n=141 + metabolomik n=150 + mikrobiyom n=141 (eksik-zamanlar hariç); Procrustes/ağ-aracılık n=47 (tam-çoklu-omik); yanıt-kümeleme n=50 (24 majör + 26 minör); random-forest %70-eğitim/%30-test + 10-kat-CV; **biyolojik replikat** 50 katılımcı / teknik replikat yok
- **Süre:** 52 hafta: 0–3 ay ~850 kcal/gün formül-diyet + 3–6 ay ~1000 kcal/gün geçiş + 6–12 ay dengeli-diyet (kademeli ≤2000 kcal/gün) + egzersiz/davranışsal-terapi/tıbbi-muayene 4-modülü; örnekleme bazal/6/12 ay (Fig 1)
- **Maruziyet / müdahale:** standart-multidisipliner kilo-kaybı-programı (yukarıdaki-kalori-fazları); FMT yok — bu kayıt prospektif mikrobiyota→adipozite-yönü + bazal-öngörü kontrastı sağlar
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kontrol-kolu yok (tek-kol; bazal her-katılımcının-kendisi). Muhafazakâr alternatif = minör-yanıt-verenler (klinik-kümeleme) + plasebo-benzeri-null-karşılaştırmalar (mikrobiyom-shift↔klinik-shift Procrustes + metabolom-shift↔klinik-shift; 6M-metabolom p=.6 null). Diyet-kontrolü standart-program + haftalık-toplantı-izlemi (uyum katılım-oranı).
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (PERMANOVA cinsiyet/birey-düzeltmeli; lineer-karma yaş/cinsiyet-düzeltmeli)
- **Birincil sonlanım (önceden belirlenmiş):** kayıt NCT01344525'teki kilo-kaybı + metabolik-iyileşme + bariyer/mikrobiyom/metabolom paneli (bu kayıt VA-166 için bazal-öngörü + shift-ilişkilerine odaklanır; tek-ağırlık-sonlanımı yok)
- **Ölçüm yöntemi:** tartı/boy/bel + vücut-yağ-% + RMR/faz-açısı + plazma total/LDL/HDL-kolesterol/CRP/LBP + fekal-zonulin + fekal-SCFA (butirat/propiyonat/asetat) + hedefli-serum-metabolomik (amino-asit/asilkarnitin/fosfatidilkolin/sfingomyelin) + 16S-rRNA (CLR-ASV) + laktuloz-mannitol referanslı-bariyer-bağlamı + istatistik: PERMANOVA/Bray-Curtis/UniFrac, lineer-karma, sPLS, aracılık (500-bootstrap), dinamik-Bayes-ağı (BIC), gradyan-artırma, random-forest, PLS-DA
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT01344525; ek-sonlanımlar kayıtta detaylı; ön-kayıtlı-öngörü-modeli yok (ağ→öngörü akışı keşifsel + iç-CV; dış-validasyon yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Pencere + doz birimi + endikasyon notu:** pencere = bazal→6 ay (birincil-öngörü) + bazal→12 ay (sürdürme); doz birimi = program-fazı (850→1000→≤2000 kcal/gün); endikasyon işleme = dahil BMI≥30 + yaş 18–65 + GI-hastalık/ağır-yeme-bozukluğu dışlama; antibiyotik işleme = örneklemden-önceki-3-ayda anti-/pre-/probiyotik-kullananlar dışlandı (Metot); diyet işleme = standart-formül + haftalık-izlem + katılım-oranı-uyumu (majör/minör-arası 6-ay p=.578, 12-ay p=.512 NS).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI / vücut-yağ-% / bel (6 ay + 12 ay) | bazal (BL; ort BMI 42±7.0) | 6 ay + 12 ay (her-ikisi BL'den-düşük) | mutlak-kg Excel'de | — | her-üçünde padj<.001 (lineer-karma yaş/cinsiyet-düzeltmeli) | Fig 2B–C + Excel |
| Total-kolesterol / LDL / CRP (6 ay + 12 ay) | BL | 6 ay + 12 ay düşük | Excel'de | — | tümü padj<.001 | Fig 2B–C + Excel |
| LBP plazma (6 ay + 12 ay) | BL | düşük | Excel'de | — | padj<.001 (her-ikisi) | Fig 2B–C |
| Fekal-zonulin | BL | 6 ay düşük; 12 ay düşük-eğilim | Excel'de | — | 6 ay padj<.001; 12 ay padj=.052 | Fig 2B–C |
| Fekal-butirat/propiyonat (6 ay + 12 ay) | BL | yüksek | Excel'de | — | padj<.010 (her-ikisi) | Fig 2B–C |
| Fekal-asetat (12 ay) | BL | yüksek | Excel'de | — | padj=.033 | Fig 2B–C |
| Serum-metabolom genel-kayma | BL | 6 ay farklı; 12 ay NS | — | — | PERMANOVA 6 ay anlamlı, 12 ay NS | Fig 2D |
| Serum-metabolit-örüntüsü 6 ay | BL | Asn/Gly/Ser + lizoPC ↑; Ala/Glu/alpha-AAA/kynurenin/PC/sfingomyelin ↓ | — | — | tümü padj<.05 | Fig 2E–F + Excel |
| Alfa-diversite | BL | 6 ay + 12 ay farksız | — | — | tümü padj>.1 | Fig S1A |
| Beta-diversite Bray-Curtis | BL | 6 ay + 12 ay farklı (PCoA1/2 ayrı-ayrı da) | — | — | genel-zaman p=.0002; UniFrac p=.002/.0002 | Fig 3A + Fig S1B–E |
| Akkermansia/Prevotella-oranı | BL | 0–6 ay ↑, 12 aya-kadar-sürüyor | — | — | 6 ay padj=.002; 12 ay padj=.02 | Fig S2A |
| Firmicutes/Bacteroidota | BL | farksız | — | — | padj>.1 (null) | Metin |
| Verrucomicrobiota / Akkermansia / Monoglobus / Clostridia-vadin (+ Akkermansia-ASV'leri) | BL | 6 ay + 12 ay ↑ | — | — | Verrucomicrobiota 6 ay padj<.001, 12 ay padj=.009; cinsler padj<.1 | Fig 3B + Fig S2B–C |
| Procrustes mikrobiyom-shift ↔ klinik-shift | 6M-BL p=.001; 12M-BL p=.007 (n=47) | — | — | — | Procrustes | Fig 4A–B |
| Procrustes metabolom-shift ↔ klinik-shift | 6M-BL p=.6 (null); 12M-BL p=.040 (n=47) | — | — | — | Procrustes | Fig 4C–D |
| Aracılık 1–2: Lachnospiraceae (cins-274) → butirat/propiyonat → LBP | direkt ADE NS (padj≥.1); indirekt ACME anlamlı (her-ikisi padj=.060); total padj=.060 (n=47–50) | — | — | 500-bootstrap | Fig 5C + Excel |
| Aracılık 3: B.vulgatus ASV.36 → PC-ae-C44:6 → açlık-glukozu | direkt p=.911 NS; indirekt padj=.060; total padj=.060 | — | — | — | Fig 5C |
| Dinamik-Bayes-ağı tarama | 641 bazal-öngörücü × 17 sonlanım → 170 ilişki → artık-hata×1.5-filtreyle 28-ağ (n=47) | örn. bazal-B.uniformis-ASV.3 ↔ 6-ay-GGT; bazal-PC-aa-C40:1 ↔ 6-ay-BMI | — | BIC-model-seçimi | Fig 6A–B |
| Gradyan-artırma-doğrulama (yaş/cinsiyet-düzeltmeli, R2>.15) | bazal-PC-aa-C40:1 → 6-ay-BMI total-R2=.511 | bazal-B.uniformis-ASV.3 → 6-ay-GGT total-R2=.198 (negatif) | — | MAE-düşük 2-model | Fig 6C–D |
| Yanıt-kümeleme (Ward/Euclid, SCFA-hariç, ölçekli) | 24 majör + 26 minör (6M-BL-klinik-shift; n=50) | majör-minör 6M: BMI/total-C/LDL/yağ-%/faz-açısı/RMR/bel padj<.003 + amino-asit/asilkarnitin/PC-farkları | — | lineer-model yaş/cinsiyet | Fig 7A–B |
| 12M-sürdürme-farkı | majör-minör 12M: BMI/yağ-%/RMR/bel padj<.001 (daha-az-özellik) | uyum-farkı yok (6 ay p=.578; 12 ay p=.512) + bazal-mikrobiyom-farkı yok (tümü padj>.1) | — | — | Fig 7C + Fig S4 |
| Random-forest-öngörü (tek-veri) | klinik AUC .796 → metabolom AUC .551 aralığı (n=50, 10-kat-CV) | — | — | %70/%30 + CV | Fig 8A |
| Random-forest-kombine | mikrobiyom+klinik AUC .898 (en-iyi); metabolom+klinik AUC .827 | top-özellikler RMR/yağ-%/lökosit + PC-aa-C40:1 (tekrarlı) | — | Gini-önem + PLS-DA PERMANOVA R2=%28.3 p=.001 | Fig 8B–F |

- **Dağılım ölçüsü:** ana-metin volcano/padj + R2/AUC/ACME; mutlak-ort±SD Supplementary Excel File'da (bu kayıt ana-metin + Excel-atfı; SD/SEM-çevirisi Excel-satırında — ana-metin SD'si BMI 42±7.0 / yaş 46±9.6 SD)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bazal BMI 42±7.0 kg/m2 + yaş 46±9.6 (n=50); mutlak-Δ ölçeği Excel'de (ana-metin yalnızca yön + padj veriyor — bu sınır kayıtta korunur, K1-uyarınca sayı-eksikliği Excel'e işaretlenir)
- **Doz–yanıt (K4):** program-dozu tek-protokol (fazlı-kalori); biyolojik-doz = bazal-öngörücü-sürekliliği (PC-aa-C40:1-sürekli → BMI-R2=.511; B.uniformis-sürekli → GGT-R2=.198) + yanıt-ikiliği (majör/minör) — monoton-doz-eğrisi yok, eşik-sınıflama + sürekli-öngörü karışımı
- **Zaman seyri:** klinik/metabolomik-en-büyük-kayma 0–6 ay; 6–12 ayda kısmi-plato/geri-dönme (BMI/yağ/bel/LDL/zonulin 12-ayda-hâlâ-BL'den-farklı ama 6-aydan-küçük; HDL/SCFA/LBP 12-ayda-daha-iyi) — bakım-fazı-ayrı-evre yazar-vurgusu
- **Etki büyüklüğü (standardize):** öngörü-R2=.511 (BMI) + R2=.198 (GGT) + kombine-AUC=.898 + PLS-DA-R2=%28.3 (ayırt-gücü büyük); klinik-Δ-standardize Excel'den-hesaplanabilir (bu kayıt hesaplamaz)
- **Dropout / kayıp veri:** 50'den 141-klinik/150-metabolomik/141-mikrobiyom-noktası (bazı-zaman-eksikleri); Procrustes/ağ n=47 (tam-çoklu-omik); ITT-imputasyon yok (lineer-karma-eksik-veri-toleranslı); uyum-seçilim-yanlılığı katılım-oranıyla dışlandı (p>.5)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2-volcano-yön/padj-örüntüleri (mutlak-sayı Excel'de); Fig 5B-ağ 3-küme (BMI-yağ-RMR-kolesterol-LDL-diasilPC / B.vulgatus-glukoz-alkilasilPC / butirat-propiyonat-LBP-CRP); Fig 8C–E top-5-Gini + kutu-dağılımları; Fig 9 elastik-net → 7-ASV (alpha-AAA/kynurenin) + MicrobiomeNet-akış-tahminleri (deneysel-validasyonsuz-hipotez); Fig S1–S5 duyarlılık/oran/doğruluk eğrileri

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Standart-programda BMI/yağ/bel/lipid/CRP/bariyer (LBP/zonulin/SCFA) 6 + 12-ayda BL'den-iyi (padj<.001-ölçeği); mikrobiyom-shift ↔ klinik-shift boylamsal-uyumlu (p=.001/.007) ve bazal-çoklu-omik 6-ay-yanıtı-öngörüyor (PC-aa-C40:1→BMI R2=.511; kombine-AUC=.898; majör/minör-ayrımı uyumdan-bağımsız).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Nedensellik + “mikrobiyom kilo-verdirir” göstermez — tek-kol (kontrolsüz), öngörü-iç-validasyonlu (dış-kohort yok), aracılık-padj=.060-sınırda + keşifsel-ağ (BIC-filtreli 28/170), mikrobiyom-tek-başına-AUC-orta (klinikle-birlikte-güçlü); mutlak-kg-etkisi bu-kayıtta-ana-metin-volkanodan-okunamaz (Excel-gerekir).
- **Nedensellik etiketi (K6):** KORELE (prospektif-öngörü) · **Gerekçe:** maruziyet (bazal-omik) sonlanımdan-önce + boylamsal-shift-uyumu + uyum-eşitliği var ancak randomizasyon/kontrol-kolu yok + dış-validasyon yok + aracılık-deneysel-değil.
- **Ters nedensellik kontrolü (K7):** kısmen (bazal-öngörü-zaman-sıralı + majör/minör-bazal-mikrobiyom-farkı-yok Fig S4 + uyum-eşitliği; ancak bazal-BMI/klinik-karıştırma Bayes-ağında-kısmi-düzeltmeli; formal-negatif-kontrol yok)
- **İnsana çeviri mesafesi:** doğrudan insan (aynı-program-aralığı); evren şiddetli-obezite (BMI 42±7) tek-merkez + 3-ay-anti/pre/probiyotik-dışlamalı — antibiyotikli/genel-popülasyona + FMT-dozuna çevrilemez; 12-ay-bakım-farklı-evre-olarak-çevrilmeli.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** “Bazal-mikrobiyom/metabolom-profilleri kilo-kaybı-başarısını-öngörebilir (PC-aa-C40:1 biyobelirteç-adayı); Lachnospiraceae→butirat/propiyonat→LBP + B.vulgatus→PC-ae-C44:6→glukoz aracılıkları mekanik-hipotez; kişiselleştirilmiş-beslenmeye-temel.”
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** öngörü-R2/AUC + shift-uyumu yön-uyumlu; ancak “yüksek-doğruluk/kişiselleştirme” dili iç-CV + n=50 + sınırda-aracılık (padj=.060) + dış-validasyonsuzluktan güçlü; yazar “warranting-further-validation” kipiyle yazıyor — bu kayıt kipi korur.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-kol-kontrolsüz (program-etkisi vs doğal-seyir ayrışmaz); n=50 + çoklu-omik-boyut (641-öngörücü×17-sonlanım → aşırı-uyum-riski; iç-CV-dışı-test-yok); 3-ay-anti/pre/probiyotik-dışlaması antibiyotik-sorusunu-kısıtlar (genelleme-sınırlı); mutlak-klinik-Δ ana-metinde-sayı-değil-volcano (Excel-bağımlılığı); diyet standardize-ama-bireysel-alım-günlüğü-detayı-yok (katılım-oranı-vekil).
- **İstatistik sorunları:** keşifsel-zincir (PERMANOVA→sPLS→aracılık→Bayes-ağı→gradyan-artırma→random-forest) çoklu-test-yükü; aracılık-padj=.060-sınırda (500-bootstrap); ağ-filtre eşiği (artık×1.5) keyfi; fungal/oran-analizleri padj<.1-gevşek-eşikli (Fig 3B); bazal-mikrobiyom-majör/minör-null'u güç-sınırlı (Fig S4).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** makalede beyanlı (kayıt-dışı bırakıldı)
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu kayıtta yok; yazar-önceki-küçük-örneklem (n=15/16 Akkermansia + bazal-öngörü ref 9/23) yön-uyumlu (ayrı kayıt gerekir)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** “bazal-mikrobiyom-tek-başına-güçlü-öngörür” okumasını zayıflatır (tek-mikrobiyom-AUC-orta; güç klinikle-birlikte AUC .898); “metabolom-shift erken-kliniği-yansıtır” okumasını zayıflatır (6M-metabolom↔klinik p=.6 null, yalnızca 12M p=.040); “Firmicutes/Bacteroidota-oranı yanıtı-belirler” okumasını zayıflatır (bu-kohortta padj>.1 null)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yazar ref 9/23 (n=15/16 önceki-program Akkermansia + bazal-öngörü); NCT01344525-kayıtlı ek-sonlanımlar (laktuloz-mannitol + ek-metabolom); VDAART-sezaryen-mikrobiyom-BMI kohortu (PMID 42361405, doğum-penceresi-karşı-örneklemi)
- **Açtığı veri açığı:** dış-kohortta PC-aa-C40:1→BMI + B.uniformis→GGT validasyonu ve anti/pre/probiyotik-kullananları-içeren tabakalı-öngörü (bu kayıt 3-ay-kullananları-dışlıyor) + mutlak-kg-Δ Excel-çıkarımı (ana-oturum Excel-satırını-çekerse)
