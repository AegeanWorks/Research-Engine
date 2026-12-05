# VA-187 — GI/GL/rafine-tahıl zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-187 trend-eklemli (T350 L1)
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama
- Arama dizesi (birebir, görev-emri):
  `TITLE_ABS:(("glycemic index" OR "glycemic load" OR "refined grain") AND TITLE_ABS:(trend OR "time series" OR "supply") AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim; iç-içe TITLE_ABS düzleştirildi):
  `TITLE_ABS:("glycemic index" OR "glycemic load" OR "refined grain") AND TITLE_ABS:(trend OR "time series" OR supply) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22glycemic%20index%22%20OR%20%22glycemic%20load%22%20OR%20%22refined%20grain%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20supply)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 96 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı (döküm aşağıda)
- Figür+supplement-kuralı: Bu kayıtta abstracttan sayı/iddia alınmadı; tarama yalnızca başlık + lite-meta (kaynak/yıl/başlık) düzeyindedir; Fig/Tab/Supplement açılmadı
- H01-BAĞIMLILIK-TAVANI uygulandı (UPF/ED/protein/lif-ayarlanmamış GI-etkisi bağımsız-kanıt DEĞİL)
- EKLEMLİ≠AYRI KURALI uygulandı (aynı-popülasyonda GI × adipozite joint-model/Fig/Tab gerekir)
- OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite); tam-metin Fig/Tab/Supplement doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (GI/GL-trend × adipozite-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ-YOK — `bulunamadı` (sorgu-iz + sayı ile); Fig-düzeyinde eklemli GI-trend × adipozite zaman-serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (kesitsel GI-korelasyon ayrı, prospektif-kohort ayrı, derleme ayrı, arz-betimleme ayrı, alakasız-token ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (96) ilk-25 lite-kayıt
- Tarama mantığı: Popülasyon GI-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) GI-kaynağı adı, 2) adipozite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde GI-maruziyeti + kilo-sonucu bağlantısı veya tek-zamanlı kompozisyon EKLEMLİ-trend sayılmaz; arz-serisi tüketim-kanıtı DEĞİL
- H01-TAVANI sayım kuralı: GI × kilo ilişkisi UPF/ED/protein/lif-ayarlı joint-modelde gösterilmedikçe bağımsız-sürücü sayılmaz; lite-başlıktan ayarlama çıkarılamaz → tavan-notu düşülür, EKLEMLİ sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Bu kayda Fig-düzeyinde beşli alınmadı (tam-metin açılmadı); aşağıdaki sayılar yalnızca sorgu-düzeyi sayılardır, birleştirilemez
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab/Supplement açılmadı → TASLAK, iddia yok; ilk-25 dışı 71 kayıt açılmadı → `taranmadı` notu)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 96 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 42937713 | 2026 | Spatiotemporal BMI-burden + dietary-risk global/regional/national | GBD-yük-betimleme, GI-trend-serisi lite-başlıkta yok → AYRI
  2. MED | 40515743 | 2025 | FAOSTAT food-supply + obesity/height/IQ Western | arz-serisi + obezite aynı-başlıkta geçen TEK aday; Fig/Tab açılmadı, joint-model lite-düzeyde doğrulanamaz + arz=tüketim DEĞİL → AYRI (Fig-bekleyen aday)
  3. MED | 36750913 | 2023 | Dietary GI/GL vs insomnia-risk adult | uyku-sonlanımı, trend-seri yok → AYRI
  4. PPR | PPR1051004 | 2025 | Cephalaria-added bread glucose/appetite pilot | preprint + akut-pilot, popülasyon-trend yok → AYRI
  5. MED | 38814364 | 2024 | Carbohydrate-quality-index vs obesity-related cancers SUN | kanser-sonlanımı prospektif, trend-seri yok → AYRI
  6. PMC | PMC9194274 | 2022 | High-resistant-starch menu glycemic-response pilot | konferans-özeti + pilot, trend yok → AYRI
  7. MED | 40317096 | 2025 | PCOS nutritional/herbal review | derleme, trend-seri yok → AYRI
  8. MED | 33396964 | 2020 | Dietary GI/GL vs cardiometabolic-risk CHNS | kesitsel/kohort-korelasyon, trend-seri yok + H01-tavanı lite-çıkarılamaz → AYRI
  9. MED | 33291721 | 2020 | GI/GL/carbohydrate vs cervical-neoplasia case-control | kanser-sonlanımı, trend yok → AYRI
  10. MED | 29533150 | 2018 | GI/GL vs body-shape/fat-distribution Iranian | kesitsel-antropometri, trend-seri yok → AYRI
  11. MED | 35745274 | 2022 | Carbohydrate-metrics vs fasting-insulin/HOMA Brazilian-adolescents | kesitsel, trend yok → AYRI
  12. MED | 32619242 | 2020 | GI/GL vs CHD pan-European cohort | KHD-sonlanımı, trend-seri yok → AYRI
  13. MED | 34609398 | 2021 | Low-carb pattern vs postpartum weight-retention | birey-kohort, popülasyon-trend yok → AYRI
  14. MED | 25453541 | 2015 | High-GL vs oxidative-stress young-women | biyobelirteç-kesit, trend yok → AYRI
  15. MED | 34900786 | 2021 | CQI vs anthropometry/glucose T1D cross-sectional | kesitsel, trend yok → AYRI
  16. MED | 25335643 | 2014 | GI/GL/bread vs overweight-obesity SUN-Mediterranean | prospektif-kohort (birey-sonuç), popülasyon-trend-serisi yok → AYRI
  17. MED | 29378036 | 2018 | GI/GL vs oxidative-stress premenopausal | kesitsel, trend yok → AYRI
  18. MED | 26340313 | 2015 | Carbohydrate/GI/GL vs breast-cancer Mexican | kanser-sonlanımı, trend yok → AYRI
  19. MED | 34255848 | 2021 | Whole-/refined-grain vs cardiometabolic Framingham-longitudinal | birey-boyuna kohort, popülasyon-trend-serisi yok → AYRI
  20. MED | 33420527 | 2021 | Breakfast/dinner insulin-index vs overweight children | kesitsel-çocuk, trend yok → AYRI
  21. MED | 24370346 | 2013 | GI/GL vs T2D JPHC-prospective Japan | diyabet-sonlanımı, trend-seri yok → AYRI
  22. MED | 37955087 | 2023 | Diet vs Alzheimer-risk review | derleme, trend-seri yok → AYRI
  23. MED | 34231276 | 2022 | Refined-cereal vs apnoea-hypopnoea OSA | uyku-sonlanımı kesit, trend yok → AYRI
  24. MED | 36294527 | 2022 | Disposable-circumcision-anastomat Taiwanese | konu-dışı token-eşleşme → AYRI
  25. MED | 28249018 | 2017 | Meal-frequency/glycemic vs preterm-delivery MoBa | doğum-sonlanımı, trend yok → AYRI
