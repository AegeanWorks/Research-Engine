# VA-189 — Protein-intake/dilüsyon/leverage zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-189 trend-eklemli (T352)
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama
- Arama dizesi (birebir, görev-emri):
  `TITLE_ABS:(("protein intake" OR "protein dilution" OR "protein leverage") AND TITLE_ABS:(trend OR "time series" OR NHANES) AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim; iç-içe TITLE_ABS düzleştirildi):
  `TITLE_ABS:("protein intake" OR "protein dilution" OR "protein leverage") AND TITLE_ABS:(trend OR "time series" OR NHANES) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22protein%20intake%22%20OR%20%22protein%20dilution%22%20OR%20%22protein%20leverage%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20NHANES)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 160 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı (döküm aşağıda)
- Figür+supplement-kuralı: Bu kayıtta abstracttan sayı/iddia alınmadı; tarama yalnızca başlık + lite-meta (kaynak/yıl/başlık) düzeyindedir; Fig/Tab/Supplement açılmadı
- ORAN-vs-MUTLAK-TAVANI uygulandı (protein-%enerji ≠ g/gün-kanıtı; toplam-enerjisiz oran leverage-kanıtı DEĞİL)
- EKLEMLİ≠AYRI KURALI uygulandı (aynı-popülasyonda protein × adipozite joint-model/Fig/Tab gerekir)
- OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite); tam-metin Fig/Tab/Supplement doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (protein-trend × adipozite-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ-YOK — `bulunamadı` (sorgu-iz + sayı ile); Fig-düzeyinde eklemli protein-trend × adipozite zaman-serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (kesitsel protein×obezite ayrı, NHANES-tek-dalga ayrı, amino-asit-trend ayrı, RCT/pilot ayrı, derleme ayrı, konu-dışı token ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (160) ilk-25 lite-kayıt
- Tarama mantığı: Popülasyon protein-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) protein-kaynağı adı, 2) adipozite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde protein-maruziyeti + kilo-sonucu bağlantısı veya tek-zamanlı kesit EKLEMLİ-trend sayılmaz; NHANES-tek-dalga trend-serisi DEĞİL
- ORAN-vs-MUTLAK-TAVANI sayım kuralı: Protein-%enerji (oran) trendi mutlak g/gün (veya g/kg) + toplam-enerji olmadan protein-dilüsyon/leverage kanıtı sayılmaz; mutlak-trend oran olmadan dilüsyon-kanıtı sayılmaz; lite-başlıktan oran/mutlak/enerji ayrımı çıkarılamaz → tavan-notu düşülür, EKLEMLİ sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Bu kayda Fig-düzeyinde beşli alınmadı (tam-metin açılmadı); aşağıdaki sayılar yalnızca sorgu-düzeyi sayılardır, birleştirilemez
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab/Supplement açılmadı → TASLAK, iddia yok; ilk-25 dışı 135 kayıt açılmadı → `taranmadı` notu)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 160 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 42602583 | 2026 | Hidden nutritional inadequacy US children obesity NHANES 2021-2023 | tek-dalga NHANES kesit, trend-serisi yok → AYRI
  2. MED | 42401371 | 2026 | Dietary inflammatory index obesity dietary intake Japanese T2D JDDM86 | kesitsel, popülasyon-trend yok → AYRI
  3. MED | 41991364 | 2026 | Animal/plant protein intake obesity ERICA adolescents | kesitsel protein×obezite, trend-serisi yok + ORAN/MUTLAK lite-ayrılamaz → AYRI
  4. MED | 42807399 | 2026 | Soy protein frequency lower-limb strength adolescents China | sonlanım kas-kuvveti, adipozite-trend yok → AYRI
  5. MED | 42334457 | 2026 | Protein pregnancy GDM multi-center case-control | sonlanım GDM, popülasyon-trend yok → AYRI
  6. MED | 42068037 | 2026 | Nutritional supplementation chemotherapy journey cohort | kanser-kohortu, konu-dışı token → AYRI
  7. MED | 42461870 | 2026 | SFA/protein intakes hyperandrogenism lean women NHANES 2013-2016 | NHANES-tek-pencere + lean-kadın + sonlanım hiperandrojenizm, obezite-trend yok → AYRI
  8. MED | 39487401 | 2024 | ML lifestyle importance overweight/obesity pooled CHNS+NHANES | havuzlanmış-önem-sıralama, trend-serisi yok → AYRI
  9. MED | 38983459 | 2024 | Protein-to-energy ratio overweight/obesity children NHANES | ORAN×obezite aynı-popülasyon kesit ama trend-serisi yok → AYRI (ORAN-tavanı; EKLEMLİ-trend değil)
  10. MED | 42280466 | 2026 | Continuous vs intermittent restriction fat-loss RCT | kısa-RKÇ, popülasyon-trend yok → AYRI
  11. MED | 40037212 | 2025 | Protein intake overweight PKU 10y longitudinal | özel-popülasyon (PKU) boyuna, genel-popülasyon trendi değil → AYRI
  12. MED | 40507075 | 2025 | Protein intake/quality patterns NZ vegan DTW | diyet-patern, adipozite-serisi lite-düzeyde yok → AYRI
  13. MED | 41356829 | 2025 | Plant-based high-energy ONS malnourished RCT | malnütrisyon-RKÇ, trend yok → AYRI
  14. MED | 41098402 | 2025 | Trends dietary amino acid intake food sources Korean KNHANES 2010-2022 | GERÇEK protein-trend serisi VAR ama adipozite-serisi lite-başlıkta YOK → AYRI (Fig-bekleyen aday; Supplement Y)
  15. MED | 38299186 | 2023 | Dietary fat intake muscle mass/strength NHANES 2011-2014 | maruziyet yağ, sonlanım kas, protein-trend yok → AYRI
  16. MED | 39135163 | 2024 | Sociodemographic/lifestyle/dietary intake overweight/obesity US children NHANES | tek-zamanlı NHANES kesit, trend-serisi yok → AYRI
  17. MED | 41030248 | 2024 | Regional protein intake/sources Korean older MetS KNHANES 2016-2019 | kesitsel protein+MetS, trend-serisi yok → AYRI
  18. MED | 41852164 | 2026 | Dental implant mortality tooth-loss | konu-dışı token-eşleşme → AYRI
  19. MED | 41145603 | 2025 | Aromatic amino acids pemphigus severity | sonlanım pemfigus, trend yok → AYRI
  20. MED | 42057662 | 2026 | Dietary patterns US older diet-quality/health/insecurity | patern-tanım, protein×adipozite joint-trend yok → AYRI
  21. MED | 40780497 | 2025 | Animal/plant proteins GI-cancer mortality Golestan | sonlanım kanser-mortalite, trend yok → AYRI
  22. MED | 39702499 | 2024 | Copper abdominal-obesity NAFLD case-control | maruziyet bakır, protein-trend yok → AYRI
  23. MED | 40342371 | 2025 | Risk factors obesity Korean adolescents KNHANES 2017-2020 | risk-faktör kesiti, protein-trend serisi lite-düzeyde yok → AYRI
  24. MED | 37717272 | 2023 | Diet modification body-mass kidney diabetic-nephropathy pilot | pilot, popülasyon-trend yok → AYRI
  25. MED | 41063248 | 2025 | High-protein support mortality critically-ill RCT | yoğun-bakım RKÇ, trend yok → AYRI
