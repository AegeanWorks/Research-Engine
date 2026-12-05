# VA-186 — LA/adipoz-flux zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-186 trend-eklemli (T349)
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama
- Arama dizesi (birebir, görev-emri):
  `TITLE_ABS:(("linoleic acid" OR "n-6 PUFA" OR "seed oil") AND TITLE_ABS:(trend OR "time series" OR adipose) AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim; iç-içe TITLE_ABS düzleştirildi):
  `TITLE_ABS:("linoleic acid" OR "n-6 PUFA" OR "seed oil") AND TITLE_ABS:(trend OR "time series" OR adipose) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22linoleic%20acid%22%20OR%20%22n-6%20PUFA%22%20OR%20%22seed%20oil%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20adipose)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 377 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı (döküm aşağıda)
- Figür+supplement-kuralı: Bu kayıtta abstracttan sayı/iddia alınmadı; tarama yalnızca başlık + lite-meta (kaynak/yıl/başlık) düzeyindedir; Fig/Tab/Supplement açılmadı
- STOK-TAVANI uygulandı (adipoz-% ≠ flux-kanıtı)
- EKLEMLİ≠AYRI KURALI uygulandı (aynı-popülasyonda LA × adipozite joint-model/Fig/Tab gerekir)
- OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite); tam-metin Fig/Tab/Supplement doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (LA-flux-trend × adipozite-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ-YOK — `bulunamadı` (sorgu-iz + sayı ile); Fig-düzeyinde eklemli LA-flux × adipozite zaman-serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (hayvan-müdahale adipoz-kompozisyonu ayrı, kesitsel serum-LA ayrı, RCT-plazma-FA ayrı, derleme ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (377) ilk-25 lite-kayıt
- Tarama mantığı: Popülasyon LA-flux-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) LA-kaynağı adı, 2) adipozite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde LA-maruziyeti + kilo-sonucu bağlantısı veya tek-zamanlı kompozisyon EKLEMLİ-trend sayılmaz
- STOK-TAVANI sayım kuralı: Adipoz-doku LA-%/kompozisyon değişimi stok-ölçüsüdür, akı (flux) kanıtı değildir; flux için alım-oksidasyon dengesi / izotop / oxylipin-paneli / zamanlı akı-modeli gerekir; kompozisyon-tek-başına EKLEMLİ-flux sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Bu kayda Fig-düzeyinde beşli alınmadı (tam-metin açılmadı); aşağıdaki sayılar yalnızca sorgu-düzeyi sayılardır, birleştirilemez
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab/Supplement açılmadı → TASLAK, iddia yok; ilk-25 dışı 352 kayıt açılmadı → `taranmadı` notu)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 377 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 41825739 | 2026 | Serum total omega-6 + LA vs inflamasyon kesitsel | kesitsel, trend-seri yok → AYRI
  2. MED | 42843892 | 2026 | Fermente-gıda mikrobiyal-metabolit derlemesi | derleme, trend-seri yok → AYRI
  3. MED | 42701783 | 2026 | DIO-fare adipoz metabolomik UHPLC-HRMS | hayvan tek-zaman, popülasyon-trend yok + STOK (kompozisyon ≠ flux) → AYRI
  4. MED | 41746465 | 2026 | Kafeteria-diyet sıçan fonksiyonel-lipid müdahalesi | hayvan-müdahale, trend yok → AYRI
  5. MED | 42571581 | 2026 | Civciv soya-yağı-zengin diyet çocukluk-obezite modeli | hayvan-müdahale, trend yok → AYRI
  6. MED | 41489802 | 2026 | Okside-LA metabolitleri beta-hücre T2D-obez | kesitsel/biyobelirteç, trend-seri yok → AYRI
  7. MED | 41525801 | 2026 | Yukon-Arctic-Ultra oxylipin-yanıtı | akut-egzersiz, popülasyon-trend yok → AYRI
  8. PPR | PPR1218761 | 2026 | Adipoz-kompleman-lipid OA preprint | preprint + mekanistik, trend yok → AYRI
  9. MED | 42109720 | 2026 | Şeker-lipid-oran diyetleri T2D | diyet-oran müdahalesi, trend yok → AYRI
  10. MED | 40579620 | 2025 | Tol vd. Nat Metab membran-lipid-remodelling adipoz-kapasite | fare-mekanistik, popülasyon-trend yok + STOK-TAVANI → AYRI
  11. MED | 42242621 | 2026 | t10-c12 CLA yavru-karaciğer AMPK + mikrobiyota | hayvan-müdahale, trend yok → AYRI
  12. PPR | PPR932280 | 2024 | Tol-preprint (10'un preprinti) | preprint + hayvan-mekanistik → AYRI
  13. MED | 40975796 | 2025 | CLA-izomerleri karaciğer+adipoz FA-kompozisyonu | kompozisyon-müdahalesi, STOK-TAVANI → AYRI
  14. MED | 41808123 | 2026 | Lipödem low-carb vs low-fat plazma-FA RCT | RCT-kısa-izlem, popülasyon-trend yok → AYRI
  15. MED | 41387729 | 2025 | Orta-lard-diyet adipoz-yağ/inflamasyon | hayvan, STOK → AYRI
  16. MED | 42974236 | 2026 | Astımda FA-disregülasyon derlemesi | derleme, trend-seri yok → AYRI
  17. MED | 42602749 | 2026 | Laktasyondaki-domuz LA-gereksinimi doz-yanıt | hayvan-besleme, trend yok → AYRI
  18. MED | 41037882 | 2025 | 10,12-CLA tavuk-hepatosit ERK-AMPK | hücre/hayvan, trend yok → AYRI
  19. MED | 40164316 | 2025 | Zebrafish HFD beyin-adipoz | hayvan, trend yok → AYRI
  20. MED | 41258240 | 2025 | Hemp-seed-oil MSC kahverengi-benzeri adiposit | hücre, trend yok → AYRI
  21. MED | 41464979 | 2025 | Eurotium cristatum obez-fare glukolipid | hayvan-müdahale → AYRI
  22. MED | 40886868 | 2026 | Nelumbo HFD-fare kahverengi-termogenez | hayvan-müdahale → AYRI
  23. MED | 40758868 | 2025 | Sargassum-fukoidan obezite TGR5 | hayvan-müdahale → AYRI
  24. MED | 42677730 | 2026 | Soya-vs-palm MAFLD 16-hafta RCT | RCT, popülasyon-trend yok → AYRI
  25. MED | 41034179 | 2025 | Potasyum+Garcinia HFD-fare | hayvan-müdahale → AYRI
- Fig/Tab sayımı: 0 Fig + 0 Tab (tam-metin açılmadı; lite-düzeyde eklemli-Fig iddiası yok)
- Geri-çekilme notu: Lite-dökümde retraction-alanı taranmadı; bu kayıtta geri-çekilme hükmü yok (yokluk-kanıtı değil, arama-notudur)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 377 vuruşun ilk-25'inde popülasyon LA-flux zaman-trendi Fig/Tab'ı taşıyan kayıt yok; en-yakın adaylar hayvan-müdahale kompozisyon-serileri (42701783, 40579620/PPR932280, 40975796, 41387729), kesitsel serum/oxylipin kayıtları (41825739, 41489802, 41525801) ve kısa-süreli RCT'lerdir (41808123, 42677730)
  - EKLEMLİ-sayım = 0: LA-kaynağı + adipozite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için LA-flux-trendinin adipozite-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri eklemlilik-kanıtı sayılmaz
  - STOK-TAVANI: İlk-25'teki adipoz-kompozisyon kayıtları flux-kanıtı sayılmaz; flux-hükmü için izotop/oxylipin-paneli/akı-modeli gerekir — lite-düzeyde yöntem-ayrımı çıkarılamadı
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki 377 sayısı yalnızca sorgu-düzeyidir

## YAZAR İDDİASI
- Bu taramada abstract okunmadı (figures+supplements-only kuralı); yazar-iddiası çıkarılmadı
- Lite-başlıklardan iddia üretilmedi; Fig/Supplement açılmadan YAZAR İDDİASI kayda alınmaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, LA→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; 377 sayısı AYRI-havuz büyüklüğüdür, birleştirilemez
- K12f: İlk-25 dışı 352 kayıt açılmadı (kapsam-dışı, TASLAK değil); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab/Supplement kontrolü gerekir
- Erişim: Lite-düzeyde açık-erişim ayrımı yapılmadı; erişilemeyen-kayıt TASLAK üretilmedi (tam-metin açılmadı)
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (377 vuruşun ilk-25'i ağırlıklı hayvan/mekanistik/RCT/derleme); başlıkta `trend/"time series"` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Tarama-notu dışında geri-çekme taraması yapılmadı; yokluk-kanıtı değildir

## BAĞLANTILAR
- Europe PMC sorgu (377 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Hüküm-yineleme: EKLEMLİ≠AYRI + STOK-TAVANI kurallarıyla EKLEMLİ-flux-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
