# VA-191 — Niasin/fortifikasyon zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-191 trend-eklemli (T354)
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama
- Arama dizesi (birebir, görev-emri):
  `TITLE_ABS:(niacin AND TITLE_ABS:(trend OR fortification OR "time series") AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim; iç-içe TITLE_ABS düzleştirildi):
  `TITLE_ABS:(niacin) AND TITLE_ABS:(trend OR fortification OR "time series") AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(niacin)%20AND%20TITLE_ABS:(trend%20OR%20fortification%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 23 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı — 23 kayıt döndü, tamamı aşağıda
- Figür+supplement-kuralı: Bu kayıtta abstracttan sayı/iddia alınmadı; tarama yalnızca başlık + lite-meta (kaynak/yıl/başlık) düzeyindedir; Fig/Tab/Supplement açılmadı
- FDC-TAVANI uygulandı (fortifikasyon-doz-karıştırıcı tavanı: un-fortifikasyonu/mg-düzey diyet-niasini ≠ gram-doz farmakolojik niasin (nikotinik-asit/nikotinamid) ≠ multivitamin-niasini; arz-fortifikasyon ≠ tüketim-niasini ≠ status-niasini; lite-başlıktan doz-kaynağı/assay ayrımı çıkarılamaz)
- EKLEMLİ≠AYRI KURALI uygulandı (aynı-popülasyonda niasin × adipozite joint-model/Fig/Tab gerekir)
- OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite); tam-metin Fig/Tab/Supplement doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (niasin-trend × adipozite-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ-YOK — `bulunamadı` (sorgu-iz + sayı ile); Fig-düzeyinde eklemli niasin-trend × adipozite zaman-serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (kesitsel niasin×sonlanım ayrı, NHANES-tek-dalga ayrı, ekolojik-hipotez ayrı, hayvan-müdahale ayrı, derleme ayrı, DII-token ayrı, konu-dışı token ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor (lite-düzeyde)

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (23) ilk-25 lite-kayıt (23/23 tarandı)
- Tarama mantığı: Popülasyon niasin-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) niasin-kaynağı adı, 2) adipozite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde niasin-maruziyeti + kilo-sonucu bağlantısı veya tek-zamanlı kesit EKLEMLİ-trend sayılmaz; NHANES-tek-pencere trend-serisi DEĞİL; ekolojik korelasyon Fig-açılmadan EKLEMLİ sayılmaz
- FDC-TAVANI sayım kuralı: Fortifiye-un/mg-diyet trendi farmakolojik-niasin kanıtı sayılmaz; nikotinik-asit/nikotinamid/niasin-bağlı-krom ayrımı lite-başlıktan çıkarılamaz → tavan-notu düşülür, EKLEMLİ sayılmaz; arz-fortifikasyon + obezite yan-yana Fig'i bile doz-kaynağı ayrımı olmadan joint-kanıt sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Bu kayda Fig-düzeyinde beşli alınmadı (tam-metin açılmadı); aşağıdaki sayılar yalnızca sorgu-düzeyi sayılardır, birleştirilemez
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab/Supplement açılmadı → TASLAK, iddia yok; ilk-25 dışı 0 kayıt — havuz 23 ile kapandı)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 23 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 42030351 | 2026 | Dietary thiamine riboflavin niacin intake hypertension subtypes 1999-2023 cross-sectional | kesitsel niasin×hipertansiyon, adipozite-trend serisi lite-yok → AYRI
  2. MED | 39415265 | 2024 | Niacin intake mortality CVD NHANES 2003-2018 | NHANES-pencereli kohort ama sonlanım mortalite, adipozite-trend ile eklemli lite-yok → AYRI
  3. MED | 40038732 | 2025 | Oral nicotinic acid dogs lipids thyroid oxidative | hayvan (köpek), popülasyon-trend yok + FDC-tavanı (farmakolojik-doz) → AYRI
  4. MED | 37572704 | 2023 | Niacin intake depression nationwide cross-sectional | kesitsel, trend-serisi yok → AYRI
  5. MED | 38242100 | 2023 | Dietary inflammatory index body fat breast cancer | DII-token, niasin-trend serisi yok → AYRI
  6. MED | 39097690 | 2024 | Dietary inflammatory index sarcopenic obesity frailty | DII-token, niasin-kaynağı lite-yok + trend-serisi yok → AYRI
  7. MED | 40573157 | 2025 | EAT-Lancet adherence micronutrient UPF Latin adolescents | mikronütriyent-tanım, niasin×adipozite joint-trend lite-yok → AYRI
  8. MED | 38112070 | 2024 | Micronutrient intake 15-65 urban 8 Latin countries ELANS | kesitsel mikronütriyent, trend-serisi yok → AYRI
  9. MED | 37590048 | 2023 | Dietary inflammatory index fracture Chinese longitudinal | sonlanım kırık, niasin-trend yok → AYRI
  10. MED | 38297283 | 2024 | Multivitamin childhood asthma NHANES | sonlanım astım, NHANES-kesit, trend-seri yok + FDC-tavanı (multivitamin-karışımı) → AYRI
  11. MED | 30570955 | 2018 | Actual nutrition working Samara Region | bölgesel-beslenme kesiti, trend-seri lite-yok → AYRI
  12. MED | 26322161 | 2015 | Vitamin paradox obesity deficiency or excess review | derleme, popülasyon-trend serisi yok → AYRI
  13. MED | 21126339 | 2010 | B-vitamin consumption diabetes obesity US ecological | EKOLOJİK B-vitamin×obezite/diyabet ama Fig-açılmadan eklemli sayılmaz → AYRI (Fig-bekleyen aday #1; Supplement N)
  14. MED | 20480523 | 2010 | Chronic niacin overload obesity US children | niasin-aşırı-yük × çocuk-obezite hipotezi ama Fig-açılmadan eklemli sayılmaz → AYRI (Fig-bekleyen aday #2; Supplement N)
  15. MED | 23768418 | 2013 | Nicotinamide supplementation rats metabolic epigenetic | hayvan (sıçan-gelişim), popülasyon-trend yok + FDC-tavanı (supplement-doz) → AYRI
  16. MED | 23766884 | 2013 | Dietary patterns hypertension Korean KNHANES 2008-2010 | patern×hipertansiyon, niasin-serisi lite-yok → AYRI
  17. MED | 26299577 | 2015 | Household food insufficiency dietary intake Korean | gıda-yetersizliği kesiti, niasin-trend lite-yok → AYRI
  18. MED | 21814217 | 2011 | Dietary methyl-consuming compounds metabolic syndrome | metil-tüketici bileşikler, niasin-trend serisi lite-yok → AYRI
  19. MED | 19504269 | 2009 | Age menarche Korean secular trends | sonlanım menarş, niasin-serisi yok → AYRI (konu-dışı token)
  20. MED | 19621194 | 2009 | Micronutrient intakes two US older LRC | iki-popülasyon karşılaştırma, zaman-serisi yok → AYRI
  21. MED | 20827346 | 2010 | Vegetables B-complex stroke Korea | sonlanım inme, niasin-trend yok → AYRI
  22. MED | 14577612 | 2003 | Niacin-bound chromium Maitake HCA Zucker rats | hayvan + FDC-tavanı (niasin-bağlı-krom farmakolojik-kombinasyon), popülasyon-trend yok → AYRI
  23. MED | 24394392 | 2000 | Nutritional status young Chinese Kuala Lumpur | beslenme-durumu kesiti, trend-seri yok → AYRI
- Fig/Tab sayımı: 0 Fig + 0 Tab (tam-metin açılmadı; lite-düzeyde eklemli-Fig iddiası yok)
- Geri-çekilme notu: Lite-dökümde retraction-alanı taranmadı; bu kayıtta geri-çekilme hükmü yok (yokluk-kanıtı değil, arama-notudur)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 23 vuruşun ilk-25'inde (23/23) popülasyon niasin-trend zaman-serisi Fig/Tab'ı taşıyan doğrulanmış kayıt yok; en-yakın adaylar 21126339 (Zhou-2010 B-vitamin×obezite/diyabet ekolojik) ve 20480523 (Li-2010 niasin-overload×çocuk-obezite hipotezi) olup ikisi de Fig-açılmadan eklemli sayılmaz
  - EKLEMLİ-sayım = 0: niasin-kaynağı + adipozite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan doğrulanmış kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/sabit hükmü verilemez: EKLEMLİ-seri olmadığı için niasin-trendinin adipozite-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri eklemlilik-kanıtı sayılmaz
  - FDC-TAVANI: İlk-25'teki niasin kayıtları (40038732 köpek-nikotinik-asit, 23768418 sıçan-nikotinamid, 14577612 niasin-bağlı-krom, 38297283 multivitamin) lite-düzeyde diyet-mg/farmakolojik-g/multivitamin ayrımı vermez; fortifikasyon-doz hükmü bu kayıttan çıkarılamaz; 21126339 + 20480523 ekolojik-niasin iddiaları doz-kaynağı + assay ayrımı olmadan joint-kanıt sayılmaz
  - NHANES-tavanı: İlk-25'teki NHANES kayıtları (39415265, 38297283) pencere-taşısa da tek-sonlanım (mortalite/astım) düzeyindedir; niasin×adipozite zaman-serisi DEĞİLDİR
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki 23 sayısı yalnızca sorgu-düzeyidir

## YAZAR İDDİASI
- Bu taramada abstract okunmadı (figures+supplements-only kuralı); yazar-iddiası çıkarılmadı
- Lite-başlıklardan iddia üretilmedi; Fig/Supplement açılmadan YAZAR İDDİASI kayda alınmaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, niasin→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; 23 sayısı AYRI-havuz büyüklüğüdür, birleştirilemez
- K12f: Havuz 23 ile kapandı (ilk-25 dışı 0); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab/Supplement kontrolü gerekir (öncelik: 21126339 Zhou-2010 ekolojik Fig + 20480523 Li-2010 hipotez Fig — ikisi de Supplement N lite-alanı)
- Erişim: Lite-düzeyde açık-erişim ayrımı yapılmadı; erişilemeyen-kayıt TASLAK üretilmedi (tam-metin açılmadı)
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (23 vuruşun ilk-25'i ağırlıklı kesitsel/DII-token/hayvan/derleme/sonlanım-dışı); başlıkta `trend/fortification/"time series"` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Tarama-notu dışında geri-çekme taraması yapılmadı; yokluk-kanıtı değildir

## BAĞLANTILAR
- Europe PMC sorgu (23 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Hüküm-yineleme: EKLEMLİ≠AYRI + FDC-TAVANI kurallarıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
- Fig-bekleyen adaylar: 21126339 (Zhou-2010, B-vitamin ekolojik) — Supplement `N` (lite-alanı); 20480523 (Li-2010, niasin-overload hipotezi) — Supplement `N` (lite-alanı); Fig-düzeyinde niasin-kaynağı + adipozite-kaynağı + örtüşme-penceresi + birlikte-sonuç kontrolü yapılmadı
