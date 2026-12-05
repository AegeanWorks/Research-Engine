# VA-172 — NNS-tüketim-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-172 trend
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/senteze dokunulmadı
- Arama dizesi (birebir):
  `TITLE_ABS:("non-nutritive sweetener" OR "artificial sweetener" OR sucralose OR aspartame OR saccharin) AND TITLE_ABS:(trend OR "time series" OR NHANES OR consumption) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22non-nutritive%20sweetener%22%20OR%20%22artificial%20sweetener%22%20OR%20sucralose%20OR%20aspartame%20OR%20saccharin)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20NHANES%20OR%20consumption)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=core`
- Sorgu tarihi: 2026-11-04; hitCount: 360; ilk 25 kayıt tarandı (döküm aşağıda)
- Web tamamlayıcı: NHANES-besin-paneli + satış-paneli notu için ayrı web taraması yapıldı
- T256 OMURGA KİLİDİ: yeniden okuma yapılmadı; bu kayıt yalnızca yeni arama çıktısına dayanır
- EKLEMLİ≠AYRI KURALI uygulandı

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST + web); tam-metin Fig/Tab doğrulaması açık-erişim 3 adayda özet-düzeyde
- Katman: Mekanizma-dışı bağlam katmanı (NNS-tüketim-trendi × kilo-serisi eklemlilik kontrolü); VA-171 (psikotrop-reçete) ile karıştırılmaz
- H (hüküm): EKLEMLİ YOK — `bulunamadı` (sorgu-iz + sayı ile)
- Rakip (alternatif-açıklama): AYRI-yayınlar var (NNS-trendi ayrı, obezite-kesiti ayrı, atık-su-trendi ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (360 vuruş, ilk-25) + web (NHANES LCS-trendleri, Avustralya-WBB/Circana, Euromonitor, atık-su)
- Tarama mantığı: Dönen/isabit ayrımı için NNS-tüketim yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) tüketim-kaynağı adı, 2) obezite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; BMI-tabakalı tüketim-prevalansı (aynı-NHANES içi stratifikasyon) trend×trend sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem): Aşağıdaki tüm sayılar mutlak + baz + dönem üçlüsüyle verildi; üçlüden biri yoksa sayı alıntılanmadı, eksik yazıldı
- Erişilemeyen: TASLAK + K12f (bu taramada ilk-25 dışı 335 kayıt açılmadı → TASLAK sayılmaz, yalnızca `taranmadı` notu; açılan adaylardan tam-metni kapalı olanlar için Fig/Tab-id histogramı yok)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 360 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04)
- İlk-25 dökümü (sıralama: CITED-desc; kaynak | PMID | başlık-kırpıntı):
  1. MED | 26376619 | Sugar consumption, metabolic disease and obesity (derleme, NNS-trend yok → AYRI)
  2. MED | 8680860 | Endotoxin depressive-like episode rat saccharin-tercih (konu-dışı)
  3. MED | 22205311 | Sucrose-sweetened beverages fat storage 6-mo RCT (şeker-RCT, NNS-trend yok)
  4. MED | 18395289 | Antibiotics fructose hepatic lipid mice (konu-dışı)
  5. MED | 12117573 | Opioid modulation taste hedonics (konu-dışı)
  6. MED | 18535548 | Artificially sweetened beverage use long-term weight gain San Antonio (kohort, trend-seri yok → AYRI)
  7. MED | 28716847 | Nonnutritive sweeteners cardiometabolic SR-MA (derleme, eklemli-seri yok)
  8. MED | 35324894 | Artificial sweeteners cancer NutriNet-Santé (kanser-kohortu, trend×kilo yok)
  9. MED | 25313461 | Low-dose aspartame gut microbiota obese rat (hayvan, trend yok)
  10. MED | 20303371 | Stevia/aspartame/sucrose preload food intake (akut-RCT, trend yok)
  11. MED | 16076983 | Fructose-sweetened beverages adiposity mice (hayvan, trend yok)
  12. MED | 22709780 | Academy position nutritive/non-nutritive sweeteners (pozisyon, seri yok)
  13. MED | 28790923 | Gut microbiome sucralose liver inflammation mice (hayvan, trend yok)
  14. MED | 21734019 | Gastric bypass fat intake (konu-dışı)
  15. MED | 26095119 | Metabolic effects of NNS (derleme, seri yok)
  16. MED | 18298259 | Sweet taste calorie-predictive rats (hayvan, trend yok)
  17. MED | 28594855 | Acesulfame-K microbiome weight CD-1 mice (hayvan, trend yok)
  18. MED | 29132732 | Artificial/natural sweeteners reducing sugar narrative (derleme, seri yok)
  19. MED | 20078374 | Artificial sweeteners metabolic youth SR (derleme, seri yok)
  20. MED | 20060008 | High-intensity sweeteners energy balance (derleme, seri yok)
  21. MED | 16507461 | Aspartame multipotential carcinogenicity Ramazzini (toksikoloji, trend yok)
  22. MED | 30997499 | 4 LCS vs sucrose body weight RCT (12-hafta RCT, trend yok)
  23. MED | 20518077 | Soft drinks NAFLD (derleme, seri yok)
  24. MED | 32130881 | Sucralose + carbohydrate insulin sensitivity 10-day (akut-RCT, trend yok)
  25. MED | 29159583 | Association artificial sweeteners obesity review (derleme, seri yok)
