# VA-190 — Demir/ferritin/hepsidin/kırmızı-et zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-190 trend-eklemli (T353)
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama
- Arama dizesi (birebir, görev-emri):
  `TITLE_ABS:(("iron" OR ferritin OR hepcidin OR "red meat") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim; iç-içe TITLE_ABS düzleştirildi):
  `TITLE_ABS:("iron" OR ferritin OR hepcidin OR "red meat") AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22iron%22%20OR%20ferritin%20OR%20hepcidin%20OR%20%22red%20meat%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 289 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı (döküm aşağıda)
- Figür+supplement-kuralı: Bu kayıtta abstracttan sayı/iddia alınmadı; tarama yalnızca başlık + lite-meta (kaynak/yıl/başlık) düzeyindedir; Fig/Tab/Supplement açılmadı
- FERRİTİN≠DEMİR-TAVANI uygulandı (ferritin-tek-başına demir-yükü kanıtı DEĞİL; CRP/inflamasyon-ayarlı veya hepsidin/IL-6/demir-paneli olmadan ferritin×BMI demir-kanıtı sayılmaz)
- EKLEMLİ≠AYRI KURALI uygulandı (aynı-popülasyonda demir × adipozite joint-model/Fig/Tab gerekir)
- OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite); tam-metin Fig/Tab/Supplement doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (demir-trend × adipozite-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ-YOK — `bulunamadı` (sorgu-iz + sayı ile); Fig-düzeyinde eklemli demir-trend × adipozite zaman-serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (kesitsel ferritin×BMI ayrı, NHANES-tek-dalga ayrı, bariatrik/RKÇ ayrı, derleme ayrı, hayvan ayrı, konu-dışı token ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (289) ilk-25 lite-kayıt
- Tarama mantığı: Popülasyon demir-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) demir-kaynağı adı, 2) adipozite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde demir-maruziyeti + kilo-sonucu bağlantısı veya tek-zamanlı kesit EKLEMLİ-trend sayılmaz; NHANES-tek-dalga trend-serisi DEĞİL
- FERRİTİN≠DEMİR-TAVANI sayım kuralı: CRP/inflamasyon-ayarsız ferritin×BMI (ham-β) demir-yükü kanıtı sayılmaz; hepsidin/IL-6/demir-paneli olmadan ferritin-trend demir-trend sayılmaz; lite-başlıktan CRP-ayar/assay/panel ayrımı çıkarılamaz → tavan-notu düşülür, EKLEMLİ sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Bu kayda Fig-düzeyinde beşli alınmadı (tam-metin açılmadı); aşağıdaki sayılar yalnızca sorgu-düzeyi sayılardır, birleştirilemez
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab/Supplement açılmadı → TASLAK, iddia yok; ilk-25 dışı 264 kayıt açılmadı → `taranmadı` notu)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 289 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 42867295 | 2026 | Maternal adiposity iron status pregnancy systematic review | derleme, popülasyon-trend serisi yok + FERRİTİN-tavanı → AYRI
  2. PPR | PPR1274911 | 2026 | Metabolic hyperferritinaemia bariatric candidates cross-sectional | kesitsel, trend-serisi yok + FERRİTİN-tavanı (CRP-ayar lite-yok) → AYRI
  3. MED | 42762408 | 2026 | EPO resistance iron markers extended-hours hemodialysis | hemodiyaliz-kohortu, popülasyon-trend yok → AYRI
  4. MED | 42229187 | 2026 | Sleeve gastrectomy adolescents Grade-V obesity | cerrahi-kohort, demir-trend serisi yok → AYRI
  5. MED | 41551721 | 2026 | Minimally processed red meat plant-forward crossover feeding RCT | kısa-RKÇ, popülasyon-trend yok → AYRI
  6. PPR | PPR1064507 | 2025 | Red-meat plant-forward preprint (5'in preprinti) | preprint + kısa-RKÇ, trend yok → AYRI
  7. MED | 40746806 | 2025 | School-based package adolescent obesity Kanyakumari | okul-müdahalesi, demir-serisi yok → AYRI
  8. MED | 42370347 | 2026 | Serum ferritin anemia Chinese children matched case-control | sonlanım anemi, obezite-trend yok + FERRİTİN-tavanı → AYRI
  9. MED | 40638591 | 2025 | Bench press Iron Cross maximal isometric | konu-dışı token (cimnastik iron-cross) → AYRI
  10. MED | 39244535 | 2024 | Meat types CLTI Singapore Chinese Health Study | sonlanım iskemi, demir×adipozite eklemli-trend yok → AYRI
  11. MED | 38674900 | 2024 | Maternal one-carbon overweight offspring transgenerational | maruziyet one-carbon, demir-trend yok → AYRI
  12. MED | 42030325 | 2026 | Iron overload Pythium mice | hayvan, popülasyon-trend yok → AYRI
  13. MED | 39426026 | 2024 | Haemolysis donor ferritin BMI donation | donör ferritin×BMI kesitsel ama trend-serisi yok + FERRİTİN-tavanı → AYRI (en-yakın AYRI #1)
  14. PPR | PPR1261531 | 2026 | BMI ADHD youth reverse-J | sonlanım ADHD, demir-serisi yok → AYRI
  15. MED | 39702499 | 2024 | Copper abdominal obesity NAFLD case-control | maruziyet bakır, demir-trend yok → AYRI
  16. MED | 42767413 | 2026 | Metals lead-poisoning workers | kurşun-işçi kohortu, trend-seri yok → AYRI
  17. MED | 39920862 | 2025 | Dietary patterns Tehran insulin prospective | patern-kohortu, demir-serisi lite-yok → AYRI
  18. MED | 41972879 | 2026 | Long-term nutritional bariatric India multicentre | bariatrik-kohort, demir-trend lite-yok → AYRI
  19. MED | 39931349 | 2025 | Ferritin OSA overweight/obese NHANES | NHANES-kesit ferritin×OSA, trend-serisi yok + FERRİTİN-tavanı → AYRI
  20. MED | 37749647 | 2023 | BMI/WWI ferritin US adults national | ulusal-kesit ferritin×BMI ama trend-serisi yok + FERRİTİN-tavanı → AYRI (en-yakın AYRI #2)
  21. MED | 41131530 | 2025 | Secular trends dietary patterns Korean KNHANES 2007-2022 | GERÇEK diyet-trend serisi VAR ama demir/adipozite eklemli lite-yok → AYRI (Fig-bekleyen aday; Supplement N)
  22. MED | 40181948 | 2025 | Dietary patterns hypertension Tibet | kesitsel patern, trend-seri yok → AYRI
  23. PPR | PPR1150554 | 2026 | Trace elements muscle quality NHANES cross-sectional | kesitsel, trend yok → AYRI
  24. MED | 40592564 | 2025 | Lifestyle diverticulitis 4 cohorts biobank | sonlanım divertikülit, demir-serisi yok → AYRI
  25. MED | 42356402 | 2026 | Red beetroot low-protein WKY rats | hayvan + pancar-token, popülasyon-trend yok → AYRI
- Fig/Tab sayımı: 0 Fig + 0 Tab (tam-metin açılmadı; lite-düzeyde eklemli-Fig iddiası yok)
- Geri-çekilme notu: Lite-dökümde retraction-alanı taranmadı; bu kayıtta geri-çekilme hükmü yok (yokluk-kanıtı değil, arama-notudur)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 289 vuruşun ilk-25'inde popülasyon demir-trend zaman-serisi Fig/Tab'ı taşıyan doğrulanmış kayıt yok; en-yakın adaylar donör-ferritin×BMI kesiti (39426026) ve ulusal-ferritin×BMI kesiti (37749647) olup ikisi de trend-serisi taşımıyor ve CRP-ayar lite-düzeyde yok; en-yakın gerçek-trend kaydı 41131530 (KNHANES 2007-2022 diyet-trend) demir/adipozite eklemli lite-düzeyde değil
  - EKLEMLİ-sayım = 0: demir-kaynağı + adipozite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan doğrulanmış kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/sabit hükmü verilemez: EKLEMLİ-seri olmadığı için demir-trendinin adipozite-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri eklemlilik-kanıtı sayılmaz
  - FERRİTİN≠DEMİR-TAVANI: İlk-25'teki ferritin×BMI kayıtları (PPR1274911, 39426026, 39931349, 37749647) lite-düzeyde CRP/inflamasyon-ayar/hepsidin/panel ayrımı vermez; demir-yükü-hükmü bu kayıttan çıkarılamaz
  - NHANES-tavanı: İlk-25'teki NHANES kayıtları (39931349, PPR1150554) tek-dalga veya kesit düzeyindedir; tek-pencere NHANES zaman-serisi DEĞİLDİR
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki 289 sayısı yalnızca sorgu-düzeyidir

## YAZAR İDDİASI
- Bu taramada abstract okunmadı (figures+supplements-only kuralı); yazar-iddiası çıkarılmadı
- Lite-başlıklardan iddia üretilmedi; Fig/Supplement açılmadan YAZAR İDDİASI kayda alınmaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, demir→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; 289 sayısı AYRI-havuz büyüklüğüdür, birleştirilemez
- K12f: İlk-25 dışı 264 kayıt açılmadı (kapsam-dışı, TASLAK değil); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab/Supplement kontrolü gerekir (öncelik: 41131530 Tak-2025 KNHANES-trend Fig/Supplement — eklemli-olup-olmadığı lite-dışı)
- Erişim: Lite-düzeyde açık-erişim ayrımı yapılmadı; erişilemeyen-kayıt TASLAK üretilmedi (tam-metin açılmadı)
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (289 vuruşun ilk-25'i ağırlıklı kesitsel/RKÇ/derleme/hayvan/sonlanım-dışı/konu-dışı); başlıkta `trend/"time series"` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Tarama-notu dışında geri-çekme taraması yapılmadı; yokluk-kanıtı değildir

## BAĞLANTILAR
- Europe PMC sorgu (289 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Hüküm-yineleme: EKLEMLİ≠AYRI + FERRİTİN≠DEMİR-TAVANI kurallarıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
- Fig-bekleyen adaylar: 41131530 (Tak-2025, KNHANES 2007-2022 diyet-seküler-trend) — Supplement `N` (lite-alanı); Fig-düzeyinde demir-kaynağı + adipozite-kaynağı + örtüşme-penceresi + birlikte-sonuç kontrolü yapılmadı
