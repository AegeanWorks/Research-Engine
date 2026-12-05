# ÇALIŞMA KAYDI — S01.14 T300-K5 sıkı-unimodal-null ADVERSARİAL avı (VA-196 turu)

> Tur-300 K5 (VA-196) adversarial karşı-kanıt avı · Soru S01.14: GLP-1RA altında bireysel makro-tercih dağılımı heterojen midir (Ö1), yoksa sıkı-unimodal-null mu geçerlidir (Ö4: dağılım DAR, herkes aynı yönde)? · şablon: `99_SABLONLAR/calisma-kaydi.md` · kural: figürler + supplementler kanıt sayılır, abstract asla kanıt sayılmaz; tam-metnine ulaşılamayan aday Fig-borcu yazılır, sayı uydurulmaz; heterojenite-lehte bulgular bu kayda YAZILMADI (brifing kuralı).
> Bu kayıt heterojenite hipotezine KARŞI yazıldı. Her şeyle hemfikir dönen av yeniden-brifinglenir — aşağıdaki öz-eleştiri ve Fig-borçları bu testin parçasıdır.

---

## ARAMA KÜNYESİ (VA-196 T300-K5, 2026-11-04)

- **Tam sorgu dizesi (tek, değiştirilmeden — görev dizesi):**
  `TITLE_ABS:(GLP-1) AND TITLE_ABS:(food preference OR macronutrient) AND TITLE_ABS:(null OR "no difference")`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2020-01-01 TO 2026-12-31]` (2020–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=<yukarıdaki>+AND+FIRST_PDATE:[2020-01-01+TO+2026-12-31]&format=json&pageSize=25&resultType=core` (cursorMark ile 3 dilimde çekildi)
- **hitCount:** **68** (2026-11-04; `resultType=core`); **68/68 başlık tarandı** (25 + 25 + 18)
- **Tekrar-üretim URL'si (GET, 1. dilim):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28GLP-1%29%20AND%20TITLE_ABS%3A%28food%20preference%20OR%20macronutrient%29%20AND%20TITLE_ABS%3A%28null%20OR%20%22no%20difference%22%29%20AND%20FIRST_PDATE%3A%5B2020-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core`
- **Bu kaydın seçimi:** Literal 68 vuruşta S01.14-ölçütünü (prospektif/RKÇ + gıda makro-tercih dağılımı + Fig-düzeyi bireysel-SD/range/waterfall) karşılayan **0 kayıt** vardır. En güçlü sıkı-null adayı bu yüzden sorgu-dışı köprüyle S01.14 evreninden kürate edildi: **Gibbons vd. 2021 (PMID 33184979, PMCID PMC7839771, OA)** — aşağıdaki detay kayıt bu makalenindir. Gerekçe: kör-plasebo-kontrollü prospektif RKÇ + başlığında `food preference` + 4-kategorili tercih-kırılımı (Fig 1B) + wanting + intake AYNI kohortta + tiksinme-kontrolü (Tab S2). Literal dizeye TAKILMAZ (doğrulandı: başlığında `GLP-1` yok; özetinde `null` / `"no difference"` literal yok) — bu, dizenin değil sorgu-disiplininin kaydıdır.
- **Özgüllük tuzağı notu:** Üçüncü kloz (`null OR "no difference"`) beslenme başlık/özetlerinde neredeyse hiç geçmediği için literal hit'lerin çoğunluğu `null` kelimesinin genetik-anlamıyla (`null mutant`, `null mice`, `null hypothesis`) eşleşen hayvan/genetik/anestezi/farmakovijilans kayıtlarıdır. Örnekler: PMID 42933595 (GHSR-deficient fare), PMID 39630884 (`Glp1r-Lepr` nöron fare), PMID 41032460 (anestezi-öncesi gastrik ultrason), PMID 40150111 (endoskopi güvenlik derlemesi). Bu kayıtların sayıları VERİ'ye girmedi.

---

## LİTERAL ADAYLAR (68 içinden gıda-bağlamlı 2; Fig-hükmü YOK — ikisi de ölçüt-dışı)

