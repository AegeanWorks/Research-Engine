# VA-188 — HFCS/fruktoz/ilave-şeker zaman-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-188 trend-eklemli (T351 L1)
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/sentez/iddia-defteri/INDEX'e dokunulmadı — yalnızca toplama
- Arama dizesi (birebir, görev-emri):
  `TITLE_ABS:(("fructose" OR "high fructose corn syrup" OR HFCS OR "added sugar") AND TITLE_ABS:(trend OR "time series" OR supply) AND TITLE_ABS:(obesity OR "body weight" OR BMI))`
- Europe PMC REST normalize-iz (eşdeğer üçlü-kesişim; iç-içe TITLE_ABS düzleştirildi):
  `TITLE_ABS:("fructose" OR "high fructose corn syrup" OR HFCS OR "added sugar") AND TITLE_ABS:(trend OR "time series" OR supply) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22fructose%22%20OR%20%22high%20fructose%20corn%20syrup%22%20OR%20HFCS%20OR%20%22added%20sugar%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20supply)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- Sorgu tarihi: 2026-11-04; hitCount: 151 (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04); ilk 25 lite-kayıt tarandı (döküm aşağıda)
- Figür+supplement-kuralı: Bu kayıtta abstracttan sayı/iddia alınmadı; tarama yalnızca başlık + lite-meta (kaynak/yıl/başlık) düzeyindedir; Fig/Tab/Supplement açılmadı
- YÖN-TAVANI uygulandı (ayrı fruktoz-trendi + ayrı adipozite-trendi yan-yana yön-kanıtı DEĞİL; arz=tüketim DEĞİL)
- EKLEMLİ≠AYRI KURALI uygulandı (aynı-popülasyonda fruktoz × adipozite joint-model/Fig/Tab gerekir)
- OMURGA KİLİDİ: H-kartı/omurga yeniden okunmadı; bu kayıt yalnızca yeni arama çıktısına dayanır

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST lite); tam-metin Fig/Tab/Supplement doğrulanması yok → TASLAK, iddia üretmez
- Katman: Mekanizma-dışı bağlam katmanı (fruktoz-trend × adipozite-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ-YOK — `bulunamadı` (sorgu-iz + sayı ile); Fig-düzeyinde eklemli fruktoz-trend × adipozite zaman-serisi bu dizide `bulunamadı`
- Rakip (alternatif-açıklama): AYRI-yayınlar var (birey-prospektif kohort ayrı, derleme ayrı, hayvan-müdahale ayrı, politika-değerlendirme ayrı, sonlanım-dışı ayrı, konu-dışı token ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (151) ilk-25 lite-kayıt
- Tarama mantığı: Popülasyon fruktoz-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) fruktoz-kaynağı adı, 2) adipozite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde fruktoz-maruziyeti + kilo-sonucu bağlantısı veya tek-zamanlı kompozisyon EKLEMLİ-trend sayılmaz; arz-serisi tüketim-kanıtı DEĞİL
- YÖN-TAVANI sayım kuralı: Ayrı-yayınlanan fruktoz-trendi ile ayrı-yayınlanan obezite-trendinin aynı-yönde hareketi yön-kanıtı sayılmaz; eklemli joint-model/Fig olmadan dönen/isabit hükmü verilemez; lite-başlıktan ayar/örtüşme çıkarılamaz → tavan-notu düşülür, EKLEMLİ sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n + yöntem): Bu kayda Fig-düzeyinde beşli alınmadı (tam-metin açılmadı); aşağıdaki sayılar yalnızca sorgu-düzeyi sayılardır, birleştirilemez
- Erişilemeyen: TASLAK + K12f (bu taramada tam-metin Fig/Tab/Supplement açılmadı → TASLAK, iddia yok; ilk-25 dışı 126 kayıt açılmadı → `taranmadı` notu)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 151 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı | neden-AYRI):
  1. MED | 41383338 | 2025 | HFCS liver-injury/glucose systematic-review | derleme, popülasyon-trend-serisi yok → AYRI
  2. MED | 40450677 | 2025 | HFCS + citric-acid broiler performance/gut-pH | hayvan-yem (broiler), popülasyon-trend yok → AYRI
  3. MED | 42670173 | 2026 | Male-infertility deviation review | derleme + konu-dışı token-eşleşme, trend yok → AYRI
  4. MED | 40135583 | 2025 | HFCS vs sucrose asthma Black-young-adults CARDIA | birey-kohort, sonlanım astım, popülasyon-trend yok → AYRI
  5. MED | 34769488 | 2021 | ChREBP carbohydrate-intake diseases review | derleme, trend-seri yok → AYRI
  6. MED | 41836291 | 2026 | FMT high-fat/high-sugar fatty-liver mice | hayvan tek-zaman, popülasyon-trend yok → AYRI
  7. MED | 35995049 | 2022 | Dietary-fructose pathologies Annual-Review | derleme, trend-seri yok → AYRI
  8. MED | 42324999 | 2026 | Fructose-food/beverage childhood→adulthood hypertension prospective | birey-prospektif, sonlanım hipertansiyon, popülasyon-trend yok → AYRI
  9. MED | 39307279 | 2024 | Added-sugar mortality/CVD role-of-BMI | birey-kohort (BMI aracılık), trend-seri yok → AYRI
  10. MED | 40104606 | 2025 | Nativity/time-in-US added-sugar consumption | tüketim-farkı (trend-benzeri) ama adipozite-serisi lite-düzeyde yok + arz/tüketim ayrımı lite-çıkarılamaz → AYRI (Fig-bekleyen aday)
  11. MED | 42641959 | 2026 | Lactose/sucrose hepatic-DNL crossover-RCT | akut-RKÇ, popülasyon-trend yok → AYRI
  12. MED | 39640567 | 2024 | Adipocyte-Angptl8 KO mice glucose/obesity-inflammation | hayvan-mekanistik, trend yok → AYRI
  13. MED | 41534304 | 2026 | Fructose-beverages diurnal-redox pediatric-MASLD RCT | kısa-RKÇ, popülasyon-trend yok → AYRI
  14. MED | 42959705 | 2026 | Sugar-1.0-to-4.0 biomanufacturing review | derleme/teknoloji, trend-seri yok → AYRI
  15. MED | 40939275 | 2025 | Sweeteners pediatric-hypertension multicenter | sonlanım hipertansiyon, trend yok → AYRI
  16. MED | 42663503 | 2026 | UK Soft-Drinks-Levy systems-evaluation | politika-değerlendirme; arz/tüketim-trendi olabilir ama adipozite ile aynı-Fig/Tab lite-doğrulanamaz + arz=tüketim DEĞİL → AYRI
  17. MED | 37443272 | 2023 | Aspartame/saccharin adipose-volumes CARDIA | birey-prospektif (tatlandırıcı, fruktoz-değil), popülasyon-trend yok → AYRI
  18. MED | 40115249 | 2025 | SSB/ASB/sugar-forms IBS prospective-cohort | sonlanım IBS, trend yok → AYRI
  19. MED | 38195258 | 2024 | Added-sugar weight-gain/obesity 30y CARDIA | birey-prospektif (en-yakın birey-kanıt) ama popülasyon-trend-serisi yok → AYRI (EKLEMLİ-trend değil)
  20. PPR | PPR774619 | 2023 | Excess-fructose adipose childhood-obesity preprint | preprint/derleme-benzeri, trend-seri yok → AYRI
  21. MED | 38354758 | 2024 | Fructose renal-dysfunction db/db mice | hayvan-mekanistik, trend yok → AYRI
  22. MED | 37370157 | 2023 | HEI-2015 10y-CVD-risk | sonlanım CVD, trend yok → AYRI
  23. MED | 30166639 | 2019 | Glucose- vs fructose-beverages fasting-insulin RCT | kısa-RKÇ, popülasyon-trend yok → AYRI
  24. MED | 28347724 | 2017 | Sweetened-solutions mice high-caloric-diet | hayvan, trend yok → AYRI
  25. MED | 42121724 | 2026 | Lipid/starch grouper-fish growth/hepatic-metabolism | hayvan-dışı (balık-besleme), konu-dışı token → AYRI
- Fig/Tab sayımı: 0 Fig + 0 Tab (tam-metin açılmadı; lite-düzeyde eklemli-Fig iddiası yok)
- Geri-çekilme notu: Lite-dökümde retraction-alanı taranmadı; bu kayıtta geri-çekilme hükmü yok (yokluk-kanıtı değil, arama-notudur)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - L1-dizesi 151 vuruşun ilk-25'inde popülasyon fruktoz/HFCS/ilave-şeker zaman-trendi Fig/Tab'ı taşıyan doğrulanmış kayıt yok; en-yakın adaylar 40104606 (nativity/süre-tüketim farkı) ve 42663503 (UK-Levy değerlendirmesi) Fig-açılmadan eklemli sayılmaz
  - EKLEMLİ-sayım = 0: fruktoz-kaynağı + adipozite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan doğrulanmış kayıt yok
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için fruktoz-trendinin adipozite-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri eklemlilik-kanıtı sayılmaz
  - YÖN-TAVANI: İlk-25'teki birey-kohort kayıtları (40135583, 39307279, 38195258, 42324999) popülasyon-trend sorusuna cevap vermez; 38195258 (CARDIA 30-y ilave-şeker→kilo) en-yakın birey-kanıt olsa da EKLEMLİ-trend sayılmaz; arz/politika kayıtları (40104606, 42663503) tüketim-kanıtı değildir, arz + obezite yan-yana Fig'i bile joint-model sayılmaz
  - K8-eksik notu: Bu kayda Fig-düzeyinde mutlak-baz-dönem-n-yöntem beşlisi alınmadı (tam-metin açılmadı); yukarıdaki 151 sayısı yalnızca sorgu-düzeyidir

## YAZAR İDDİASI
- Bu taramada abstract okunmadı (figures+supplements-only kuralı); yazar-iddiası çıkarılmadı
- Lite-başlıklardan iddia üretilmedi; Fig/Supplement açılmadan YAZAR İDDİASI kayda alınmaz
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, fruktoz→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönem-n-yöntemli eklemli-etki verilemedi; 151 sayısı AYRI-havuz büyüklüğüdür, birleştirilemez
- K12f: İlk-25 dışı 126 kayıt açılmadı (kapsam-dışı, TASLAK değil); adayların tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab/Supplement kontrolü gerekir (öncelik: 40104606 tüketim-farkı Fig/Supplement + 42663503 Levy-değerlendirme Fig/Supplement + 38195258 CARDIA Fig/Supplement — sonuncusu birey-kanıt, trend-değil)
- Erişim: Lite-düzeyde açık-erişim ayrımı yapılmadı; erişilemeyen-kayıt TASLAK üretilmedi (tam-metin açılmadı)
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (151 vuruşun ilk-25'i ağırlıklı derleme/hayvan/kısa-RKÇ/sonlanım-dışı/birey-kohort); başlıkta `trend/"time series"/supply` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Tarama-notu dışında geri-çekme taraması yapılmadı; yokluk-kanıtı değildir

## BAĞLANTILAR
- Europe PMC sorgu (151 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- Hüküm-yineleme: EKLEMLİ≠AYRI + YÖN-TAVANI kurallarıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
- Fig-bekleyen adaylar: 40104606 (Godala-2025, tüketim-farkı) — Supplement `Y` (lite-alanı); 42663503 (Jones-2026, Levy-değerlendirme); 38195258 (Endy-2024, CARDIA 30-y) — Fig-düzeyinde fruktoz-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç kontrolü yapılmadı
