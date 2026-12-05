# VA-193 ÇÖZÜM-5 (T394) — KUŞAK × VARIŞ-YAŞI × KALIŞ-SÜRESİ ÜÇ-EKSEN ÖLÇÜMLÜ KOHORT AVI — 2026-11-06 DAMGALI

> Round: T394 VA-193 cozum5-uc-eksen — tek görev: kuşak×varış-yaşı×kalış-süresi üç-eksen-ayrıştıran ÖLÇÜMLÜ prospektif göçmen kohortu avı.
> Yöntem: Europe PMC REST + web-tamamlayıcı; figures+supplements/tam-metin only, never abstract-hüküm. D4/E3 TAVANI uygulandı (abstract-hüküm yasak; tam-metinli kohortlar dahi KORELE tavanında, nedensellik yok).
> Kural: ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'e dokunulmadı · omurga yeniden okunmadı · yeni dosya yalnızca toplama.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` (aşağıda 2 kohort bu şablonla kayıtlı; VERİ yalnızca Fig/Tab/Results-ölçümünden).
> Durum: **TASLAK-değil kayıtlı-tarama + 2 Fig-doğrulanmış kohort kaydı; üç-eksen-joint (tek-kohortta kuşak×varış×süre) Fig-düzeyinde YOK → hüküm: three-axis-found? HAYIR.**

---

## KÜNYE (arama-tur kaydı)

- **Başlık:** Kuşak × varış-yaşı × kalış-süresi üç-eksen-ayrıştıran ölçümlü prospektif göçmen kohortu avı (Europe PMC + web, ilk-20 Fig/Tab eleme + en-güçlü-2 kayıt)
- **Yazarlar / yıl / dergi:** tarama+kayıt dosyası (birincil araştırma değil); kaydeden: literature swarm worker / 2026-11-06
- **DOI / PMID:** yok (kayıt-dosyası; kohort PMID/DOI'ları KOHORT-1/2'de)
- **Tam metne erişildi mi:** kısmen — arama-düzeyi hayır (TASLAK-değil-tarama); KOHORT-1/2 için evet (PMC tam-metin, aşağıda) → kohort-VERİ'leri Fig/Tab'dan; arama-ötesi iddia yok
- **Supplement okundu mu:** KOHORT-1 hayır (ek-dosya yok/okunmadı); KOHORT-2 hayır (Suppl Fig1 + Suppl Tab1-4 açılmadı, sayı alınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 (UTC) / T394 VA-193 cozum5 worker

## SINIFLANDIRMA (arama-tur düzeyi)

- **D kodu:** D0 (arama-tur; tek-çalışma değil) · kohortlar: her ikisi de **D4** (gözlemsel kohort/kesit; randomizasyon yok) — D4/E3 tavanı aşılmadı
- **E kodu:** arama-tur: — · kohortlar: her ikisi de **E3** (tavan; insan-aralığında ölçümlü antropometri ama maruziyet-dozu göç-vekilidir, doz-oranı kurulamaz) · **Gerekçe:** kullanılan doz = göç-vekil (kırsal→kentsel yıl / göçmen-vs-yerli); insanda ölçülen aralık = aynı-vekil; oran = kurulamaz (ölçümlü-maruziyet-paneli yok)
- **İlgili katman(lar):** L-atanamaz (tarama+kayıt; biyoloji katmanına bulgu taşınmaz)
- **İlgili hipotez kartı/kartları:** VA-193 (AJAR; kayıt; kart-hükmü yok)
- **Rakip model bağlantısı:** yok (TASLAK-değil ama model-testi yok)

## TASARIM (arama-tur)

- **Model sistemi:** insan popülasyonu hedefli literatür avı (migrant/immigrant + obesity/BMI + generation/duration/"age at arrival", TITLE_ABS) + web-tamamlayıcı (ölçümlü + prospektif + varış×süre-tablosu arayışı)
- **n:** sorgu-hitCount **179** + ilk-20 dilimi Fig/Tab-eleme + web/atıf-tamamlayıcıdan 2 kohort (n'ler kohort-kayıtlarında)
- **Süre:** tarama-anlık (2026-11-06 damga)
- **Maruziyet / müdahale:** (i) kalış-süresi, (ii) varış-yaşı, (iii) kuşak/grup (rural/migrant/urban veya generational-status) — hiçbiri ölçümlü-maruziyet-dozu değil (vekil-tavanı)
- **Birincil sonlanım (bu turun):** "Fig/Tab düzeyinde doğrulanmış, ölçümlü, kuşak×varış×süre-ayrıştıran prospektif kohort var mı?" → **YOK (three-axis-joint YOK); iki-eksenli en-güçlü-2 VAR**
- **Ölçüm yöntemi:** Europe PMC REST `search` (resultType=core) + PMC tam-metin Fig/Tab okuma (kohortlar); abstract cümlesi veri sayılmadı
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama+kohort-gözlem kayıtlarında ön-kayıt aranmadı, sonlanım-kayması değerlendirilemez)

### Tasarım kontrol listesi

Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür avı).

---

## ARAMA — TEK SORGU (verbatim, başka sorgu çalıştırılmadı)

- **Kullanılan sorgu (verbatim):**
  `TITLE_ABS:(migrant OR immigrant) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(generation OR duration OR "age at arrival")`