| # | Kayıt | Tasarım | Neden ölçüt-dışı / Fig durumu |
|---|---|---|---|
| L1 | Johnson vd. 2025, Obes Pillars (PMID 40852562 / PMCID PMC12369429, OA) — "Diet quality and nutrient distribution while using GLP-1RA: secondary cross-sectional analysis" | Kesitsel çevrimiçi anket sekonderi, GLP-1RA kullanan obezite-yetişkinleri, N=69 (yaş 49.6±12.3, BMI 35.9±9.1 kg/m2); 3-günlük yemek kaydı → HEI + öğün-kalori (kahvaltı/öğle/akşam/atıştırmalık) | **Kontrol kolu YOK + kesitsel (prospektif/RKÇ DEĞİL) + bireysel-%E-Δ SD/range/waterfall YOK.** Abstract-seviyesi görüldü (HEI 54±12, akşam-yoğun kalori, süreyle HEI-farkı ns yönü) — abstract hüküm üretmez (§6.2); tam-metin Fig/Tab ekstraksiyonu bu turda YAPILMADI → **Fig-borcu** (bu satır iddia üretmez). |
| L2 | Liraglutid duyusal-haz RKÇ preprinti (PPR516001, PMID YOK / PMCID YOK, OA preprint) — "Does GLP-1 receptor agonist liraglutide alter food-related sensory pleasure in patients with obesity? A randomized controlled trial" | Randomize, tek-merkez, çift-kör, plasebo-kontrollü paralel-grup (özet-seviyesi) | **Preprint (akran-denetime tabi değil) + sonlanım duyusal-haz (makro-%E dağılımı DEĞİL) + tam-metin Fig-doğrulaması bu turda YAPILMADI** → **Fig-borcu** (bu satır iddia üretmez, sayı taşınmadı). |

> Not: L1/L2 dışındaki 66 vuruş S01.14 gıda-dağılımına taşınamaz (fare/nöron-knockout, anestezi/GI-güvenlik, Mendel-alkol, uyku/protein-kahvaltı, egzersiz-iştah, farmakovijilans, derleme). VERİ'ye sayı girmedi.

---

## KÜNYE

- **Başlık:** Effects of oral semaglutide on energy intake, food preference, appetite, control of eating and body weight in subjects with type 2 diabetes.
- **Yazarlar / yıl / dergi:** Gibbons C, Blundell J, Tetens Hoff S, Dahl K, Bauer R, Bækdal T / 2021 / Diabetes, Obesity & Metabolism
- **DOI / PMID:** 10.1111/dom.14255 / PMID 33184979 · PMCID PMC7839771 (açık erişim)
  - Doğrulama: `EXT_ID:33184979` → hitCount 1, inPMC Y, OA Y, hasPDF Y; `PMC7839771/fullTextXML` bu turda çekildi (len 72726 bayt, research-article).
- **Tam metne erişildi mi:** evet (Europe PMC fullTextXML: Fig 1A/B + Fig 2A/B + Tab 1 + metin; 2026-11-04)
- **Supplement okundu mu:** evet (Tab S1/S2, Fig S1–S5 metin-referanslı — Tab S2 palatabilite-eşitliği + S2/S3 VAS-ekleri + S4 CoEQ-kırılımı; tedavi×yağ/tatlılık etkileşim-p hücresi XML-metin çıktısında BULUNAMADI → hüküm-eksiği olarak işaretli)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-196 turu (T300-K5 unimodal-null avı)

## SINIFLANDIRMA