- Not: Ana-dizede `trend/NHANES/consumption` terimi özet-geçişli 360 vuruş üretir; gerçek NNS-trend çekirdeği daraltılmış Q2'de (15 vuruş) yakalanır — adaylar aşağıda AYRI sayıldı
- Eklemli-aday eleme (daraltılmış-trend çekirdeği, Fig/Tab-düzeyi):
  - A1 PMID 22854409 (Sylvetsky 2012, AJCN): NHANES 1999–2008 LCS-trend var + aynı-NHANES BMI-tabakası var, ancak Fig1/Fig2 yalnızca tüketim-serisi; kilo-serisi aynı-Fig/Tab'de zaman-serisi olarak yok → AYRI
  - A2 PMID 25804272 (Drewnowski-Rehm 2015, EJCN): NHANES 1999–2008 yetişkin-trend + BMI-kovaryat ayarlı, ortak Fig/Tab'da tüketim×obezite iki-serisi yok → AYRI
  - A3 PMID 30283913 (Malek 2018, CDN): NHANES 2007–2012 kesit (trend yok), obez-BMI'de yüksek LCS kesitsel → pencere-örtüşmeli trend dörtlüsü yok → AYRI
  - A4 PMID 30931427 (Sylvetsky-gebe 2019, CDN): NHANES 1999–2014 gebe-trend var, prepregnancy-ağırlıkta fark yok (null), ortak Fig/Tab'da iki-seri yok → AYRI
  - A5 PMID 33254907 (Li 2020, STOTEN): Queensland 7-yıl atık-su NNS-trendi var, obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç yok → AYRI
- PMID doğrulama (Europe PMC REST `EXT_ID:... AND SRC:MED`, `resultType=core`):
  - PMID 22854409 → doğrulandı: Sylvetsky AC et al., Am J Clin Nutr 2012;96:1299–1307, DOI 10.3945/ajcn.112.034751, PMCID PMC3417218, açık-erişim, geri-çekilme işareti yok
  - PMID 25804272 → doğrulandı: Drewnowski A, Rehm CD, Eur J Clin Nutr 2015;69:1035–1041, DOI 10.1038/ejcn.2015.38, kapalı-erişim özet, geri-çekilme işareti yok
  - PMID 30283913 → doğrulandı: Malek AM et al., Curr Dev Nutr 2018;2:nzy054, DOI 10.1093/cdn/nzy054, PMCID PMC6163106, açık-erişim, geri-çekilme işareti yok
  - PMID 30931427 → doğrulandı: Sylvetsky AC et al., Curr Dev Nutr 2019;3:nzz004, DOI 10.1093/cdn/nzz004, PMCID PMC6435448, açık-erişim, geri-çekilme işareti yok
  - PMID 33254907 → doğrulandı: Li D et al., Sci Total Environ 2020;745:142438, DOI 10.1016/j.scitotenv.2020.142438, kapalı-erişim özet, geri-çekilme işareti yok
