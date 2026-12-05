# VA-166 K5 — MİKROBİYOTA-KİLO-NULL-KARŞITI + SHANNON-NULL + TRANSFER-BAŞARISIZLIĞI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T411 VA-166 K5):** Tek görev — mikrobiyota-kilo-null-karşıtı + Shannon-null + transfer-başarısızlığı Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–2 + Fig 2–5 + S1-Data-atıflı Results-metin'den (PMC7062239 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Doğrudan Fig-kanıtı bu turda Yu 2020 FMT-TRIM'dir (açık erişim, klemp-birincil + kilo-tablosu + Shannon + engraftman-klinik-ayrışması aynı makalede). Bu turun en güçlü Fig-düzeyli null + transfer-başarısızlığı kanıtı Tablo 2 kilo/HOMA-IR-null + S1-Fig-I Shannon-null + Fig 4–5 engraftman-VAR / Mantel-NS üçlüsüdür.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2 + Fig 2/3/4/5 + Results-metin + S1-Data-atıflı cümleler; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T411 VA-166 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2020–2026
- **S_K5a (mikrobiyota-kilo-null avı):** `TITLE_ABS:(microbiota OR microbiome OR FMT OR "fecal transplant") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no effect" OR "no association")` → **hitCount 4342** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sayfada obezite-mikrobiyota-null havuzu; bu kaydın Fig-kaynağı sayfa-dışı seçim değil — EXT_ID ile doğrudan çekildi)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(microbiota%20OR%20microbiome%20OR%20FMT%20OR%20%22fecal%20transplant%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20effect%22%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (transfer/engraftman-başarısızlığı avı):** `TITLE_ABS:(FMT OR "fecal transplant") AND TITLE_ABS:(obesity) AND TITLE_ABS:(engraftment OR Mantel)` → **hitCount 19** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra: Jiang 2026 virom-FMT Gut-Microbes — bu kaydın Fig-kaynağı değil, transfer-ekolojisi bağlamı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(FMT%20OR%20%22fecal%20transplant%22)%20AND%20TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(engraftment%20OR%20Mantel)&format=json&pageSize=1&resultType=core`
- **S_K5c (Shannon/alfa-diversite-null avı):** `TITLE_ABS:(microbiota OR microbiome) AND TITLE_ABS:(obesity) AND TITLE_ABS:(Shannon OR "alpha diversity") AND TITLE_ABS:(null OR "no difference")` → **hitCount 44** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra: Demmer 2026 prediyabet-RKÇ — bu kaydın Fig-kaynağı değil, diversite-null bağlamı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(microbiota%20OR%20microbiome)%20AND%20TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(Shannon%20OR%20%22alpha%20diversity%22)%20AND%20TITLE_ABS:(null%20OR%20%22no%20difference%22)&format=json&pageSize=1&resultType=core`
- **S_K5-D (künye-doğrulama, bu turda çekildi):** EXT_ID:32150549 → 1 (Yu 2020, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam-metin erişimi:** `PMC7062239/fullTextXML` OKUNDU (bu tur, Results + Tablo 1–2 + Fig 2/3/4/5 + S1-Data-atıflı Results-cümleleri; sayıların tamamı buradan) · Jiang-2026/Demmer-2026 tam-metinleri bu turda yeniden-OKUNMADI (Fig-borcu değil — V5-köprüde yalnızca yöntem-atası olarak anıldı, sayı taşınmadı)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Fecal microbiota transplantation for the improvement of metabolism in obesity: The FMT-TRIM double-blind placebo-controlled pilot trial
- **Yazarlar / yıl / dergi:** Yu EW, Gao L, Stastka P, Cheney MC, Mahabamunuge J, Torres Soto M, Ford CB, Bryant JA, Henn MR, Hohmann EL / 2020 / PLoS Med 17(3):e1003051
- **DOI / PMID:** 10.1371/journal.pmed.1003051 / 32150549 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC7062239, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`, `inPMC=Y`, `inEPMC=Y`)
- **Tam metne erişildi mi:** evet (PMC7062239 fullTextXML; Results + Tablo 1–2 + Fig 2/3/4/5 + Metot okundu; sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** evet (S1 Data ana-metin-içi atıflarıyla: Tab A donör-bazali, Tab B düşük-diversite-alt-grup, Tab C advers-olay, Fig A klemp-duyarlılık, Fig B–C donör-kümeleme, Fig D–G engraftman-ısılharita, Fig H enterotip, Fig I diversite, Fig J–K shotgun-doğrulama — sayılar Results-metin + Tablo 2 + Fig 2/4/5'ten; ayrı PDF açılmadı, sayı abstracttan alınmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T411 VA-166 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D2 (insan, çift-kör randomize plasebo-kontrollü FMT RKÇ, sham-kapsül kontrol; klemp-altın-standart + DXA + indirekt-kalorimetre objektif; serbest-yaşam + sabit-diyet talimatı)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 6-hafta haftalık oral FMT (bazalde 2 gün × 15 kapsül + 5 hafta × 15 kapsül; tek-donör eşleşmesi, 4 donör BMI 19,5–21,8; ~24 g/doz) ; insanda ölçülen aralık = aynı (klinik kapsül-FMT aralığı) ; oran ≈ 1 kat (gözlemsel değil, müdahale)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: klemp-M, kilo, DXA-yağ/yağsız-kitle/VAT, HOMA-IR, HbA1c, REE) + L7 (mikrobiyota: 16S-V4 ASV + subset-shotgun StrainPhlAn, Shannon, beta-benzerlik, engraftman)
- **İlgili hipotez kartı/kartları:** VA-166 (mikrobiyota zaman-kapısı adayı; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-MB (test edilen: sağlıklı-lean donör mikrobiyotası → kilo/insülin-faydası) + M-EBM (alternatif: diyet/aktivite stabil-tutuldu, kalori-alımı Tablo 2'de gruplar-arası NS)

## TASARIM

- **Model sistemi:** insan popülasyonu; ABD tek-merkez (MGH), obez + hafif-orta insülin-dirençli yetişkinler (HOMA-IR 2,0–8,0), 25–60 yaş; %71 kadın; bazal BMI FMT 38,8±6,7 / plasebo 41,3±5,1 kg/m2
- **n:** toplam 24 (FMT 12 / plasebo 12); 23/24 (%96) 12-haftayı tamamladı (FMT'de 1 dropout + 1 kaçırılmış-6hf-viziti) ; **biyolojik replikat** 24 katılımcı / teknik replikat yok (16S + 3+3 shotgun-subset)
- **Süre:** 0–6 hafta doz-fazı (haftalık kapsül) + 6–12 hafta doz-sonrası izlem (engraftman-kalıcılık penceresi)
- **Maruziyet / müdahale:** sağlıklı-lean donörden dondurulmuş oral FMT kapsülleri (her katılımcı tek-donöre eşli; 4 donör, donör-başına 1–5 alıcı); bazalde 2 gün üst-üste 15 kapsül + 5 hafta haftada 15 kapsül; açlık 4 saat öncesi/1 saat sonrası; bağırsak-temizliği YOK (bilinçli tercih)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** eş-görünüm plasebo kapsül (katılımcı + uygulayıcı + analiz kör; haftalık gözetimli alım); diyet-kontrolü reçete-değil: sabit-diyet/aktivite talimatı + NDSR-kalori (12-hf kalori-farkı +389 kcal, NS)
- **Randomizasyon:** var (bilgisayar, 1:1, blok-4) · **Körleme:** katılımcı var / uygulayıcı var / analiz var
- **Birincil sonlanım (önceden belirlenmiş):** 0–6 hafta insülin-duyarlılığı % değişimi (hiperinsülinemik-öglisemik klemp M-değeri), ITT
- **Ölçüm yöntemi:** klemp (M mg/kg/dk) + tartı (üç-tekrar) + DXA (yağ/yağsız-kitle, VAT) + indirekt-kalorimetre (REE) + açlık-kan (glukoz/insülin/HbA1c/lipid/CRP, RIA insülin) + 16S-V4/DADA2/Silva + subset-shotgun (MetaPhlAn2/StrainPhlAn)
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT02530385; birincil-sonlanım kayması yok; ITT + longitudinal-karma-model; güç-hesabı %40–60 fark (n=12/grup, SD %30–45 varsayımı)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan RKÇ + mikrobiyom-alt-çalışması — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Results + Tablo/Fig/S1-atıflı-metin; abstracttan sayı YOK*

**Pencere + doz birimi + endikasyon notu:** pencere = 0–6 hf doz + 0–12 hf toplam; doz birimi = kapsül-sayısı (bazal 30 + 5×15 = ~105 kapsül/katılımcı; donör-materyali ~24 g/doz); endikasyon işleme = dahil BMI≥30 + HOMA-IR 2–8 + son-6-ay antibiyotik-dışı + kilo/insülin-etkileyen-ilaç-dışı; antibiyotik işleme = 6-ay antibiyotik-dışlama; diyet işleme = sabit-diyet talimatı + NDSR (12-hf kalori-farkı NS).

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 + Results-metin — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım) | Kaynak |
|---|---|---|
| Analitik kohort | 24 randomize (FMT 12 / plasebo 12); 23/24 tamamladı | Results-metin + Fig 1 akış |
| Yaş / cinsiyet | 25–60 yaş; %71 kadın | Tablo 1 + Results-metin |
| Bazal BMI | FMT 38,8±6,7 / plasebo 41,3±5,1 kg/m2 | Tablo 1 |
| Bazal kilo | ~110±26 (FMT) / ~111±20 (plasebo) kg | Tablo 1 + Tablo 2 |
| Bazal HOMA-IR | 3,5±1,4 (FMT) / 3,5±1,9 (plasebo) | Tablo 1 + Tablo 2 |
| Bazal M-değeri (klemp) | medyan 6,4 / 7,4 mg/kg/dk | Results-metin |

### V2. Mikrobiyota-kilo-null-karşıtı — birincil + kilo/yağ/HOMA-IR (Tablo 2 + Fig 2 — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma (FMT vs plasebo, değişim-farkı) | Sayı | %95 CI / p | Kaynak |
|---|---|---|---|
| Birincil: klemp-M % değişim 0–6 hf | FMT +%5±%12 vs plasebo −%3±%32; MD %9 | −%5–+%28; p=.16 (null) | Results-metin + Fig 2 |
| Klemp insülin-düzeltmeli / bazal-düzeltmeli | — | p=.14 / p=.46 (null); aykırı-hariç p=.06 (hâlâ null) | Results-metin + S1-Data-Fig-A-atfı |
| Kilo değişimi 0–12 hf | 110±26→111±27 (FMT) / 111±20→111±19 (plasebo); MD +0,2 kg | −2,0–+2,4 (null) | Tablo 2 |
| Kilo değişimi 0–6 hf | MD −0,2 kg | −2,4–+2,0 (null) | Tablo 2 |
| Yağ-kitlesi (DXA) 0–12 hf | 49±13→50±14 (FMT) / 53±10→52±10 (plasebo); MD +1,2 kg | −0,6–+3,0; p=.18 (null) | Tablo 2 |
| Yağsız-kitle 0–12 hf | MD −0,1 kg | −1,9–+1,6; p=.87 (null) | Tablo 2 |
| VAT-hacmi 0–12 hf | 1048±368→982±358 (FMT) / 998±319→976±308 (plasebo); MD −52 cm³ | −147–+42 (null) | Tablo 2 |
| ★ **HOMA-IR 0–12 hf** | **3,5→4,7 (FMT) / 3,5→4,8 (plasebo); MD −0,02** | **−0,9–+0,9; p=.96 (null, sıfıra-en-yakın)** | **Tablo 2** |
| HOMA-IR 0–6 hf | MD +0,3 | −0,6–+1,3 (null) | Tablo 2 |
| Açlık-glukozu 0–12 hf | MD −0,1 mmol/L | −0,4–+0,3 (null) | Tablo 2 |
| HbA1c 0–12 hf (minör-pozitif) | 5,6±0,2→5,4±0,4 (FMT) / 5,5±0,3→5,5±0,3 (plasebo); MD −%0,1 | −0,3–−0,01; p=.04 (istatistiksel-anlamlı, klinik-minör) | Tablo 2 |
| Total/LDL/HDL/TG 0–12 hf | ör. TG MD −0,8; LDL MD −0,2; HDL MD +0,08; TC MD −0,3 | tümü CI-sıfır-kapsar (null) | Tablo 2 |
| CRP 0–6 / 0–12 hf | 0–6 hf MD +1,8 (0,3–3,3) p=.02 (FMT-lehine-artış); 0–12 hf MD −0,1 (−1,6–1,3) (null) | — | Tablo 2 |
| REE 0–6 hf | MD +8,4 kcal/gün | −97–+114 (null) | Tablo 2 |
| Kalori-alımı 0–12 hf | MD +389 kcal/gün | −155–+932 (null) | Tablo 2 |

### V3. Shannon-null — diversite-farkı YOK (S1-Data-Fig-I + Fig 3 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| FMT vs plasebo diversite-değişimi (bazal→6 hf) | fark YOK (null) | Results-metin + S1-Data-Fig-I-atfı ("did not display a notable increase") |
| Donör-1 ASV-diversitesi | diğer-3-donörden ~%50 daha-fazla benzersiz-ASV (donör-1 ~%50-yüksek) | Results-metin + Fig 3 |
| Diğer-3-donör medyan-diversitesi | bazal-katılımcı IQR-içi (katılımcı-aralığında) | Results-metin + Fig 3 |
| Donör-benzerliği platosu | 3.-haftada plato (daha-uzun-doz ek-engraftman vermedi) | Results-metin |

### V4. Transfer-başarısızlığı — engraftman VAR ama klinik YOK (Fig 4–5 + shotgun + Mantel — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Beta-benzerlik kayması (donöre-yakınlaşma) | FMT donör-benzerliği↑, bazal-benzerlik↓; donör-1/3/4 alıcılarında (donör-2 tek-alıcıda zayıf) | Results-metin + Fig 4 (Wilcoxon *p<.05, **p<.01) |
| Donör-spesifik-ASV engraftmanı | TÜM FMT-alıcılarında donör-spesifik-ASV (post-doz, bazalde-yok) | Results-metin + Fig 5 |
| Engraftman-büyüklüğü | donör-1 alıcılarında medyan %47 read engraftman-ASV; diğer-donörlerde ~%9,5 | Results-metin + Fig 5 |
| Arka-plan-aşımı | çoğunlukta engraftman-abundansı plasebo-yeni-tespit-arka-planını aştı; istisna katılımcı 13 ve 18 | Results-metin + Fig 5 (kesikli-çizgi: plasebo-75.-çeyreklik) |
| Kalıcılık | 12-hf'ye kalıcı (doz-bitiminden 6 hf sonra da); benzerlik 3.-haftada plato | Results-metin |
| Prevotella-kayması (donör-1) | 2 Prevotella-ASV güçlü-engraftman; Prevotellaceae ≥8-kat↑; P/B-enterotip-kayması | Results-metin + S1-Data-Fig-H-atfı |
| Shotgun-doğrulama (donör-1 subset, 3+3) | FMT'de donörle-ortak-tür↑, bazalla-ortak-tür↓ (plaseboda ters); ortak-türlerin ~%50'si donör-suşuna-daha-yakın (6. ve 12. hf) | Results-metin + S1-Data-Fig-J/K-atfı |
| ★ **Mikrobiyom-değişimi ↔ metabolik-değişim korelasyonu** | **Mantel-testi ANLAMSIZ (NS, tüm sonlanımlar)** | **Results-metin** |
| Donör-etkisi (klemp-yanıtında) | p=.88 (null); cinsiyet p=.24–1.00, etnisite p=.70, BMI p=1.00 (null) | Results-metin |
| Düşük-diversite-alt-grup (post-hoc, FMT n=4 / plasebo n=7) | TC MD −0,6 (−1,0–−0,1); HbA1c MD −0,2 (−0,4–−0,01); açlık-glukoz MD −0,6 (−1,1–−0,1) (exploratuvar, n=11) | Results-metin + S1-Data-Tab-B-atfı |
| Advers-olay (ishal ≥1 epizod) | FMT 10 vs plasebo 5; p=.09 (null); ciddi-FMT-ilişkili yok | Results-metin + S1-Data-Tab-C-atfı |

### V5. Fig-borcu (tam-metinsiz / bu-turda-yeniden-okunmadı — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Wilson 2025 (PMID 40877311 / PMC12394558): ergen-FMT 4-yıllık BMI-null + Shannon-null + engraftman-klinik-null (r=−.19 p=.40) sayıları BU kayda TAŞINMADI (peer-kayıt va166-2025-wilson-fmt-4yil; yeniden-okuma-yok).
- Zhang 2025 (PMID 41473248 / PMC12745229): 11-RKÇ BMI-MD-−0.65-null + HOMA-IR-null sayıları BU kayda TAŞINMADI (peer-kayıt va166-k5a-2025-zhang-fmt-meta-null; yeniden-okuma-yok).
- Sze 2016 (PMID 27555308 / PMC4999546): Shannon-−%2.07 + B/F-null + çapraz-çalışma-0.57 sayıları BU kayda TAŞINMADI (peer-kayıt va166-k5b-2016-sze-sinyal-null; yeniden-okuma-yok).
- Zhernakova 2016 (PMID 27126040 / PMC5240844): 126-faktör-%18.7 + CgA-R²-%3 sayıları BU kayda TAŞINMADI (peer-kayıt va166-k5b-2016-zhernakova-karistirici; yeniden-okuma-yok).
- Lietzén 2024 (PMID 39458548 / PMC11510543): ΔBMI-7.6'ya-rağmen 9-metrik-null sayıları BU kayda TAŞINMADI (peer-kayıt va166-k5b-2024-lietzen-ikiz-null; yeniden-okuma-yok).

- **Dağılım ölçüsü:** ort ± SD (normal) / medyan [Q1–Q3] (M-değeri, TG, CRP — çevrim yok) + MD %95 CI (longitudinal-karma-model) ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) bazal kilo ~110–111 kg, BMI 38,8/41,3, HOMA-IR 3,5/3,5, HbA1c 5,5/5,6 (Tablo 1); M-değeri medyan 6,4/7,4 mg/kg/dk; mutlak-ölçek yukarıda
- **Doz–yanıt (K4):** FMT-dozu tek-seviye (haftalık); biyolojik-doz = engraftman-% (sürekli: donör-1 %47 vs diğer ~%9,5): zaman-platosu 3.-haftada (daha-uzun-doz ek-engraftman vermedi) + engraftman-klinik-korelasyonu YOK (Mantel NS) — monoton-doz→etki gradyanı YOK
- **Zaman seyri:** engraftman 1.-haftadan itibaren, 12.-haftaya (doz-bitiminden 6 hf sonra) kalıcı; metabolik null 6 ve 12 hf'de tutarlı
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar vermedi; bu kayıt üretmedi); yön-büyüklük: birincil MD %9 / havuz-SD ~%23 → ~0,4 SD ama CI-sıfır-kapsar + p=.16 (null); kilo +0,2 kg / ~110-kg-bazda ~%0,2 (klinik-sıfır)
- **Dropout / kayıp veri:** %4 (1/24 dropout + 1 kaçırılmış-vizit); ITT + longitudinal-karma-model
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 akış (145 tarama → 24 randomize); Fig 3 donör-diversite (donör-1 ~%50-fazla-ASV); Fig D–G engraftman-ısılharitaları (tüm-donörlerde çeşitli-enterik-cinsler); Fig 2 kutu-grafiği bireysel-noktalı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Lean-donör kapsül-FMT, altın-standart-klempte birincili ıskaladı (MD %9 [−%5–+%28] p=.16, Fig 2) + kilo (+0,2 [−2,0–+2,4]) + yağ-kitlesi (+1,2 [−0,6–+3,0] p=.18) + VAT (−52 [−147–+42]) + HOMA-IR (−0,02 [−0,9–+0,9] p=.96) 6 ve 12 hf'de tutarlı-nulldur; tek-anlamlı HbA1c (−%0,1 p=.04) klinik-minördür.
  - (V3) FMT-tedavililerde plaseboya-kıyasla bazal→6hf Shannon-artışı YOKTUR (S1-Fig-I null); donör-1'in ~%50-fazla-ASV'sine-rağmen alıcı-diversitesi oynamadı.
  - (V4) Saf engraftman-etki ayrışmasıdır: TÜM-alıcılarda donör-spesifik-ASV (donör-1'de readlerin medyan %47'si; Prevotella ≥8-kat; shotgun-suş-doğrulamalı ~%50-donör-suşu; 12-hf kalıcı) — buna RAĞMEN Mantel NS (tüm-sonlanımlar) + donör-etkisi p=.88 null + kilo/insülin null. Mikrobiyom kaydı başarılı, fenotip kaydı yok; driver-iddiasının gerektirdiği doz→etki zinciri koptu.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "FMT asla-işe-yaramaz-kanıtı" göstermez — pilot (n=24), hafif-orta-IR, eşzamanlı-diyet/lif-yok, tek-doz-rejimi, bağırsak-temizliği-yok, 12-hf kısa-pencere; HbA1c-minör-sinyali sıfır-değil; düşük-diversite-alt-grup sinyali (n=11, post-hoc) hipotez-üretir.
  - "Engraftman-olmadı" göstermez — engraftman OLDU (Fig 4 p<.05/.01 + Fig 5 + shotgun Fig J/K); başarısız olan TRANSFERİN-KLİNİĞİDİR (ekoloji→fenotip köprüsü), ekolojinin kendisi değil.
  - "Prevotella-kayması yeterli-fayda-üretir" göstermez — P/B-kaymasına-rağmen Mantel NS + kilo-null aynı-makalede.
  - Donör-1-üstünlüğü "donör-seçimi-çözer" DEMEK DEĞİLDİR (donör-etkisi klemp-yanıtında p=.88 null; güç-sınırlı).
- **Nedensellik etiketi (K6):** KORELE-null / YETERSİZLİK-kanıtı · **Gerekçe:** randomize-sham-kontrollü + körleme + altın-standart-klemp var; maruziyet (engraftman) belgeli gerçekleşti, sonuç (kilo/insülin) oynamadı — driver-iddiasının gerektirdiği doz→etki zinciri koptu
- **Ters nedensellik kontrolü (K7):** uygulanabilir (FMT→kilo yönü test edildi) — ayrıştırıcı veri var (eşit-kalori NS altında engraftman-olumlu/fenotip-null ayrışması + sham-kontrol)
- **İnsana çeviri mesafesi:** doğrudan insan (aynı doz/yol); evren tek-merkez ABD + %71 kadın + sınıf-II/III obezite + hafif-orta-IR — genelleme-sınırlı; erkek-ağırlıklı Hollanda çalışmaları + antibiyotikli/bağırsak-temizlikli-zemin + lif-eşli-rejimlere çevrilemez (yazar-tartışması)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Discussion tam-metinden: "Haftalık-FMT kapsülleri çoğu-alıcıda en-az-12-hafta engraftman sağlar. Engraftmana-rağmen klinik-anlamlı metabolik-etki gözlenmedi." + "Sonuçlar intestinal-mikrobiyal-manipülasyonun obez-yetişkinlerde metabolizma ve kiloyu anlamlı-değiştirmediğini düşündürüyor." + germ-free-fare-fenotip-transferinin kolonize-insana taşınamayabileceği + daha-fazla-engraftman/diyet-eşleşmesi-gereği kaydı.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — özet-cümle Tablo 2/Fig 2–5 ile birebir uyumlu; tek çekince HbA1c-minör-sinyalin "klinik-anlamlı-değil" çerçevesi (veri −%0,1 p=.04, yazar-çerçevesi makul)

## GEÇİCİ NOTLAR (taslak işlik; hüküm değildir)

- Kilo-null bu kayıtta TEST-EDİLDİ: birincil-klemp-null (p=.16) + kilo-+0,2-null + HOMA-IR-−0,02-null + Mantel-NS dörtlüsü aynı-makalede; VA-166'nın ihtiyaç-duyduğu kilo + Shannon + transfer-ayrışması üçlüsünün çalışan-örneğidir.
- Shannon-null bu kayıtta TEST-EDİLDİ (S1-Fig-I null + Fig 3 donör-fazlalığına-rağmen alıcı-oynamazlığı).
- Transfer-başarısızlığı bu kayıtta TEST-EDİLDİ: engraftman-VAR (Fig 4/5 + shotgun) / klinik-YOK (Mantel-NS + kilo/insülin-null) ayrışması; ekoloji-başarısı fenotip-başarısızlığıdır.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** pilot n=24 (güç %40–60-farka ayarlı — küçük-etki körü); hafif-orta-IR (şiddetli-dirençliye genellenemez); eşzamanlı-diyet/lif-yok (yazar-önerisi); bağırsak-temizliği-yok (engraftmanı sınırlamış olabilir ama engraftman yine de oldu); tek-donör-eşleşmesi donör-etkisini ayıramaz (donör-etkisi p=.88 — güçsüz); 12-hf kısa
- **İstatistik sorunlar:** birincil aykırı-değerli (yangın-alarmı vakası; hariç-analiz p=.06 — hâlâ null ama sınır); düşük-diversite-alt-grup post-hoc medyan-bölme n=11 (çoklu-karşılaştırma-düzeltmesiz); cinsiyet/etnisite/BMI-etkileşimleri güçsüz (p=.24–1.00)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Seres-Therapeutics çalışanı 3 ortak-yazar (CBF/JAB/MRH); EWY-Amgen/Doris-Duke hibesi; ELH-danışmanlık — makalede beyanlı
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-uyumu V5-yöntem-atalarında (Wilson-4yıl BMI-null + Zhang-2025 11-RKÇ-null + Sze-çapraz-0.57 — sayılar taşınmadı, peer-kayıtlarda)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Lean-mikrobiyota nakli → kilo/insülin-faydası (driver)" iddiası — (i) birincil-klemp MD %9 [−%5–+%28] p=.16 null (Fig 2), (ii) kilo MD +0,2 [−2,0–+2,4] null + yağ-kitlesi +1,2 [−0,6–+3,0] p=.18 null + VAT −52 [−147–+42] null (Tablo 2), (iii) HOMA-IR MD −0,02 [−0,9–+0,9] p=.96 null (Tablo 2, sıfıra-en-yakın), (iv) Shannon-artışı YOK (S1-Fig-I null), (v) engraftman-VAR (donör-1 %47-read + Prevotella ≥8-kat + shotgun ~%50-donör-suşu + 12-hf-kalıcı) / Mantel-NS + donör-etkisi-p=.88-null ayrışması (Fig 4–5 + Results-metin). [K5-adversarial: bu "zayıflatma", mikrobiyota-driver-değil hükmü için LEHTE aleyhte-veridir — alan boş bırakılmadı.]
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "FMT asla-işe-yaramaz" (pilot + hafif-IR + diyetsiz + kısa-pencere + temizliksiz-zemin; HbA1c-minör −%0,1 + düşük-diversite-alt-grup hipotez-açık); "engraftman-olmadı" (engraftman OLDU; başarısız olan klinik-transferdir); "Prevotella/P-B-yetersizdir" (P/B-kayması tek-donörde; donör-seçimi + lif-eşleşmesi test-edilmedi); "şiddetli-IR/diyabetik-kohortta da nulldur" (evren hafif-orta-IR; Kootte-diyabetik-HOMA-IR-sinyali ayrı-kayıt)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Vrieze 2012 (PMID 22728514, Hollanda-öncül); Kootte 2017 (PMID 28978426, bazal-mikrobiyota-yanıt); Mocanu 2021 (PMID 34217367, FMT+lif); Ng 2022 (PMID 33785557, 24-hf engraftman-RKÇ)
- **Açtığı veri açığı:** düşük-diversiteli-alıcı × yüksek-diversiteli-donör (donör-1-tipi) ön-seçimli, lif-eşli, ≥24-hf güçlü-RKÇ + antibiyotikli/bağırsak-temizlikli-zemin karşılaştırması gerekli — bu kayıt antibiyotiksiz/temizliksiz/liyfsizdir

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(microbiota%20OR%20microbiome%20OR%20FMT%20OR%20%22fecal%20transplant%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20effect%22%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core
# hitCount=4342 (2026-11-06) · S_K5a null-avı

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(FMT%20OR%20%22fecal%20transplant%22)%20AND%20TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(engraftment%20OR%20Mantel)&format=json&pageSize=1&resultType=core
# hitCount=19 (2026-11-06) · S_K5b transfer-avı; ilk-sıra Jiang-2026 virom (bu kaydın Fig-kaynağı değil)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(microbiota%20OR%20microbiome)%20AND%20TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(Shannon%20OR%20%22alpha%20diversity%22)%20AND%20TITLE_ABS:(null%20OR%20%22no%20difference%22)&format=json&pageSize=1&resultType=core
# hitCount=44 (2026-11-06) · S_K5c Shannon-avı; ilk-sıra Demmer-2026 (bu kaydın Fig-kaynağı değil)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A32150549&format=json&resultType=core
# hitCount=1 (2026-11-06) · Yu, DOI 10.1371/journal.pmed.1003051, PMCID PMC7062239, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7062239/fullTextXML
# Yu tam-metin (bu turda okundu)
# Tablo 1: BMI 38.8±6.7 / 41.3±5.1; %71 kadın; 24 randomize
# Tablo 2: kilo MD +0.2 (-2.0–+2.4) null; yağ +1.2 (-0.6–+3.0) p=.18 null; HOMA-IR MD -0.02 (-0.9–+0.9) p=.96 null; HbA1c MD -%0.1 (-0.3–-0.01) p=.04 minör; klemp MD %9 (-%5–+%28) p=.16 null (Fig 2)
# Fig 3: donör-1 ~%50-fazla-ASV; Fig 4: donör-benzerliği↑ p<.05/.01; Fig 5: TÜM-alıcılarda engraftman, donör-1 medyan %47-read, diğer ~%9.5; S1-Fig-I: Shannon-artışı-YOK; Mantel NS
```

(End of file — T411 VA-166 K5, 2026-11-06)