- **REST URL (denenen, encode edilmiş):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(migrant%20OR%20immigrant)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(generation%20OR%20duration%20OR%20%22age%20at%20arrival%22)&format=json&pageSize=20&resultType=core`
- **Tarih (UTC):** 2026-11-06 (damga; bu dosyanın tarihi sorgu-tarihidir)
- **hitCount:** **179** (Europe PMC `version: 6.9`, `request.resultType: core`, `cursorMark: *`, ilk-sayfa, pageSize=20)
- **İlk-20 tarama:** aşağıda (başlık+meta+erişilebilir-Fig/Tab; abstract kanıt sayılmaz)
- **Web-tamamlayıcı:** Europe PMC-dışı klasik kohortlar (Yi 2021, PERU MIGRANT 2016, NIS 2008, HILDA 2021/2025, HCHS/SOL 2021-trajektori) web-snippet/PMC ile Fig-düzeyinde doğrulama için tarandı; yalnızca tam-metni açılan 2'si kaydedildi, snippet-düzeyindekiler ALEYHTE/ek-notta ve hüküm üretmez

---

## TARAMA — İLK 20 (Fig/Tab düzeyi eleme; abstract kanıt sayılmaz)

| # | PMID / ID | Yıl | Başlık (kısaltılmış) | Dergi | Eleme gerekçesi (Fig/Tab düzeyi) |
|---|---|---|---|---|---|
| 1 | 42692414 | 2026 | North Korean refugee/immigrant children double burden | Epidemiol Health | ELENDİ: çocuk-mülteci kesiti; varış×süre-tablosu yok; üç-eksen Fig'i yok |
| 2 | 42802018 | 2026 | Duration of residence + region of birth → perinatal outcomes (migrant cohort) | Paediatr Perinat Epidemiol | ELENDİ: sonlanım perinatal (obesite değil); üç-eksen-adiposite Fig'i yok |
| 3 | 42026823 | 2026 | Generational status + family structure → obesity severity (pediatric clinic, retrospective longitudinal) | Child Obes | EN-YAKIN kuşak-adayı ama ELENDİ (bu turda sayılmadı): klinik-çocuk, kuşak×süre×varış joint-tablosu başlıkta kurulmuyor; Fig/supplement açılmadı |
| 4 | 42704792 | 2026 | Racialized incorporation, migration timing, cardiometabolic risk (Afro-Caribbean, US) | Ethn Health | EN-YAKIN timing-adayı ama ELENDİ (sayılmadı): timing×risk Fig'i görülmedi; ölçümlü-prospektif joint doğrulanmadı |
| 5 | 42152492 | 2026 | Migration, BMI, BP in rural/urban Peruvian indigenous women (exploratory cross-sectional) | Glob Public Health | ELENDİ: kesitsel-keşifsel; varış×süre-ayrışımı yok; prospektif-izlem yok |
| 6 | 42415744 | 2026 | Campus sports peer model, migrant children adaptation | Front Public Health | ELENDİ: okul-uyumu; adiposite-sonlanımı yok |
| 7 | 41548694 | 2026 | Internal migration → CVD risk (industrial cohort Ludhiana) | Indian Heart J | ELENDİ: iç-göç var ama sonlanım CVD-risk; varış×süre×BMI joint Fig'i yok |
| 8 | 42531174 | 2026 | Atopic disease by nativity/citizenship/years of residence | Dermatology | ELENDİ: atopik-sonlanım; obesite yok |
| 9 | 41170626 | 2026 | Dietary choices Black African immigrant women OW/OB (UK) | Behav Med | ELENDİ: diyet-seçimi; prospektif-varış×süre-BMI Fig'i yok |
| 10 | 42309409 | 2026 | Dietary habits Asian American subgroups + immigrant generations | Appetite | ELENDİ: diyet-kesiti; kuşak var ama BMI-izlemi yok |
| 11 | 41462856 | 2025 | Liraglutide adolescents (single-center longitudinal) | Children | ELENDİ: ilaç-kohortu; göç-ekseni yok |
| 12 | — (preprint) | 2026 | Residency duration + primary care + hypertension (African/Nigerian, pilot) | — (Res Sq) | ELENDİ: hipertansiyon-pilot; preprint; üç-eksen-BMI Fig'i yok |
| 13 | — (preprint) | 2025 | Income/education/age at arrival → food parenting (medRxiv) | — (medRxiv) | ELENDİ: ebeveynlik-aracısı; çocuk-BMI-sonlanımı joint-tablosuz; preprint |
| 14 | 42816897 | 2026 | Infant feeding Indian immigrant mothers (cross-sectional) | Int Breastfeed J | ELENDİ: bebek-beslenmesi kesiti; anne-BMI-trajektorisi yok |
| 15 | 42266627 | 2026 | Dietary diversity children 3–7 (China) | Front Nutr | ELENDİ: göç-ekseni yok |
| 16 | 41106816 | 2025 | PRIMI app protocol migrant women postpartum | JMIR Res Protoc | ELENDİ: protokol (veri yok) |
| 17 | 38888879 | 2025 | Body-size perceptions + BMI (two immigrant populations) | J Racial Ethn Health Dispar | ELENDİ: algı-kesiti; varış×süre-tablosu yok |
| 18 | 40972161 | 2025 | Generational status + enculturation → disordered eating (college) | Eat Behav | ELENDİ: yeme-bozukluğu; BMI-trajektorisi yok |
| 19 | — (preprint) | 2026 | Second-gen migrants vs Italians self-rated health/lifestyle | — (Res Sq) | ELENDİ: öz-bildirim kesiti; ölçümlü-BMI yok; preprint |
| 20 | 36931036 | 2023 | Peer generational status → adolescent weight (Hispanic, network) | Soc Sci Med | ELENDİ: akran-ağ-kesiti; varış×süre-ölçümlü joint yok |

> Not: Eleme başlık+meta+erişilebilir-özet düzeyinde ön-eleme; abstract hüküm üretmez. İlk-20'de Fig-düzeyinde doğrulanmış ölçümlü-prospektif üç-eksen jointi **0**. En-güçlü-2 bu yüzden web/atıf-tamamlayıcıdan, tam-metni açılarak kaydedildi (aşağıda). Bu, sorgu-dışı uydurma değil; sorgu-eksiğini kapatma kaydıdır ve her kohortta prospektiflik/ölçüm tavanı açıkça işaretlendi.

---

# KOHORT-1 — Yi Migrant Study (varış-yaşı × kalış-süresi tam-tablolu, ÖLÇÜMLÜ; prospektif DEĞİL)

## KÜNYE

- **Başlık:** Association between age at arrival, duration of migration, and overweight/obesity in Chinese rural-to-urban migrants: the Yi migrant study
- **Yazarlar / yıl / dergi:** Wang Y, Pan L, Wan SP, Yi HWL, Yang F, He HJ, Li Z, Zhang J, Yong ZP, Shan GL / 2021 (saha 2015) / Chin Med J (Engl) 134(1):60–67
- **DOI / PMID:** DOI 10.1097/CM9.0000000000000973 / PMID 32826606 / PMCID PMC7862807
- **Tam metne erişildi mi:** evet (PMC tam-metin HTML; Tablo 1–2 + Fig 1–3 + Methods/Results/Discussion okundu)
- **Supplement okundu mu:** hayır (ek-dosya aranmadı; bu kayda supplement-sayısı girilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T394 VA-193 cozum5 worker

## SINIFLANDIRMA

- **D kodu:** D4 (kesitsel göçmen-kohortu; ileriye-dönük izlem yok; randomizasyon yok) — tavan aşılmadı
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = göç-vekil (kentsel-kalış yılı 1–10/11–20/21–30/>30 + varış-yaşı 0–20/>20) ; insanda ölçülen aralık = aynı-vekil ; oran = kurulamaz (ölçümlü-maruziyet-paneli yok; diyet-ölçümü yok)
- **İlgili katman(lar):** — (kayıt; katman-hükmü yok)
- **İlgili hipotez kartı/kartları:** VA-193 (kayıt; hüküm yok)
- **Rakip model bağlantısı:** — (model-testi yok)

## TASARIM

- **Model sistemi:** insan popülasyonu; Yi etnik-grup (aynı-genetik-arka-plan iddiası yazarların; genetik-ölçüm yok), kırsal-çiftçi (doğumdan beri kırsal) vs kırsal→kentsel göçmen (≥1 yıl kentsel: Xichang kenti + Puge ilçesi, Liangshan, Sichuan); 20–80 yaş; tabakalı-küme-örnekleme
- **n:** toplam **3056** (çiftçi **1894** + göçmen **1162**); erkek %34.16 çiftçi / %33.05 göçmen; göçmen ortalama-kalış **20.00±14.69 yıl**, ortalama-varış **28.91±14.67 yıl**; varış 0–20 **n=423** (1–10y n=43 / 11–20y n=113 / 21–30y n=102 / >30y n=165); varış >20 **n=739** (1–10y n=343 / 11–20y n=208 / 21–30y n=97 / >30y n=91); **biyolojik replikat** 3056 / teknik replikat —
- **Süre:** kesitsel-saha 2015 (izlem yok; kalış-süresi retrospektif-anket: ilk-kırsal→kentsel yıl-ay)
- **Maruziyet / müdahale:** kırsal→kentsel göç + kalış-süresi (4-bant) × varış-yaşı (2-bant); etkileşim-terimi p=0.027 (metin)
- **Kontrol grubu:** Yi çiftçileri (kırsal-stayer; iç-karşılaştırma) + göçmen-içi kısa-kalış referansı (1–10 yıl, varış-tabakalı)
- **Randomizasyon:** yok · **Körleme:** yok (saha-antropometrisi; analiz-körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** BMI + overweight/obezite (BMI ≥25) — ön-kayıt/registry yok (K9 değerlendirilemez)
- **Ölçüm yöntemi:** ÖLÇÜMLÜ — ağırlık hafif-giysi elektronik-terazi (Tanita BC-420, 0.1 kg) + boyun çıplak-ayak stadiometre (TZG-2, 0.1 cm, 2-ölçüm-ortalaması); BMI = kg/m²; kesim WHO BMI ≥25 (Methods + Table 1–2)
- **Kayıt (registry) no ve protokol uyumu:** (K9) bulunamadı → sonlanım-kayması değerlendirilemez

### Tasarım kontrol listesi

Hayvan/hücre uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI, ham-ort (ölçümlü) | çiftçi 22.28±3.62 (n=1894) | göçmen 24.48±3.80 (n=1162) | +2.20 | — | p<0.0001 (Tablo 1) | Tablo 1 |
| BMI, ayarlı-fark (yaş+cinsiyet+eğitim+gelir+sigara+içki+fiziksel-aktivite) | çiftçi ref (0) | göçmen β **+1.71** | +1.71 kg/m² | — | %95 CI **1.36–2.06**, p<0.0001 | Tablo 2 Model 2 |
| BMI, varış 0–20: 21–30y vs 1–10y (ayarlı) | 1–10y ref (n=43; 23.20±4.05) | 21–30y (n=102; 25.00±3.94) β **+1.61** | +1.61 | — | %95 CI **0.07–3.16**, p=0.0410 | Tablo 2 |
| BMI, varış 0–20: 11–20y vs 1–10y (ayarlı) | ref | β +0.36 | — | — | %95 CI −0.98–1.71, p=0.5970 (ns) | Tablo 2 |
| BMI, varış 0–20: >30y vs 1–10y (ayarlı) | ref | β +1.65 | — | — | %95 CI −0.56–3.85, p=0.1422 (ns) | Tablo 2 |
| BMI, varış >20: 11–20y vs 1–10y (ayarlı) | 1–10y ref (n=343; 23.95±3.71) | (n=208; 24.65±3.91) β **+0.71** | +0.71 | — | %95 CI **0.04–1.37**, p=0.0373 | Tablo 2 |
| BMI, varış >20: 21–30y vs 1–10y (ayarlı) | ref | (n=97; 25.59±4.52) β **+1.70** | +1.70 | — | %95 CI **0.78–2.62**, p=0.0003 | Tablo 2 |
| BMI, varış >20: >30y vs 1–10y (ayarlı) | ref | (n=91; 24.89±3.21) β **+1.36** | +1.36 | — | %95 CI **0.31–2.40**, p=0.0111 | Tablo 2 |
| OW/OB (BMI≥25) ayarlı-OR, göçmen vs çiftçi | çiftçi ref | OR **2.13** | — | — | %95 CI **1.71–2.65** | Fig 3 + metin |
| OW/OB, varış >20: >30y vs 1–10y (ayarlı) | 1–10y ref | OR **1.85** | — | — | %95 CI **1.04–3.29** | metin + Fig 3 |
| OW/OB, varış 0–20: süre-trendi (ayarlı) | 1–10y ref | 11–20/21–30/>30 hepsi ns | — | — | ns (değer-verilmeden ns) | metin |
| Standardize OW/OB prevalans (yaş+cinsiyet, 2010-Çin-sayımı) | çiftçi %19.78 | göçmen %39.92 | +20.14 pp | — | p<0.0001 | Fig 2 + metin |
| Standardize prevalans, varış >20: 11–20y vs 1–10y | %28.84 | %48.00 | +19.16 pp | — | p=0.0108 | Fig 2 + metin |
| Standardize prevalans, varış >20: 21–30y vs 1–10y | %28.84 | %61.26 | +32.42 pp | — | p=0.0143 | Fig 2 + metin |
| Süre–BMI korelasyonu (ham) | — | varış 0–20: R=0.13; varış >20: R=0.11 | — | — | p=0.0074 / p=0.0030 | Fig 1 + metin |
| Etkileşim (süre×varış) | — | — | — | — | p=0.027 | metin |

- **Dağılım ölçüsü:** ort±SD (Tablo 1–2 ham-ortlar); ayarlı-β/OR için %95 CI; SEM değil → çeviri yok
- **Baz değer ve mutlak ölçek (K8):** çiftçi-BMI 22.28 + göçmen-BMI 24.48 mutlakları var; referans-dilim mutlakları (23.20 / 23.95) tabloda; OR'lar mutlak-prevalansla birlikte okunmalı (standardize %19.78 vs %39.92)
- **Doz–yanıt (K4):** 4-süre-seviyesi; varış>20'de monotonik-değil (β: 0 / +0.71 / +1.70 / +1.36 — 21–30y tepeli); varış 0–20'de yalnızca 21–30y anlamlı (zayıf-eğri, ref n=43 kırılgan)
- **Zaman seyri:** kesitsel-dilim hız kurmaz (hangi-yılda-arttığı bilinemez)
- **Etki büyüklüğü (standardize):** hesaplanmadı (SD var ama yazar-standardize-etki vermez; uydurulmadı)
- **Dropout / kayıp veri:** kesitsel → izlem-kaybı yok; eksik-veri-ele-alımı belirtilmemiş
- **Yalnızca figürden okunabilen:** Fig 1 saçılım-doğrusu (R + p metinde; bireysel-nokta değerleri yok); Fig 2 bar-yükseklikleri (anlamlı-çiftler metinde p'li; diğer-dilim p'leri yok); Fig 3 OR-nokta+CI-barları (ana-OR'lar metinde; yaş-alt-grup OR'ları figürde, sayıya dökülmedi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Ölçümlü-BMI'da göçmen-çiftçi farkı ayarlı +1.71 (1.36–2.06) ve OW/OB OR 2.13 (1.71–2.65); varış-tabakalı süre-gradyanı yalnızca >20-varışta 3-dilimde anlamlı (β +0.71/+1.70/+1.36; OR >30y 1.85 [1.04–3.29]); 0–20-varışta süre-OW/OB ilişkisi ayarlı-anlamsız (tek-anlamlı β 21–30y, ref-n=43). Etkileşim p=0.027.
- **Ne göstermiyor:** Prospektif-hız GÖSTERMEDİ (kesitsel-dilim; nedensel-sıra yok); 0–20-varışta "süre-etkisizdir" GÖSTERMEDİ (ref n=43 güçsüz; >30y β-CI geniş ve ns); kuşak-ekseni GÖSTERMEDİ (kuşak-değişkeni yok); diyet-aracılığı GÖSTERMEDİ (diyet-ölçümü yok; yazar-spekülasyonu VERİ değil).
- **Nedensellik etiketi (K6):** KORELE (tavan) · **Gerekçe:** kesitsel; seçim/sağlıklı-göçmen/geri-dönüş/SES-karışımı Fig ile dışlanamaz; diyet/fiziksel-aktivite-ölçüm-eksikleri var; E3-tavanı aşılamaz
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi evet; ayrıştırıcı veri var mı hayır (göç-öncesi-BMI yok; seçim-duyarlılık-analizi yok)
- **İnsana çeviri mesafesi:** iç-göç (kırsal→kentsel Çin) + BMI-kesimi (≥25 OW/OB-birleşik; ≥30-obezite ayrı-yok) + 2015-saha; uluslararası-göç/kuşak-bağlamına taşınamaz; doğrudan-adiposite (DXA/BIA/deri-kıvrımı) yok

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** göçmenlerde OW/OB-riski yüksek; risk kentsel-kalışla artar, özellikle yaşlı-varışta; yaşam-tarzı/SES-değişimi + mesleki-aktivite-düşüşü + enerji-yoğun-gıda-erişimi rol-oynar; eğitimli-genç-varışta farkındalık koruyucu-olabilir.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yön-uyumu var (ölçümlü-fark + tabakalı-gradyan) ama mekanizma-cümleleri (diyet, aktivite-düşüşü, farkındalık) bu çalışmada ölçülmedi (yazarlar da diyet-verisi-yok der); "özellikle yaşlı-varış" ifadesi 0–20-ref-kırılganlığına rağmen yazılmıştır (n=43 notu Discussion'da var).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik:** kesitsel (prospektiflik-tavanı — bu turun ana-tavanı); WHO BMI ≥25 OW/OB-birleşik (obezite-özgül değil); yağ/yağsız-kütle ve dağılım ayrımı yok; diyet-ölçümü yok; Han-kentsel-karşılaştırma yok (sağlıklı-göçmen-etkisi test-edilemez); 0–20-varış 1–10y ref n=43 (güç-kırılganı); ön-kayıt yok
- **İstatistik:** çoklu-karşılaştırma-düzeltmesi raporlanmadı; standart-prevalans 2010-sayımına göre (ham-prevalans ayrıca yok); Fig 3 yaş-alt-grup OR'ları sayıya dökülmedi
- **Finansman / çıkar çatışması (K11):** NSFC No.81273158; çıkar-çatışması yok beyanlı
- **Tekrarlanabilirlik (K10):** aynı-saha 2007→2015 artış-serisi yazar-atfında var (BMC Public Health 2018) ama bu kayda tekrar-sayısı girilmedi (okunmadı)

---

# KOHORT-2 — PERU MIGRANT Study, prospektif sonuçlar (kuşak-vekil × süre, ÖLÇÜMLÜ; varış-yaşı YOK)

## KÜNYE

- **Başlık:** Obesity risk in rural, urban and rural-to-urban migrants: prospective results of the PERU MIGRANT study
- **Yazarlar / yıl / dergi:** Carrillo-Larco RM, Bernabé-Ortiz A, Pillay TD, Gilman RH, Sanchez JF, Poterico JA, Quispe R, Smeeth L, Miranda JJ / 2016 (saha bazal 2007–2008, izlem 2012–2013) / Int J Obes (Lond) 40(1):181–185
- **DOI / PMID:** DOI 10.1038/ijo.2015.140 / PMID 26228458 / PMCID PMC4677453
- **Tam metne erişildi mi:** evet (PMC tam-metin; Tablo 1–3 + Methods/Results okundu)
- **Supplement okundu mu:** hayır (Suppl Fig 1 + Suppl Tab 1–4 açılmadı; sayı alınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T394 VA-193 cozum5 worker

## SINIFLANDIRMA

- **D kodu:** D4 (prospektif kohort ama gözlemsel; randomizasyon yok; maruziyet göç-vekilidir) — tavan aşılmadı
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = demografik-grup (kırsal-stayer / göçmen / kentsel-stayer; kalış-yılı-sürekli-değil) ; insanda ölçülen aralık = aynı-vekil ; oran = kurulamaz (varış-yaşı + kalış-yılı-sürekli-dozu yok)
- **İlgili katman(lar):** — (kayıt; katman-hükmü yok)
- **İlgili hipotez kartı/kartları:** VA-193 (kayıt; hüküm yok)
- **Rakip model bağlantısı:** — (model-testi yok)

## TASARIM

- **Model sistemi:** insan popülasyonu; Peru iç-göç (siyasi-şiddet-dönemi göçü; sosyoekonomik-seçim-baskısı düşük-bağlam iddiası yazarların); kırsal (San Jose de Secce, Ayacucho) / göçmen (Ayacucho-doğumlu, Lima-Pampas'ta) / kentsel (Lima-doğumlu, Lima-Pampas'ta); ≥30 yaş, gebe/ruhsal-bozukluk-dışı, tek-aşamalı-rastgele-örnekleme
- **n:** bazal **989** (7 BMI/bel-eksik-çıkarıldı: 982); grup-dağılımı kırsal **%20.2** / göçmen **%59.7** / kentsel **%20.1**; yaş 47.9±12.0, kadın %53.0; izlem **895** yeniden-değerlendirildi + **33** ölüm (5-yıl-izlem-oranı %94); insidans-analizi genel-obezite **n=680**, santral-obezite **n=386**; kişi-yıl **3598** (genel) / **2174** (santral); ortalama-izlem **5.2 yıl**; **biyolojik replikat** yukarıdaki n'ler / teknik replikat —
- **Süre:** bazal 2007–2008 → izlem 2012–2013 (~5.2 yıl)
- **Maruziyet / müdahale:** demografik-grup (kırsal/göçmen/kentsel) + varlık-endeksi (tertil) + eğitim (3-düzey); maruziyet bazalda
- **Kontrol grubu:** kırsal-stayer (referans); göçmen-içi süre/varış referansı YOK (bu turun ana-eksiği)
- **Randomizasyon:** yok · **Körleme:** yok (saha-antropometrisi standart-prosedür, aynı-araçlar/bazı-aynı-saha-ekibi; analiz-körlüğü belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** izlemde genel-obezite (BMI ≥30) + santral-obezite (bel: kadın ≥80 / erkek ≥90 cm, Etnik-Orta/Güney-Amerika kesimi); ön-kayıt/registry yok (K9 değerlendirilemez)
- **Ölçüm yöntemi:** ÖLÇÜMLÜ — eğitimli-saha-ekibi standart-prosedür BMI + bel-çevresi (izlemde); kesimler yukarıda (Methods + Tablo 1–2)
- **Kayıt (registry) no ve protokol uyumu:** (K9) bulunamadı → sonlanım-kayması değerlendirilemez

### Tasarım kontrol listesi

Hayvan/hücre uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal genel-obezite prevalansı | kırsal %2.5 (97.5 yok / n≈196 kırsal) | göçmen %21.2 / kentsel %33.8 | — | — | p<0.001 | Tablo 1 |
| Bazal santral-obezite prevalansı | kırsal %15.2 | göçmen %60.4 / kentsel %66.7 | — | — | p<0.001 | Tablo 1 |
| Kümülatif-insidans genel-obezite (/100 kişi-yılı) | kırsal 0.4 (0.1–1.0) | göçmen 2.3 (1.7–3.1) / kentsel 2.6 (1.6–4.3); toplam 1.8 (1.4–2.3) | — | — | p<0.001 | metin |
| Kümülatif-insidans santral-obezite (/100 kişi-yılı) | kırsal 3.5 (2.4–4.9) | göçmen 7.1 (5.7–9.0) / kentsel 6.6 (4.2–10.4); toplam 5.6 (4.6–6.6) | — | — | p=0.001 | metin |
| İnsidans-oranı genel-obezite, göçmen vs kırsal (Model B: cinsiyet+yaş+eğitim+varlık+fiziksel-aktivite+sigara+içki) | kırsal ref (1) | IR **8.19** | — | — | %95 CI **2.72–24.67** | Tablo 2 |
| İnsidans-oranı genel-obezite, kentsel vs kırsal (Model B) | ref | IR **9.51** | — | — | %95 CI **2.74–33.01** | Tablo 2 |
| İnsidans-oranı santral-obezite, göçmen vs kırsal (Model B) | ref | IR **1.95** | — | — | %95 CI **1.22–3.13** | Tablo 2 |
| İnsidans-oranı santral-obezite, kentsel vs kırsal (Model B) | ref | IR 1.83 | — | — | %95 CI 0.98–3.41 (ns) | Tablo 2 |
| Varlık-endeksi → santral-obezite, üst vs alt-tertil (ayarlı) | alt ref | IR **1.45** | — | — | %95 CI **1.03–2.05** | Tablo 3 + metin |
| Varlık/eğitim → genel-obezite (ayarlı) | ref | IR'lar ns (orta 0.97 [0.54–1.76]; üst 0.79 [0.45–1.39]; eğitim ns) | — | — | ns | Tablo 3 |
| Ham IR genel-obezite (kırsal ref) | 1 | göçmen 6.01 (2.20–16.44) / kentsel 6.74 (2.29–19.80) | — | — | — | Tablo 2 |

- **Dağılım ölçüsü:** prevalans % + insidans /100-kişi-yılı (%95 CI); IR (%95 CI, Poisson-robust-SE, küme-etkisi); SD yalnızca bazal-yaşta (12.0)
- **Baz değer ve mutlak ölçek (K8):** bazal-prevalans + kırsal-insidans mutlakları var (kırsal genel-insidans 0.4/100-kişi-yılı — küçük-payıda; IR 8–9.5× bu küçük-tabanla okunmalı)
- **Doz–yanıt (K4):** doz-seviyesi kurulamadı (grup-kategorik; kalış-yılı-sürekli yok; varlık-tertili genel-obezitede gradyan kurmadı)
- **Zaman seyri:** 5.2-yıl-ortalama-izlemde insidans; varıştan-itibaren-hız kurulamadı (göç-tarihi-süresi yok)
- **Etki büyüklüğü (standardize):** hesaplanmadı (uydurulmadı)
- **Dropout / kayıp veri:** %6 izlem-kaybı + 33 ölüm; eksik-BMI/bel <1%; ele-alınış (IPW/duyarlılık) belirtilmemiş; Suppl Fig 1 açılmadı
- **Yalnızca figürden okunabilen:** yok (figür-yok makale; tablolar + metin-insidansları)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Ölçümlü-prospektif-insidansta göçmen ve kentsel grubun kırsala göre genel-obezite-IR'si yüksek (8.19 [2.72–24.67] / 9.51 [2.74–33.01]; 3598 kişi-yılı); santral-obezitede yalnızca göçmen anlamlı (1.95 [1.22–3.13]); kentsel-santral ns (0.98–3.41 sınırda). Cinsiyet-detayı: genel-insidans-en-yüksek kentsel-kadın, santral-en-yüksek göçmen-kadın (metin; tablo-sayısı Suppl'da, alınmadı).
- **Ne göstermiyor:** Varış-yaşı × kalış-süresi-ayrışımı GÖSTERMEDİ (ikisi de yok); kuşak-ekseni gerçek-kuşak olarak GÖSTERMEDİ (rural/migrant/urban iç-göç-vekilidir; second-gen yok); hız-gradyanı GÖSTERMEDİ (tek-izlem-noktası); diyet-aracılığı GÖSTERMEDİ (diyet-ölçümü yok).
- **Nedensellik etiketi (K6):** KORELE (tavan) · **Gerekçe:** prospektif-sıra var ama maruziyet göç-vekilidir; seçim/kayıt-kapsama/geri-dönüş dışlanamaz; kırsal-taban-insidansı küçük (CI'lar geniş); diyet-ölçümü yok; E3-tavanı aşılamaz
- **Ters nedensellik kontrolü (K7):** prospektif-tasarım ters-nedenselliği azaltır ama ayrıştırıcı-veri yok (göç-öncesi-obezite dışlanarak insidans kuruldu — bu güç; ancak göç-nedeni-seçilimi için duyarlılık yok)
- **İnsana çeviri mesafesi:** Peru iç-göç + BMI≥30-obezite + Güney-Amerika-bel-kesimi; uluslararası-göç/varış-yaşı/kuşak-bağlamına taşınamaz; bazal-yanıt-oranı kırsal-lehine-asimetrik (eğitim-farkı; sonuçlar eğitimde dikkatle-okunmalı — yazar-uyarısı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** kentsel + göçmen yüksek-obezite-insidansı; yalnızca-göçmen yüksek-santral-insidans; varlık/eğitim genel-obezite-riski-belirlemedi; obezojenik-kentsel-çevre + diyet/aktivite + Western-yaşam-erişimi açıklaması; göçmenlere-obezite-önceliği.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** insidans-farkları veriyle uyumlu; obezojenik-çevre/diyet/Western-erişim cümleleri bu çalışmada ölçülmedi (yazarlar diyet-yok der); "seçim-baskısı-düşük" bağlam-cümlesi tasarım-gerekçesidir, seçim-dışlama-kanıtı değildir.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik:** varış-yaşı + kalış-sürekli-yılı + kuşak yok (üç-eksen kurulamaz); diyet-ölçümü yok; fiziksel-aktivite IPAQ-bazal (izlem-değişimi yok); kırsal-yanıt-oranı-yüksekliği + kentsel-yanıt-eğitim-farkı (eğitim-sonucu temkinli); tek-izlem-dalgası
- **İstatistik:** kırsal-taban-olay-azlığı → geniş-CI'lar (örn. 2.72–24.67); santral-kentsel sınırda-ns (0.98–3.41) kırılgan; Suppl Tab 1–4 açılmadı (cinsiyet-detay-sayıları alınmadı)
- **Finansman / çıkar çatışması (K11):** Wellcome Trust + UPCH + NIH/NHLBI HHSN268200900033C; çıkar-çatışması yok beyanlı
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu kayda girmedi

---

## VARIŞ-YAŞI × KALIŞ-SÜRESİ JOINT-TABLOSU (ölçümlü; KOHORT-1'den — Fig/Tab-dışı sayı yok)

> Kaynak: Yi Tablo 2 Model 2 (yaş+cinsiyet+eğitim+gelir+sigara+içki+fiziksel-aktivite-ayarlı). Referans her-varış-tabakasında 1–10 yıl. BMI-birim kg/m²; OW/OB-OR ayrıca.

| Varış \ Süre | 1–10y (ref) | 11–20y | 21–30y | >30y |
|---|---|---|---|---|
| **0–20 yaş-varış — BMI β (%95 CI)** | 0 (n=43) | +0.36 (−0.98–1.71) ns | **+1.61 (0.07–3.16)** p=0.041 | +1.65 (−0.56–3.85) ns |
| **>20 yaş-varış — BMI β (%95 CI)** | 0 (n=343) | **+0.71 (0.04–1.37)** | **+1.70 (0.78–2.62)** | **+1.36 (0.31–2.40)** |
| **OW/OB OR (ayarlı, 1–10y ref)** | 1 | 0–20: ns (tümü) · >20: metinde yalnızca >30y verildi: **1.85 (1.04–3.29)** | — | — |
| **Standardize-prevalans** | >20 1–10y %28.84 | >20 11–20y %48.00 (p=0.0108) | >20 21–30y %61.26 (p=0.0143) | (0–20'de süre-farkı ns) |

> Okuma-notu (yorum-değil sınır): 0–20-ref n=43 → geniş-CI'lar; >20'de 21–30y-tepe monotonik-değil; kesitsel-dilim hız-değildir. KOHORT-2'de bu tablo kurulamaz (süre/varış-sürekli-yok).

## KUŞAK-EKSENİ NOTU (üçüncü-eksen neden eksik)

- PERU rural/migrant/urban = iç-göç kuşak-VEKİLİDİR (gerçek generational-status değil; second-gen/third-gen yok). Genel-obezite-IR göçmen 8.19 + kentsel 9.51 (kırsal-ref) → kuşak-benzeri gradyan KURMAZ (kentsel≈göçmen; seçim/çevre-karışık).
- İlk-20'deki gerçek-kuşak adayları (#3 pediatrik-klinik generational-status; #18 college-enculturation; #20 peer-generational-network) Fig/Tab-açılmadan sayılmadı; ölçümlü-prospektif-varış×süre-jointleri yok.
- Web-tamamlayıcıda kuşak×süre×BMI-prospektif iddiaları (HILDA NES/ES/NB×süre×varış; HCHS/SOL doğum-kohortu/cinsiyet/nativity/varış-yaşı-trajektori; NLAAS 1./1.5-kuşak) snippet-düzeyinde kaldı (tam-metin-Fig açılmadı) → bu kayda sayı girilmedi, hüküm üretmez. Sonuç: tek-kohortta kuşak×varış×süre-joint-Fig **YOK**.

---

## ALEYHTE-VERİ (dolu; Fig/Tab-dışı snippet hüküm üretmez — yön yalnızca tam-metinli kohortlardan)

1. **Yi 0–20-varışta süre–OW/OB ilişkisi YOK (ayarlı-ns)** — genç-varışta uzun-kalış ≠ yüksek-OW/OB (bu kohortun kendi-ters-yönü; ref-kırılganlığı notuyla). Kaynak: Yi metin + Tablo 2.
2. **Yi 0–20 >30y β ns (−0.56–3.85)** + **PERU kentsel-santral ns (0.98–3.41)** + **PERU varlık/eğitim→genel-obezite ns** — gradyan-ideynman sınırları. Kaynak: Yi Tablo 2; PERU Tablo 2–3.
3. **İspanya-süre–obezite-ilişkisizliği + Peru-kırsal-kentsel-süre-ilişkisizliği (Yi-Discussion atfı)** — süre-gradyanının evrensel-olmadığına dair yazar-aktarımı; birincil-Fig açılmadı → bu kayda sayı girilmedi, yalnızca ters-yön-varlığı notu.
4. **Ölçüm-tavanı aleyhtarı:** HILDA-Avustralya boyuna-süre×varış-analizi (11.726 kişi, 156.195 gözlem, dalga 6–21) + NIS-Yeni-Göçmen-Anketi etkileşimi (≤20-varış + ≥15y OR 11× [5.33–22.56], p<0.001) + NHIS-kesitleri öz-bildirime-dayanır (HILDA/NIS/NHIS BMI öz-bildirim) → ölçümlü-sayılmaz; bu turda Fig-sayısı girilmedi. Kaynak: web-snippet (2026-11-06), Fig-doğrulanmadı.
5. **HCHS/SOL-trajektori (n=8830 >21-varış, 23.518 ağırlık, pre 13.5y + post 15.3y; 5-yıl-pre +3.5 kg vs post +4.4 kg, fark +0.88 [0.04–1.72]; 15y-sonra-yavaşlama)** — prospektif-trajektori-adayı ama ağırlıklar öz-bildirim-tarihçeli + Fig-tam-okunmadı (Springer-JS-engeli) → bu kayda VERİ-girilmedi; yalnızca aday-notu.
6. **Kırsal-taban-küçüklüğü:** PERU kırsal-genel-insidans 0.4/100-kişi-yılı → IR 8–9.5× geniş-CI'lı (2.72–33.01); mutlak-risk-küçükken relatif-büyüme şişer (K8-uyarısı).
7. **Diyet-boşluğu (her-iki-kohortta):** Yi + PERU diyet-ölçmedi (yazarlar açıkça yazar) → mekanizma-atfı (enerji-yoğun-gıda/Western-diyet) VERİ-değil.

## VERİDEN ÇIKARDIĞIMIZ — TUR-DÜZEYİ (bizim yorumumuz; ledger/sentez yok)

- **Ne gösteriyor:** (i) Ölçümlü-kesitte varış-tabakalı-süre-gradyanı >20-varışta var, 0–20-varışta OW/OB-düzeyinde yok (Yi). (ii) Ölçümlü-prospektifte göçmen/kentsel-insidans kırsaldan yüksek; santralde yalnızca-göçmen (PERU). İkisi birlikte üç-ekseni TEK-kohortta birleştirmez: Yi'de kuşak-yok + prospektiflik-yok; PERU'da varış+süre-sürekli-yok + kuşak-vekil.
- **Ne göstermiyor:** Üç-eksen-joint-etkisi (kuşak×varış×süre) GÖSTERMEDİ (hiçbir-tek-kohortta Fig-yok); yakınsama/ıraksama-hızı GÖSTERMEDİ (kesitsel-dilim + tek-izlem); obezite-nedeni GÖSTERMEDİ (seçim/SES/diyet-karışımı dışlanamaz; KORELE-tavanı).
- **Nedensellik etiketi (K6, tur-düzeyi):** KORELE (tavan) · **Gerekçe:** en-güçlü-Fig'lerde dahi maruziyet göç-vekilidir; seçim-duyarlılığı (sağlıklı-göçmen/salmon/kayıt-kapsama) yok; diyet-paneli yok; E3/D4-tavanı aşılamaz
- **Ters nedensellik kontrolü (K7):** PERU'da bazal-obezler-dışlanarak-insidans (güç) ama göç-seçimi-ayrışması yok; Yi'de göç-öncesi-BMI yok → ayrıştırılamadı
- **İnsana çeviri mesafesi:** iç-göç-Çin + iç-göç-Peru; uluslararası-kuşak/varış-bağlamına, BMI≥30-obezite-özgülüne ve DXA-düzey-adipositeye taşınamaz

## YAZAR İDDİASI — TUR-DÜZEYİ  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** kohort-kayıtlarındaki yazar-cümleleri yukarıda her-kohortta ayrı-tutuldu; arama-düzeyi abstract-cümlesi kayda geçirilmedi (never-abstracts).
- **Veriyle uyumlu mu:** kohort-bazında kısmen (yukarıda); tur-düzeyinde üç-eksen-iddiası kurulamaz → uyum-hükmü yok.

## ZAYIFLIKLAR VE UYARILAR (tur-düzeyi)

- **Metodolojik:** (1) İlk-20 sorgu-özgüllüğü düşük-değil ama Fig-verimi sıfır (2026-ağırlıklı güncel-gürültü + preprint/protokol/algı-kesitleri); (2) en-güçlü-2 sorgu-dışı-tamamlayıcıdan (şeffaf-işaretli); (3) kuşak-gerçek-değişkeni hiçbir-Fig'de yok; (4) BMI-kesimleri heterojen (≥25-birleşik vs ≥30); doğrudan-adiposite yok; (5) ön-kayıt/registry hiçbir-kohortta yok; (6) supplementler okunmadı.
- **İstatistik:** hitCount anlık-değişir (179, 2026-11-06); Yi-ref-kırılganlığı (n=43); PERU-geniş-CI'lar; HILDA/NIS/HCHS-sayıları Fig-doğrulanmadığından girilmedi (girilseydi abstract-hüküm-olurdu — yasak).
- **Finansman / çıkar çatışması (K11):** kohort-bazında yukarıda; arama-düzeyi bakılmadı.
- **Tekrarlanabilirlik (K10):** REST-URL + verbatim-sorgu + tarih + pageSize/cursorMark ile tekrarlanabilir; kohort-Fig'leri PMCID'lerle sabit.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (kayıt; iddia-defterine işlenmedi — kural gereği dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** HCHS/SOL-trajektori tam-metin (Fig 1B + Suppl Tab 4, JS-engelsiz-erişimde) + NIS-Oza-Frank 2008 tam-Tab (ölçüm-yöntemi-doğrulamalı) + HILDA 2021/2025 tam-Tab (öz-bildirim-tavanlı) + Cyrenne-2026 + Melius-2026 Fig-kontrolü
- **Açtığı veri açığı:** tek-kohortta kuşak×varış-yaşı×kalış-süresi-joint-Fig'i + ölçümlü-prospektif-hız + diyet/panel-ayarlı-seçim-duyarlılığı açığı sürüyor

---

**Hüküm:** three-axis-joint-found? = **HAYIR (0 Fig)** · two-axis-found = EVET-2 (Yi-varış×süre-ölçümlü + PERU-grup×süre-prospektif-ölçümlü) · durum = **kayıtlı (2 kohort Fig-doğrulanmış)** · Fig = Yi Tablo 1–2/Fig 1–3 + PERU Tablo 1–3 · K6 = KORELE (tavan) · K7 = ayrıştırılamadı · D4/E3-tavanı aşımlmadı · **VA-193 AJAR statüsü bu kayıtla değişmez.**
