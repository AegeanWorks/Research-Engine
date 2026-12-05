# VA-177 K5 — EMÜLGATÖR-KİLO-NULL-KARŞITI + UPF-KARIŞMASI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T419 VA-177 K5):** Tek görev — emülgatör-kilo-null-karşıtı + UPF-karışması Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–3 + Fig 1 atıflarından (`PMC12935198/fullTextXML`, bu turda okundu). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Doğrudan emülgatör→prospektif-kilo Fig-kanıtı bu turda YOKTUR (kesit-tasarım; Atary-2026 izlem-süresi taşımaz). Bu turun en güçlü Fig-düzeyli emülgatör-kilo-null + UPF-ayrıştırma kanıtı Atary-Sheetryt 2026'dır (açık erişim, FFQ-katkı + öz-bildirim BMI + MD/SHED/UPF-paylaşımı + 4-modelli ayarlı regresyon; karragenan 4 modelde de null). Kilo-delta Fig'i DEĞİLDİR — kesitsel-null + UPF/örüntü-karışması mekanik köprüsüdür; sınır V5'te kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2/3 + Results-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T419 VA-177 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2022–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:(emulsifier OR carrageenan OR carboxymethylcellulose OR polysorbate) AND TITLE_ABS:(obesity OR BMI OR weight) AND TITLE_ABS:(null OR "no association" OR "no difference" OR "no effect")` → **hitCount 1020** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Atary-Sheetryt 2026 PMID 41739765 / PMCID PMC12935198 — bu kaydın Fig-kaynağı; diğerleri: broyler-yem emülgatör-büyüme, dondurma-reolojisi, yaşam-tarzi-RKÇ + 1 konu-dışı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(emulsifier%20OR%20carrageenan%20OR%20carboxymethylcellulose%20OR%20polysorbate)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20%22no%20difference%22%20OR%20%22no%20effect%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (UPF-karışması avı):** `TITLE_ABS:(emulsifier OR carrageenan) AND TITLE_ABS:(obesity OR BMI OR weight) AND TITLE_ABS:(UPF OR "ultra-processed" OR confounding OR confounder)` → **hitCount 5** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra yine Atary-2026; diğerleri: maternal-emülgatör fare, derleme, karragenan-derleme, ağrı-konfounder sıçan — insan-UPF-ayrıştırması yalnızca Atary'de Fig-düzeyli)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(emulsifier%20OR%20carrageenan)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)%20AND%20TITLE_ABS:(UPF%20OR%20%22ultra-processed%22%20OR%20confounding%20OR%20confounder)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:41739765 → 1 (Atary 2026, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`) · EXT_ID:34774538 → 1 (Chassaing-FRESH 2022, `inPMC=Y`, `isOpenAccess=Y`) · EXT_ID:39593091 → 1 (Wagner 2024, `inPMC=Y`, `isOpenAccess=Y`) · EXT_ID:40816342 → 1 (FOAM/Wellens 2026, `inPMC=N`, `isOpenAccess=N` — kapalı, sayı ALINMADI)
- **Tam-metin erişimi:** `PMC12935198/fullTextXML` OKUNDU (bu tur, Tablo 1/2/3 + Fig 1 atfı + Results-metin §3; sayıların tamamı buradan) · `PMC9639366/fullTextXML` bu turda HTTP-500 (FRESH Fig-borcu — V5'te yöntem-atası olarak anıldı, sayı taşınmadı) · `PMC11590543/fullTextXML` bu turda çekildi-doğrulandı (Wagner açık-erişim; Fig/Tab satır-çekimi bu tura sığmadı — V5-borcu, sayı taşınmadı) · FOAM kapalı-erişim (`isOpenAccess=N` — abstract-sayısı ALINMADI)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** The associations of dietary exposure to selected food additives with dietary patterns and overweight.
- **Yazarlar / yıl / dergi:** Atary-Sheetryt I, Shahar DR, Ben-Avraham S, Avital K, Tepper S / 2026 / PLoS One 21(2):e0341825
- **DOI / PMID:** 10.1371/journal.pone.0341825 / 41739765 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC12935198, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin XML; Tablo 1–3 + Fig 1 atfı + §3 Results-metin okundu; Tablo-düzeyi kanıt)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=Y`; Appendix 1 ADI-karşılaştırma + Appendix 2 UPF-pay + Appendix 3 makro — yalnızca ana-metin atıfları alındı, ham satır-satır okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T419 VA-177 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3z (insan, gözlemsel kesit-anket; maruziyet FFQ-tahmini katkı-mg/gün, sonlanım öz-bildirim boy/kilo BMI; izlem-süresi YOK — prospektif DEĞİL)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = FFQ + maksimum-izin-düzeyli katkı-tahmini (karragenan ~191–205 mg/gün; total katkı ~307–380 mg/gün; ortalama alım JECFA-ADI altı, Appendix 1) ; insanda ölçülen aralık = aynı toplum-diyeti maruziyeti ; oran ≈ 1 kat
- **İlgili katman(lar):** L1 (organizma-düzeyi maruziyet/sonlanım: katkı-mg/gün + BMI>25) + L7 (diyet-örüntü: MD/SHED/UPF-paylaşımı — UPF-karışması kanalı)
- **İlgili hipotez kartı/kartları:** VA-177 (emülgatör→adiposite; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-UPF (test edilen: emülgatör-sinyali UPF/örüntü-vekilinden ayrışıyor mu) + M-OBS (gözlemsel kesit — nedensellik kurmaz)

## TASARIM

- **Model sistemi:** insan popülasyonu; Tel-Hai kohort-çerçeveli kesit (İsrail, Yahudi+Arap, 19–65 yaş); Şubat-2021–Mart-2022 telefon+anket
- **n:** toplam 924 yanıt (622 normal %67,3 / 302 excess %32,7) ; **biyolojik replikat** yok (kesit) / teknik replikat yok
- **Süre:** tek-kesit (FFQ geçmiş-1-yıl; izlem-süresi 0)
- **Maruziyet / müdahale:** 116-madde FFQ → 507-gıda-kompozisyon DB (maksimum-izin-düzeyi) → günlük katkı-mg/gün: E202 sorbat, E250/251/252 nitrat/nitrit, E280–283 propiyonat, E450–452 fosfat, E407 karragenan (max), E950 asesülfam-K, E951 aspartam, E952 siklamat, E955 sukraloz + total-tatlandırıcı + total-katkı; müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** normal-kilo (BMI≤25, n=622) vs excess-kilo (BMI>25, n=302); diyet-kontrolü regresyon-kovaryetli (MD-skoru, SHED-skoru, total-enerji, işlenmiş-gıda-ağırlığı, diyet-kompozisyonu)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (anket; SPSS-23 + Excel)
- **Birincil sonlanım (önceden belirlenmiş):** kilo-statüsü (normal vs excess, BMI eşiği 25)
- **Ölçüm yöntemi:** öz-bildirim boy/kilo → BMI; FFQ-sıklık × porsiyon × katkı-mg/100g (maksimum-izin); MD-skoru (Panagiotakos 11-grup 0–55) + SHED-indeksi; ki-kare/t-testi + tek-yön-ANOVA (Bonferroni) + Spearman-kolinearite + blok-yöntemli çok-değişkenli lojistik-regresyon
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt bilgisi yok; kesit-tasarım; ön-kayıt yok — sonlanım-kayması değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kesit-anketi — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 + Results-metin — Fig-düzeyi)

| Sonlanım | Sayı (oran / ort ± dağılım) | Kaynak |
|---|---|---|
| Yanıt | 924 analiz (622 normal %67,3 / 302 excess %32,7) | Tablo 1 + §3-metin |
| Cinsiyet (ağırlık-farkı) | erkek %44,9 (normal %65,1 / excess %34,9); kadın %55,1 (%69,2 / %30,8); p=0,204 | Tablo 1 |
| Yaş (ağırlık-farkı) | ≤30 %51,5 (%76,7 / %23,3); >30 %48,5 (%57,4 / %42,6); p<0,001 | Tablo 1 |
| Etnisite (ağırlık-farkı) | Yahudi %74,5 (%73,8 / %26,2); Arap %25,5 (%48,3 / %51,7); p<0,001 | Tablo 1 |
| Medeni-durum | evli %53 (%61,2 / %38,8); bekâr/boşanmış/dul/ayrı %47 (%74,2 / %25,8); p<0,001 | Tablo 1 |
| Eğitim | ≤12-yıl %21,6 (%75,0 / %25,0); akademik %78,4 (%65,2 / %34,8); p=0,01 | Tablo 1 |
| İstihdam | çalışan %83,2 (%65,0 / %35,0); çalışmayan %16,8 (%78,7 / %21,3); p=0,001 | Tablo 1 |
| Fiziksel-aktivite | ≤90-dk/hf %37,9 (%59,7 / %40,3); 91–240 %33,3 (%65,8 / %34,2); >240 %28,8 (%77,8 / %22,2); p<0,001 | Tablo 1 |
| Sigara | içmeyen %88,3 (%68,5 / %31,5); içen %11,7 (%58,3 / %41,7); p=0,038 | Tablo 1 |
| Diyet-örüntüsü | omnivor %59,7 (%66,7 / %33,3); vejetaryen/vegan/fleksiteryan %29,4 (%74,6 / %25,4); yüksek-hayvansal %10,8 (%51,0 / %49,0); p<0,001 | Tablo 1 |
| SHED-tertili | 1.tertil %22,5 (%47,6 / %52,4); 2.tertil %57,6 (%71,0 / %29,0); 3.tertil %19,9 (%78,0 / %22,0); p<0,001 | Tablo 1 |
| MD-skoru | düşük (12–30) %35,0 (%58,9 / %41,1); orta (31–35) %33,8 (%69,3 / %32,7); yüksek (36–50) %31,3 (%74,8 / %25,2); p<0,001 | Tablo 1 |
| Enerji-alımı | tüm 2025,24±880,22; normal 1985,69±852,26; excess 2106,97±931,33 kcal/gün | Tablo 1 |

### V2. Emülgatör-kilo-null — ham-tabakalama (Tablo 2 — Fig-düzeyi; **karragenan-null ★**)

| Katkı (mg/gün, ort±SD) | Normal (n=622) | Excess (n=302) | p (t-testi) + %95 CI | Kaynak |
|---|---|---|---|---|
| E202 potasyum-sorbat | 73,33±58,86 | 82,98±67,08 | p=0,033 (CI −18,55 – −0,77) | Tablo 2 |
| E251/E252/E250 nitrat/nitrit | 0,36±0,98 | 0,49±1,09 | p=0,071 (CI −0,27 – 0,01) | Tablo 2 |
| E282 potasyum-propiyonat | 66,56±74,10 | 67,27±81,25 | p=0,894 (CI −11,25 – 9,82) | Tablo 2 |
| ★ **E407 karragenan (max)** | **191,22±216,99** | **205,02±231,20** | **p=0,375 (CI −44,32 – 16,73) NULL** | **Tablo 2** |
| E450/451/452 fosfat | 119,20±142,90 | 160,44±181,29 | p=0,001 (CI −64,63 – −17,86) | Tablo 2 |
| E955 sukraloz | 3,68±12,30 | 4,36±12,43 | p=0,428 (CI −2,39 – 1,01) | Tablo 2 |
| E950 asesülfam-K | 18,12±55,98 | 26,33±59,77 | p=0,041 (CI −16,09 – −0,33) | Tablo 2 |
| E952 siklamik-asit | 0,99±3,39 | 1,18±3,43 | p=0,402 (CI −0,67 – 0,27) | Tablo 2 |
| E951 aspartam | 24,67±90,39 | 37,44±100,29 | p=0,052 (CI −25,67 – 0,13) | Tablo 2 |
| Total-tatlandırıcı | 47,45±149,74 | 69,32±161,01 | p=0,043 | Tablo 2 |
| Total-katkı | 306,89±261,95 | 380,50±315,49 | p<0,001 (CI −112,23 – −34,99) | Tablo 2 |

### V3. UPF-karışması ayrıştırması (Results-metin + Tablo 1/Fig 1 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| UPF-enerji-paylaşımı (normal vs excess) | 0,22±0,11 vs 0,21±0,10; p=0,441 NULL (UPF-paylaşımı ağırlık-gruplarında AYNI) | Results-metin (Appendix 2 atfı) |
| UPF-katkısı | UPF toplam-enerjinin ~%22'si (tüm-örneklem) | Results-metin |
| Ortalama-katkı ADI-karşılaştırması | incelenen katkıların ortalaması JECFA-ADI altında (sayısal Appendix 1 — ana-metin atfı) | Results-metin |
| Makro-örüntü (excess-yönü) | excess-grupta total-şeker + protein + total-yağ + doymuş-yağ + kolesterol + trans-yağ + sodyum daha-yüksek (hepsi p<0,05; %enerji olarak da) | Results-metin (Appendix 3 atfı) |
| Fig 1 (kaynak-haritası, sayı-çıkarımsız) | aspartam/asesülfam-K → diyet-içecek; nitrit → işlenmiş-et/pastrami; fosfat → işlenmiş-et/yoğurt/nugget/pastrami; propiyonat → tam-buğday-ekmek; sorbat → sert-peynir/ekmek/dolgulu-hamur | Fig 1 başlık/atfı |
| MD-katmanlı katkı (ANOVA) | nitrit düşük-MD'de yüksek (p<0,001); fosfat aynı-yön (p<0,001); total-katkı aynı-yön (p<0,001); propiyonat MD-uyumu-arttıkça ARTAR (p<0,001) | Results-metin |
| Demografik-karıştırıcı | yaş/etnisite/MD-uyumu hem katkı-alımı hem obeziteyle korele (Tablo 1 p<0,001'leri) | Tablo 1 + Results-metin |

### V4. Ayarlı-null — çok-değişkenli lojistik (Tablo 3 — Fig-düzeyi; **en-güçlü-null ★**)

| Değişken | M1 OR (%95 CI) p | M2 OR p | M3 OR p | M4 OR p | Kaynak |
|---|---|---|---|---|---|
| Potasyum-sorbat E202 | 1,001 (0,998–1,003) p=0,472 | 1,001 (0,999–1,004) p=0,387 | 1,001 (0,998–1,004) p=0,536 | 1,001 (0,998–1,004) p=0,632 | Tablo 3 |
| Sodyum-nitrat E250_3G | 1,305 (1,091–1,562) p=0,004 | 1,227 (1,001–1,488) p=0,038 | 1,285 (1,045–1,579) p=0,017 | 1,235 (0,996–1,530) p=0,054 | Tablo 3 |
| Fosfat E450/1/2_4G | 1,243 (0,979–1,577) p=0,074 | 1,032 (0,785–1,357) p=0,820 | 0,932 (0,693–1,251) p=0,638 | 0,788 (0,561–1,106) p=0,168 | Tablo 3 |
| ★ **Karragenan E407_6G** | **0,952 (0,862–1,052) p=0,334** | **1,043 (0,938–1,161) p=0,438** | **1,048 (0,936–1,174) p=0,638** | **1,101 (0,958–1,265) p=0,176** | **Tablo 3** |
| Total-tatlandırıcı _3G | 1,370 (1,087–1,726) p=0,008 | 1,632 (1,275–2,090) p<0,001 | 1,729 (1,318–2,244) p<0,001 | 1,860 (1,379–2,508) p<0,001 | Tablo 3 |

### V5. Fig-borcu (tam-metinsiz/taslaklar — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Chassaing-FRESH 2022 (PMID 34774538 / PMC9639366): insan kontrollü-besleme CMC-RKÇ (n=16: 9 emülgatörsüz + 7 CMC 15 g/gün × 11 gün); `fullTextXML` bu turda HTTP-500; Fig1C-D kilo + Fig5 enkroachment sayıları BU kayda TAŞINMADI (VA-177 K5a'daki Fig-çekim yöntem-atası olarak anıldı).
- Wagner 2024 (PMID 39593091 / PMC11590543): karragenan çapraz-RKÇ (n=20 erkek, 27,4±4,3y, bazal BMI 24,5±2,5, 250 mg sabah+akşam ×2 hf); açık-erişim doğrulandı; Fig/Tab satır-çekimi bu tura sığmadı — sayı ALINMADI.
- FOAM/Wellens 2026 (PMID 40816342): 5-emülgatör plasebo-kontrollü RKÇ (n=60, 2-hf EFD + 4-hf brownie-ekleme); kapalı-erişim (`isOpenAccess=N`) — abstract-sayısı ALINMADI.
- Salame-2024 NutriNet-Santé (PMID 38663950): emülgatör→T2D prospektif kohort; sonlanım diyabet (adiposite DEĞİL) — SONLANIM-TAVANI, sayı taşınmadı.
- S_K5a ilk-sıra-dışı broyler/dondurma/yaşam-tarzi kayıtları: insan-adiposite vekili DEĞİL — sayı taşınmadı.

- **Dağılım ölçüsü:** ort±SD (katkı-mg/gün, enerji-kcal, UPF-paylaşımı) + satır/sütun-% + t/ki-kare-p + OR + %95 CI ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz prevalans excess %32,7 (302/924); karragenan mutlak 191,22 vs 205,02 mg/gün (Δ +13,80 mg/gün, p=0,375); UPF-paylaşımı mutlak 0,22 vs 0,21 (Δ −0,01, p=0,441); total-katkı 306,89 vs 380,50 mg/gün (Δ +73,61, p<0,001)
- **Doz–yanıt (K4):** tek-kesit FFQ-sürekli ama doz-eğrisi raporlanmadı; Table 3 _6G/_3G/_4G katmanları doz-basamaklı DEĞİL (maruziyet-tertil-kodlaması, monotonluk değerlendirilemez)
- **Zaman seyri:** 0-yıl (izlem yok); ara-nokta yok
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar OR/CI verdi; ham-farkın havuz-SD ile d'si uydurulmadı); karragenan M4 OR 1,101 CI 0,958–1,265 (dar-null bandı)
- **Dropout / kayıp veri:** 924 analiz (yanıt-oranı telefon-tarama-dışı bırakmayla koşullu; ayarlı-model n'i Tablo 3'te blok-yöntemli — eksik-veri-dışı n raporlanmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 kaynak-haritası (gıda→katkı akışı, sayı-çıkarımsız); Appendix 1 ADI-tablosu + Appendix 2 UPF-pay-tablosu + Appendix 3 makro-tablosu (ana-metin atfı, ham satır-satır okunmadı)

## ALEYHTE-VERİ (BU K5'TA LEHTE-NULL) ⟵ *kural gereği dolu; yorum yok, sayı-V2/V3/V4'ten*

- Karragenan ham-null: 191,22±216,99 vs 205,02±231,20 mg/gün, p=0,375 (Tablo 2).
- Karragenan ayarlı-null (4 modelde sebat): M1 0,952 p=0,334; M2 1,043 p=0,438; M3 1,048 p=0,638; M4 1,101 (0,958–1,265) p=0,176 (Tablo 3) — **en-güçlü-null-sayı ★**.
- UPF-paylaşımı-null: 0,22±0,11 vs 0,21±0,10, p=0,441 (Results-metin).
- Fosfat çöküşü (karışma-demonstrasyonu): ham p=0,001 → M4 p=0,168 (Tablo 2→3).
- Sorbat ayarlı-null: 4 modelde p=0,387–0,632 (Tablo 3).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V4) Emülgatör-sınıfından karragenan bu örneklemde kilo-statüsüyle İLİŞKİSİZDİR: ham p=0,375 + 4 ayarlı-modelde OR 0,952–1,101 aralığında p=0,176–0,638 (CI'lar 1'i kapsar). Demografi + yaşam-tarzi + diyet-kompozisyonu + MD/SHED + total-enerji + işlenmiş-gıda-ağırlığı ayarına rağmen null sebat eder — tek-model-null DEĞİL, 4-modelli sebat-nulldur.
  - (V3) UPF-karışması bu-kayıtta TEST-EDİLDİ: UPF-enerji-paylaşımı gruplarda AYNI (p=0,441) + makro-örüntü excess-yönlü (p<0,05'ler) + MD/SHED-tertilleri ağırlıkla ters-yönlü (p<0,001'ler) + fosfatın ham-anlamlılığının (p=0,001) ayarlıda sönmesi (M4 p=0,168). Yani "katkı-farkı" UPF-paylaşımından DEĞİL, spesifik-gıda-kaynağı + genel-diyet-kalitesi + demografi paketinden sürüklenir — emülgatör→kilo okuması UPF/örüntü-vekilinden ayrışmaz.
  - (V1) Maruziyet E1-köprüsü kuruludur (oran ≈1; ADI-altı gerçek-diyet maruziyeti) — doz-bilinmiyor borcu bu-kayıt-içi kapanır (bu-kayıt-içi; prospektif-kilo-sonlanımına taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Bu çalışma prospektif DEĞİLDİR (izlem 0) — karragenan-null'unu "karragenan kilo-yapmaz" diye OKUMA. Temporalite yok (K7); ters-nedensellik açık (excess-kilo → işlenmiş-gıda-seçimi).
  - M4 OR 1,101'in CI'sı (0,958–1,265) üst-yönü dışlamaz — "etkisizlik-kanıtı" DEĞİLDİR; güç-sınırlı kesit-null'dur (n=924 ama excess 302; FFQ-maksimum-izin tahmin-hatası).
  - Total-tatlandırıcı OR'ları (1,370→1,860, p<0,001'ler) emülgatör-null'unu "doğrular" DEĞİLDİR — iki ayrı-sınıftır; tatlandırıcı-pozitifi karragenan-null'una taşınamaz.
  - Fosfat-çöküşü (p=0,001→0,168) "fosfat etkisizdir" DEMEK DEĞİLDİR (ayar-modeli aşırı-ayar riski + kolinearite; kesit-tasarım yön-kuramaz).
  - UPF-paylaşımı-null'u (p=0,441) "UPF kilo-yapmaz" DEMEK DEĞİLDİR (tek-örneklem, öz-bildirim-boy/kilo, FFQ-katkı-tahmini, enerji-paylaşımı-vekil).
- **Nedensellik etiketi (K6):** KORELE (ham-katkı-farkları) → AYARLI-NULL (karragenan) · **Gerekçe:** kesit-anket; maruziyet-manipülasyonu yok; zaman-önceliği kurulamaz; ayarlı-OR'lar konfounder-kontrolü taşır ama nedensellik kurmaz. Emülgatör-kilo sorusuna katkısı "kesitsel-null + UPF/örüntü-ayrıştırma-yöntemi" düzeyindedir.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kesit) ; ayrıştırıcı veri yok — ancak V3'teki UPF-paylaşımı-null + MD/SHED-ters-yönü + fosfat-çöküşünün BİRLİKTELİĞİ, ham-katkı-farklarının diyet-örüntü-vekilinden sürüklendiği şüphesini GÜÇLENDİRİR, emülgatör-lehine okumayı ZAYIFLATIR.
- **İnsana çeviri mesafesi:** doğrudan insan + gerçek-diyet-maruziyeti + ADI-altı (E1) — maruziyet-mesafesi KISA; ancak ölçüm-mesafesi ORTA (öz-bildirim boy/kilo + FFQ-maksimum-izin-tahmini + etiket-dışı/maruziyet-sınıflama-hatası); tasarım-mesafesi BÜYÜK (kesit → prospektif-kilo-trajektorisine taşınamaz).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "Güvenlik-limitleri aşılmasa da katkı-maruziyeti (koruyucu/stabilizan/tatlandırıcı, dahil karragenan) obeziteyle ilişkili; UPF-ötesi diyet-kılavuzu gerekir; MD-uyumu/demografi karıştırıcıları kabul edildi; nedensellik için prospektif + biyobelirteç gerekir."
- **Veriyle uyumlu mu:** kısmen (Tablo 2 total-katkı/total-tatlandırıcı ham-farkları + Tablo 3 tatlandırıcı/nitrat ayarlı-pozitifleriyle uyumlu; AMA karragenan ham+ayarlı-null + UPF-paylaşımı-null ile kısmi-uyumsuz — yazarların karragenan-özgül cümlesi Fig-desteğinden geniştir) · **Fark nerede:** yazar-özeti katkı-sınıflarını birleştirir; Tablo 2/3 karragenanı (E407) her-düzeyde null tutar (p=0,375; M4 p=0,176); UPF-paylaşımı-null'u (p=0,441) özet-cümlede yer almaz.

## UPF ELE ALIŞI (VA-177 zorunlu notu)

- Çalışmanın UPF-boyutu = enerji-paylaşımı-vekil (~%22) + MD/SHED-örüntü-skorları + işlenmiş-gıda-ağırlığı-kovaryeti + Fig 1 kaynak-haritası; **UPF-dışı emülgatör-izolasyonu YOK, katkı-biyobelirteci YOK.**
- UPF/emülgatör-karışması bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) UPF-paylaşımı-null (0,22 vs 0,21, p=0,441 — paylaşım-özgüllüğü YOK); (ii) örüntü-tabakası (MD-düşük/SHED-1.tertil/yüksek-hayvansal/düşük-aktivite excess-yönlü, p<0,001'ler — katkı-farkının taşıyıcısı örüntü-paketi); (iii) ayarlı-çöküş (fosfat p=0,001→0,168; sorbat 4-model-null; karragenan 4-model-null — ham-sinyalin ayar-dayanımı YOK).
- Karragenan-negatif-kontrolü VAR (E407_6G 4-model-null) — emülgatör-özgüllük iddiası bu-kayıtta test-edildi ve null bulundu (özgüllük-lehine-değil, genel-kesit-null-lehine).
- T243 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** kesit-tasarım (neden-sonuç kurulamaz); öz-bildirim boy/kilo (BMI) + FFQ-katkı-tahmini (maksimum-izin-düzeyi, etiket-dışı ürün + marka-varyasyonu + doğal-emülgatör DB-dışı); UPF-paylaşımı enerji-vekil (gramaj/katkı-yükü-değil); izlem-süresi 0 (prospektif-sinyal üretemez).
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi yok (Tablo 2'de 11 katkı-testi; Tablo 3'te 5 değişken × 4 model); küçük-hücre riski (Arap-excess, yüksek-hayvansal); ayarlı-modelde blok-sıralama + aşırı-ayar/kolinearite riski (MD/SHED/total-enerji/işlenmiş-ağırlık birlikte); eksik-veri n'i raporlanmadı; total-tatlandırıcı CI-dizgisi (-0,74 – -0,18) ölçek-tutarsız (birim-notu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Competing-Interests: yok (fullTextXML author-notes); İsrail Sağlık-Bakanlığı + Tel-Hai örneklemi.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); karragenan-null yönü Wagner-2024 genel-null + FRESH-kilo-null + FOAM-metabolik-null yönüyle uyumlu (V5-borcu, sayı taşınmadı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V4 Fig-sayıları "diyetsel karragenan kilo-statüsünü artırır" formunu bu-örneklemde tutmaz + V3 "katkı-farkı UPF-paylaşımından bağımsız emülgatör-sinyalidir" formunun UPF-paylaşımı-null + örüntü-paketi + fosfat-çöküşüyle tutulamayacağını gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Karragenan kilo-yapmaz/yaptırmaz" (izlem YOK + öz-bildirim + FFQ-tahmin-hatası + M4 CI üst-sınır 1,265); "UPF-karışması VA-177'de kapatıldı" (bu-örneklem Tel-Hai-kesiti + enerji-paylaşımı-vekil + biyobelirteçsiz — prospektif emülgatör-kilo-kohortuna taşınamaz); "FRESH/Wagner/FOAM çözüldü" (üçü-de V5-borcu; Fig-satır-çekimleri bu-kayıda alınmadı); "tatlandırıcı-emülgatör-eşdeğerdir" (iki-null/pozitif-denklik DEĞİLDİR)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) FRESH tam-metin (PMID 34774538 / PMC9639366 — Fig1C-D kilo + Fig5 enkroachment 2/7-vs-0/9 Tab/Fig; HTTP-500 borcu) · Wagner 2024 tam-metin (PMID 39593091 / PMC11590543 — OGTT/klemp Tab/Fig + BMI-etkileşim + zonulin/kalprotektin; satır-çekim borcu) · FOAM tam-metin (PMID 40816342 — 5-emülgatör SCFA/kalprotektin/CRP/LBP + kilo-stabilite Tab/Fig; erişim borcu) · Shah 2017 (PMID 28346062 — NHANES-maruziyet-isabit; paywall borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) emülgatör-maruziyet-biyobelirteçli + tekrarlı-kilo/BMI/bel/DXA prospektif kohort (karragenan/CMC/P80-ayrımlı, UPF-gramaj + MD/SHED + sosyoekonomik-katmanlı, ön-kayıtlı adiposite-sonlanımı — VA-177'nin açık-borcu sürer)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(emulsifier%20OR%20carrageenan%20OR%20carboxymethylcellulose%20OR%20polysorbate)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20%22no%20difference%22%20OR%20%22no%20effect%22)&format=json&pageSize=5&resultType=core
# hitCount=1020 (2026-11-06) · ilk-sıra 41739765 (Atary 2026, bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(emulsifier%20OR%20carrageenan)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)%20AND%20TITLE_ABS:(UPF%20OR%20%22ultra-processed%22%20OR%20confounding%20OR%20confounder)&format=json&pageSize=5&resultType=core
# hitCount=5 (2026-11-06) · ilk-sıra 41739765 (Atary, UPF-ayrıştırma Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A41739765&format=json&resultType=core
# hitCount=1 (2026-11-06) · Atary, DOI 10.1371/journal.pone.0341825, PMCID PMC12935198, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12935198/fullTextXML
# Atary tam-metin (bu turda okundu)
# Tablo 1: n=924, 622 %67.3 / 302 %32.7; yaş p<0.001; etnisite p<0.001; MD p<0.001; SHED p<0.001; enerji 1985.69±852.26 vs 2106.97±931.33
# Tablo 2: karragenan 191.22±216.99 vs 205.02±231.20 p=0.375 NULL; total-katkı 306.89±261.95 vs 380.50±315.49 p<0.001; fosfat p=0.001; sorbat p=0.033; asesülfam p=0.041
# Tablo 3: karragenan M1 0.952 p=0.334 / M2 1.043 p=0.438 / M3 1.048 p=0.638 / M4 1.101 (0.958-1.265) p=0.176 NULL; fosfat M1 p=0.074 → M4 p=0.168 çöküş; sorbat 4-model p=0.387-0.632 null
# Metin: UPF-pay 0.22±0.11 vs 0.21±0.10 p=0.441 NULL; UPF ~%22 enerji; katkı-ortalaması ADI-altı; excess-grupta makro (şeker/protein/yağ/sodyum) p<0.05 yüksek
```

(End of file — T419 VA-177 K5, 2026-11-06)