- **D kodu:** D1 (insan, randomize plasebo-kontrollü, objektif tartımlı ad-lib alım ölçümü — öğle + akşam + snack-kutu tartımı; Tab/Fig 1. Not: CoEQ/VAS ölçekleri aynı kaydın içinde öz-bildirim düzeyindedir; D1 yalnızca tartımlı toplam-alım içindir, CoEQ tek başına D3z tavanındadır.)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = oral semaglutid 14 mg idame (3→7→14 mg titrasyon) ; insanda ölçülen aralık = aynı popülasyon (terapötik) ; oran = ~1 kat (ilaç RKÇ'si, fizyolojik-dışı karşılaştırma yok)
- **İlgili katman(lar):** L1 (enerji alımı — tartı-ad-lib), L3 (ödül/davranış — CoEQ craving + VAS-iştah), L4 (GLP-1RA farmakolojisi bağlamı)
- **İlgili hipotez kartı/kartları:** S01.14 Ö4 (sıkı-unimodal-null: seçici-kayma-YOK + wanting-intake ayrışması-YOK, grup-düzeyi)
- **Rakip model bağlantısı:** — (mekanizma kaydı değil; ilaç-altı yeme-davranışı kaydı. En yakın bağ M-EBM alım-kolu, ancak bu kayıt model testi değildir.)

## TASARIM

- **Model sistemi:** insan; T2D'li erişkinler, tek-merkez (Leeds, Covance CRU); %86.7 erkek; yaş ort 58.2; kilo 93.9 kg; BMI 30.8; HbA1c %6.9; T2D süresi ~3 yıl
- **n:** toplam taranan 53 → **rand 15** (planlanan 22 tutmadı) → **tamamlayan 13** → birincil (toplam ad-lib) **değerlendirilebilir 13** ; **biyolojik replikat** 13 kişi (crossover'da kişi kendi kontrolü) / teknik replikat yok
- **Süre:** 12 hafta/kol × 2 dönem + 5–9 hafta washout (2016–2018 yürütme)
- **Maruziyet / müdahale:** oral semaglutid sabah aç, 120 mL suyla; 3 mg (0–4 hf) → 7 mg (4–8 hf) → 14 mg (8–12 hf idame); veya ters-sekans
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo + dönem (2 düzey) + denek sabit-etkili ANOVA; snack-kutu uçlarında ek tedavi×yağ/tatlılık etkileşimi (etkileşim p'si XML-metin çıktısında BULUNAMADI — seçicilik testi hükmü eksik, aşağıda işaretli). Lab günleri: gün-2 standart kahvaltı ~527 kcal (%30 yağ/%15 prot/%55 karb) + gün-4 yağ-zengin kahvaltı ~844 kcal (%65 yağ/%15 prot/%20 karb); ad-lib öğle + akşam + snack-kutu tartımı
- **Randomizasyon:** var (1:1 sekans) · **Körleme:** katılımcı var / uygulayıcı var / analiz belirtilmemiş (kör analiz varsayılmadı)
- **Birincil sonlanım (önceden belirlenmiş):** ad-libitum öğle-öğünü enerji alımı (NCT02773381; K9 — sonlanım kayması yok)
- **Ölçüm yöntemi:** tartı-ad-lib (öğle + akşam + snack-kutu, kJ; birincil, objektif); VAS-iştah (standart + yağ-zengin kahvaltı-sonrası); CoEQ-21 (kraving/yeme-kontrolü, 20 kapalı-soru); Bodpod-vücut kompozisyonu
- **Kayıt (registry) no ve protokol uyumu:** NCT02773381; birincil korunmuş

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3): N/A (insan)

Hücre çalışması ise (§3.4): N/A (insan)

## VERİ  ⟵ *sayılar buraya; yorum yok*

> Aşağıdaki değişimler crossover tahmin-ortalamalarıdır (denek + dönem sabit-etkili ANOVA); snack-kJ Fig 1B, iştah Fig 2A/B + S2/S3, CoEQ Fig S4, palatabilite Tab S2. INT (ölçülen-yiyecek) ile WANTING (CoEQ/VAS) ayrı satırlardadır. Heterojenite-lehte hiçbir bulgu bu tabloya alınmadı (brifing kuralı).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Toplam günlük ad-lib enerji (öğle+akşam+snack) | (tahmini ort; ETD/−%38.9'dan ~13.1 MJ) | −5096.0 kJ (müdahale-farkı) | ETD −5096.0 kJ | −%38.9 | %95 CI −7000.0,−3192.1; P=.0001; n=13 | Fig 1A |
| Snack: yüksek-yağ + tatlı | 2336.7 kJ | 1431.0 kJ | −905.7 kJ | −%38.8 | CI −1538.5,−272.9; P=.0055 (anlamlı) | Fig 1B |
| Snack: yüksek-yağ, tatlı-değil | 1053.7 kJ | 577.6 kJ | −476.2 kJ | −%45.2 | CI −1109.0,156.6; P=.1384 (ns) | Fig 1B |
| Snack: düşük-yağ + tatlı | 1301.9 kJ | 899.8 kJ | −402.1 kJ | −%30.9 | CI −1034.9,230.7; P=.2100 (ns) | Fig 1B |
| Snack: düşük-yağ, tatlı-değil | 518.2 kJ | 328.9 kJ | −189.3 kJ (türetilmiş) | −%36.5 | ns (CI metin-çıktıda yakalanamadı) | Fig 1B |
| İştah VAS (standart kahvaltı, postprandiyal ort) | — | — | yön sema-lehine | — | anlamsız (ns) | Fig 2A + Fig S2 |
| İştah VAS (yağ-zengin kahvaltı: tokluk/doygunluk↑, açlık/ileriye-dönük-tüketim↓, toplam-skor↓) | — | — | sema-lehine | — | anlamlı (4/4 + toplam) | Fig 2B + Fig S3 |
| CoEQ craving/yeme-kontrolü (21 sorudan 20 kapalı) | — | — | 4 soru sema-lehine (daha-az/zayıf kraving, daha-iyi kontrol, direnmede-daha-az güçlük) | — | anlamlı (4/20) | Fig S4 |
| Damak-tadı (kahvaltılar+öğünler+snack) | VAS ≥50 mm | VAS ≥50 mm, benzer | genel tiksinme YOK | — | — | Tab S2 |
| Ağırlık (Bodpod) | −0.1 kg | −2.7 kg | −2.6 kg | — | — | Tab 1 |
| Vücut-yağ kitlesi | — | −2.6 kg (yağsız korunmuş) | — | yağ-% −2.0 vs −0.8 | — | Tab 1 |
| **Makro %E / makro-gram dağılımı (S01.14 hedefi)** | **raporlanmadı = veri açığı** | **raporlanmadı = veri açığı** | — | — | kJ-kategori var, %E-dönüşümü yok | Metin + Fig 1B |
| **Bireysel Δ dağılımı (SD/range/waterfall/IPD-şekli)** | **raporlanmadı = veri açığı** | **raporlanmadı = veri açığı** | — | — | grup-ort + %95 CI var; bireysel nokta/waterfall YOK (tam-metin taraması: `waterfall` 0) | Fig 1, Fig 2 |

- **Dağılım ölçüsü:** grup-ort + %95 CI (SE-tabanlı); **bireysel SD/range/waterfall YOK** — sıkı-unimodal-null'un falsifikatörü (`bireysel Δ SD ≤2 %E` + waterfall-tekillik) bu makaleyle TEST EDİLEMEZ; makro-%E hiç raporlanmamış (kJ-kategori, %E yok). **SEM→SD çevirisi yapılmadı** (değişim-SE'leri MI/ANCOVA-tabanlı değil ama ham bireysel CHO-%E SD'si yine üretilemez → çevirim uygulanmadı, sayı uydurulmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 93.9 kg tabanında −2.7 kg; BMI 30.8; öğün-bazalleri kJ-kategori Fig 1B'de plasebo-kolu ortalamaları (yukarıda)
- **Doz–yanıt (K4):** tek idame-doz (14 mg; titrasyon tolerans amaçlı) — monotoniklik testi yok; doz seviyesi sayısı 1 (etkili)
- **Zaman seyri:** tek 12-hf noktası/dönem — süre-gradyan testi YOK (Ö3'e malzeme değil)
- **Etki büyüklüğü (standardize):** yazar-hesabı yok; güç-hesabı referansı: öğle-öğünü 856 kJ fark için %80 güç (dönem-içi SD 850 kJ varsayımı) — gerçekleşen n planın altında (15 vs 22)
- **Dropout / kayıp veri:** rand 15 → tamamlayan 13 (%13.3; 1 SAE-AMI çekilmesi + 1 rıza-çekilmesi); ITT-değil tamamlayıcı-analiz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1B dört-snack kolu + Fig 2B yağ-zengin VAS-eğrileri + Fig S4 CoEQ-kırılımı (4/20 anlamlı); tedavi×kategori etkileşim-p'si XML-metin çıktısında BULUNAMADI (seçicilik-hükmü borç); Fig'lerden görsel-tahminle sayı çıkarılmadı, dijitleme yapılmadı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** (i) **Seçici-karb-kayması grup-ortalamasında YOK:** 4 snack kategorisinin 4'ü de aynı yönde ~%31–45 düşer (Fig 1B); anlamlılık deseni (1/4) güç-sorunu, yön-sorunu değil. Karbonhidrat-özel kaçınma hikâyesi bu desende barınamaz. (ii) **Wanting-intake AYNI yönde:** iştah-skorları (yağ-zengin testte) + CoEQ-kraving (4/20) + ad-lib-kJ hep birlikte baskılanır (Fig 2B/S3/S4 + Fig 1A) → **ayrışma YOK**, paralel-küçülme var. Bu, sıkı-unimodal-null'un grup-düzeyindeki iki ayağıdır (seçici-kayma-YOK + ayrışma-YOK). (iii) Tiksinme-karıştırıcısı dışlanmış (Tab S2 ≥50 mm, benzer).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bireysel-dağılım heterojenitesini ÇÜRÜTMEZ — waterfall/SD yok; grup-ort null ≠ bireysel null (plan §6-RİSK "ortalama-raporlama"). Tedavi×kategori etkileşim-p'si bulunamadı → "kategoriler arası fark yoktur" cümlesi KURULAMAZ, yalnızca "hepsi aynı yönde düştü" kurulur. %E-seçicilik (karb-%E Δ) test edilmemiş. Süre-gradyanı test edilmemiş. Tirzepatide taşınamaz (K12e: sema≠tirz). **Sıkı-unimodal (dar bireysel SD) hükmü bu kayıtla KURULAMAZ — kill kısmi kalır, Fig-borcu açıktır.**
- **Nedensellik etiketi (K6):** KATKILI (randomize-crossover toplam-alım yönü kurar; makro-dağılım için KORELE bile değil — makro-%E ölçülmedi) · **Gerekçe:** plasebo-kontrollü fark + kayıtlı-birincil; ancak makro estimandı yok, bireysel-dağılım estimandı yok
- **Ters nedensellik kontrolü (K7):** uygulanabilir — kilo-kaybı→iştah-düşüşü ters-yön dışlanamaz; ama plasebo-kontrollü fark + 12-hf erken-pencere ters-yönü zayıflatır; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** T2D (obezite değil), %87 erkek, 58 yaş, oral-sema (tirz değil), laboratuvar-ad-lib (serbest-yaşam değil), tek-merkez — S01.14 tirzepatid-obezite hedefine 4 mesafe basamağı; doğrudan insan + terapötik-doz avantajı korunur
- **Adversarial hüküm (ne ölür, ne sağ kalır):** ÖLÜR (bu kayıt doğruysa, grup-düzeyinde): seçici-karbonhidrat-kayması + wanting-intake ayrışması (bu kohortta). SAĞ KALIR (bu kayıt öldüremez): bireysel-dağılım heterojenitesi (waterfall/SD hiç raporlanmadı — falsifikatörün `SD ≤2 %E` yarısı test edilmedi) + süre-gradyanı (tek 12-hf noktası) + tirzepatid-özgüllüğü (K12e). En güçlü kill-cümlesi: kör-plasebo-kontrollü RKÇ'de Fig 1B'nin dört kolu da aynı yönde düşerken Fig 2B/S3/S4'ün wanting-ölçümleri alımla aynı yönde baskılanıyorsa, S01.14'ün "seçici + ayrışan" versiyonu grup-ortalamasında tutunamaz; geriye yalnızca bireysel-dağılım (VA) sorusu kalır.
- **Öz-eleştiri (yeniden-brifing testi):** Bu dosya literal 68 vuruşun boş döndüğünü gizlemedi (L1 kesitsel-kontrolsüz, L2 preprint-makro-dışı); N1'in etkileşim-p eksiğini itiraf etti; bireysel-SD yokluğunu kill-sınırlaması olarak yazdı; heterojenite-lehte hiçbir sayıyı (brifing kuralı gereği) bu kayda taşımadı. Her şeye katılan ajan testine tabidir — Stage-3 defter + IPD-waterfall (etkileşim-p + yazar-veri) bu hükmü değiştirebilir.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Ad-lib alım oral-semada plasebodan düşük; yağ-kütle kaybı; yağ-zengin sonrası tokluk/doygunluk artışı; yeme-kontrolü iyileşmesi; kilo-kaybına kompansatuvar yeme-sürücüsü artışı görülmediği.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** "kompansatuvar artış yok" Fig 2/CoEQ ile uyumlu; ama "daha az yüksek-yağ/tatlı tercihi" cümlesi Fig 1B'nin 1/4-anlamlılık deseniyle **kısmi** uyumlu (yön-tamam, anlamlılık-kısmi; etkileşim-p eksik).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** n=13 (plan 22'nin altında; güç-açığı); tek-merkez lab-ad-lib (ekolojik geçerlilik düşük); %87 erkek; T2D-popülasyonu; 12-hf tek-nokta (süre yok); CoEQ 4/20 (çoklu-karşılaştırma düzeltmesiz görünüyor); ITT yok
- **İstatistik sorunları:** Etkileşim-p raporlanmamış (seçicilik-hükmü eksik); bireysel-dağılım (SD/range/waterfall) yok — S01.14/VA-196 için kritik eksik; %E-dönüşümü yok; CI'lar geniş (örn. HF-tatlı-değil CI −1109,+157)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Novo Nordisk sponsor + yazar-çalışan (endüstri-faz-1; veriyi geçersiz kılmaz, temkin notu)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayda aranmadı; sc-sema çizgisinde yön-tekrarı (ayrı kayıtların işi)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no Stage-3 defterde verilir — bu kayda numara uydurulmadı): S01.14 Ö4 grup-null (seçici-kayma-YOK + ayrışma-YOK, bu kohortta)
- **Bu çalışmanın zayıflattığı iddia(lar):** Ö1-seçici (karb-yönlü seçici kayma, grup-ortalamada) · Ö2 (wanting-intake ayrışması, bu kohortta)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** sc-sema LFPQ çalışması (Gibbons ref 10, Blundell çizgisi — wanting-ölçüm standardı için); Hironaka 2025 KAMOGAWA-DM tam-metni (PMID 39878607 / PMCID PMC11780656 — BDHQ-%E + CoEQ-tablosu + n-tutarsızlığı Fig-borcu); Friedrichsen 2021 20-hf semaglutid alım/iştah (güç-hesabı referansı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı Stage-3'te numaralanır): VA adayı — bireysel snack-kJ waterfall + karb-%E Δ SD (yazar-veri isteği) + tedavi×kategori etkileşim-p açıklığı; L1 (PMID 40852562) tam-metin Fig/Tab-borcu + L2 preprint Fig-borcu VA'ya kalır

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(GLP-1)
         AND TITLE_ABS:(food preference OR macronutrient)
         AND TITLE_ABS:(null OR "no difference")
         AND FIRST_PDATE:[2020-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core (cursorMark ile 3 dilim)
# Tarih damgası: 2026-11-04 · hitCount: 68 · Döndürülen: 68/68 tarandı
# Gıda-bağlamlı: PMID 40852562 (kesitsel, kontrolsüz) + PPR516001 (preprint, makro-dışı); ikisi de Fig-hükmü üretmez
# S01.14-ölçütünü karşılayan literal Fig-düzeyi sıkı-null: 0/68

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:33184979&format=json&resultType=core
# Gibbons C et al., Diabetes Obes Metab 2021;23(2) · PMID 33184979 · PMCID PMC7839771 · DOI 10.1111/dom.14255

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7839771/fullTextXML
# len 72726 bayt · Fig 1A (toplam-kJ) + Fig 1B (4-snack-kJ) + Fig 2A/B (VAS) + Tab 1 (kilo/kompozisyon)
#   + Tab S2 (palatabilite) + Fig S4 (CoEQ) bu kayda alındı
# Etkileşim-p (tedavi×yağ/tatlılık) BORÇ — sayı uydurulmadı
# Tam-metin taraması: waterfall 0 · individual 5 (jenerik) · Fig'lerden sayı okunmadı, dijitleme yapılmadı
```

(End of file — T300-K5 sıkı-unimodal-null adversarial avı; literal 68'de 0 Fig-hükmü + kürate en-güçlü RKÇ Gibbons 2021; bireysel-SD/waterfall borcu açık; heterojenite-lehte bulgu bu kayda yazılmadı.)