- Fig/Tab sayımı: 0 Fig + 0 Tab (tam-metin açılmadı; lite-düzeyde eklemli-Fig iddiası yok)
- Geri-çekilme notu: Lite-dökümde retraction-alanı taranmadı; bu kayıtta geri-çekilme hükmü yok (yokluk-kanıtı değil, arama-notudur)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 96 vuruşun ilk-25'inde popülasyon GI-trend zaman-serisi Fig/Tab'ı taşıyan doğrulanmış kayıt yok; en-yakın aday 40515743 (FAOSTAT-supply + obezite aynı-başlıkta) Fig-açılmadan eklemli sayılmaz
  - EKLEMLİ-sayım = 0: GI-kaynağı + adipozite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan doğrulanmış kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için GI-trendinin adipozite-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri eklemlilik-kanıtı sayılmaz
  - H01-TAVANI: İlk-25'teki GI × kilo kayıtları (33396964, 29533150, 25335643, 34255848) lite-düzeyde UPF/ED/protein/lif-ayar ayrımı vermez; ayarlı-bağımsız-sürücü hükmü bu kayıttan çıkarılamaz
  - Arz-tavanı: 40515743 FAOSTAT-arz serisi tüketim-kanıtı değildir; arz + obezite yan-yana Fig'i bile joint-model sayılmaz (aynı-popülasyon maruziyet + sonlanım modeli gerekir)
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki 96 sayısı yalnızca sorgu-düzeyidir

## YAZAR İDDİASI
- Bu taramada abstract okunmadı (figures+supplements-only kuralı); yazar-iddiası çıkarılmadı
- Lite-başlıklardan iddia üretilmedi; Fig/Supplement açılmadan YAZAR İDDİASI kayda alınmaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, GI→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; 96 sayısı AYRI-havuz büyüklüğüdür, birleştirilemez
- K12f: İlk-25 dışı 71 kayıt açılmadı (kapsam-dışı, TASLAK değil); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab/Supplement kontrolü gerekir (öncelik: 40515743 Grasgruber-2025 Fig/Supplement)
- Erişim: Lite-düzeyde açık-erişim ayrımı yapılmadı; erişilemeyen-kayıt TASLAK üretilmedi (tam-metin açılmadı)
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (96 vuruşun ilk-25'i ağırlıklı kesitsel/kohort/derleme/sonlanım-dışı); başlıkta `trend/"time series"/supply` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Tarama-notu dışında geri-çekme taraması yapılmadı; yokluk-kanıtı değildir

## BAĞLANTILAR
- Europe PMC sorgu (96 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Hüküm-yineleme: EKLEMLİ≠AYRI + H01-BAĞIMLILIK-TAVANI kurallarıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
- Fig-bekleyen tek aday: PMID 40515743 (Grasgruber-2025, FAOSTAT-supply) — Supplement `Y` (lite-alanı); Fig-düzeyinde GI-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç kontrolü yapılmadı
