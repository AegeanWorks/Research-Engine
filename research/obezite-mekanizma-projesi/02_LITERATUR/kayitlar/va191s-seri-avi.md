# ÇALIŞMA KAYDI — va191s-seri-avi (T439 VA-191 GERÇEK: kesintisiz-niasin-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (niasin/nikotinik-asit/NNMT/1-MNA/NAD+ × obezite/BMI/ağırlık × trend/kohort).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz.
> ledger/Z/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama. chunk/peer/trap işletilmedi.

---

## KÜNYE
- **Başlık:** Kesintisiz niasin-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı; analit: niasin/NNMT/1-MNA/NAD+)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın adaylar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID'ler Europe PMC lite ile doğrulandı, geri çekilme taraması yapılmadı)
- **Tam metne erişildi mi:** hayır (başlık + lite-meta taraması; Fig/Tab/Supplement açılmadı → bu kayıt TASLAK, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T439 VA-191
- **Beklenen iz:** `NNMT/obesity 151` + `VA-17b n=33.771` (veri-aciklari VA-191 satırı, 2026-10-30 Europe PMC)

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — başlık/lite taraması, Fig yeniden-digitize edilmedi, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** niasin-NNMT-1-MNA-NAD+ / adipozite ekseni (kesin katman eşleşmesini ana oturum yapar)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda H-kartı/omurga yeniden okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=lite) + PubMed E-utilities esearch (web-ayağı); damga tarihi 2026-11-06
- **n:** ana sorgu hitCount **59** (2026-11-06 anlık; indeks değişir); 59/59 başlık-düzeyinde elendi + 2 tamamlayıcı Europe PMC sayımı + 1 web-eseach sayımı
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (görev-emri, değiştirilmeden, aynen):
  `TITLE_ABS:(niacin OR "nicotinic acid" OR NNMT OR "1-MNA") AND TITLE_ABS:(trend OR cohort) AND TITLE_ABS:(obesity OR BMI OR weight)`