- Fig/Tab sayımı: 0 Fig + 0 Tab (tam-metin açılmadı; lite-düzeyde eklemli-Fig iddiası yok)
- Geri-çekilme notu: Lite-dökümde retraction-alanı taranmadı; bu kayıtta geri-çekilme hükmü yok (yokluk-kanıtı değil, arama-notudur)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 160 vuruşun ilk-25'inde popülasyon protein-trend zaman-serisi Fig/Tab'ı taşıyan doğrulanmış kayıt yok; en-yakın aday 41098402 (KNHANES 2010-2022 amino-asit-trend) adipozite-serisiyle lite-düzeyde eklemli değil; en-yakın ORAN×adipozite kaydı 38983459 (protein-to-energy ratio NHANES kesit) trend-serisi taşımıyor
  - EKLEMLİ-sayım = 0: protein-kaynağı + adipozite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan doğrulanmış kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/sabit hükmü verilemez: EKLEMLİ-seri olmadığı için protein-trendinin adipozite-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri eklemlilik-kanıtı sayılmaz
  - ORAN-vs-MUTLAK-TAVANI: İlk-25'teki protein×kilo kayıtları (41991364, 38983459, 41030248) lite-düzeyde oran/mutlak/enerji ayrımı vermez; dilüsyon/leverage-hükmü bu kayıttan çıkarılamaz; 41098402 mutlak-amino-asit trendi oran + enerji olmadan dilüsyon-kanıtı sayılmaz
  - NHANES-tavanı: İlk-25'teki NHANES kayıtları (42602583, 42461870, 39487401, 38983459, 38299186, 39135163) tek-dalga veya havuzlanmış-kesit düzeyindedir; tek-pencere NHANES zaman-serisi DEĞİLDİR
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki 160 sayısı yalnızca sorgu-düzeyidir

## YAZAR İDDİASI
- Bu taramada abstract okunmadı (figures+supplements-only kuralı); yazar-iddiası çıkarılmadı
- Lite-başlıklardan iddia üretilmedi; Fig/Supplement açılmadan YAZAR İDDİASI kayda alınmaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, protein→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; 160 sayısı AYRI-havuz büyüklüğüdür, birleştirilemez
- K12f: İlk-25 dışı 135 kayıt açılmadı (kapsam-dışı, TASLAK değil); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab/Supplement kontrolü gerekir (öncelik: 41098402 Kim-2025 KNHANES-trend Fig/Supplement + 38983459 Zhao-2024 ORAN-kesit Fig/Supplement — ikincisi trend-değil)
- Erişim: Lite-düzeyde açık-erişim ayrımı yapılmadı; erişilemeyen-kayıt TASLAK üretilmedi (tam-metin açılmadı)
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (160 vuruşun ilk-25'i ağırlıklı kesitsel/RKÇ/derleme/sonlanım-dışı/konu-dışı); başlıkta `trend/"time series"/NHANES` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Tarama-notu dışında geri-çekme taraması yapılmadı; yokluk-kanıtı değildir

## BAĞLANTILAR
- Europe PMC sorgu (160 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Hüküm-yineleme: EKLEMLİ≠AYRI + ORAN-vs-MUTLAK-TAVANI kurallarıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
- Fig-bekleyen adaylar: 41098402 (Kim-2025, KNHANES 2010-2022 amino-asit-trend) — Supplement `Y` (lite-alanı); 38983459 (Zhao-2024, protein-to-energy NHANES-kesit) — Supplement `Y` (lite-alanı, trend-değil); Fig-düzeyinde protein-kaynağı + adipozite-kaynağı + örtüşme-penceresi + birlikte-sonuç kontrolü yapılmadı