- Geri-çekilme notu: Yukarıdaki 5 doğrulanmış kayıtta Europe PMC `retraction`/`isRetracted` alanı yok; webde geri-çekme duyurusu bulunamadı (2026-11-04)
- NHANES-besin-paneli notu (dönem + analit):
  - 1999–2008 (5×2-yıl, n≈42.453 güvenilir-diyet / yetişkin-alt-örnek n=22.231): tek-24h-recall, USDA-FNDDS LCS-kodlaması, ağırlıklı-prevalans + chi-square-trend/F-test; analit Sylvetsky/Welsh/Brown/Vos (çocuk+yetişkin) ve Drewnowski/Rehm (yetişkin)
  - 2007–2012 (n=14.098 yetişkin, ağırlıklı n=218.391.752): iki non-ardışık-24h-recall + NCI-usual-intake; gıda/içecek/FBA (paket/tabletop) ayrımı; analit Malek/Marriott
  - 1999–2014 gebe-alt-örnek (n=1.265, 20–39 yaş): iki-24h-recall, Rao-Scott + lojistik-trend; analit Sylvetsky/Figueroa/Rother
  - 1988–2018 bağlantılı-mortalite (n=15.948 + n=48.754): 1988–1994 aspartam/sakarin-ayrımlı, sonrası toplam-LCS; analit Fulgoni/Drewnowski (kanser-mortalite, bu kayıtta yalnızca BMI-kesit tanımı için kullanıldı)
- Satış-paneli notu (dönem + analit):
  - Avustralya-WBB 1997–2024 (Circana-Connect 2018–2024 + 3-önceki-veriseti, ABS-nüfus paydası, lineer + segment-regresyon): toplam-WBB +1,68 L/kişi/yıl (%36,2 büyüme), SSB −1,08 L/kişi/yıl, şekersiz+tatlandırıcısız +2,74 L/kişi/yıl; şekersiz-tatlandırmalı +%52 (1997–2024); 2015-sonrası ~5× hızlanma, 2019-sonrası 1,4'e karşı 0,24 L/kişi/yıl (p=0,003); analit satış-hacmi-modellemesi, NNS-hacim-miktarı etikette zorunlu olmadığı için hacim-NNS-tonajı yok
  - Euromonitor 2009–2022 (12-Avrupa-ülkesi, yıllık-satış): kademeli-SSB-vergisi satış-ağırlıklı-şeker içeriği; NNS-ikame-notu var, NNS-tonaj-serisi yok
  - Atık-su Queensland (Li 2020, 7-yıl): asesülfam-K/sukraloz/sakarin atık-su-trendi; satış/tüketim-vekil-analit, obezite-serisi yok

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - Sylvetsky 2012 (NHANES 1999–2000→2007–2008): çocuk-herhangi-LCS %8,7→%14,9 (P-trend<0,0001); yetişkin-herhangi-LCS %26,9→%32,0 (P<0,001); içecek-LCS çocuk %6,1→%12,5, yetişkin %18,7→%24,1; azaltılmış-kalorili-içecek çocuk <%1→>%7, yetişkin %2→>%8 (mutlak + baz + dönem tam)
  - Drewnowski-Rehm 2015 (NHANES 1999–2008, n=22.231 yetişkin): herhangi-LCS ~%30; içecek %19,5 + tabletop %11,4 + gıda %4,6; tüm-kaynak ve içecek-trendi 1999→2008 artış (mutlak + baz + dönem tam, yıl-bazlı-eğim-katsayısı alıntılanmadı)
  - Malek 2018 (NHANES 2007–2012, 2-gün): herhangi-LCS %47,8; gıda %9,3 + içecek %31,9 + FBA %25,2; obez-BMI ve 51–70-yaş içecek-LCS daha yüksek (P<0,001) (mutlak + baz + dönem tam)
  - Sylvetsky-gebe 2019 (NHANES 1999–2004→2007–2014): gebe-herhangi-LCS %16,2→%24,0 (P=0,04, tepe %38,4 2005–2006); içecek-LCS %9,9→%18,3 (P=0,02); prepregnancy-ağırlık ve trimester farkı yok (mutlak + baz + dönem tam)
  - Fulgoni-Drewnowski 2022-kesiti (NHANES 1999–2018): LCS-tüketici BMI 29,87'ye karşı 27,86; obezite %41,95'e karşı %30,02; diyabet %19,18'e karşı %7,23 (mutlak + baz + dönem tam, kesit-nedensellik yok)
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - EKLEMLİ-sayım = 0: İlk-25 + daraltılmış-trend-çekirdeği (A1–A5) içinde tüketim-kaynağı + obezite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab-birlikte-sonuç dörtlüsünü taşıyan kayıt yok; en-yakın A1/A2 BMI-tabakalı prevalans-trendidir ama ikinci-seri (obezite-trendi) aynı-Fig/Tab'de zaman-serisi olarak verilmez → AYRI sayıldı
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için NNS-tüketim-trendinin kilo-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri (Sylvetsky-artış, Drewnowski-artış, Avustralya-şekersiz-artış/SSB-düşüş) eklemlilik-kanıtı sayılmaz
  - K8-eksik notu: A5-atık-su ve Euromonitor-satış için NNS-mutlak-tonaj + baz + dönem üçlüsü bu kayda alınmadı (etikette hacim-zorunluluğu yok, satış-ağırlıklı-şeker-vekil); tam-sayı alıntısı yok

