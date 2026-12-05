# ÇALIŞMA KAYDI — VA-160 K5-mikrobiyota-v1 (T466 ADVERSARIAL: H2RA-kilo-doğrudan-etkisine karşı mikrobiyota-aracılı karşı-kanıt)

> Kopya → `02_LITERATUR/kayitlar/va160-k5-mikrobiyota-v1.md` olarak kaydedildi.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.
> Kapsam kilidi (T466 ADVERSARIAL): H2RA-kilo ilişkisini MİKROBİYOTA-aracılığıyla açıklayan karşı-kanıt avı — H2RA→disbiyoz/C.diff→kilo; T452-mirası "infant H2RA-BMI C.diff/mikrobiyota ile mediate". **"H2RA nötr" hükmü değil, DOĞRUDAN-etki iddiası hedeflenir (zayıflatma). Lehte H2RA-kanıtı toplanmadı (yasak).**
> YASAK-PMID (17, bu kayda alınmadı): 33516648 · 12119661 · 6364798 · 2861650 · 8388286 · 8388285 · 15163444 · 23984393 · 37935487 · 20706200 · 33348647 · 30377188 · 40696806 · 9822940 · 11208394 · 39788691 · 37269368.

---

## ARAMA KÜNYESİ (T466 VA-160 K5-mikrobiyota, 2026-11-07)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC HTML tam-metin, 2010–2026
- **S_K5m-a (görev-literal-1):** `H2 blocker gut microbiota Clostridioides weight AND FIRST_PDATE:[2010-01-01 TO 2026-12-31]` → **hitCount 57** (2026-11-07, `resultType=core`, `pageSize=57`; ilk-sıralar: broyler-mavi-ışık 42792243, P-CAB-mikrobiyota 42935576, asit-süpresan-CDI 40919008, PPI-CDI-meta 41047657, vonoprazan-CDI 39091466; geri-kalanın çoğu UEG/SGIM özetleri)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=H2%20blocker%20gut%20microbiota%20Clostridioides%20weight%20AND%20FIRST_PDATE%3A%5B2010-01-01%20TO%202026-12-31%5D&format=json&pageSize=57&resultType=core`
  - Eleme: 57 içinde gerçek-makale ~15; H2RA-içeren + mikrobiyota + kilo-üçlüsü + Fig/Tab taşıyan TEK birincil YOK (40919008 PPI-only + kilo-YOK; 42935576 P-CAB/PPI + kilo-YOK; 38243838 loratadin-H1 + kilo-YOK; diğerleri PPI-derleme/CDI-seri/broyler). Literal-1 tek-başına K5-Fig vermez.
- **S_K5m-b (görev-literal-2):** `famotidine microbiome BMI mediation AND FIRST_PDATE:[2010-01-01 TO 2026-12-31]` → **hitCount 15** (2026-11-07, `resultType=core`; tamamı özet/abstrakt: UEG-Week posterleri + SGIM özetleri + 1 JCA-özeti; birincil-araştırma SIFIR)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=famotidine%20microbiome%20BMI%20mediation%20AND%20FIRST_PDATE%3A%5B2010-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core`
  - Eleme: 15/15 özet → Fig/Tab-YOK → K1'e takılır, kayda alınmadı.
- **S_K5m-c (üçlü-tamamlayıcı, başlık-düzeyi):** `("H2 receptor antagonist" OR "H2 blocker" OR H2RA OR famotidine OR cimetidine OR ranitidine) AND (microbiota OR microbiome OR Clostridioides OR "C. difficile") AND (weight OR BMI OR obesity OR growth) AND FIRST_PDATE:[2010-01-01 TO 2026-12-31]` → **hitCount 1660** (2026-11-07); ilk 299 tarandı; **başlığında üçlüyü birden taşıyan TEK yeni birincil: Liu-2024 CF-büyüme-mikrobiyom-akciğer (PMID 39465618)** — bu kaydın Fig-kaynağı. Diğer üçlü-başlık Bridgman-2025 (PMID 40696806) YASAK-listede (T452-mirası), kayda alınmadı.
  - Tekrar-üretim: yukarıdaki sorgu `pageSize=100&resultType=core` + `cursorMark` ile 3 sayfa (299 kayıt).