- **Europe PMC REST sorgu-izi (verbatim URL'ler):**
  - Sayfa-1: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(niacin%20OR%20%22nicotinic%20acid%22%20OR%20NNMT%20OR%20%221-MNA%22)%20AND%20TITLE_ABS:(trend%20OR%20cohort)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)&format=json&pageSize=25&resultType=core`
  - Sayfa-2/3: aynı sorgu + `resultType=lite` + cursorMark zinciri (`AoIIP439jCg0MjA2ODQ3NQ==` → `AoIIPoXIiCgxNDMzODkwNQ==`)
  - Tamamlayıcı: `TITLE_ABS:(NNMT) AND TITLE_ABS:(obesity)` ; `TITLE_ABS:(NNMT OR "nicotinamide N-methyltransferase") AND TITLE_ABS:(cohort OR prospective OR longitudinal)` ; `TITLE_ABS:("1-MNA" OR "1-methylnicotinamide") AND TITLE_ABS:(obesity OR BMI OR weight OR cohort OR trend)`
- **Kontrol grubu:** 59 başlık tek-tek okuma + NNMT-odaklı iki tamamlayıcı sayım (52 / 38) + web-eseach (PubMed, count=113, mapping-geniş)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) niasin/NNMT/1-MNA/NAD+ + obezite/BMI eş-zamanlı ölçümü AYNI popülasyonda + ≥2 zaman noktası Fig/Tab (kesintisiz-seri), (b) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (c) kesitsel niasin×sonlanım / tek-dalga NHANES / tek-kohort-tek-sonlanım / hayvan-müdahale / derleme / ekolojik-hipotez SERİ SAYILMAZ (AYRI notu düşülür)
- **Ölçüm yöntemi:** başlık/lite taraması (abstract-hüküm YOK)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan-literatür taraması).
Hücre çalışması ise (§3.4): uygulanamaz.
> Not: bu kayıt seri-avı olduğundan §3.3/§3.4 işletilmedi. FDC-TAVANI + EKLEMLİ≠AYRI + abstract-hüküm-yasağı HER satırda uygulandı.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti | — | **59** kayıt (2026-11-06 Europe PMC, lite/core) — 59/59 başlık listesi tek-tek okundu (döküm aşağıda) | — | — | — | Europe PMC REST hitCount=59 (2026-11-06 anlık) |
| Uygun kesintisiz niasin/NNMT-obezite eş-serisi (≥2 zaman noktası + aynı-popülasyon niasin×adipozite Fig/Tab) | beklenen ≥1 | **0 (sıfır)** | − | − | — | bu kayıt (tarama) |
| En-yakın aday-1 (NNMT ekspresyon + 1-MNA, KESİTSEL) | — | PMID **25596852**: insan adipoz-dokusunda NNMT mRNA ekspresyonu + plazma 1-MNA ürününün insülin-dirençle ilişkisi — tek-zamanlı kesit, trend-seri YOK → AYRI | — | — | — | Europe PMC lite başlık (2026-11-06; tam-metin açılmadı → TASLAK) |
| En-yakın aday-2 (NAD+/SIRTs, HAYVAN) | — | PMID **32278117**: farede yüksek-yağlı-diyet vs kalori-kısıtlamasında adipoz-depo-spesifik NAD+/SIRTs regülasyonu — hayvan-müdahale, popülasyon-trend YOK → AYRI | — | — | — | Europe PMC lite başlık (TASLAK) |
| En-yakın aday-3 (maternal-niasin × bebek-adipositesi, TEK-ÇALIŞMA) | — | PMID **28161859**: Healthy Start — maternal yüksek-yağlı-diyet bebek-adipositesiyle bağımsız-ilişkili ama niasin-alımı ilişkisiz; tek-kohort-tek-sonlanım, zaman-serisi YOK → AYRI | — | — | — | Europe PMC lite başlık (TASLAK) |
| Beklenen-iz kontrolü (veri-aciklari VA-191) | 2026-10-30: NNMT/obesity **151** | bu tur tamamlayıcı: `TITLE_ABS:(NNMT) AND TITLE_ABS:(obesity)` = **52** (2026-11-06, daha-dar kesişim); 151-sayısı ayrı-sorgu izidir, birleştirilmedi | — | — | — | sorgu-izi (yukarıda) |
| Tamamlayıcı NNMT-kohort sayımı | — | `TITLE_ABS:(NNMT OR "nicotinamide N-methyltransferase") AND TITLE_ABS:(cohort OR prospective OR longitudinal)` = **38**; ilk-5: HCC-derleme (42260786), HFpEF-fare-NNMT-inhibisyonu (40484359), RCC-tanı (41015874), alkol-ilişkili-yağlı-karaciğer genetik-inhibisyon (39695269), obezite-ilişkili-metabolik-disfonksiyonda NNMT-inhibisyonu (39161060) — tamamı AYRI (derleme/hayvan/tanı/sonlanım-dışı; prospektif NNMT→adiposite serisi YOK) | — | — | — | Europe PMC lite (2026-11-06, TASLAK) |
| Tamamlayıcı 1-MNA sayımı | — | `TITLE_ABS:("1-MNA" OR "1-methylnicotinamide") AND TITLE_ABS:(obesity OR BMI OR weight OR cohort OR trend)` = **64**; ilk-25 abstract-token gürültüsü (gastrik-neoplazi metabolomiksi, prematüre-AKI, HNSCC tek-karbon, CARBFUNC RKÇ, glokom-nikotinamid, 1-MNA-novel-food-güvenlik 32625296) — niasin×adipozite eş-serisi YOK | — | — | — | Europe PMC lite (2026-11-06, TASLAK) |
| Web-ayağı (PubMed E-utilities esearch, VERİ DEĞİL) | — | count=**113** (mapping-geniş: MeSH/All-Fields çevirisi, TITLE_ABS-kısıtlı DEĞİL → Europe PMC-59 ile birleştirilemez); ilk-5 id: 42265807, 42067476 (NNMT-inhibitör derlemesi), 42030351 (tiamin/riboflavin/niasin-hipertansiyon kesiti), 41838327, 41698592 — eş-seri sinyali YOK | — | — | — | E-utilities esearch (2026-11-06) |
| Web-ayağı-2 (canlı web-arama) | — | **yapılamadı** — arama-kotası tükenmiş (402: Exa free-allowance exhausted, 2026-11-06); E-utilities sayımı web-ayağı yerine geçti | — | — | — | websearch-hata-notu (dosyada) |
| Aleyhte-veri-1 (Fig-düzeyinde doğrulanmış, önceki tur — devir) | düşük-niasin-yoğunluğu beşliği | VA-17b, NHANES 2007+, n=**33.771**: diyet+takviye toplam-niasin **35,6 mg/gün** (%34,1 UL-35-mg-üstü, %31 takviye); niasin-yoğunluğu beşliklerinde BMI **29,31→28,88→29,14**; sürekli katsayı **+0,123 (p=0,32)** → BMI-DOZ-YANIT-YOK (null) | +0,123 BMI-birimi | — | p=0,32 | iddia-1108 + VA17-RAPOR §4–5 (T275 kaydı; yeniden-okunmadı) |
| Aleyhte-veri-2 (trend, önceki tur — devir) | — | VA-17b, NHANES 2003–2023, n=**40.965**: preformed-niasin **+%1,57/10-yıl (p=0,0499, sınırda)**; tiamin −2,94 / riboflavin −4,71 / sentetik-folik-asit −13,33 (tümü p<0,0001) → maruziyet fortifikasyondan-ayrışık AMA triptofan-kaynaklı-NE (~%35) eklenince anlamlılık KAYBOLUYOR (p=0,11–0,20, VA-17e) | — | — | yukarıdaki p'ler | iddia-35/62 + VA17-RAPOR §3 + VA17E-RAPOR (yeniden-okunmadı) |
| Aleyhte-veri-3 (önceki tur taraması — devir) | — | VA-191 trend-eklemli (T354, 2026-11-04): `niacin AND (trend OR fortification OR "time series") AND (obesity OR "body weight" OR BMI)` = **23** vuruş, 23/23 elendi → EKLEMLİ-YOK; en-yakınlar Zhou-2010 ekolojik (21126339) + Li-2010 overload-hipotezi (20480523), ikisi de Fig-açılmadan EKLEMLİ sayılmaz | — | — | — | va191-niasin-trend-eklemli.md (yeniden-okunmadı) |
| Sayfa-1 dökümü (25/59; neden-AYRI; başlık-düzeyi, VERİ DEĞİL) | — | 40038732 köpek-nikotinik-asit (hayvan); tiamin/riboflavin/niasin-hipertansiyon 1999-2023 kesiti (sonlanım adipozite DEĞİL); NHANES-niasin-mortalite CVD 2003-2018 + CKD-niasin-mortalite + kanser-niasin-mortalite (pencere VAR ama sonlanım mortalite, adipozite-trend YOK); Jersey-inek katyon-anyyon+nikotinik-asit (hayvan); niasin-depresyon kesiti; DII-sarkopenik-obezite + DII-kırık + DII-meme-kanser-yağ (DII-token, niasin-seri YOK); Kore-gebelik-GDM 2227-kohort (sonlanım GDM); PNPLA3-I148M-niasin-NAFLD (genetik-etkileşim, trend YOK); Kore-toddler-büyüme 2010-2021 kesiti; EAT-Lancet Latin-adölesan + Gothenburg-H70 (patern-kesitleri); vitamin-frailty kesiti; **NNMT-adipoz-epigenetik-imza (en-yakın, yukarıda aday-1)**; BORN2020-GDM mikronütriyent; multivitamin-astım NHANES; NSSI-metabolomik-ergen; CADM1-anoreksiya (konu-dışı); glokom-niasin-Kore; anne-sütü B-vitamin-kolin longitudinal (sonlanım süt-kompozisyonu); levrek-kas transkriptomik (hayvan); ELICIT-Tanzanya bazal-karakteristik (müdahale-öncesi) | — | — | — | Europe PMC lite/core sayfa-1 (2026-11-06) |
| Sayfa-2 dökümü (25/59; 26–50; VERİ DEĞİL) | — | 35149320 gebelik-diyet-ruh-sağlığı kohortu (sonlanım mental); frailty-düşük-vitamin yaşlı; **32278117 fare-NAD+/SIRTs (aday-2)**; Kore-kontraseptif-mikronütriyent-obezite kesiti (trend YOK); Samara-beslenme kesiti; **25596852 NNMT-mRNA+1-MNA-insülin-direnç (aday-1)**; **28161859 Healthy-Start maternal-niasin (aday-3)**; gaz-şirketi-diyet karşılaştırması; fıstık-DM-öğün RKÇ; kaynak-dumanı serum-protein longitudinal (sonlanım nörolojik); KNHANES-hipertansiyon-patern; Kota-Bharu okul-çocuğu kesiti; Endonezya-bebek mikronütriyent; PREVIEW-protein-GI alt-çalışması; Ace2-null-fare aminoasit (hayvan); Kore-gıda-yetersizliği kesiti; gemfibrozil+niasin+kolestiramin metabolik-sendrom (kombinasyon-terapi, trend YOK); pigment-epitel-kaynaklı-faktör-HDL; Kore-menarş seküler-trend (konu-dışı token); dermal-penetrasyon taşıyıcı (konu-dışı); Kore-inme B-kompleks (sonlanım inme); gebe-mikronütriyent ABD-kentsel; fibrat-HDL retrospektif (8-yıl, sonlanım KVH); Çin-genç-erişkin beslenme-durumu kesiti; niasin-bağlı-krom Zucker-sıçan (hayvan+FDC) | — | — | — | Europe PMC lite sayfa-2 (2026-11-06) |
| Sayfa-3 dökümü (9/59; 51–59; VERİ DEĞİL) | — | 16526201 aterojenik-plazma-indeksi derlemesi; 7695875 diyabet-diyet-faktörleri; 11065068 Kenya-toddler emzirme-büyüme; 9200359 DISC çocuk-yağ-kısıtlı-diyet; 17536126 süt-kısıtlayan-emzirenler; 12198001 diyaliz-mikronütriyent; 1772865 yaşlı-Çin antropometri-diyet; 8414831 çocuk-boy-diyet-yağ; 8630116 diz-osteoartrit antioksidan-mikronütriyent — tamamı konu-dışı/token-eşleşme | — | — | — | Europe PMC lite sayfa-3 (2026-11-06) |

- **Dağılım ölçüsü:** tarama-sayıları (59/52/38/64/113) hitCount'tur, dağılım taşımaz. VA-17b sayıları kendi raporundan devirdir (yeniden-hesap yok).
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (niasin/NNMT×adipozite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı — eş-seri sıfır).
- **Doz–yanıt (K4):** kurulamaz (eş-seri yok). VA-17b kesitsel-nullu (+0,123, p=0,32) prospektif-doz-kanıtı DEĞİLDİR.
- **Zaman seyri:** ≥2 zaman-noktalı niasin/NNMT/1-MNA/NAD+ × obezite/BMI eş-serisi 59+web taramasında YOK.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok).
- **Dropout / kayıp veri:** ana-sorguda havuz 59 ile kapandı (59/59 elendi; ilk-25-dışı kalmadı). Tamamlayıcı sayımlarda (52/38/64) yalnızca ilk-5/ilk-25 dilimi elendi → `taranmadı` notu.
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figürler açılmadı — K1).
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-06 anlık hitCount=59 geçerlidir, indeks zamanla değişir. Beklenen-iz 151 (2026-10-30, ayrı-sorgu) ile birleştirilmedi.
- **Geri çekilme:** taranmadı (lite `isRetracted` alanı yok; formal RetractionWatch/PubMed-retraction sorgusu yapılmadı → TASLAK-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 2026-11-06 itibarıyla bu TEK-sorguda Fig/Tab düzeyinde doğrulanmış kesintisiz (≥2 zaman-noktalı, aynı-popülasyon) niasin/nikotinik-asit/NNMT/1-MNA/NAD+ × obezite/BMI eş-serisi YOK (EKLEMLİ-sıfır; 59/59 elendi). En-yakın üç aday (25596852 NNMT-mRNA+1-MNA kesiti; 32278117 fare-NAD+/SIRTs; 28161859 Healthy-Start maternal-niasin) gerçek birer çalışmadır AMA hiçbiri popülasyon-düzeyinde kesintisiz eş-seri taşımaz. Tamamlayıcı NNMT-kohort (38) ve 1-MNA (64) sayımlarında da prospektif NNMT→adiposite serisi YOK. VA-17b (n=33.771) kesitsel-nullu (+0,123, p=0,32) ve VA-17eanlamlılık-kaybı (p=0,11–0,20) bu yoklukla aynı yöndedir ama ayrı-kanıt satırındadır, birleştirilmedi.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, niasin-NNMT-obezite mekanizmasının yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış eş-serinin bu sorguda bulunamadığını gösterir. NNMT-inhibitör derlemelerinden (42067476, 38919254) veya hayvan-NNMT-inhibisyonundan (39161060) popülasyon-serisi çıkarılamaz (FDC-tavanı + tür-mesafesi). Kesitsel NNMT-mRNA/1-MNA-β'larından (25596852) trend çıkarılamaz. 59/52/38/64/113 sayıları AYRI-havuz büyüklükleridir, birleştirilemez. KPC/Gambiya-tipi kesitler bu turda taranmadı.
- **Nedensellik etiketi (K6):** **K6-uygulanamaz** (eş-seri yok; nedensellik kurulamaz).
- **Ters nedensellik kontrolü (K7):** **Değerlendirilemez** (eş-seri yok). Mevcut en-yakın veri ters-yöne açıktır (adiposite/inflamasyon→NNMT-ekspresyonu; kesitsel-tasarım K7'yi kapatmaz).
- **İnsana çeviri mesafesi:** çok-uzak — Fig-doğrulanmış kesintisiz niasin/NNMT→adiposite eş-serisi sıfırdır (Fig-düzeyi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Bu taramada abstract okunarak iddia çıkarılmadı** (figures+supplement-only kuralı). Adayların yazar-iddiaları bu kaydın konusu dışındadır; uyum-değerlendirmesi yapılmadı.
- **VA-17b/VA-17e yazar-sonuçları (devir, VERİ DEĞİL):** toplam-niasin 35,6 mg/gün (%34,1 UL-üstü) ama BMI-doz-yanıtı null (β +0,123, p=0,32); preformed-trend +1,57 %/10-yıl sınırda-anlamlı iken triptofan-NE eklenince anlamsız (p=0,11–0,20). Uyum: değerlendirilmedi (raporlar yeniden-açılmadı).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Ana-sorgu TITLE_ABS-kısıtlıdır; başlık+özette geçmeyen gerçek-eş-seriyi kaçırır. (2) Tamamlayıcı NNMT-kohort (38) ve 1-MNA (64) havuzlarında yalnızca ilk-dilim elendi; taranmayan kuyruk kaldı. (3) Canlı web-arama kota-nedeniyle yapılamadı (402); web-ayağı yalnızca E-utilities-esearch sayımıyla (mapping-geniş, TITLE_ABS-dışı) temsil ediliyor. (4) Fig/Tab/Supplement hiç açılmadı → TASLAK. (5) Core/lite doğrulama + geri-çekilme taraması yapılmadı (TEK-sorgu sınırı).
- **İstatistik sorunlar:** hitCount anlıktır; lite/özet-sayılarına CI/güç uygulanamaz. Sıfır-eş-seri-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** fon-beyanı çekilmedi (tarama düzeyi) → değerlendirilemedi.
- **Tekrarlanabilirlik (K10):** sorgu-dizeleri + REST-URL'ler + tarih (2026-11-06) + hitCount'lar (59/52/38/64; PubMed-eseach 113) bu kayıtta; aynı REST ile tekrarlanabilir. Ancak indeks değişir; hitCount'lar anlıktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK + tarama; iddia-defterine satır yazılmadı — görev yasağı: ledger/Z/sentez/iddia/INDEX'e dokunulmadı).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi eş-seri YOK; aleyhte Fig-sayıları VERİ tablosunda devir-notuyla tutulur, hüküm kurulmaz).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yok (görev TEK-arama ile sınırlı; yeni okuma önerilmedi).
- **Açtığı veri açığı:** (1) genel-popülasyonda ≥2-noktalı niasin/NNMT/1-MNA × BMI eş-serisi Fig/Supplement (bu sorguda YOK; öncelik: NHANES-tekrarlı-dalga Fig/Supplement eklemlilik kontrolü + 25596852'nin prospektif-devamı var mı); (2) prospektif NNMT→adiposite kohortu Fig-tablosu (38-havuzun taranmayan kuyruğu); (3) 1-MNA/NAD+ biyobelirteçli kilo-trend kohortu (64-havuzun taranmayan kuyruğu).

---
*Arama kaydı (dosyada): Europe PMC REST hitCount=59 (2026-11-06) + 59/59 başlık-döküm (yukarıda, 3 sayfa) + tamamlayıcı sayımlar (NNMT/obesity=52, NNMT-kohort=38, 1-MNA=64) + PubMed E-utilities esearch count=113 + websearch-kota-hata-notu (402, 2026-11-06). Abstract-hüküm YOK (D4/E3 tavanı).*
*Beklenen-iz notu: `NNMT/obesity 151` (2026-10-30, ayrı-sorgu) bu turda 52 (daha-dar TITLE_ABS-kesişim) olarak görüldü — birleştirilmedi; `VA-17b n=33.771` aleyhte-veri-1'de devir-notuyla tutuldu, eş-seri taşımıyor.*