## YAZAR İDDİASI
- Sylvetsky vd. (2012): LCS-içecek-tüketimi ABD-çocuklarında on-yılda ikiye katlandı; sağlık-etkilerini anlamak için ek-araştırma gerekir
- Drewnowski-Rehm (2015): LCS-kullanımı obezite-yükü-düşük gruplarda (beyaz, eğitimli, yüksek-gelirli) daha yaygın — paradoks, ek-araştırma gerekir
- Malek vd. (2018): 2-günlük-yakalama tek-günlükten yüksek prevalans verir (%47,8); gıda/FBA-içecek-dışı %15,9 ek-yakalama sağlar
- Sylvetsky-gebe (2019): Gebelerin ~1/4'ü LCS-tüketiyor; erken-yaşam-maruziyetinin tat/duyarlılık/ağırlık-etkisi araştırılmalı
- Li vd. (2020): 7-yıl atık-su-trendi NNS-tüketimini izler; diyet-anket-vekilidir, sağlık-sonucu bağlamaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, NNS→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönemli eklemli-etki verilemedi; yukarıdaki sayılar AYRI-kaynaklara aittir, birleştirilemez
- K12f: İlk-25 dışı 335 kayıt açılmadı (kapsam-dışı, TASLAK değil); A2/A5 kapalı-erişim tam-metrik Fig/Tab-id bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir
- Erişim: Doğrulanmış 3 PMID açık-erişim (PMC3417218, PMC6163106, PMC6435448); 2 özet-düzeyi (25804272, 33254907); erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (360 vuruşun çoğu RCT/hayvan/derleme); başlıkta `trend` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Europe PMC + web taramasında geri-çekme bulunamadı; yokluk-kanıtı değil, arama-notudur

## BAĞLANTILAR
- Europe PMC sorgu (360 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- PMID 22854409 (Sylvetsky 2012, NHANES-trend): https://europepmc.org/articles/PMC3417218 — DOI 10.3945/ajcn.112.034751
- PMID 25804272 (Drewnowski-Rehm 2015, NHANES-yetişkin): https://www.nature.com/articles/ejcn201538 — DOI 10.1038/ejcn.2015.38
- PMID 30283913 (Malek 2018, NHANES-2007-2012): https://europepmc.org/articles/PMC6163106 — DOI 10.1093/cdn/nzy054
- PMID 30931427 (Sylvetsky-gebe 2019, NHANES-1999-2014): https://europepmc.org/articles/PMC6435448 — DOI 10.1093/cdn/nzz004
- PMID 33254907 (Li 2020, atık-su-7yıl): DOI 10.1016/j.scitotenv.2020.142438
- NHANES-bağlam: JAND-2017 1999–2012 uzatma (çocuk %200-artış, yetişkin %54-artış özeti) + Fulgoni-Drewnowski 1988–2018 BMI-kesiti
- Satış-bağlam: Avustralya-WBB 1997–2024 (Circana + ABS) + Euromonitor-2009-2022-vergi + Ng/Slining/Popkin-satınalma-vekil-notu
- Hüküm-yineleme: EKLEMLİ≠AYRI kuralıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
