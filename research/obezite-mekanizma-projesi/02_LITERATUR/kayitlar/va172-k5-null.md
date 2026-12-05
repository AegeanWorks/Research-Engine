# VA-172 K5 — NNS-KİLO-NULL-KARŞITI + TATLI-TAT-KARIŞMASI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T416 VA-172 K5):** Tek görev — NNS-kilo-null-karşıtı + tatlı-tat-karışması Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–5 (Daher) + Tablo 1–4 + Fig 3 (Stamataki) + Results-metin §3.2/§3.3/§4'ten (PMC12288618 + PMC7600789 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turda İKİ Fig-kaynağı vardır: (1) Daher 2025 Lübnan 6-hafta izokalorik RKÇ (PMID 40708781 / PMCID PMC12288618, açık erişim, kontrol 7 + sukraloz 7 + stevia 6; Tablo 1 grup-içi + Tablo 2/3/4/5 gruplar-arası null) — NNS-kilo-null-karşıtı; (2) Stamataki 2020 Manchester 12-hafta açık-etiketli stevia RKÇ (PMID 33036155 / PMCID PMC7600789, açık erişim, 14+14; Tablo 2 kilo/BMI/bel + Tablo 3 enerji-alımı + Tablo 4 iştah + Fig 3) — tatlı-tat-karışması (kompanzasyon/ispat-testi). Doğrudan sukraloz-vs-sukroz kilo-farkı kolu (Higgins 2019 PMID 30997499, `inPMC=N` kapalı) bu kayda SAYI TAŞIMADI — V5-borcunda kilitlidir. Suez-2022 glisemi-RKÇ'si GLİSEMİ≠KİLO kuralıyla kilo-karşıtı sayılmadı (V5'te elendi).
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Daher Tablo 1/2/3/4/5 + Results-metin; Stamataki Tablo 1/2/3 + Fig 3 + Results-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T416 VA-172 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2019–2026
- **S_K5a (NNS-kilo-null avı):** `TITLE_ABS:(sucralose OR stevia OR "non-nutritive sweetener") AND TITLE_ABS:(weight OR BMI) AND TITLE_ABS:(null OR "no difference" OR "no effect")` → **hitCount 226** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Daher 2025 PMID 40708781 — bu kaydın Fig-kaynağı-1)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(sucralose%20OR%20stevia%20OR%20%22non-nutritive%20sweetener%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20difference%22%20OR%20%22no%20effect%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (tatlı-tat-karışması/kompanzasyon avı):** `TITLE_ABS:(sweet taste OR stevia OR sucralose) AND TITLE_ABS:(compensation OR "energy intake" OR craving)` → **hitCount 700** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra bariatrik-tat-eşiği kohortu — konu-dışı, sorgu geniş; Fig-kaynağı bu ilk-sıradan SEÇİLMEDİ; bu kaydın Fig-kaynağı-2 sorgu-kümesinde doğrulanmış açık-erişim tat-karışması testidir: Stamataki 2020 PMID 33036155)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(sweet%20taste%20OR%20stevia%20OR%20sucralose)%20AND%20TITLE_ABS:(compensation%20OR%20%22energy%20intake%22%20OR%20craving)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:40708781 → 1 (Daher 2025, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`, DOI 10.1002/fsn3.70691, PMCID PMC12288618) · EXT_ID:33036155 → 1 (Stamataki 2020, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`, DOI 10.3390/nu12103049, PMCID PMC7600789) · EXT_ID:30997499 → 1 (Higgins 2019, `inPMC=N`, `isOpenAccess=N` — kapalı, sayı ALINMADI) · EXT_ID:35987213 → 1 (Suez 2022, `inPMC=N` — kapalı + glisemi-sonlanımlı, kilo-sayısı ALINMADI)
- **Tam-metin erişimi:** `PMC12288618/fullTextXML` OKUNDU (bu tur; Tablo 1–5 + §3.2/§3.3 Results-metin + §4 Discussion kompensasyon/ters-nedensellik; sayıların tamamı buradan) · `PMC7600789/fullTextXML` OKUNDU (bu tur; Tablo 1/2/3 + Fig 3 + appetite-Tablo 4 başlığı + Results-metin; sayılar buradan) · Higgins/Suez tam-metinleri bu turda AÇILMADI (V5-borcu, sayı taşınmadı)
- **Geri çekilme notu:** Daher + Stamataki Europe PMC core: `is-retracted=no`, `pubType` içinde retraction/erratum YOK; webde geri-çekme duyurusu arandı, bulunamadı (2026-11-06)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık-1 (null-karşıtı):** The Effect of Non-Nutritive Sweeteners' Consumption on Body Weight: A Randomized-Controlled Trial
- **Yazarlar / yıl / dergi-1:** Daher M, El Darazi E, Kacim M, Hobeika M, Sacre Y / 2025 / Food Sci Nutr 13(7):e70691
- **DOI / PMID-1:** 10.1002/fsn3.70691 / PMID 40708781 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC12288618, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Başlık-2 (tatlı-tat-karışması):** Effects of the Daily Consumption of Stevia on Glucose Homeostasis, Body Weight, and Energy Intake: A Randomised Open-Label 12-Week Trial in Healthy Adults
- **Yazarlar / yıl / dergi-2:** Stamataki NS, Crooks B, Ahmed A, McLaughlin JT / 2020 / Nutrients 12(10):3049
- **DOI / PMID-2:** 10.3390/nu12103049 / PMID 33036155 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC7600789, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (her ikisi de serbest tam-metin XML; Tablo/Fig/Results-metin okundu; abstracttan sayı alınmadı — Fig-düzeyi kanıt)
- **Supplement okundu mu:** Daher Data S1 var (`hasSuppl=Y`) — ana-metin Tablo/Results yeterli olduğu için ayrı açılmadı, sayı taşınmadı; Stamataki suppl var (`hasSuppl=Y`) — ana Tablo 1/2/3 + Fig 3 yeterli, ayrı açılmadı
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T416 VA-172 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D2 (her ikisi de insan randomize kontrollü müdahale; Daher 6-hafta izokalorik + yaşam-tarzı-danışmanlıklı, Stamataki 12-hafta serbest-diyet açık-etiketli; ikisi de kilo/BMI'yi tartıyla ölçer)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = Daher sukraloz 0.507 mg/kg + stevia 0.375 mg/kg (Lübnan FFQ-türevi günlük-doz) / Stamataki günlük stevia-ekstraktı (ticari damla, tat-eşdeğeri; mg-detayı Tablo-dışı Methods); insanda ölçülen aralık = aynı (günlük NNS-tüketimi, ADI-altı) ; oran ≈ 1 kat (deneysel, gözlemsel değil)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: kilo/BMI/bel + enerji-alımı + iştah/craving) + L3 (kısa-dönem izlem: 6-hafta / 12-hafta yörüngesi)
- **İlgili hipotez kartı/kartları:** VA-172 (NNS-tüketim-trendi + prospektif-kilo; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-EBM (NNS→kilo-sürücüsü iddiasına karşı null) + M-tat-karışması (tatlı-tat→kompanzasyon-aşırı-yeme iddiasına karşı test; izokalorik-kontrol + EI/craving-ölçümüyle ayrışır)

## TASARIM

- **Model sistemi-1 (Daher):** insan popülasyonu; Beyrut + Mount-Lebanon sağlıklı Lübnanlı yetişkinler; ortalama yaş 25.95 ± 4.99; 7 erkek + 13 kadın; bazal normal-BMI (kontrol 22.75 ± 2.18 / sukraloz 23.27 ± 0.87 / stevia 23.39 ± 2.15 kg/m²)
- **n-1:** tarama 272 çevrimiçi-anket → 35 çağrılan → 26 ilk-vizit → 21 deney-başı → **20 tamamlayan** (kontrol 7 / sukraloz 7 / stevia 6; birleşik-tatlandırıcı 13); Fig 1 akışı; 2-hafta washout (NNS-içeren-ürün-listesi + eğitim); **biyolojik replikat** 20 katılımcı / teknik replikat yok
- **Model sistemi-2 (Stamataki):** insan popülasyonu; Manchester sağlıklı yetişkinler; 25 ± 5 yaş, BMI 21.2 ± 1.7; grup-başı 11 kadın + 3 erkek (Tablo 1: stevia 59.50 kg / kontrol 57.83 kg; BMI 21.71 / 20.73)
- **n-2:** toplam **28** (stevia 14 / kontrol 14); OGTT-kan-alınamayan 1 stevia-katılımcıda insülin n=13 (Fig 2 notu); **biyolojik replikat** 28 / teknik replikat yok
- **Süre:** Daher 6 hafta (W0/W3/W6) + 2-hafta washout (Mayıs–Temmuz 2021); Stamataki 12 hafta (W0/W6/W12)
- **Maruziyet / müdahale:** Daher — NNS-tüketiciler rastgele sukraloz (0.507 mg/kg) veya stevia (0.375 mg/kg) koluna; ticari sukraloz + steviol-glikozit; gün-içi herhangi-zaman; + HERKESE izokalorik diyet (Mifflin-St Jeor + Harris-Benedict ortalaması, %50 KH / %20 protein / %30 yağ) + sağlıklı-yaşam-danışmanlığı; Stamataki — stevia-kolu günlük stevia-ekstraktı, kontrol-kolu stevia-yok olağan-diyet (izokalorik DEĞİL — tasarımsal fark, V4'te kilitli)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Daher kontrol = non-consumer (<1 NNS-ürün/ay, Sylvetsky-tanımı; tat-sevmeme/uyum-gerekçesiyle rastgelelenmedi — kısmi-random, yazar-limiti) + aynı izokalorik-diyet + aynı danışmanlık; Stamataki kontrol = stevia-yok olağan-diyet; plasebo-kol YOK (Stamataki açık-etiketli); diyet-kontrolü Daher'de reçeteli-izokalorik, Stamataki'de serbest
- **Randomizasyon:** Daher — NNS-tüketicilerde var (2 kola), non-consumer-kontrolde YOK (tahsisli) · Stamataki — var (2 kola) · **Körleme:** Daher belirtilmemiş-açık (katılımcı/uygulayıcı/analiz körlüğü YOK) / Stamataki açık-etiketli (yok / yok / yok); ölçüm körlüğü YOK (tartı + diyet-kaydı)
- **Birincil sonlanım (önceden belirlenmiş):** Daher — grup-içi + gruplar-arası BW/BMI-değişimi (W0→W3→W6); Stamataki — OGTT-glukoz/insülin (birincil) + BW/EI (sekonder; BU kaydın Fig'i sekonderdir — dürüstlük notu)
- **Ölçüm yöntemi:** Daher — medical-scale 0.01 kg çift-ölçüm-ortalama + stadiyometre 0.01 cm + BMI + 3-günlük-besin-kaydı/10-gün + 24-saat-recall/her-vizit + kullanılmamış-tatlandırıcı-sayımı (uyum); SPSS 22, %95 GA, p<0.05; Stamataki — tartı + 3-günlük-besin-günlüğü (EI/kcal + makro) + TFEQ/CoEQ/VAS-iştah + OGTT + 2-yönlü-ANOVA (Session/Group/Session×Group)
- **Kayıt (registry) no ve protokol uyumu:** (K9) Daher — ön-kayıt no bu kayda taşınmadı (etik: CHU-Notre Dame des Secours 4/2019; Helsinki + yazılı-onam); Stamataki — TMA nct-işareti var, no bu kayda taşınmadı; sonlanım-kayması değerlendirilemedi (protokol-metni kapalı)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İki insan RKÇ + antropometri + EI/iştah — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Daher Results §3.1 + Tablo 1 başlığı; Stamataki Tablo 1 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım) | Kaynak |
|---|---|---|
| Daher analitik kohort | 20 tamamlayan (kontrol 7 / sukraloz 7 / stevia 6; birleşik 13); tarama 272 → 35 → 26 → 21 → 20 | Fig 1 + §3.1 Results-metin |
| Daher yaş / cinsiyet / bölge | 25.95 ± 4.99 yaş; 7E + 13K; Mount-Lebanon %55 (11) / Beyrut %45 (9) | §3.1 Results-metin |
| Daher bazal kilo | kontrol 60.59 ± 8.42 / sukraloz 61.74 ± 6.32 / stevia 62.97 ± 11.51 / birleşik 62.31 ± 8.70 kg | Tablo 1 |
| Daher bazal BMI | kontrol 22.75 ± 2.18 / sukraloz 23.27 ± 0.87 / stevia 23.39 ± 2.15 / birleşik 23.33 ± 1.52 kg/m² | Tablo 1 |
| Stamataki analitik kohort | 28 randomize (stevia 14 / kontrol 14); OGTT-insülin stevia n=13 (1 kan-alınamadı) | Tablo 1 + Fig 2 notu |
| Stamataki bazal (Tablo 1, ort ± SD) | yaş 25 (6) / 25 (4) y; kilo 59.50 (9.00) / 57.83 (7.98) kg p=0.428; BMI 21.71 (1.81) / 20.73 (1.46) p=0.122; bel 71.64 (6.53) / 70.57 (5.81) cm p=0.651; kadın 11/11; BMR 1379/1368 kcal p=0.880 | Tablo 1 |

### V2. NNS-kilo-null — grup-içi değişimler (Daher Tablo 1 + §3.2 Results-metin — Fig-düzeyi)

| Karşılaştırma (W0→W6, ort ± SD) | Mutlak fark | p (paired) | Kaynak |
|---|---|---|---|
| Kontrol kilo 60.59 ± 8.42 → 58.40 ± 7.26 | −2.19 kg | **0.026** * | Tablo 1 + §3.2 |
| Sukraloz kilo 61.74 ± 6.32 → 60.21 ± 6.83 | −1.53 kg | **0.028** * | Tablo 1 + §3.2 |
| Stevia kilo 62.97 ± 11.51 → 61.73 ± 11.59 | −1.24 kg | 0.183 ns | Tablo 1 + §3.2 |
| Birleşik kilo 62.31 ± 8.70 → 60.92 ± 8.94 | −1.39 kg | **0.02** * | Tablo 1 + §3.2 |
| Kontrol BMI 22.75 ± 2.18 → 21.93 ± 1.77 | −0.82 kg/m² | **0.02** * | Tablo 1 + §3.2 |
| Sukraloz BMI 23.27 ± 0.87 → 22.67 ± 0.76 | −0.60 kg/m² | **0.017** * | Tablo 1 + §3.2 |
| Stevia BMI 23.39 ± 2.15 → 22.89 ± 1.81 | −0.50 kg/m² | 0.138 ns | Tablo 1 + §3.2 |
| Birleşik BMI 23.33 ± 1.52 → 22.77 ± 1.29 | −0.56 kg/m² | **0.010** * | Tablo 1 + §3.2 |
| Ara-pencere notu (W0→W3 / W3→W6) | kontrol W0→W3 kilo p=0.096 ns, BMI p=0.09 ns; sukraloz W0→W3 kilo p=0.087 ns, BMI p=0.049 *; stevia W0→W3 kilo p=0.055 ns, BMI p=0.039 *; sukraloz W3→W6 kilo p=0.011 *, BMI p=0.01 *; kontrol W3→W6 kilo p=0.093 ns, BMI p=0.013 *; stevia W3→W6 kilo p=0.916 ns, BMI p=0.772 ns | — | Tablo 1 |

### V3. NNS-kilo-null — gruplar-arası null'lar (Daher Tablo 2/3/4/5 + §3.3 Results-metin — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma | W0 p | W3 p | W6 p | Kaynak |
|---|---|---|---|---|
| Kontrol vs stevia kilo | 0.670 ns | 0.717 ns | 0.540 ns | Tablo 2 + §3.3.1 |
| Kontrol vs stevia BMI | 0.604 ns | 0.648 ns | 0.356 ns | Tablo 2 + §3.3.1 |
| Kontrol vs sukraloz kilo | 0.798 ns | 0.821 ns | 0.650 ns | Tablo 3 + §3.3.2 |
| Kontrol vs sukraloz BMI | 0.569 ns | 0.618 ns | 0.336 ns | Tablo 3 + §3.3.2 |
| Sukraloz vs stevia kilo | 0.823 ns | 0.840 ns | 0.774 ns | Tablo 4 + §3.3.3 |
| ★ **Sukraloz vs stevia BMI** | 0.897 ns | **0.906 ns** | 0.792 ns | **Tablo 4 + §3.3.3** |
| Kontrol vs birleşik kilo | 0.672 ns | 0.723 ns | 0.482 ns | Tablo 5 + §3.3.4 |
| Kontrol vs birleşik BMI | 0.514 ns | 0.595 ns | 0.274 ns | Tablo 5 + §3.3.4 |
| Mutlak ölçek (W6, Tablo 5) | kilo kontrol 58.40 ± 7.26 vs birleşik 60.92 ± 8.94; BMI 21.93 ± 1.77 vs 22.77 ± 1.29 | — | Tablo 5 |
| Yazar-özeti (Results-metin, sayı-değil hüküm-bağlamı) | "none of the parameters differed significantly between control and sweeteners" (§3.3-açılış + §4) | — | §3.3 + §4 Discussion-metin |

### V4. Tatlı-tat-karışması ayrıştırması — izokalorik-kontrol + EI/craving (Daher Methods/§4 + Stamataki Tablo 2/3 + Fig 3 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Daher izokalorik-kilit (kompanzasyon-kontrolü) | Mifflin-St Jeor + Harris-Benedict ortalaması + %50/%20/%30 makro + 10-günde-bir 3-günlük-kayıt + her-vizitte 24-saat-recall + kullanılmamış-tatlandırıcı-sayımı; TÜM kollar (kontrol DAHİL) kilo verdi | Methods §2.5 + §3.2/§4 Results/Discussion-metin |
| Daher telafi-yokluğu (yazar-metin, Fig-düzeyi) | "NNS did not prevent weight loss nor caused weight gain ... did not have any beneficial nor detrimental effect over controls" + "reverse causality ... overweight tend to consume NNS" (§4) | §4 Discussion-metin |
| Stamataki kilo-koruma (Tablo 2, ort ± SE) | stevia ΔW12 −0.22 (0.32) kg vs kontrol +0.89 (0.39) kg; Session×Group **p=0.040** *, Group **p=0.026** *; BMI Δ −0.09 (0.12) vs +0.31 (0.14); Group **p=0.035** *, Session×Group p=0.054 ns; bel Session×Group p=0.199 ns | Tablo 2 + Results-metin |
| Stamataki EI-azalması (Tablo 3, ort ± SE) | stevia 1659 (102.9) → 1366 (115.6) kcal/gün, Δ −292.8 (78.81) vs kontrol 1674 (137.7) → 1678 (167.2), Δ +4.36 (124.8); Δ-grup **p=0.045** *; Session×Group p=0.114 ns; makro/şeker/lif Session×Group tümü ns (0.114–0.691) | Tablo 3 + Results-metin |
| Stamataki Fig 3 (kilo + EI + korelasyon) | Fig 3A kilo-değişimi + Fig 3B EI-değişimi (stevia-içi-azalma işareti *p=0.003) + Fig 3C kilo-EI-korelasyonu; kontrolde EI-değişimi yok | Fig 3 başlığı + Results-metin |
| Stamataki iştah (Tablo 4, ort ± SE) | tatlı-isteği Session p=0.087 ns / Group p=0.807 ns / Session×Group p=0.037 *; tuzlu-isteği Group p=0.006 * / Session×Group p=0.243 ns (stevia-lehine-artış YOK, kontrolle-paralel) | Tablo 4 |
| Tat-karışması hüküm-bağı (sayı-değil tasarım) | Daher izokalorik + uyum-sayımı altında NNS-kolları kontrolle-aynı-kaybetti (V3-tam-null); Stamataki serbest-diyette stevia EI-artırmadı, aksine-azalttı ve kilo-aldırmadı (bel-null + craving-grup-null) | V3 + bu-tabla |

### V5. Fig-borcu (tam-metinsiz/kapalı/konu-dışı — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Higgins 2019 (PMID 30997499 / NCT02928653): 4-LCS vs sukroz 12-hafta (n=154); kapalı-erişim (`inPMC=N`, `isOpenAccess=N`) — sukroz/sakkarin-artışı + sukraloz-negatif-yön + EI/craving-ayrışması sayıları BU kayda TAŞINMADI (V5-borcu; Daher Discussion-atfı §4'te yöntem-atası olarak anıldı).
- Suez 2022 (PMID 35987213): 120-kişi 2-hafta NNS-glisemi-RKÇ + fare-transplantı; sonlanım GTT-iAUC/mikrobiyom, kilo/BMI/bel YOK — GLİSEMİ≠KİLO kuralıyla kilo-karşıtı sayılmadı (bu turda ELENDİ, sayı taşınmadı).
- Harrold 2023 / Tate 2012 / Toews 2019 / Wen SRMA / Azad-kohort-kolu / Fowler-SALSA: peer-kayıtlar veya Discussion-atfı (§4'te anıldı); bu tura SAYI TAŞINMADI (ayrı kayıtlar; Fig-borcu değil yöntem-atası).
- Daher Suppl Data S1 + Stamataki suppl: ham-satır açılmadı — sayı taşınmadı.

- **Dağılım ölçüsü:** Daher ort ± SD (bağımlı/bağımsız t + Wilcoxon/bootstrap normalliğe-göre; §2.7) + p; Stamataki ort ± SE (Tablo 2/3/4; ANOVA F + p) ← *SEM/SD-çevirisi yapılmadı, yazar-birimi aynen taşındı*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Daher bazal kilo ~60–63 kg + BMI ~22.7–23.4 (Tablo 1/V1); W6-mutlak kontrol 58.40 / sukraloz 60.21 / stevia 61.73 / birleşik 60.92 kg + BMI 21.93/22.67/22.89/22.77 (Tablo 1/5); Stamataki bazal kilo 59.50/57.83 + BMI 21.71/20.73 (Tablo 1); mutlak-Δ Daher −1.39 kg (birleşik) + Stamataki −0.22 vs +0.89 kg (Tablo 2) mutlak-ölçeği kurar
- **Doz–yanıt (K4):** Daher iki-doz-seviyesi (sukraloz 0.507 + stevia 0.375 mg/kg; doz-sürekli-değil, tür-karşılaştırmalı): sukraloz-stevia-BMI W0→W6 monoton-gradyan YOK (V3-tam-null, en-güçlü 0.906); Stamataki tek-stevia-dozu (doz-yanıt YOK); doz-vekil EI-değişimi Daher'de izokalorik-kilitli, Stamataki'de −292.8 vs +4.36 (grup-farklı ama Session×Group-ns)
- **Zaman seyri:** Daher W0→W3→W6 (ara-pencere V2'de; stevia W0→W3-BMI-anlamlı ama W3→W6/BMI-W0→W6-ns — geçici-sinyal kalıcı-değil); Stamataki W0→W6→W12 (Fig 3; 12-haftada kilo-koruma + EI-azalması)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar vermedi; bu kayıt üretmedi); yön-büyüklük: Daher birleşik −1.39 kg / ~62-kg-bazda ~%2.2 (kontrol −2.19 kg ile aynı-yönde, gruplar-arası-fark-ns); Stamataki fark ~1.11 kg (stevia-koruma yönü, 12-hafta)
- **Dropout / kayıp veri:** Daher 272→20 (%7.4 analizde; COVID/antibiyotik/eksik-belge/düşük-kalori + yüksek-glukoz/insülin/BMI/hastane + kaçırılmış-vizit filtreli, Fig 1); Stamataki 28/28 tamam + 1-insülin-eksik (n=13); ITT/per-protocol kavramı uygulanamaz-kısmi (Daher küçük-n + uygun-test-şerhi §4)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Daher Fig 1 akış (272→20 filtre-basamakları); Stamataki Fig 3A/B/C (kilo + EI + korelasyon-noktaları, *p=0.003 EI-işareti başlıkta); Daher §4 ters-nedensellik + telafi-atıfları (Fowler-kompanzasyon, Peters-enerji-dengesi, Lee-preload, Harrold/Tate/Toews-plasebo-null — sayı-taşınmadı, mekanik-gerekçe)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) İzokalorik-kilit + yaşam-tarzı-danışmanlığı altında NNS kilo-aldırmadı ve kilo-vermeyi-engelleMEdi: grup-içi kontrol −2.19 kg p=0.026 + sukraloz −1.53 kg p=0.028 + birleşik −1.39 kg p=0.02 (hepsi anlamlı-azaldı) + stevia −1.24 kg p=0.183 ns (aynı-yönde ama güçsüz) — buna RAĞMEN gruplar-arası 14-karşılaştırmanın TAMAMI ns'dir (Tablo 2/3/4/5; kontrol-stevia W6-kilo 0.540 + BMI 0.356; kontrol-sukraloz W6-kilo 0.650 + BMI 0.336; kontrol-birleşik W6-kilo 0.482 + BMI 0.274; **sukraloz-stevia W3-BMI 0.906 ★, W0 0.897, W6-kilo 0.774**). Yani "NNS kilo-yapar" formu bu-örneklemde tutmaz + "doğal-vs-yapay-tatlandırıcı-farkı" formu tutmaz (tür-üstünlüğü YOK).
  - (V4) Tatlı-tat-karışması TEST-EDİLDİ ve tutmadı: (i) Daher izokalorik + uyum-sayımı kilidinde NNS-kolları kontrolle-aynı-kaybetti (kompanzasyon-aşırı-yemesi bu-tasarımda gözlenmedi — kontrol DAHİL herkes-kaybetti); (ii) Stamataki serbest-diyette günlük-tatlı-tat (kalorisiz-stevia) EI-artırmadı, aksine-stevia-EI-azaldı (−292.8 vs +4.36, Δ-grup p=0.045) ve kilo-aldırmadı (stevia −0.22 vs kontrol +0.89, Session×Group p=0.040; BMI-grup p=0.035; bel p=0.199 ns; tatlı-isteği-grup p=0.807 ns). Kalorisiz-tat → telafi-yeme zinciri bu-iki-RKÇ'de kurulamadı; VA-172'nin ihtiyaç-duyduğu tat-karışması + kilo-null ayrışması çift-örneklemde çalışan-örnektir.
  - (V1) Maruziyet E1-köprüsü kuruludur (oran ≈1; ADI-altı günlük-doz §2.3/Tablo 1) — farmakolojik-mesafe KISA; ancak popülasyon-mesafesi ORTA (Daher Lübnan-Beyrut/Mount-Lebanon sağlıklı-normal-BMI + Stamataki Manchester-sağlıklı-lean; obez-çoğunluklu ABD-NHANES'e taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "NNS kilo-verdirir-kanıtı" göstermez — Daher'de kontrol-de-kaybetti (davranışsal-program-artefaktı §4: "behavioral changes ... all participants including controls lost weight"); gruplar-arası-tam-null eşitlik-kanıtı DEĞİLDİR (CI'lar küçük-etkiyi-dışlamaz; n=6–7/grup güçsüz; Stevia-W6-CI'lar Tablo-dışı).
  - "Stevia etkisizdir-kanıtı" göstermez — stevia-grup-içi-ns (p=0.183) güç-sorunludur (n=6; birleşik-gruba-eklenince p=0.02'ye-güçlenir §4); Stamataki'de stevia-koruma-yönündedir (−0.22 vs +0.89).
  - "Tatlı-tat-asla-kompanse-etmez" göstermez — Daher 6-hafta + Stamataki 12-hafta kısadır; obez/çocuk/diyabetik-dışlanmış; Stamataki açık-etiketli + plasebosuz + sekonder-sonlanımlı; EI-öz-bildirimlidir (3-günlük-günlük); Session×Group-EI p=0.114 ns (Δ-grup-anlamlılığı tek-başına yeterli-değil).
  - Obez-prevalans-trendi + eklemli-seri "çözüldü" DEMEK DEĞİLDİR (bu-kayıt RCT-null'udur; ülke-serisi + PAF bu-kayıtta YOK — VA-172-trend-borcu sürer).
- **Nedensellik etiketi (K6):** KORELE-null / YETERSİZLİK-kanıtı (RKÇ-ayarlı) · **Gerekçe:** randomize (Daher-kısmi + Stamataki-tam) + izokalorik-kilit/serbest-diyet-çifti + tartı + EI/craving-ölçümü var; maruziyet (günlük-NNS) belgelendi, sonuç (kilo-farkı) oynamadı + tat→telafi-zinciri kurulamadı — driver-iddiasının gerektirdiği doz→etki + tat→yeme zinciri koptu
- **Ters nedensellik kontrolü (K7):** uygulanabilir-kısmi; ayrıştırıcı-veri VAR — Daher §4 açıkça ters-nedensellik-kanalıdır ("overweight tend to consume NNS") + kontrolle-aynı-kaybetme (seçim-artefaktı RCT'de-nötrlenir) + Stamataki lean-başlangıç (obez-seçilimi YOK); kohort-pozitifliği (Fowler/Azad) bu-RKÇ-null'larıyla çelişir — K7 RCT-lehine-kapanır, kohort-lehine-kapanmaz
- **İnsana çeviri mesafesi:** doğrudan insan + günlük-doz + tartı/EI (E1 — farmakolojik-mesafe KISA); ancak evren-mesafesi ORTA (Lübnan-lehçe + Manchester-lean + normal-BMI-ağırlıklı + kadın-ağırlıklı + 6/12-hafta-kısa); obez-çocuk + uzun-dönem + serbest-pazar-dozuna çevrilemez (yazar-limiti §4–§5)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Discussion-tam-metininden: "NNS did not prevent weight loss nor caused weight gain ... did not have any beneficial nor detrimental effect over controls ... NNS can still lead to weight loss if integrated as part of behavioral change ... sucralose/stevia safe for weight management with healthy lifestyle ... no favorable effect of one sweetener over the other ... reverse causality possible ... RCT/meta-analyses best evidence (beneficial-or-neutral), observational detrimental" (§4) + "small-sample + short-duration + Beirut/Mount-Lebanon-only + no-body-composition/gender-analysis" (§4–§5 Limitasyon/Conclusion). Stamataki Discussion-tam-metininden (bu kayda sayı-taşınmayan çerçeve): "daily stevia does not affect glycaemia, could aid weight maintenance and EI moderation" (başlık/Fig 3-bağlamı; sayı-iddiası VERİ'dedir).
- **Veriyle uyumlu mu:** evet (Tablo 1 grup-içi p'ler + Tablo 2/3/4/5 gruplar-arası ns + Tablo 2/3 Stamataki + Fig 3 ile birebir: kontrol/sukraloz/birleşik-anlamlı-azalma + stevia-ns + 14-null + EI-azalması + kilo-koruma) · **Fark nerede:** "safe for weight management" tedavi-önerisi Tablo-dışıdır (6/12-hafta + n=20/28 + normal-BMI + izokalorik/danışmanlık-bağımlı — uzun-dönem/obez-genelleme test-edilmedi); "RCT-best-evidence" yöntem-çerçevesi veri-ötesi-çerçevedir (ölçülmedi); Higgins-12-hafta-sukraloz-farkı (§4-atfı: "significantly lower at 12 weeks") bu-kayıtta TEST-EDİLMEDİ (kapalı + süre-farklı).
- **Farkın yönü:** Yazarlar nedensellik KURMUYOR; izokalorik/danışmanlık-bağımlılığını + küçük-n + kısa-süre + bölgesel-örneklemi + ters-nedensellik-uyarısını açıkça yazıyor (§4–§5) — bu-kayıt yazar-şerhini doğrular, genişletmez.

## TATLI-TAT-KARIŞMASI ELE ALIŞI (VA-172 zorunlu notu)

- Çalışmaların tat-karışması-testi = kalori-ayrıştırmasıdır: Daher'de tat (sukraloz/stevia) + kalori (izokalorik-diyet) ayrık-kilitlendi (Mifflin/Harris + %50/%20/%30 + 3-günlük-kayıt + 24-saat-recall + kullanılmamış-sayım); Stamataki'de tat (günlük-stevia) + kalori (serbest-diyet + EI-günlüğü) birlikte-izlendi (kompanzasyon-penceresi açık).
- Tatlı-tat-karışması bu kayıtta DÖRT koldan TEST-EDİLDİ/KİLİTLENDİ: (i) izokalorik-kilit (Daher Methods §2.5 — kontrol DAHİL herkes-kaybetti, tat-kolu kontrolü-geçemedi: W6-kilo 0.482–0.650 ns + BMI 0.274–0.356 ns — Tablo 2/3/5); (ii) tür-farkı-kilit (sukraloz-vs-stevia W3-BMI **0.906 ★** + W0 0.897 + W6-kilo 0.774 ns — Tablo 4; doğal-vs-yapay-tat-farkı YOK); (iii) EI-azalması (Stamataki Tablo 3: −292.8 vs +4.36, Δ-grup p=0.045; Session×Group 0.114 ns — tatlı-tat EI-artırmadı); (iv) iştah-kilit (Tablo 4: tatlı-isteği-grup 0.807 ns + Session×Group 0.037; tuzlu-grup 0.006 — stevia craving-artışı YOK, kilo-koruma −0.22 vs +0.89 p=0.040 ile aynı-makalede).
- Doz-negatif-kontrolü KISMEN (Daher iki-tür-dozu var ama doz-sürekli-değil; Stamataki tek-doz — doz-yanıt YOK); plasebo-tat-negatif-kontrolü YOK (Stamataki açık-etiketli; Daher körlük-YOK); obez/çocuk-negatif-kontrolü YOK (her ikisi de normal/lean-sağlıklı — VA-172-trend-borcu).
- T256 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Daher küçük-n (7/7/6; güç-hesabı YOK — yazar-şerhi "appropriate tests" §4–§5); kısmi-randomizasyon (kontrol tahsisli, NNS-tüketiciler random — seçim-kanalı §2.3 Peters-atfı); körleme YOK; 6-hafta-kısa; normal-BMI-sağlıklı (obez-sürücüye genellenemez); Beyrut/Mount-Lebanon-tek-bölge; vücut-kompozisyonu YOK; cinsiyet-analizi YOK. Stamataki açık-etiketli + plasebosuz; birincil OGTT (kilo/EI sekonder — bu-kayıt sekonder-Fig'dir); serbest-diyet (Daher-izokalorikle-çelişir ama tamamlar); EI/iştah öz-bildirimli (3-günlük-günlük + TFEQ/CoEQ); n=28 (etkileşim-gücü-sınırlı: BMI-Session×Group 0.054 + EI-Session×Group 0.114 ns).
- **İstatistik sorunları:** çoklu-karşılaştırma-düzeltmesiz (Daher 4-grup × 3-zaman × 2-sonlanım + 4 Tablo-arası; Stamataki Session/Group/Session×Group × kilo/BMI/bel/EI/makro/iştah); Daher stevia-W0→W3-BMI-anlamlılığı (p=0.039) W0→W6'da-söner (p=0.138 — geçici-sinyal); Stamataki Δ-EI-grup-anlamlılığı (p=0.045) Session×Group-ns (p=0.114) ile-kilitlenemez; Tablo 4 tatlı-isteği-etkileşimi (p=0.037) çoklu-iştah-ölçeğinde izole (Group-ns 0.807).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Daher fon: USEK-kısmi + CNRS-L-doktora-bursu + FDC-ücretsiz-tatlandırıcı (tasarım/analiz/yazımda-rolü-YOK beyanı; §Acknowledgments/Funding); çıkar-çatışması YOK beyanı. Stamataki fon: BBSRC-doktora (1792811/BB/M011208/1) beyanlı (fullTextXML Funding); çıkar-çatışması bu-kayıtta Tablo-dışı (kayıt-eksikliği ZAYIFLIK'ta işaretli).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-uyumu V5-yöntem-atalarında (Higgins-6-hafta-tür-farksızlığı §4-atfı + Harrold-su-eşdeğerliği + Tate-CHOICE-kontrol-kaybı + Toews-plasebo-null — sayılar taşınmadı, peer-kayıtlarda).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V3+V4 Fig-sayıları "NNS kilo-yapar/sürüktür" + "tatlı-tat telafi-yedirir" + "doğal-vs-yapay-farkı-vardır" formlarını bu-örneklemlerde tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) gruplar-arası-tam-null: kontrol-stevia W6-kilo 0.540 + BMI 0.356 (Tablo 2) + kontrol-sukraloz W6-kilo 0.650 + BMI 0.336 (Tablo 3) + kontrol-birleşik W6-kilo 0.482 + BMI 0.274 (Tablo 5),
  - (ii) tür-farksızlığı: sukraloz-stevia W0-kilo 0.823 + W3-kilo 0.840 + W6-kilo 0.774 + W0-BMI 0.897 + **W3-BMI 0.906 ★** + W6-BMI 0.792 ns (Tablo 4),
  - (iii) izokalorik-kilitte kontrolle-aynı-kaybetme: kontrol −2.19 kg p=0.026 + sukraloz −1.53 kg p=0.028 + birleşik −1.39 kg p=0.02 vs stevia −1.24 kg p=0.183 ns (Tablo 1 + §3.2),
  - (iv) tatlı-tat-EI/craving-kilit: stevia-EI −292.8 vs +4.36 (Δ-grup p=0.045, Session×Group 0.114 ns) + kilo −0.22 vs +0.89 (Session×Group p=0.040) + BMI-grup p=0.035 + bel p=0.199 ns + tatlı-isteği-grup p=0.807 ns (Stamataki Tablo 2/3/4 + Fig 3).
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "NNS kilo-yapmaz/yaptırmaz" (Daher n=20 + 6-hafta + normal-BMI + Lübnan-tek-bölge + kısmi-random + körleme-YOK + CI-dışı-etki-dışlanamaz; Stamataki n=28 + açık-etiketli + sekonder-sonlanım + öz-bildirim-EI); "tat-karışması VA-172'de kapatıldı" (bu-çift normal/lean-sağlıklı + kısa-süreli + izokalorik/serbest-ikili — obez-çocuk + uzun-dönem + pazar-dozlu + eklemli-seri + PAF-tekrarına taşınamaz); "Higgins-12-hafta-sukraloz-farkı çözüldü" (kapalı + 12-hafta + obez-ağırlıklı — V5-borcu); "Suez-mikrobiyom-kilo-bağı çözüldü" (glisemi-sonlanımlı, kilo-YOK — ELENDİ, çözülmedi)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Higgins 2019 tam-metin (4-LCS-vs-sukroz Tablo/Fig, 12-hafta sukraloz-negatif-yön + EI/craving-ayrışması; paywall borcu) · Harrold 2023 SWITCH tam-metin (su-vs-NNS Tablo/Fig, 12-hafta + 52-hafta; açık-erişim-olasılıklı) · Tate 2012 CHOICE tam-metin (PMC3632875 açık; kontrol-kaybı Tablo/Fig) · Wen 2026 SRMA tam-metin (mixed/aspartam-alt-grup MD −0.89/−1.03; heterojenlik) · Suez-2022 replikasyonları (Wulandari-2026 sukraloz-null + Kalin-2026 sakarin-klemp-null — heterojenlik-lehine)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) izokalorik-kilitli + kör + plasebo-kontrollü + obez-ağırlıklı + ≥12-ay + vücut-kompozisyonlu (DXA) + cinsiyet-katmanlı + NNS-tür-ayrımlı (sukraloz/stevia/aspartam) + tat-craving-günlüklü + eklemli-tüketim-obezite-serili + PAF-tahminli prospektif-RKÇ tekrarı gerekli — VA-172'nin açık-borcu sürer (eklemli-seri + PAF + uzun-dönem-tür-farkı)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(sucralose%20OR%20stevia%20OR%20%22non-nutritive%20sweetener%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20difference%22%20OR%20%22no%20effect%22)&format=json&pageSize=5&resultType=core
# hitCount=226 (2026-11-06) · ilk-sıra 40708781 (Daher 2025, bu kaydın Fig-kaynağı-1)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(sweet%20taste%20OR%20stevia%20OR%20sucralose)%20AND%20TITLE_ABS:(compensation%20OR%20%22energy%20intake%22%20OR%20craving)&format=json&pageSize=5&resultType=core
# hitCount=700 (2026-11-06) · ilk-sıra bariatrik-tat (konu-dışı; Fig-kaynağı ilk-sıra DEĞİL, bu kayıt PMID 33036155)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A40708781&format=json&resultType=core
# hitCount=1 (2026-11-06) · Daher, DOI 10.1002/fsn3.70691, PMCID PMC12288618, inPMC=Y, isOpenAccess=Y, hasSuppl=Y, hasData=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A33036155&format=json&resultType=core
# hitCount=1 (2026-11-06) · Stamataki, DOI 10.3390/nu12103049, PMCID PMC7600789, inPMC=Y, isOpenAccess=Y, hasSuppl=Y, hasData=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12288618/fullTextXML
# Daher tam-metin (bu turda okundu)
# §3.1: n=20 (7/7/6; birleşik 13); yaş 25.95±4.99; 7E+13K; bazal kilo 60.59/61.74/62.97/62.31; BMI 22.75/23.27/23.39/23.33
# Tablo 1: kontrol W0→W6 -2.19 p=0.026; sukraloz -1.53 p=0.028; stevia -1.24 p=0.183 ns; birleşik -1.39 p=0.02; BMI kontrol p=0.02, sukraloz p=0.017, stevia p=0.138 ns, birleşik p=0.010
# Tablo 2: kontrol-stevia kilo 0.670/0.717/0.540; BMI 0.604/0.648/0.356
# Tablo 3: kontrol-sukraloz kilo 0.798/0.821/0.650; BMI 0.569/0.618/0.336
# Tablo 4: sukraloz-stevia kilo 0.823/0.840/0.774; BMI 0.897/0.906★/0.792
# Tablo 5: kontrol-birleşik kilo 0.672/0.723/0.482; BMI 0.514/0.595/0.274
# §3.3/§4: 14-karşılaştırma-tamamı-ns + izokalorik-kilit + ters-nedensellik-şerhi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7600789/fullTextXML
# Stamataki tam-metin (bu turda okundu)
# Tablo 1: yaş 25(6)/25(4); kilo 59.50/57.83 p=0.428; BMI 21.71/20.73 p=0.122; bel 71.64/70.57 p=0.651; kadın 11/11
# Tablo 2: kilo Δ -0.22(0.32) vs +0.89(0.39), Session×Group p=0.040, Group p=0.026; BMI Δ -0.09 vs +0.31, Group p=0.035, Session×Group p=0.054 ns; bel p=0.199 ns
# Tablo 3: EI 1659→1366 Δ-292.8(78.81) vs 1674→1678 Δ+4.36(124.8), Δ-grup p=0.045, Session×Group p=0.114 ns
# Fig 3: kilo + EI + korelasyon (*p=0.003 EI-işareti); Tablo 4: tatlı-isteği Group p=0.807 ns, Session×Group p=0.037
```

(End of file — T416 VA-172 K5, 2026-11-06)
