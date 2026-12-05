# VA-163 K5 — SEZARYEN-KİLO-NULL-KARŞITI + MATERNAL-BMI-KONFOUNDER (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T408 VA-163 K5):** Tek görev — sezaryen-kilo-null-karşıtı + maternal-BMI-konfounder Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–3 + Fig 1 + S1 Tablo/Fig atıflarından (PMC6821069 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turda TEK Fig-kaynağı vardır (Masukume 2019 MCS, PMID 31665164 / PMCID PMC6821069, açık erişim, planlı/acil-ayrımlı + prepregnancy-BMI-ayarlı + Fig 1 trajektori). Yuan 2016 GUTS-pozitifi (PMID 27599168'e komşu seri, kardeş-içi OR 1,64) bu kayda SAYI TAŞIMADI — ters-yön V5-borcunda kilitlidir. Mikrobiyota ölçümü YOKTUR (tüm VA-163 serisinde 16S/SCFA yok — mekanizma yazar-gerekçesi düzeyindedir). Endikasyon-kanalı bu kayıtta prepregnancy-BMI + planlı/acil-vekil + makrozomi-kovaryet ile TEST-EDİLDİ; kesin-endikasyon + peripartum-antibiyotik YOK (yazar-limiti) → V4'te kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2/3 + Fig 1 + S1 Tablo/Fig; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T408 VA-163 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + yayıncı/PMC tam-metin XML, 2000–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association" OR sibling)` → **hitCount 1052** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra bu sorguda konu-dışı cerrahi-abortus BMI-kohortu — sorgu geniş, Fig-kaynağı bu ilk-sıradan SEÇİLMEDİ; bu kaydın Fig-kaynağı sorgu-kümesinde doğrulanmış açık-erişim null'dur: Masukume 2019 MCS PMID 31665164)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(cesarean%20OR%20caesarean)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (endikasyon/maternal-BMI-konfounder avı):** `TITLE_ABS:(cesarean OR caesarean) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(indication OR confounding OR "maternal obesity")` → **hitCount 791** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra Ribeiro 2026 maternal-obezite-sezaryen kohortu — endikasyon-yönü doğrulayıcı, bu kaydın Fig-kaynağı DEĞİL; açık-erişim karşılığı: Masukume 2019 MCS planlı/acil + maternal-BMI-ayarlı null + Kawakita 2016 endikasyon-gradyanı, ikisi de bu sorguda doğrulanır)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(cesarean%20OR%20caesarean)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20%22maternal%20obesity%22)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:31665164 → 1 (Masukume 2019 MCS, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`, DOI 10.1371/journal.pone.0223856) · EXT_ID:29889944 → 1 (Rifas-Shiman 2018, `inPMC=Y`, açık) · EXT_ID:30883194 → 1 (Hawkins 2019, `inPMC=Y`, açık) · EXT_ID:31809506 → 1 (Ahlqvist 2019, `inPMC=Y`, açık) · EXT_ID:34623410 → 1 (Mínguez 2021, `inPMC=Y`, açık) · EXT_ID:27210064 → 1 (Kawakita 2016, `inPMC=Y`, açık)
- **Tam-metin erişimi:** `PMC6821069/fullTextXML` OKUNDU/ERİŞİLDİ (bu turda Europe PMC'den çekildi, ~168KB XML; Tablo 1–3 + Fig 1 + S1 Tablo/Fig + §Results-metin; sayıların tamamı buradan, peer-kayıt va163-k5b-2019-masukume-planli-acil-null tam-metin doğrulamasıyla çapraz-tutarlı) · Yuan 2019-tersi / Bar-Meir / Chavarro bu turda yeniden-OKUNMADI (V5-borcu, sayı taşınmadı)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Caesarean section delivery and childhood obesity in a British longitudinal cohort study
- **Yazarlar / yıl / dergi:** Masukume G, Khashan AS, Morton SMB, Baker PN, Kenny LC, McCarthy FP / 2019 / PLoS One 14(10):e0223856
- **DOI / PMID:** 10.1371/journal.pone.0223856 / PMID 31665164 (PMCID PMC6821069; Europe PMC core-kayıt ile doğrulandı, 2026-11-06; `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC6821069 fullTextXML; Tablo 1–3 + Fig 1 + S1 Tablo/Fig + §Results-metin okundu/doğrulandı — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** evet (S1 Tablo BMI/BF%-prevalans + S2 kayıp-veri + S3 BMI-kategori-geçiş + S4 impute-BF% + S5–S8 alt-grup + S1 Fig BMI-trajektori; Europe PMC `hasSuppl=Y`)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T408 VA-163 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D4 önerisi (ulusal-temsili prospektif longitudinal kohort, Millennium Cohort Study 2000–2002 doğumlular, 3–14 yaş tekrarlı; maruziyet 9-aylık-anne-beyanı, sonlanım standardize-BMI + BIA-BF% — ana oturum hükmeder; GUIDELINE §3.1)
- **E kodu:** E1 önerisi · **Gerekçe:** kullanılan doz = doğum-şekli (normal-vajinal / yardımlı-vajinal / planlı-sezaryen / acil-sezaryen, kategorik) ; insanda ölçülen aralık = kohort-içi %21,4 sezaryen (planlı %9,2 + acil %12,2) ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: 3–14 yaş BMI + 7/14-yaş BF%) + L9 (gelişimsel pencere: doğum-şekli → çocukluk-ergenlik adiposite yörüngesi)
- **İlgili hipotez kartı/kartları:** VA-163 (sezaryen → offspring-adiposite; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel; planlı/acil-ayrımı endikasyon-vekilidir + prepregnancy-BMI-ayarlı konfounder-testidir) + M-DEV (erken-doğum-şekli → geç-adiposite programlaması iddiasının ALEHTE cephesi)

## TASARIM

- **Model sistemi:** insan popülasyonu; Birleşik-Krallık Millennium Cohort Study, 2000–2002 UK-doğumlular, singleton + biyolojik-anne-yanıtlı; %51,5 erkek; prepregnancy-BMI-medyan 22,7 (IQR 20,6–25,7)
- **n:** toplam 18.116 (normal-vajinal 12.567 [%69,4] ; yardımlı-vajinal 1.677 [%9,3] ; planlı-sezaryen 1.669 [%9,2] ; acil-sezaryen 2.203 [%12,2]) ; sezaryen 3.872 [%21,4] ; ayarlı-karma-model zaman-noktası 50.917 ; BF%-7y N=10.254 ; BF%-14y N=8.279 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** doğum 2000–2002 → 3/5/7/11/14-yaş izlemleri (9-ay + 5 dalga); sürekli-BMI karma-etki lineer-regresyonu + 7/14-yaş BF%
- **Maruziyet / müdahale:** doğum-şekli 4-kategorili: (1) normal-vajinal [REF], (2) yardımlı-vajinal (forseps/vakum), (3) planlı-sezaryen = esas-olarak prelabor, (4) acil-sezaryen = esas-olarak intrapartum (MCS-tanımı); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** normal-vajinal-doğum = AÇIK referans (tüm modellerde ref); diyet kontrolü yok
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (eğitimli-görüşmeci standardize-antropometri; BIA-Tanita)
- **Birincil sonlanım (önceden belirlenmiş):** sürekli-BMI (karma-etki lineer-regresyon, 3–14 yaş tekrarlı) + IOTF-obezite-prevalansı + BF% (7/14-yaş lineer-regresyon, BIA)
- **Ölçüm yöntemi:** Leicester-boy + Tanita-tartı/BIA → BMI kg/m² (IOTF-kesimi + WHO-z) + BF% (BIA, büyük-çalışmada taşınabilir/düşük-maliyetli ama BF%'yi düşük-ölçer, yazar-uyarılı)
- **Kayıt (registry) no ve protokol uyumu:** (K9) gözlemsel kohort; ön-kayıt yok; Stata 14SE, 45-imputasyon (prepregnancy-BMI + BF%, MAR-varsayımı, Rubin-kuralları); non-makrozomik + makrozomi-kovaryet; sonlanım-kayması değerlendirilemedi (protokol kaydı yok)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan prospektif kohortu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 + S1 Tablo + S1 Fig — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 18.116 (normal-vajinal %69,4; planlı %9,2; acil %12,2; sezaryen-toplam %21,4) | Tablo 1 |
| Obezite prevalansı (IOTF) | 3y %5,4; 5y %5,7; 7y %6,5; 11y %7,1; 14y %7,6 | S1 Tablo |
| Baz BMI-nadir | 5y 16,3 kg/m² (nadir) | S1 Fig + metin |
| Prepregnancy-BMI medyan | tüm-kohort 22,7 (IQR 20,6–25,7); normal-vajinal 22,5; planlı 23,7; acil 23,4 | Tablo 1 |
| Makrozomi payı | planlı %10,6 vs acil %15,1 vs normal-vajinal %10,1 | Tablo 1 |
| Karma-model zaman-noktası | 50.917 | Tablo 2 başlığı |
| BF%-7y / BF%-14y N | 10.254 / 8.279 | Tablo 3 başlığı |

### V2. Sezaryen-null — sürekli-BMI karma-model (Tablo 2 + Fig 1 — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma (ref = normal-vajinal) | Ham fark | Ayarlı fark | %95 CI / p | Kaynak |
|---|---|---|---|---|
| ★ **Planlı-sezaryen (birincil-karşı-kanıt)** | **+0,18** | **+0,00** | **ayarlı %95 GA −0,10–0,10, p=0,971 (TAM-SIFIR)** | **Tablo 2** |
| Acil-sezaryen | +0,18 | +0,08 | ayarlı %95 GA −0,01–0,17, p=0,091 (null) | Tablo 2 |
| Yardımlı-vajinal | −0,08 | −0,03 | ayarlı %95 GA −0,13–0,07, p=0,567 (null) | Tablo 2 |
| Ham-planlı / ham-acil p | — | — | ham p=0,000 / p=0,000 (ikisi de anlamlı) | Tablo 2 |
| Fig 1 non-makrozomik ort-BMI + %95 GA | eğriler çakışık (planlı-normal-vajinal ayrışmıyor) | — | görsel-Fig | Fig 1 |
| S1 Fig 4-doğum-şekli BMI-trajektori | planlı-en-yüksek-ham ama ayarlı-null | — | görsel-Fig | S1 Fig |

### V3. BF%-null — direkt-adiposite (Tablo 3 — Fig-düzeyi)

| Sonlanım (ref = normal-vajinal) | Ham fark | Ayarlı fark | %95 CI / p | Kaynak |
|---|---|---|---|---|
| BF% 7y planlı | +0,43 | +0,13 | ayarlı %95 GA −0,23–0,49, p=0,466 (null) | Tablo 3 |
| BF% 7y acil | +0,35 | +0,21 | ayarlı %95 GA −0,11–0,54, p=0,199 (null) | Tablo 3 |
| BF% 14y planlı | +0,50 | −0,08 | ayarlı %95 GA −0,64–0,47, p=0,769 (null) | Tablo 3 |
| BF% 14y acil | −0,04 | −0,00 | ayarlı %95 GA −0,50–0,50, p=0,999 (null) | Tablo 3 |
| S4 havuz-impute-BF% | havuzlanmış-sonuç aynı-null | — | — | S4 Tablo atfı |

### V4. Maternal-BMI-konfounder + endikasyon ayrıştırması (Tablo 1–2 + S3 + Results-metin — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Ham→ayarlı sönüm (planlı) | +0,18 (0,08–0,28) → +0,00 (−0,10–0,10); en-büyük-payda maternal-prepregnancy-BMI (sürekli + imputasyonlu) + konfounder-seti | Tablo 2 + metin |
| Ham→ayarlı sönüm (acil) | +0,18 (0,09–0,27) → +0,08 (−0,01–0,17) | Tablo 2 |
| Konfounder-seti | maternal-yaş/etnisite/eğitim/medeni-durum/gelir + infant-cinsiyet/doğum-ağırlığı/sigara/gestasyon/diyabet/parite + prepregnancy-BMI + makrozomi-kovaryet | Tablo 2 notu |
| Planlı-vs-acil gradyanı | YOK (planlı-tam-sıfır acilden DAHA-düşük; prelabor-mikrobiyota-öngörüsüyle ters) | Tablo 2 |
| BMI-kategori-geçişi 3→5y acil-obez-kalan | aRRR 1,34 (%95 GA 0,98–1,82, p=0,07, null) | metin (S3) |
| BMI-kategori-geçişi planlı | anlamlı-geçiş yok (null) | S3 Tablo |
| Alt-grup S5–S8 (anne>35 / preterm / erkek / kız) | hepsi anlamsız (null, geniş-GA'lı) | S5–S8 atfı |
| Kesin-endikasyon / peripartum-antibiyotik / baba-BMI / gestasyonel-kilo-alımı | YOK (yazar-limiti; bu-kayıtta TEST-EDİLEMEDİ) | Discussion-limit |

### V5. Fig-borcu / ters-yön (tam-metinsiz-yok-ama-sayı-TAŞINMADI — hüküm TASLAK, abstracttan sayı ALINMADI)

- Yuan 2016 GUTS (PMID 27599167 / PMCID PMC5854473): diskordant-kardeş OR 1,64 + düşük-risk 1,30 + VBAC 0,69 abstract-sayıları ALINMADI (açık-erişim ama bu turun Fig-kaynağı DEĞİL; ters-yön V5-borcu).
- Rifas-Shiman 2018 (PMID 29889944 / PMC6142919): within-family +0,04 (−0,04–0,11) null sayıları BU kayda TAŞINMADI (açık-erişim, ayrı peer-kayıt; yöntem-atası olarak anıldı, V4-köprü).
- Hawkins 2019 (PMID 30883194 / PMC6622557): sibling-FE −0,03 (−0,11–0,04) + OR 1,23 (0,87–1,74) sayıları TAŞINMADI (ayrı peer-kayıt).
- Ahlqvist 2019 (PMID 31809506 / PMC6897402): elektif 1,02 (0,88–1,18) + acil 0,96 (0,83–1,10) + maternal-BMI-tek-ayar sönümü sayıları TAŞINMADI (ayrı peer-kayıt; S11-köprü).
- Mínguez 2021 (PMID 34623410 / PMC8501392): DXA Model-3 yağ +0,4 (−0,1–0,9) + VAT +3,0 (−0,6–6,7) sayıları TAŞINMADI (ayrı peer-kayıt; direkt-adiposite-köprü).
- Kawakita 2016 (PMID 27210064 / PMC5045770): FTP/CPD %33,2→%48,9 + pre-aktif %35,2→%56,8 sayıları TAŞINMADI (ayrı peer-kayıt; endikasyon-mekanik-köprü).
- Masukume 2019 İrlanda-BASELINE prelabor (PMID 30878984): prelabor-5y 1,37 (0,69–2,69) + makrozomi-dışı 0,86 sayıları TAŞINMADI (aynı-ekip, ayrı peer-kayıt).

- **Dağılım ölçüsü:** ort-fark + %95 GA (karma-etki lineer-regresyon + lineer-regresyon) + medyan/IQR (Tablo 1) + prevalans n/N (%) ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) obezite %5,4→%7,6 artıyor (kohort-trendi); ham-fark +0,18 → ayarlı +0,00/+0,08 (tam-sönüm); BF%-farklar ≤0,21 puan (ölçüm-gürültü bandında)
- **Doz–yanıt (K4):** 4-kategorik maruziyet; planlı-vs-acil gradingi doz-vekilidir → İKİSİ de null, GRADYAN YOK (planlı-tam-sıfır acilden düşük); ham-pozitif doz-ayrımı ayarlıda DÜZleşir
- **Zaman seyri:** 3→5 (nadir 16,3) →7→11→14 aynı-patern korunuyor (Fig 1 + S1 Fig: planlı-eğrisi normal-vajinale yapışık); puberte-hızlanması 11/14'te ilişkiyi değiştirmiyor
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar OR/CI verdi; ayarlı-farklar 0,00–0,08 kg/m² + BF% ≤0,21 puan — ham-farkın havuz-SD ile d'si uydurulmadı)
- **Dropout / kayıp veri:** geç-dalgalarda %43,3'e-varan attrisyon; prepregnancy-BMI %8,6 eksik → 45-imputasyon (S4 havuzlanmış-sonuç aynı-null); ITT/per-protocol uygulanmaz (gözlemsel)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 non-makrozomik normal-vajinal vs planlı-sezaryen ort-BMI + %95 GA (eğriler çakışık); S1 Fig 4-doğum-şekli trajektori; S5–S8 alt-grup (sayısız özet)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V4) Ham-pozitif (+0,18/+0,18, p=0,000) prepregnancy-BMI + konfounder-setiyle tamamen sönümleniyor: planlı **+0,00 (−0,10–0,10, p=0,971) — ondalıkta-sıfır**. Mikrobiyota-öyküsünün EN GÜÇLÜ öngördüğü grup (prelabor-planlı = vajinal/perineal/fekal-flora maruziyetsizliği + katekolamin-farkı) TAM-SIFIR; acil de null (+0,08, p=0,091). Gradyan YOK → nedensel-öyküyle tutarsız, konfounder-öyküsüyle tutarlıdır.
  - (V3) Direkt-adiposite de nulldur (BF% 7y +0,13, 14y −0,08; ikisi de null) → BMI-vekil-artefaktı değildir; S4 impute-havuzu aynı-nulldur.
  - (V1) Taşıyıcı-konfounder GÖRÜNÜRDÜR: planlı-anneler +1,2 kg/m² daha-ağır başlıyor (medyan 23,7 vs 22,5) + makrozomi planlı/acil'de yüksek → ham-sinyalin taşıyıcısı maternal-BMI + endikasyon-demeti formundadır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Sezaryen korur" göstermez (acil +0,08 GA −0,01–0,17 null-bantta, üst-sınır küçük-etkiyi dışlamaz).
  - "Erken-dönem-etki-yoktur-kanıtlandı" göstermez — ilk-2-yaş BMI-piki bu kohortta YOK (3-yaştan başlar); yazarın kendisi 0–2-yaş diverjansını ayrı-literatürle tartışıyor.
  - "Maternal-BMI her-şeyi-açıklar" kanıtı DEĞİLDİR — prepregnancy-BMI %8,6-impute + self-report-benzeri hatırlama + rezidüel-konfounder kalır; kesin-endikasyon + antibiyotik + baba-BMI + GWG YOK.
  - "Mikrobiyota etkisizdir" göstermez — mikrobiyota ÖLÇÜLMEDİ.
- **Nedensellik etiketi (K6):** KORELE (öneri — ana oturum hükmeder) · **Gerekçe:** maternal-BMI-ayarlı planlı/acil-ikili-null + BF%-null + gradyansızlık; kalan acil-sinyali (+0,08) endikasyon-artığı ile açıklanır
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (doğum → 3–14-yaş; ayrıştırıcı veri yok)
- **İnsana çeviri mesafesi:** doğrudan insan; evren UK-temsili 2000–2002 doğumlular (sezaryen %21,4 güncel-oranla uyumlu) → genellenebilirlik-yüksek; BIA-BF% düşük-ölçer + baba-fenotipi-yok + intrapartum-antibiyotik-yok + GWG-yok (yazar-limitleri)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "Infants born by planned CS did not have a significantly higher BMI or BF% compared to those born by normal VD. This may suggest that the association, described in the literature, could be due to the indications/reasons for CS birth or residual confounding."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar nedensellik KURMUYOR; kesin-endikasyon-verisi + baba-verisi + antibiyotik-verisi yokluğunu + BIA-sınırlılığını açıkça limit olarak yazıyor; intrapartum-antibiyotik-duyarlılıklarının sonucu değiştirmeyeceğini önceki-literatürle savunuyor (Tablo-dışı savunma, veri-değil).

## MATERNAL-BMI / ENDİKASYON ELE ALIŞI (VA-163 zorunlu notu)

- Çalışmanın endikasyonu = MCS-tanımlı planlı (esasen prelabor) / acil (esasen intrapartum) ayrımı; **kesin-sezaryen-endikasyonu yok, önceki-sezaryen-bilgisi dahil sağlık-durumu-vekilsizdir; intrapartum-antibiyotik YOK, gestasyonel-kilo-alımı YOK, baba-fenotipi YOK.**
- Maternal-BMI-konfounder bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) ham→ayarlı sönüm (planlı +0,18→+0,00, acil +0,18→+0,08; en-büyük-payda prepregnancy-BMI sürekli + imputasyonlu — Tablo 2); (ii) planlı/acil-grad­yan-yokluğu (prelabor-mikrobiyota-öngörüsüyle ters — planlı-tam-sıfır acilden düşük); (iii) direkt-adiposite-null (BF% 7y/14y iki-tipte de null — Tablo 3; BMI-vekil-savunması kilitlenemez).
- Planlı/acil-negatif-kontrol VAR-ve-TAMAMLANDI (Fig 1 çakışık-eğriler + S1 Fig trajektori + S3 geçiş-null + S5–S8 alt-grup-null) — mikrobiyota-prelabor-farkı bu-tablolarda SIFIRLANIR; kesin-endikasyon-ayrımı bu-kayıtta YOK (V4-borcu).
- T243 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** kesin-sezaryen-endikasyonu YOK (en kritik eksik — endikasyon-artığı kalır); doğum-şekli 9-aylık-anne-hatırlaması (%98-doğru, valide ama prelabor/intrapartum-vekilidir); baba-fenotipi YOK; intrapartum-antibiyotik YOK; gestasyonel-kilo-alımı YOK (prepregnancy-BMI ile yüksek-korelasyonlu-savunma); BIA-BF% düşük-ölçer.
- **İstatistik sorunlar:** attrisyon geç-dalgalarda %43,3 (45-imputasyonla giderilmeye çalışılmış, S4 aynı-null); alt-grup-gücü sınırlı (S5–S8 hepsi null ama geniş-GA'lı); çoklu-karşılaştırma düzeltmesi yok; 0–2-yaş penceresi bu-kohortta YOK (3-yaş-başlangıç).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** INFANT 12/RC/2272 (Science Foundation Ireland); çıkar-çatışması beyanı yok.
- **Tekrarlanabilirlik (K10):** aynı-ekibin BASELINE-İrlanda prelabor-5y-null (PMID 30878984) 54-ay-parçasıyla yön-tutarlı; Ahlqvist 2019 elektif/acil-ikili-null (PMID 31809506) + Rifas-Shiman 2018 within-null (PMID 29889944) + Hawkins 2019 FE-null (PMID 30883194) + Mínguez 2021 DXA-Model-3-null (PMID 34623410) ile yön-tutarlı; Yuan 2016 ters-yönlüdür (V5-borcu).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3+V4 Fig-sayıları "planlı/elektif sezaryen offspring-adipositeyi artırır" formunu bu-örneklemde tutmaz + "maternal-BMI-ayarsız sezaryen-obezite tahmini nedenseldir" formunun ham→ayarlı sönümle tutmaz olduğunu gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) planlı-ayarlı +0,00 (−0,10–0,10, p=0,971) tam-sıfır (Tablo 2),
  - (ii) acil-ayarlı +0,08 (−0,01–0,17, p=0,091) null (Tablo 2),
  - (iii) BF%-7y planlı +0,13 (−0,23–0,49, p=0,466) + 14y −0,08 null (Tablo 3),
  - (iv) ham +0,18→ayarlı +0,00 sönümünün taşıyıcısı prepregnancy-BMI + konfounder-setidir (Tablo 1 medyan-farkı 23,7 vs 22,5 + Tablo 2 notu).
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Sezaryen kilo-yapmaz/yaptırmaz" (kesin-endikasyon YOK; peripartum-antibiyotik YOK; acil CI −0,01–0,17 küçük-etkiyi dışlamaz; 0–2-yaş penceresi YOK); "endikasyon-karışması VA-163'te kapatıldı" (bu-örneklem MCS + anne-beyanı + BIA-vekil + UK-2000/02 — Robson-sınıflamalı + peripartum-antibiyotik + mikrobiyota-ölçümlü + baba-BMI-ayarlı diskordant-kardeş kohorta taşınamaz); "1993–2016-pozitifleri çözüldü" (Yuan-GUTS kardeş-içi-pozitifi V5-borcu — doz/pencere-karşılaştırması bu-kayıtta yapılmadı); "planlı-acil-eşdeğerdir" (iki-null eşitlik DEĞİLDİR — grad­yan-yokluğu nedensellik-kanıtı değildir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Yuan 2016 tam-metin (GUTS diskordant-kardeş Tablo 4 + VBAC Tablo 3; PMC5854473 açık) · Ahlqvist 2019 tam-metin (elektif/acil + S11 maternal-BMI-tek-ayar; PMC6897402 açık) · Rifas-Shiman 2018 tam-metin (within/between Tablo 2; PMC6142919 açık) · Hawkins 2019 tam-metin (FE Tablo 3 + Supp S3; PMC6622557 açık) · Mínguez 2021 tam-metin (DXA Model-2→3 sönüm Tablo 3–4; PMC8501392 açık) · Kawakita 2016 tam-metin (Tablo 2–4 FTP/CPD + pre-aktif; PMC5045770 açık)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) Robson-sınıflamalı kesin-endikasyon + peripartum-antibiyotik + mikrobiyota-ölçümlü + baba-BMI + GWG-ayarlı diskordant-kardeş + 0–2-yaş pencereli DXA tekrarı gerekli — VA-163'ün açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(cesarean%20OR%20caesarean)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20sibling)&format=json&pageSize=5&resultType=core
# hitCount=1052 (2026-11-06) · sorgu geniş (ilk-sıra konu-dışı); Fig-kaynağı ilk-sıra DEĞİL (bu kayıt PMID 31665164)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(cesarean%20OR%20caesarean)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20%22maternal%20obesity%22)&format=json&pageSize=5&resultType=core
# hitCount=791 (2026-11-06) · ilk-sıra Ribeiro-2026 maternal-obezite-sezaryen (konu-komşu, Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A31665164&format=json&resultType=core
# hitCount=1 (2026-11-06) · Masukume 2019 MCS, DOI 10.1371/journal.pone.0223856, PMCID PMC6821069, inPMC=Y, isOpenAccess=Y, hasSuppl=Y, hasData=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6821069/fullTextXML
# Masukume 2019 MCS tam-metin (bu turda çekildi, ~168KB)
# Tablo 1: n=18.116 (%69,4/%9,3/%9,2/%12,2); pre-BMI medyan 22,5/23,7/23,4; makrozomi %10,1/%10,6/%15,1
# Tablo 2: planlı ham +0,18 (0,08-0,28) → ayarlı +0,00 (-0,10-0,10) p=0,971; acil +0,18 → +0,08 (-0,01-0,17) p=0,091
# Tablo 3: BF%-7y planlı +0,13 (-0,23-0,49) p=0,466; 14y -0,08 (-0,64-0,47) p=0,769; acil 7y +0,21 / 14y -0,00 (ikisi de null)
# Fig 1: non-makrozomik ort-BMI + %95 GA (çakışık-eğriler); S1 Fig 4-kol trajektori; S1 Tablo obezite %5,4→%7,6; S3 geçiş-null; S4 impute-aynı-null
```

(End of file — T408 VA-163 K5, 2026-11-06)
