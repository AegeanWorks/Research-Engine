# ÇALIŞMA KAYDI — VA-196 cozum5 faz-1 + CRAVE makro-dağılım (T397)

> İş: T397 VA-196-cozum5 (GLP-1RA makro-dağılım). Kapsam: faz-1-Nat-Med-2025 (PMID 40555748) + CRAVE-2026 (PMID 42440974, %E-sabit) Figür+Supplement düzeyinde.
> Kural: abstract yasak (kullanılmadı, veri sayılmadı); figures+supplements only; dağılım (mean+SD/range/waterfall/IPD) yoksa veri-açığı-notu; ledger/Z/sentez yasak; chunk/INDEX/peer/trap dokunulmadı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md`

---

## KÜNYE
- **Başlık:** (1) Tirzepatide on ingestive behavior in adults with overweight or obesity: a randomized 6-week phase 1 trial + (2) Changes in food cravings, dietary quality, body composition, and dietary intake during GLP-1 receptor agonist therapy: The CRAVE study
- **Yazarlar / yıl / dergi:** (1) Martin CK vd. / 2025 / Nature Medicine 31(9):3141–3150 · (2) Babazadeh D vd. / 2026 / Obesity Pillars 19:100292
- **DOI / PMID:** (1) DOI 10.1038/s41591-025-03774-9 / PMID 40555748 / PMCID PMC12443625 / NCT04311411 · (2) DOI 10.1016/j.obpill.2026.100292 / PMID 42440974 / PMCID PMC13334816 / NCT06467604
- **Tam metne erişildi mi:** evet (ikisi de açık erişim PMC; faz-1 Fig 1–4 + Tab 1–2 + Extended Data Fig 1–8 okundu; CRAVE Fig 1–4 + Tab 1 + §3.2–§3.4 okundu — abstract veri olarak kullanılmadı)
- **Supplement okundu mu:** kısmen — faz-1 Supp Tab 1–2/4–11/15–16 ana-metin göndermeleri + PMC Source Data üzerinden okundu (Tab 16 mutlak-makro sayıları bu kayda çekilmedi, post hoc yön olarak alındı); CRAVE mmc1.docx doğrudan indirilemedi, ana-metin §3.2–§3.3 + Fig 2–4 + Supp Tab 3–4 / Supp Fig 1–2 atıfları üzerinden okundu → supplement-detay borcu VA'ya kalır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T397 VA-196 cozum5 worker (faz1+crave)
- **Europe PMC doğrulaması:** `EXT_ID:42440974` hitCount=1, inPMC=Y, isOpenAccess=Y, hasSuppl=Y, hasPDF=Y; faz-1 `DOI:10.1038/s41591-025-03774-9` PMID 40555748 PMCID PMC12443625 isOpenAccess Y hasSuppl Y

## SINIFLANDIRMA
- **D kodu:** (1) faz-1: D1 (insan RKÇ, objektif tartımlı ad lib öğün; Tab 2 + Fig 2) — wanting ölçekleri (VAS/FCI/FCQ-S/PFS/EI/BIS) aynı kaydın içinde D3z tavanındadır, D1 yalnızca tartımlı alım içindir · (2) CRAVE: D3z (tavan) — prospektif insan kohortu ama randomizasyon yok + kontrol yok (tek kollu pre-post) + S01.14 birincil sonlanımı öz-bildirime dayanır (3-günlük yemek kaydı RxFood → NDSR RDN transkripsiyonu)
- **E kodu:** (1) faz-1: E1 · **Gerekçe:** kullanılan doz = haftalık tirzepatid (titrasyonlu, terapötik) + günlük liraglutid açık-etiket aktif karşılaştırıcı ; insanda ölçülen aralık = aynı popülasyon terapötik maruziyet ; oran = ~1 kat (ilaç RKÇ, fizyoloji-dışı karşılaştırma yok) · (2) CRAVE: E1 · **Gerekçe:** kullanılan doz = klinikte reçetelenen semaglutid (Wegovy) / tirzepatid (Zepbound) standart titrasyon-idame ; insanda ölçülen aralık = aynı kohort 24-hf maruziyet ; oran = klinik doz = insan aralığının kendisi (kat hesabı uygulanamaz)
- **İlgili katman(lar):** L1 (enerji alımı — öğün tartımı / yemek-kaydı kcal), L3 (ödül/davranış — craving/istek/disinhibisyon/PFS/BOLD food-cue), L4 (GLP-1/GIP farmakolojisi bağlamı)
- **İlgili hipotez kartı/kartları:** S01.14 Ö1 (bireysel makro-kayma SD) / Ö2 (wanting–intake eşleşmesi) / Ö4 (sıkı unimodal null); G06-b komşuluğu
- **Rakip model bağlantısı:** M-EBM alım-kolu + M-OBS (CRAVE gözlemsel pre-post; nedensellik kurulamaz); M-UPF/HED food-cue bağlamı (mekanizma kaydı değil)

## TASARIM
- **Model sistemi:** (1) faz-1: insan; diyabetsiz BMI 27–50 yetişkin; kadın %85 (97/114), erkek %15; yaş ort 44.9 (SD 10.5); bazal kilo ~99.0 kg (SD 18.8), BMI ~36.2 (SD 5.6) · (2) CRAVE: insan; obeziteli yetişkin 18–70 yaş BMI ≥30 veya ≥27+komorbidite; başlangıç kohortu %88.4 kadın (38/43); Tab 1 baz: ağırlık 210.3±43.0 lb, BMI 34.7±6.5, yağ %45.3±7.7
- **n:** (1) toplam 114 randomize (plasebo 39 / liraglutid 38 / tirzepatid 37); tamamlayan 101 (%89); fMRI verisi olan plasebo 33 / tirz 31 / lira 34 ; **biyolojik replikat** 114 kişi / teknik replikat yok · (2) kayıtlı 43 (sema 18 / tirz 25); ara-nokta 35; 24-hf bitiş 28 (%65.1); analitik n: craving+diyet-kalitesi n=28, vücut-kompozisyonu+protein n=23, aktivite n=14; HEI alt-kümesi başlangıçta n=32 (≥2 zaman-noktası kaydı olanlar)
- **Süre:** (1) 6 hafta; birincil 3. hafta; arapor 6. hafta · (2) 24 hafta; ölçümler başlangıç, ara-nokta 8–12 hf, 24-hf bitiş (ara-nokta sayısalları makalede raporlanmaz)
- **Maruziyet / müdahale:** (1) haftada bir kör tirzepatid (titrasyonlu) veya plasebo + açık-etiket günlük liraglutid (pozitif kontrol); doz-mg basamakları bu kayda çekilmedi · (2) semaglutid veya tirzepatid (rutin klinik reçete; seçim/doz klinisyende, çalışmadan bağımsız); yapılandırılmış RDN müdahalesi YOK (gerçek-dünya koşulu)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** (1) plasebo (kör, tirzepatide karşı); liraglutid açık-etiket aktif karşılaştırıcı; ad lib öğün standart laboratuvar öğünü (tartımlı) · (2) YOK — tek kollu pre-post; ilaçlar-arası karşılaştırma yalnızca keşifsel alt-grup
- **Randomizasyon:** (1) var (1:1:1) · **Körleme:** katılımcı kısmi (tirz/plasebo kör, lira açık) / uygulayıcı kısmi / analiz belirtilmemiş · (2) yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (gözlemsel)
- **Birincil sonlanım (önceden belirlenmiş):** (1) bazalden 3. haftaya ad lib öğle-öğünü enerji-alımı değişimi (tirz vs plasebo) — kayıt NCT04311411 ile uyumlu, kayma yok; makro-kırılım post hoc (Supp Tab 16) → hipotez-üretici · (2) NCT06467604 birincil = gıda-isteği değişimi (FCI); makale çoklu sonlanım test eder
- **Ölçüm yöntemi:** (1) ad lib öğle tartımı kcal (birincil, objektif); VAS-iştah, FCI, FCQ-S, Eating Inventory, PFS, BIS; BOLD fMRI food-vs-nonfood fotoğraf (açlıkta) · (2) alım 3-günlük yemek-kaydı → NDSR (RDN); diyet-kalitesi HEI-2020; wanting FCI-III (+açlık VAS); kompozisyon Seca mBCA 554 BIA (SMM/RMR cihaz-tahmini, dolaylı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) (1) NCT04311411 uyumlu; makro post hoc K9-hükmüyle kanıt değil · (2) NCT06467604 mevcut; çoklu-karşılaştırma düzeltmesi YOK (yazarlar p'leri tanımlayıcı ilan eder) → p≈0.04–0.05 kırılgan

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — N/A (iki çalışma da insan)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — N/A (iki çalışma da insan)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Faz-1 öğün kcal bazal | Plasebo 893.1±384.2 (SD) | Tirz 926.4±371.2 (SD); Lira 1044.8±562.3 (SD) | — | — | — | Tab 2 bazal mean SD |
| Faz-1 öğün Δ0→3hf ANCOVA birincil | Plasebo +11.0 (SE 49.1) | Tirz −523.2 (SE 52.8) | ETD −534.1 | — | %95 CI −668.2 ila −400.0 p<0.0001 | Par8 + Fig 2a |
| Faz-1 öğün Δ0→3hf MMRM | Plasebo −7.9 (SE44.7) medyan %+1.9 | Tirz −532.4 (SE48.3) medyan %−59.1; Lira −299.3 (SE46.2) medyan %−31.5 | Tirz-plas −524.6; Tirz-lira −233.1 | Tirz −59.1% | Tirz-plas CI −648.1 ila −401.0 p<0.0001; Tirz-lira CI −358.0 ila −108.3 p=0.0004 | Tab 2 + Fig 2b |
| Faz-1 öğün Δ0→6hf MMRM | Plasebo +28.3 (SE52.0) medyan %−0.6 | Tirz −657.8 (SE55.4) medyan %−72.4; Lira −314.5 (SE52.7) medyan %−28.8 | Tirz-plas −686.0; Tirz-lira −343.3 | Tirz −72.4% | Tirz-plas CI −830.7 ila −541.4 p<0.0001 | Tab 2 + Fig 2b |
| Faz-1 kilo Δ0→3hf kg | Plasebo −0.5 (SE0.2) | Tirz −3.7 (SE0.2); Lira −1.9 (SE0.2) | Tirz-plas −3.3 | — | CI −3.8 ila −2.7 p<0.0001 | Tab 2 + Fig 2c |
| Faz-1 kilo Δ0→6hf kg | Plasebo −0.6 (SE0.3) | Tirz −7.0 (SE0.4); Lira −3.7 (SE0.3) | Tirz-plas −6.5 | — | CI −7.4 ila −5.6 p<0.0001 | Tab 2 + Fig 2c |
| Faz-1 makro mutlak post hoc yön | Plasebo referans | Tirz: yağ+CHO+protein ÜÇÜ ↓ (3 ve 6hf, plas+lira karşı); Lira: üçü ↓ (plaseboya karşı) | — | — | ana-metin p/CI yok (Supp Tab 16) | Par post hoc |
| Faz-1 **makro %E değişimi** | **dağılım raporlanmadı = veri açığı** | **dağılım raporlanmadı = veri açığı** | — | — | — | Ana-metin Par29 + Supp Tab 16 (sayı çekilmedi) |
| Faz-1 FCI toplam Δ0→3hf | Baz 2.5±0.4 Δ −0.3 (SE0.1) | Baz 2.4±0.6 Δ −0.7 (SE0.1) | vs plas −0.4 | — | CI −0.7 ila −0.2 p=0.0008 | Tab 2 + Fig 3b |
| Faz-1 FCQ-S toplam Δ0→3hf | Baz 2.9±0.6 Δ −0.1 (SE0.1) | Baz 2.9±0.8 Δ −1.0 (SE0.1) | vs plas −0.9 | — | CI −1.2 ila −0.6 p<0.0001 | Tab 2 + Fig 3c |
| Faz-1 PFS toplam Δ0→3hf | Baz 3.0±0.8 Δ 0.0 (SE0.1) | Baz 3.2±0.9 Δ −1.0 (SE0.1) | vs plas −1.0 | — | CI −1.3 ila −0.7 p<0.0001 | Tab 2 + Fig 3d |
| Faz-1 EI disinhibisyon Δ0→3hf | Baz 10.2±3.5 Δ −0.4 (SE0.5) | Baz 9.5±3.5 Δ −3.5 (SE0.5) | vs plas −3.1 | — | CI −4.5 ila −1.8 p<0.0001 | Tab 2 + Fig 3e |
| Faz-1 EI açlık Δ0→3hf | Baz 6.8±3.4 Δ −0.4 (SE0.5) | Baz 7.1±4.3 Δ −3.6 (SE0.5) | vs plas −3.2 | — | CI −4.6 ila −1.8 p<0.0001 | Tab 2 |
| Faz-1 EI restraint Δ0→3hf | Baz 9.6±4.0 Δ +0.3 (SE0.5) | Baz 9.3±4.6 Δ +1.6 (SE0.6) | vs plas +1.3 | — | CI −0.1 ila 2.8 **p=0.0682 NS**; 6hf p=0.1192 NS | Tab 2 |
| Faz-1 BOLD HiPal toplam Δ | plasebo referans | Tirz vs plas FARK YOK (3 ve 6hf tüm ROI) | — | — | NS (Supp Tab 8) | Par27 + Fig 4a |
| Faz-1 BOLD HiF/HiS Δ3hf | plasebo referans | Tirz ↓ (medial frontal+singulat+hipokampus+orbitofrontal) | — | — | p<0.05 vs plas; 6hf plas karşı fark yok | Par27 + Fig 4b + Supp Tab 9 |
| CRAVE enerji Δ kcal/gün n=28 | — (mutlak baz metinde yok) | — (mutlak bitiş metinde yok) | −255.26±490.17 | — | p=0.008 | §3.3 metin |
| CRAVE CHO g/gün | — | — | −24.61±58.72 | — | p=0.014 | §3.3 metin |
| CRAVE yağ g/gün | — | — | −11.26±25.55 | — | p=0.037 | §3.3 metin |
| CRAVE protein g/gün mutlak | — | — (ort 0.90±0.31 g/kg/gün) | −8.73±26.44 | — | p=0.094 ns | §3.3 metin |
| CRAVE CHO %E baz→bitiş | 37.7±6.3 | 37.8±6.2 | +0.1 %E-puan | ~%0 | p=0.847 | §3.3 (Supp Tab 4) |
| CRAVE protein %E baz→bitiş | 23.4±5.9 | 24.7±5.1 | +1.3 %E-puan | ~%6 | p=0.531 | §3.3 (Supp Tab 4) |
| CRAVE yağ %E baz→bitiş | 37.2±5.4 | 37.0±5.7 | −0.2 %E-puan | ~%0 | p=0.991 | §3.3 (Supp Tab 4) |
| CRAVE FCI-III toplam n=28 | 58.6 | 55.2 | −3.39 | — | p=0.727 ns | §3.2 metin |
| CRAVE FCI baz↔Δ | — | — | r=−0.69 | — | p<0.001 | Fig 2 saçılım n=28 |
| CRAVE brownie maddesi | 2.321±1.442 | 1.607±0.956 | −0.714±1.675 | — | p=0.043 nominal düzeltmesiz | §3.2 (Supp Tab 3) |
| CRAVE HEI-2020 toplam n=28 | 59.3 | 55.4 | −3.88 | — | p=0.070 ns | §3.3 + Fig 3 |
| CRAVE HEI tirz n=19 / sema n=9 | — | — | tirz −5.16 / sema −1.19 | — | p=0.042 / p=0.813; arası p=0.468 | §3.3 (Supp Fig 2) |
| CRAVE kilo n=23 | — | — | −19.0±11.9 lb (−%9.4±5.0) | −%9.4 | p<0.001 | §3.4 (Supp Tab 5) |
| CRAVE yağ BIA n=23 | — | — | −14.4±10.1 lb; −3.4±2.6 pp | — | p<0.001 | §3.4 |
| CRAVE SMM BIA n=23 | — | — | −5.0±5.3 lb; pay %27.4±15.7 | — | p<0.001 | §3.4 |
| CRAVE RMR BIA n=23 | — | — | −88.2±51.8 kcal/gün | — | p<0.001 | §3.4 |
| CRAVE protein–SMM | — | r=0.41 (n≈23) | — | — | p=0.0498; etkili-gözlem çıkınca r=0.40 p=0.066 | Fig 4 |
| CRAVE mikrobesin düşüşleri | — | örn. K −380.49±687.85; Mg −47.35±83.19 | — | — | p=0.002–0.049 | §3.3 (Supp Tab 4) |

- **Dağılım ölçüsü:** SD / SEM / IQR — faz-1 bazaller mean (SD), değişimler LS-mean (SE) + %95 CI (MMRM/ANCOVA); CRAVE mean (SD) — **bireysel Δ(CHO %E) dağılımı (SD/range/waterfall/IPD-şekli) iki makalede de ana Fig/Tab'da YOK**
- **Baz değer (baseline) ve mutlak ölçek:** (K8) faz-1 öğün kcal baz yukarıda (893–1045 kcal SD 371–562); makro-baz ve makro-%E baz faz-1'de çekilmedi (Supp Tab 16 borcu) · CRAVE %E baz+bitiş ort±SD mevcut (yukarıda); mutlak alım baz ortalamaları CRAVE'de YOK (yalnızca Δ±SD) → mutlak-baz açığı
- **Doz–yanıt (K4):** faz-1 tek titrasyon kolu + lira kolu (sayı çekilmedi, monotoniklik değerlendirilemedi) · CRAVE doz seviyesi YOK (tek klinik maruziyet; ilaç-tipi alt-grup keşifsel p≥0.37)
- **Zaman seyri:** faz-1 etki 3hf'de tam belirgin (−59.1% öğün), 6hf'ye grup-içi ek −125.3 kcal (−35.5%) ile derinleşti · CRAVE etki 24-hf bitişte; ara-nokta sayısal yok
- **Etki büyüklüğü (standardize):** faz-1 havuz-SD çekilmedi; CRAVE enerji Δ Cohen d≈255/490≈0.52 (bizim hesabımız, orta); %E değişimleri ~0
- **Dropout / kayıp veri:** faz-1 13/114 (%11, 7 AE + 6 onam-çekme; MMRM) · CRAVE %34.9 (43→28; 43→35 ara, 35→28 bitiş; tamamlayan BMI daha düşük 33.6 vs 36.6 p=0.038; diyet-verisi olan BMI daha düşük 33.7 vs 37.4 p=0.034; complete-case)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** faz-1 Fig 2–4 Source Data bu kayda çekilmedi; Supp Tab 16 makro-sayıları çekilmedi; BOLD ROI LS-mean grafikleri sayı-tablosuna dökülmedi · CRAVE Fig 2 bireysel FCI baz-vs-Δ saçılımı (r=−0.69); Fig 3 bireysel HEI baz-vs-bitiş kimlik-çizgisi saçılımı; Fig 4 protein-vs-SMM saçılımı; Supp Fig 1 madde-düzeyi heterojenlik; Supp Fig 2 HEI ilaç-alt-grubu (sayı-dijitleme yapılmadı)
- **VERİ-AÇIĞI-NOTU (dağılım):** bireysel Δ(karbonhidrat %E) için ortalama+SD+range/waterfall/IPD-şekli faz-1 ana Fig/Tab'da YOK + CRAVE Supp Tab 4'te YOK → **distribution-YOK**. Post hoc "üç makro da azaldı" (faz-1) + "%E sabit" (CRAVE p=0.847/0.531/0.991) grup-ortalama cümleleridir; heterojeniteyi dışlamaz. "Ortalama null ≠ herkeste null" ayrımı bu iki makaleyle test edilemez.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (1) Faz-1 6-hf tirzepatid lab-öğününde büyük erken toplam-enerji düşüşü üretir (3hf −524.6, 6hf −686.0 kcal vs plas; medyan −59.1%→−72.4%) + kilo −3.7→−7.0 kg; aynı kohortta wanting (FCI/FCQ-S/PFS/EI-disinhibisyon/açlık/VAS-istek) ile intake AYNI YÖNDE (ikisi de ↓) hareket eder; tek ayrışmayan wanting-ölçeği bilişsel-restraint'tir (NS). (2) CRAVE 24-hf gerçek-dünyada toplam-enerji düşerken (−255 kcal/gün) makro-oranlar %E olarak SABİT kalır (üç makroda p>0.5) → ORTALAMA düzeyde seçici-kayma YOK, paralel/global azalış. CRAVE'de wanting (FCI-III toplam) grup-ortalamada DEĞİŞMEZKEN (p=0.727) intake DÜŞER → grup-ortalama wanting–intake ayrışması GÖZLENİR (erken-paralel faz-1 vs geç-ayrışma CRAVE; süre-tabakası Ö3 yönünde).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (1) Makro-tercih DAĞILIMI göstermiyor — bireysel CHO-%E SD/range/waterfall iki makalede de yok; "seçici kayma yok" grup-ortalama post hoc/pre-post cümlesidir, heterojeniteyi dışlamaz. (2) Karbonhidrat-%E seçici-kaymanın yağ/protein-%E'den istatistiksel ayrıştığı (etkileşim p/CI-dışı) gösterilmedi. (3) "%E sabit = her bireyde sabit" OKUNAMAZ. (4) "Craving değişmedi = ilaç craving'i etkilemez" OKUNAMAZ — CRAVE baz-yükseklerde düşüş var (r=−0.69, tavan/regresyon-ortalamaya açık). (5) Protein–SMM r=0.41 kırılgan (duyarlılıkta p=0.066). (6) 24-hf+ süre gradyanı faz-1'de yok (6 hf pencere, tek lab-öğünü).
- **Nedensellik etiketi (K6):** faz-1 toplam-alım için KATKILI (RKÇ, ama makro-dağılım için KORELE bile değil — dağılım ölçülmedi) · CRAVE için KORELE (kontrolsüz pre-post) · **Gerekçe:** randomizasyon toplam-alım yönü kurar (faz-1); makro-%E dağılımı için estimand yok; CRAVE'de karşı-olgusal yok
- **Ters nedensellik kontrolü (K7):** faz-1'de uygulanabilir değil (kilo-kaybı→istek-azalması döngüsü dışlanamaz ama 3hf erken-pencere ters-yönü zayıflatır) · CRAVE'de uygulanabilir değil (tek kol; kilo→alım vs alım→kilo ayrışmaz)
- **İnsana çeviri mesafesi:** faz-1 doğrudan insan terapötik doz ama kısa-süre (6hf) + tek lab-öğünü (günlük serbest-alım değil) + kadın-ağırlıklı (%85) + lira-kolu açık-etiket · CRAVE doğrudan insan klinik doz ama gerçek-dünya RDN-desteksiz bakım + %88 kadın + küçük n + BIA-tahmini SMM/RMR dolaylı (görüntüleme yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** faz-1: "Tirzepatide reduces food intake, potentially by impacting ingestive behavior" + "No selective changes in food preferences were detected, as food intake reductions were similar across macronutrients" + restraint hariç iştah/craving/PFS düşüşü + HiPal-BOLD toplam NS, HiF/HiS bölgesel ↓ · CRAVE: "parallel reductions … global reduction rather than selective shifts"; diyet-kalitesi ve toplam craving iyileşmedi; mutlak protein SMM-korunmasıyla ilişkili; mikrobesin düşüşleri + RDN-bakım çağrısı. — *Abstract cümleleri veri sayılmadı; yukarıdaki özet yalnızca Fig/Tab/Supp-bağlantılı Discussion cümlelerinin ayrıştırılmış kaydıdır.*
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** toplam-alım + faz-1 wanting-paralel-düşüş + restraint-NS + BOLD-detayı Fig/Tab ile uyumlu; **makro-"seçici-değişim-yok" cümlesi iki makalede de grup-ortalama post hoc/pre-post'a dayanır (faz-1 Supp Tab 16, CRAVE Supp Tab 4), bireysel-dağılım veya %E-etkileşim testi sunmaz — S01.14 dağılım sorusunu kapatmaz**; CRAVE "iyileşmedi" grup-ortalamasıdır, bireysel heterojenlik (Fig 2, Supp Fig 1) yazarlarca "individualized" not edilir ama test edilmez.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** faz-1 lira-kolu açık-etiket (performans-bias; tirz-plas körü korunur); tek lab-öğünü (öğün-dışı telafi bilinmez); kadın %85 + lira-kolunda cinsiyet dengesizliği (plas %92K / lira %66K / tirz %97K); makro-kırılım post hoc (K9) ve pre-reg etkileşim-testi değil; BOLD ROI çoklu-karşılaştırma düzeltmesiz; 6 hf kısa · CRAVE kontrolsüz; n küçük (güç 116→28); %34.9 yıpranma + BMI-ilişkili seçim yanlılığı; GI yan-etkiler sistematik yakalanmadı; aktivite n=14 öz-bildirim; BIA SMM/RMR dolaylı; VAS alt-ölçek değişim skorları raporlanmaz
- **İstatistik sorunlar:** faz-1 post hoc makro için ana-metin p/CI yok; çoklu sekonderde multiplisite düzeltmesi yok; **bireysel dağılım (SD/range/waterfall) yok — S01.14 için kritik eksik** · CRAVE çoklu-karşılaştırma düzeltmesi yok; p≈0.04 bulgular sınırda/kırılgan; alt-grup güçsüz (sema n=9); Fig 2 r=−0.69 baz↔Δ korelasyonu matematiksel-kuplaj + regresyon-ortalamaya riski taşır
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** faz-1 Eli Lilly fonlu (tasarım/analiz/yazımda rol); CRAVE A.K.F. danışma kurulları (Currax, Eli Lilly, Novo Nordisk, Rhythm, SideKick, Seca, VIVUS); fonlar USDA, UC Davis endowment/Jastro, Academy bursu
- **Tekrarlanabilirlik (K10):** faz-1 bağımsız tekrar bu kayda aranmadı (tek-makale görevi); CRAVE tek-merkezli pilot, bağımsız tekrar YOK

## AJAN-AYRI-NOTU ⟵ *K12e molekül-ikamesi yasağı; ajan sütunları birleştirilmez*
- **Faz-1 içi:** tirzepatid (dual GIP/GLP-1) ≠ liraglutid (günlük GLP-1, açık-etiket) ≠ plasebo. Tirz-lira farkları (−233.1 kcal 3hf, −343.3 kcal 6hf; FCI/FCQ-S/PFS tirz-lira p<0.025–0.0001) lira-kolunun açık-etiket olması nedeniyle saf molekül-etkisi olarak okunamaz; lira sayıları tirz sütununa taşınmadı.
- **CRAVE içi:** semaglutid (Wegovy, n=9 HEI / n≈? kompozisyon) ≠ tirzepatid (Zepbound, n=19 HEI). Vücut-kompozisyonu + kilo gruplar-arası tüm testler ns (p≥0.37, Supp Tab 6); HEI gruplar-arası p=0.468 ns. Küçük-n alt-grup farkları (tirz HEI −5.16 p=0.042 vs sema −1.19 p=0.813) ajan-etkisi olarak okunamaz.
- **Faz-1 ↔ CRAVE arası:** tirzepatid-faz-1 (6hf, lab-tartımı, RKÇ) ≠ CRAVE-tirzepatid/sema (24hf, öz-bildirim, gözlemsel) ≠ doz/süre/popülasyon/ölçüm farklı; %E-sabit cümlesi faz-1'e taşınmaz, faz-1 paralel-düşüş cümlesi CRAVE bireyseline taşınmaz. Sema-verisi tirzepatid-dozuna genellenemez.
- **Sonuç:** VA-196 makro-dağılım hükmü ajan-birleşik verilemez; her ajan-sütununda ayrı distribution-YOK hükmü korunur.

## ALEYHTE-VERİ ⟵ *bu kaydın lehte okumasını zayıflatan her bulgu; ayrı başlıkta*
- **A1 — Restraint ayrışmaz (faz-1):** EI bilişsel-restraint Δ tirz-plas +1.3 CI −0.1 ila 2.8 p=0.0682 NS (6hf p=0.1192 NS) — wanting-paralel-düşüş anlatısını bozar; tek ayrışmayan wanting-ölçeğidir (Tab 2).
- **A2 — BOLD toplam-null (faz-1):** HiPal toplam BOLD 3 ve 6hf tüm ROI'de NS (Supp Tab 8, Fig 4a); HiF/HiS ↓ yalnızca 3hf'de 4 ROI'de p<0.05, 6hf'de plaseboya karşı YOK — erken-bölgesel sinyalin sürekliliği yok.
- **A3 — Cinsiyet + açık-etiket (faz-1):** lira-kolu %66K vs tirz %97K vs plas %92K dengesizliği + lira açık-etiket → tirz-lira karşılaştırmaları ve genelleme tavanlıdır.
- **A4 — CRAVE craving-null (faz-1'e karşı):** kontrollü lab'da FCI/FCQ-S/PFS hepsi ↓ iken gerçek-dünyada FCI-III toplam Δ −3.39 p=0.727 NS — kontrollü-besleme vs RDN-desteksiz gerçek-dünya ayrışması; "ilaç craving'i düşürür" genellemesini zayıflatır.
- **A5 — CRAVE %E-sabit kırılganlığı:** CHO/protein/yağ %E p=0.847/0.531/0.991 grup-ortalama null'dur ama n=28 + mutlak-baz yok + complete-case + düzeltmesiz test → sıkı-unimodal-null olarak okunamaz; enerji SD (490) > |ortalama| (255) heterojenlik ipucu taşır.
- **A6 — Protein–SMM kırılgan (CRAVE):** r=0.41 p=0.0498 duyarlılıkta r=0.40 p=0.066'ya söner; normalize protein (g/kg) ile ilişki YOK (r=0.21 p=0.341, baz r=0.28 p=0.199) → "protein korur" hükmü tek-metriğe dayanır.
- **A7 — HEI düşüş sinyali (CRAVE):** toplam −3.88 p=0.070 ns ama tirz alt-grup −5.16 p=0.042 (gruplar-arası ns) + mikrobesinlerde 10 kalemde anlamlı düşüş → "global azalış zararsız" okumasına karşı besin-yoğunluğu kaybı.
- **A8 — Yıpranma + seçim (CRAVE):** %34.9 kayıp + tamamlayan BMI daha düşük + diyet-verisi olan BMI daha düşük + GI semptom yakalanmadı → alım-düşüşünün iştah-baskısı mı semptom mu olduğu ayrışmaz; D3z tavanı aşılamaz.
- **Sonuç:** A1–A8 lehte "ortalama-null sağlam" okumasını bireysel-düzeye taşımayı engeller; VA-196 AJAR kalır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (bu kayda numara uydurulmadı; ledger/iddia-defterine yazılmaz — Stage 3 ana-oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (sentez yapılmadı; zayıflatma-hükmü bu kayda yazılmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** faz-1 Supp Tab 16 tam-sayıları (MOESM1); Heise 2023 Diabetes Care (T2D iştah/alım ref 18); Blundell 2017 semaglutid iştah/preferans (ref 7); NCT04311411 protokol+SAP (doz-şeması + pre-reg makro-etkileşim var mı); CRAVE mmc1.docx (Supp Tab 3–4, Supp Fig 1–2 sayısal kapatma); Kennedy 2025 DOM (PMID 40874370, TZP-DOM Fig1C); Almandoz 2026 SURMOUNT-1-4 post hoc (PMID 41640675)
- **Açtığı veri açığı:** bireysel Δ(karbonhidrat %E) dağılımı (mean+SD+range/waterfall/IPD-şekli) + %E-etkileşim testi + Supp Tab 16 mutlak-makro sayılarının çekilmesi + CRAVE mmc1 sayısal kapatma; kapanacak tasarım: aynı kohort kaynak-verisinden IPD-waterfall veya pre-reg %E-etkileşimli yeniden-analiz (Vivli/kaynak-veri)