- **S_K5m-D (künye-doğrulama, bu turda çekildi):** EXT_ID:39465618 → 1 (Liu 2024, `inPMC=Y`, `isOpenAccess=N` ama `hasPDF=Y` + `hasSuppl=Y`; PMCID PMC11615133, NIHMS2029317; geri-çekilme yok)
- **Tam-metin erişimi:** `https://pmc.ncbi.nlm.nih.gov/articles/PMC11615133/` HTML OKUNDU (bu tur, 2026-11-07; Abstract + §1-§4 + Tablo 1 + Fig 1/2/3 caption + Methods/istatistik; abstracttan sayı ALINMADI — tüm VERİ tam-metin Tablo/Fig/gövde). `fullTextXML` HTTP-500 (PMC tarama-ambargosu) → XML değil HTML kullanıldı; sayıların tamamı HTML Tablo/Fig/gövde. Supplement (S1:1-4, 281.7KB PDF) indirilmedi — borç (Suppl-3 H2RA→PPI sekans-detayı Fig-borcu).
- **YASAK-kontrolü:** 39465618, yukarıdaki 17 PMID'nin hiçbirine eşit DEĞİL (EXT_ID çapraz-kontrolü). Stark-2019 (30377188) + Bridgman-2025 (40696806) T452-mirası olarak dışlandı (mediation-mükerreri yasak).
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Impact of acid blocker therapy on growth, gut microbiome, and lung disease in young children with cystic fibrosis.
- **Yazarlar / yıl / dergi:** Liu C, Bach TR, Farrell PM, Pavelec D, Antos NJ, Rock MJ, Asfour F, Howenstine M, Gaffin JM, Lai HJ / 2024 / J Pediatr Gastroenterol Nutr 79(6):1124–1133
- **DOI / PMID:** 10.1002/jpn3.12389 / 39465618 (Europe PMC ile doğrulandı, 2026-11-07; PMCID PMC11615133, NIHMS2029317, `inPMC=Y`, `hasPDF=Y`, `hasSuppl=Y`)
- **Tam metne erişildi mi:** evet (PMC11615133 serbest HTML tam-metin 2026-11-07 okundu; Tablo 1 + §2 Yöntem + §3 Sonuçlar + Fig 1/2/3 caption + Tartışma/limitasyon; abstracttan sayı alınmadı)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=Y`; S1 Supplement 1-4 PDF 281.7KB indirilemedi — borç; Suppl-3 H2RA→PPI sekans-detayı bu kayda sayı olarak ALINMADI)
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T466 VA-160 ADVERSARIAL (mikrobiyota-aracılı karşı-kanıt)

## SINIFLANDIRMA

- **D kodu:** D3 (insan, prospektif-multisenter longitudinal gözlemsel kohort; FIRST alt-çalışması; maruziyet ABT, sonlanım büyüme + GM + CFELD — §3.1)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = yok (H2RA/PPI mg/gün raporlanmadı; yalnızca kullanıcı-sınıfı: nonuser/occasional/persistent + başlama-pencereleri) ; insanda ölçülen aralık = klinik CF ABT pratiği (GERD/PERT-endikasyonlu, merkez-varyasyonlu) ; oran = kurulamaz
- **İlgili katman(lar):** L1 (büyüme: WAZ/LAZ/HAZ/BMIZ) + L4 (mikrobiyota: 16S richness/Shannon) + L7 (GERD/PERT endikasyon-kanalı)
- **İlgili hipotez kartı/kartları:** VA-160 (T452-mirası infant H2RA-BMI C.diff/mikrobiyota-mediatedinin karşı-kıyısı; yetişkin-doğrudan-etki iddiasına karşı)
- **Rakip model bağlantısı:** M-MB (mikrobiyota-aracılı/konfounder rakip: "H2RA-kilo ilişkisi doğrudan H2 obezojenitesi değil, disbiyoz + PI/antibiyotik/beslenme konfounderı eseridir")

## TASARIM

- **Model sistemi:** insan; CF'li infantlar (yenidoğan-taraması ≤3 ay tanı, 2012–2017 doğumlu, 6 ABD CF merkezi); 0–36 ay takip
- **n:** toplam 183 enrolled → 172 (12ay) → 160 (24ay) → 145 (36ay analiz) ; grup başına nonuser 64 + occasional 27 + persistent 54 ; **biyolojik replikat** 145 birey (tek-kohort longitudinal) / teknik replikat yok ; büyüme 3120 ölçüm ; ilaç 2469 form ; GM 139 bireyde 271 dışkı örneği
- **Süre:** 0–36 ay longitudinal (aylık 0–6ay, 2-ayda-bir 6–12ay, 3-ayda-bir sonrası)
- **Maruziyet / müdahale:** ABT (H2RA ve/veya PPI; çoğunluk H2RA→PPI sekansı, Suppl-3; H2RA infancy'de yaygın, sonra PPI'ye geçiş — Results §3.1 + Suppl-3 atfı); persistent: 1–11 ay başla → 3 yaşa dek sürdür (n=54); occasional heterojen: 14–27 ay başla (n=5) + 2.yılda bırak (n=14) + aralıklı on/off (n=8)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** nonuser (ilk 3 yılda hiç ABT almayan, n=64); occasional ayrı-kol; diyet-kontrolü yok (süt-tipi kovaryet)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** FIRST-protokolünde tanımlı üçlü: (1) büyüme-z (WAZ/LAZ/HAZ/BMIZ), (2) CFELD skoru (0–15), (3) GM-diversity (richness + Shannon); kilo-tekil birincil DEĞİL (üçlü-paket)
- **Ölçüm yöntemi:** boy (yatar ≤2y / ayakta >2y) + ağırlık → WHO 0–24ay + CDC 25–36ay z-skoru; CFELD (solunum-semptom + PEx + PA + hospitalizasyon, Suppl-1); GM 16S rRNA (PowerSoil/QIAamp, Illumina MiSeq 2×250bp ≥100k read, QIIME, richness=genus-sayısı + Shannon); SAS 9.4 ANOVA/median/ki-kare/Fisher + ANCOVA (1,2,3y) + mixed-effects AR(1); kovaryetler: F508del, PI/PS, doğum-ağırlık-z, CFTR-modülatör, süt-tipi, hidrolize-formül, gastrostomi, antibiyotik, merkez, sosyodemografik (Tablo 1)
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt bilgisi yok; üç sonlanım Methods'ta önceden tanımlı — sonlanım-kayması değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan longitudinal kohortu — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı tam-metin Tablo/Fig/gövde; abstracttan sayı YOK*

### V1. Tanımlayıcılar + maruziyet-dağılımı (Tablo 1 + Results §3.1 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analiz-n (36ay tamamlayan) / enrolled | 145 / 183 = %79 (12ay 172, 24ay 160) | §2.1 + Tablo 1 |
| ABT-kullanımı (ilk 3 yılda H2RA ve/veya PPI) | 81 / 145 = %56 | Results §3.1 |
| Nonuser / occasional / persistent | 64 / 27 / 54 | §2.2 + Tablo 1 |
| Persistent-başlama-penceresi | 1–11 ay → 3 yaşa dek sürdür | §2.2 |
| Occasional-kırılım | 14–27 ay başla n=5 + 2.yılda bırak n=14 + aralıklı n=8 | §2.2 |
| PI (pankreatik-insüfisiyen) / PS | 126 (%87) / 19 (%13) | Tablo 1 |
| PI-içi ABT / PS-içi ABT | %60 (76/126) / %26 (5/19) | Results §3.1 |
| Fortifiye-süt (ilk 6ay) / unfortifiye | 92 (%63) / 53 (%37) | Tablo 1 |
| Fortifiye-içi ABT / unfortifiye-içi ABT | %70 (64/92) / %32 (17/53) | Results §3.1 |
| Hidrolize/aminoasit-formül (ever) | 18 (%12); içi ABT %78 (14/18) vs diğer %53 (67/127) | Tablo 1 + §3.1 |
| Gastrostomi (ever) | 21 (%15); içi ABT %86 (18/21) vs oral %51 (63/124) | Tablo 1 + §3.1 |
| Antibiyotik (ever, CF-bakımı) | 105 (%72); içi ABT %63 (66/105) vs almayan %38 (15/40) | Tablo 1 + §3.1 |
| H2RA→PPI sekansı | çoğunluk H2RA-sonrası-PPI (detay Suppl-3, sayıya ALINMADI) | Results §3.1 |
| H2RA-zamanlaması | infancy'de yaygın, sonra PPI'ye geçiş | Results §3.1 |
| ABT-endikasyonu (ilaç-formu) | GERD %60 form + PERT/GI-belirsiz + %10 kayıtsız | Results §3.2 |
| Merkez-varyasyonu (ABT-%) | %19 → %100 | Results §3.2 |

### V2. Büyüme — null (Fig 1 + Results §3.3 — Fig-düzeyi; **doğrudan-etki-karşıtı ★**)

| Karşılaştırma (persistent vs occasional vs nonuser) | Sayı | Kaynak |
|---|---|---|
| ★ **WAZ/LAZ/HAZ/BMIZ (0–3y, ayarlı)** | **fark YOK (NS; ANCOVA 1,2,3y + mixed-effects; kovaryet-ayarlı p NS)** | Fig 1 + §3.3 |
| 3ay→3y iyileşen-% (WAZ/LAZ/HAZ/BMIZ) | fark YOK (üç-kol NS) | §3.3 |
| Büyüme-ölçüm-yükü | 3120 ölçüm (WHO 0–24ay + CDC 25–36ay) | §2.3 |
| Anlamlı-yordayıcı (ayarlı-model) | doğum-ağırlık-z + ilk-6ay süt-tipi (ABT DEĞİL) | §3.3 |

### V3. Mikrobiyota — diversity-düşüklüğü (Fig 3A/B + Results §3.5 — Fig-düzeyi; **aracılık-kolu ★**)

| Sonlanım | Sayı | Kaynak |
|---|---|---|
| GM-örneklemi | 139 bireyde 271 dışkı (persistent-tümü + occasional-%87 ABT-altında toplandı) | §2.5 |
| ★ **Richness (genus-sayısı, Fig 3A)** | **nonuser + occasional'da 0–3y artış; persistent'ta 2–3y sönümlendi** | Fig 3A + §3.5 |
| ★ **Shannon (Fig 3B, ayarlı)** | **occasional + persistent < nonuser (trend-sönümlenmesi); pointwise p<0.05 (1,2,3y her-birinde ABT vs nonuser)** | Fig 3B + §3.5 |
| Süt-tipi Shannon (kovaryet-Fig) | predominant-anne-sütü 2.065±0.470 vs parsiyel 1.848±0.572 vs predominant-formül 1.959±0.608 | §3.5 |
| Yöntem-yükü | MiSeq 2×250bp ≥100k read/örnek, QIIME | §2.5 |

### V4. Akciğer — kötüleşme (Fig 2A/B/C + Results §3.4 — Fig-düzeyi)

| Sonlanım | Sayı | Kaynak |
|---|---|---|
| Overall-CFELD (0–15, Fig 2A, ayarlı) | persistent > nonuser (KÖTÜ, anlamlı); occasional > nonuser (NS) | Fig 2A + §3.4 |
| PEx-altskor (Fig 2B, ayarlı) | persistent > nonuser (KÖTÜ, anlamlı) | Fig 2B + §3.4 |
| CFELD-değişimi 1→3y (Fig 2C) | persistent-artış > nonuser-artış (KÖTÜ) | Fig 2C + §3.4 |
| PA-ever-pozitif (3y) | nonuser %34 vs occasional %44 vs persistent %41, p=0.88 (NS) | §3.4 |
| Ek-kötü-yordayıcı | gastrostomi + antibiyotik (CFELD-kötü); fortifiye-anne-sütü > fortifiye-formül (CFELD-iyi) | §3.4 |

### V5. Konfounder-yükü (Tablo 1 p-değerleri — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| CFTR-genotip (F508del-homo/hetero/diğer) | %51/%41/%8; üç-kol p=0.53 (NS) | Tablo 1 |
| PI-fenotipi (üç-kol) | %78/%89/%96, p=0.010 | Tablo 1 |
| Doğum-ağırlık-z (ort±SD (median)) | overall −0.2±1.0 (−0.1); nonuser 0.0±0.9 (0.0); occasional −0.1±1.0 (−0.1); persistent −0.5±1.1 (−0.5), p=0.017 | Tablo 1 |
| CFTR-modülatör (3y-öncesi) | %20 (29/145), p=0.43 (NS) | Tablo 1 |
| Süt-tipi (fortifiye/unfortifiye, ilk 6ay) | p<0.001 | Tablo 1 |
| Hidrolize-formül (ever) | p=0.041 | Tablo 1 |
| Gastrostomi (ever) | p=0.004 | Tablo 1 |
| Antibiyotik (ever) | p<0.001 | Tablo 1 |
| Cinsiyet-kadın / non-White / Hispanik | %46 p=0.57 / %3 p=0.53 / %5 p=0.41 (tümü NS) | Tablo 1 |

- **Dağılım ölçüsü:** ort ± SD (doğum-ağırlık-z, Shannon-süt-altgrubu) + % + medyan (parantez) + ki-kare/Fisher-p + ANCOVA/mixed-p ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz-büyüme 3ay-z + doğum-ağırlık-z (−0.5→0.0 kol-farklı) + 3120 mutlak ölçümden türetilmiş WHO/CDC-z; payda 145 (36ay-tamamlayan) + 139 (GM-altörneklem) — tam K8 kuruldu
- **Doz–yanıt (K4):** doz-basamağı YOK (mg/gün raporlanmadı); süre-basamağı VAR (nonuser/occasional/persistent + başlama-pencereleri) ama monotonluk test-edilmedi — eğri kurulamaz
- **Zaman seyri:** longitudinal 0–3y; ABT-başlama 1–11ay (persistent) → GM-diversity ayrışması 1,2,3y pointwise (Fig 3B) + CFELD-artışı 1→3y (Fig 2C); büyüme-ara-nokta farkı YOK (Fig 1)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar β/OR vermedi; ham-farkın havuz-SD ile d'si uydurulmadı)
- **Dropout / kayıp veri:** enrolled 183 → analiz 145 (%21 kayıp; 12ay %94, 24ay %87, 36ay %79); GM-altörneklem 139/145 (%96); ITT/per-protocol kavramı uygulanamaz (gözlemsel)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1/2/3 eğri-değerleri (ort±SE-bantları) digitize-edilmedi — hüküm yön + p ile kilitli, sayı-uydurulmadı; Suppl-3 H2RA→PPI sekans-sayıları + Suppl-1 CFELD-formülü + Suppl-2 süt-tanımı + Suppl-4 anket-sayıları bu kayda ALINMADI (borç)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2★) Klinik-pratik ABT (çoğunluk H2RA-başlangıçlı→PPI) bu kohortta büyüme-faydası ÜRETMEDİ: ayarlı WAZ/LAZ/HAZ/BMIZ üç-kolda NS (Fig 1) + 3ay→3y iyileşen-% NS + anlamlı-yordayıcı doğum-ağırlık + süt-tipi (ABT DEĞİL). Doğrudan-H2-obezojenite formu (H2RA→kilo-artışı) bu-tabloda tutmaz — null, üstelik malabsorpsiyon-zemininde bile.
  - (V3★) Aynı persistent-maruziyette GM-diversity DÜŞÜKTÜR: richness-artışı 2–3y sönümlendi (Fig 3A) + Shannon occasional+persistent < nonuser, 1,2,3y pointwise p<0.05 (Fig 3B). Yani kilo-sinyali (V2-null) ile disbiyoz-sinyali (V3-pozitif) AYRILIR — T452-mirasının gerektirdiği aracılık-iskeleti (H2RA→disbiyoz→kilo/konfounder) bu-kohortta çalışan-örnektir: etki mide-asidinden değil, mikrobiyota-kanalından okunmalıdır.
  - (V1+V5) Endikasyon-kanalı ayrıştırılabilir formdadır: persistent-kol doğuştan-daha-hafif (−0.5 vs 0.0, p=0.017) + daha-PI (%96 vs %78, p=0.010) + daha-antibiyotikli (%91 vs %61, p<0.001) + daha-gastrostomili (p=0.004) + daha-fortifiye-sütlü (p<0.001) + merkez %19→100 (protokolsüz). Yani "ABT-alan daha-kötü-büyür" okuması ilaç-etkisine DEĞİL hasta-zemine ayrışır — VA-160'ın ihtiyaç-duyduğu tabakalama + ayarlama yönteminin Fig-düzeyli çalışan-örneğidir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Bu çalışma OBEZİTE-sonlanımı taşımaz — BMIZ-sürekli + WAZ/LAZ null'unu "H2RA kilo-yapmaz" diye OKUMA. Sonlanım CF-büyümesi (malnütrisyon-zemini); obezite-kategorisi, BMI-deltası-kesimi, yetişkin-kilo YOK.
  - Shannon-düşüklüğünü "H2RA disbiyoz-yapar" diye OKUMA. Maruziyet pooled-ABT'tir (H2RA+PPI); yazarlar "H2RA vs PPI karşılaştırmadık" der (limitasyon). H2RA-özgüllüğü bu-tabloda KİLİTLENEMEZ.
  - CFELD-kötülüğünü "ABT akciğeri-bozar" diye OKUMA. Gözlemsel + konfounder-yüklü (antibiyotik/gastrostomi/PI); yazarlar "associations instead of causality" der. Yön kurulamaz (K7).
  - C.diff-mediasyonu GÖSTERMEDİ (C.diff ölçülmedi, mediation-analizi YOK). T452-mirası (Bridgman β-indirekt) bu-kayıtta test-edilmedi — iskelet-düzeyinde kalır.
  - Yetişkine TAŞINAMAZ (CF-infant, 0–3y, PI/malabsorpsiyon-zemini, doz-suz, OTC-dışı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** prospektif-longitudinal ama manipülasyonsuz gözlemsel kohort; zaman-önceliği kısmi (ABT 1–11ay → GM/CFELD 1–3y) ama konfounder-yüklü + pooled-maruziyet + H2RA-ayrımı-YOK + mediation-YOK. H2RA-doğrudan-etki sorusuna katkısı "null-büyüme + disbiyoz-ayrışması + endikasyon-yükü" düzeyinde, doğrudan-etki-lehine DEĞİL aleyhinedir.
- **Ters nedensellik kontrolü (K7):** uygulanabilir-kısmi (longitudinal) ; ayrıştırıcı veri yok — hasta-bebek ABT'ye seçilir (PI/antibiyotik/gastrostomi/düşük-doğum-ağırlığı + %10-endikasyonsuz + merkez-keyfiliği); ters-yön dışlanamaz, ancak V2-null + V3-düşük + V5-yük ÜÇLÜSÜ endikasyon-karışması şüphesini bu-örneklemde GÜÇLENDİRİR, kilo-sorusuna TAŞINAMAZ.
- **İnsana çeviri mesafesi:** CF-infant → genel-infant ORTA (malabsorpsiyon + PI-%87 zemini); yetişkin-H2RA-kilo sorusuna BÜYÜK (yaş + endikasyon + doz-yok + pooled + 0–3y-penceresi). E3-mesafe KISA-değil (doz-bilinmiyor).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "Erken ve persistent ABT kullanımı anlamlı büyüme-faydasıyla ilişkili DEĞİLDİ; bunun yerine azalmış GM-diversity ve daha-şiddetli erken-akciğer-hastalığıyla ilişkiliydi. ABT masum değildir; sistematik risk-fayda ve kılavuz gerekir; daha-seçici/ihtiyatlı ABT önerilir. Bulgular yalnızca CF popülasyonuna uygulanır; sağlıklı-kontrol YOK. H2RA vs PPI karşılaştırılmadı (gelecek-iş). Tüm çalışmalar gözlemseldi, nedensellik değil ilişki."
- **Veriyle uyumlu mu:** evet (Tablo 1 + Fig 1 NS + Fig 3B pointwise-p + Fig 2A/B/C + limitasyon-cümleleri birebir) · **Fark nerede:** "PPI-hipoklorhidri→disbiyoz" mekanik-cümlesi (ref 34) + "gut-lung-axis" (ref 35/36) + PERT-tamponlama-spekülasyonu Tablo-dışıdır (ölçülmedi); "randomize-gerekir" önerisi bu-tasarımda test-edilmedi.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** pooled-ABT (H2RA vs PPI ayrımı YOK — yazar-beyanlı limitasyon; Suppl-3 açılmadı); CF-özgül (sağlıklı-kontrol YOK, genel-infant/yetişkine taşınamaz); endikasyon-karışması (PI/antibiyotik/gastrostomi/doğum-ağırlığı/süt-tipi + %10-endikasyonsuz + merkez %19→100 protokolsüzlük); GM yalnızca diversity (richness/Shannon; takson-kompozisyon Fig-3'te raporlanmadı, C.diff-YOK); obezite-kategorisi YOK; 0–3y-penceresi (uzun-kilo-takibi YOK).
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi belirsiz (Fig 3B pointwise-p; Fig 1/2 çoklu-ANCOVA); occasional-n=27 küçük (heterojen-altkırılım n=5/14/8); dropout %21 (183→145); ayarlı-model kovaryet-yüklü ama rezidüel-karışma sürer; etki-büyüklüğü (β/OR/d) raporlanmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yazar-beyanı "no conflict of interest"; fon NIH R01-DK072126/R56-DK109692/R01-DK109692 + CF-Foundation LAI14A0/15A0/17A0 + Shapiro-ödülü (Acknowledgments) — veri-dışıdır.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); CF'de ABT-akciğer-negatifliği yönü literatürle tutarlı (McCrory-2018, van-Horck-2018, Zazzeron-2023, Dimango-2014-esomeprazol-plasebo — sayı taşınmadı, yalnızca istikamet).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "H2-doğrudan-obezojenik / H2RA-doğrudan-kilo-artırır" formu — bu-kayıt içi Fig-sayılarıyla (V2-ayarlı-null + V3-diversity-düşüklüğü + V5-konfounder-yükü + pooled-H2RA→PPI + H2RA-ayrımı-YOK) bu-form bu-örneklemde tutmaz; hüküm bu-kayıt-icidir, deftere taşınmadı
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "H2RA kilo-yapmaz/yaptırmaz" (obezite-sonlanımı YOK, CF-zemini, pooled-ABT); "endikasyon-karışması VA-160'ta kapatıldı" (tek-kohort + öz-kayıt-formu + doz-suz → prospektif H2RA-tek kilo-kohortuna taşınamaz); "C.diff-mediasyonu kanıtlandı" (C.diff ölçülmedi, mediation YOK — T452-mirası iskelet-düzeyinde kalır); "PPI-H2RA-eşdeğerdir" (ayrım YOK, eşitlik DEĞİL)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Khalaf-2021 aerodigestif-mikrobiyom CF (ref 31, H2RA-ayrımlı GM Fig-borcu) · Zazzeron-2023 uzamış-PPI CF kohortu (ref 29, nütrisyon + solunum Fig-borcu) · Dimango-2014 esomeprazol-plasebo CF PEx RKÇ (ref 30, plasebo-kontrollü ABT Fig-borcu) · Lai-2024 emzirme-büyüme-akciğer CF (ref 13, süt-tipi Fig-borcu) · Huang-2022 CFELD-skor-validasyonu (ref 12, skor-metrik borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) H2RA-tek vs PPI-tek vs nonuser + C.diff-ölçümlü + formal-mediation-analizli infant kohortu (reçete-öncesi BMI-z + GERD-şiddeti + antibiyotik-eşleşmeli + diyet-kovaryetli; 0–5y BMIZ-deltası) + yetişkin H2RA-tek + mikrobiyota + kilo kohortu (famotidin/simetidin-ayrımlı, PPI-karşılaştırmalı, 1–5y weight-deltası; VA-160'ın açık-borcu sürer)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=H2%20blocker%20gut%20microbiota%20Clostridioides%20weight%20AND%20FIRST_PDATE%3A%5B2010-01-01%20TO%202026-12-31%5D&format=json&pageSize=57&resultType=core
# hitCount=57 (2026-11-07) · gerçek-makale ~15 + özet ~42; H2RA-üçlü-Fig YOK (PPI/P-CAB/H1-ağırlıklı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=famotidine%20microbiome%20BMI%20mediation%20AND%20FIRST_PDATE%3A%5B2010-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core
# hitCount=15 (2026-11-07) · 15/15 özet (UEG/SGIM/JCA) → Fig-YOK, K1-takılır

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A39465618&format=json&resultType=core
# hitCount=1 (2026-11-07) · Liu, DOI 10.1002/jpn3.12389, PMCID PMC11615133, NIHMS2029317, inPMC=Y, hasPDF=Y, hasSuppl=Y

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC11615133/
# Liu tam-metin (bu turda okundu, 2026-11-07)
# Tablo 1: n=145 (64/27/54), ABT %56 (81/145), PI %87, PI-ABT %60 vs PS %26, fortifiye %63, gastrostomi %15, antibiyotik %72; doğum-ağırlık-z −0.2±1.0, p-matrisi (PI 0.010, doğum 0.017, süt <0.001, hidrolize 0.041, gastrostomi 0.004, antibiyotik <0.001)
# Fig 1: WAZ/LAZ/HAZ/BMIZ üç-kol NS (ayarlı ANCOVA + mixed) + iyileşen-% NS + yordayıcı doğum-ağırlık + süt-tipi
# Fig 3A: richness-artışı nonuser/occasional'da sürer, persistent'ta 2-3y sönümlenir
# Fig 3B: Shannon occasional+persistent < nonuser, pointwise p<0.05 (1,2,3y); süt-altgrubu 2.065±0.470 / 1.848±0.572 / 1.959±0.608
# Fig 2A/B/C: overall-CFELD + PEx persistent>nonuser (anlamlı), değişim 1→3y persistent>nonuser; PA %34/%44/%41 p=0.88
# Limitasyon (Discussion): H2RA vs PPI karşılaştırılmadı + yalnızca-CF + observational-association-not-causality
```

(End of file — T466 VA-160 K5-mikrobiyota-v1, 2026-11-07)
