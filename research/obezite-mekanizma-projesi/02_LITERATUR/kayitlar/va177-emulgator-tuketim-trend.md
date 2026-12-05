# VA-177 — Emülgatör-tüketim-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-177 trend
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/senteze dokunulmadı
- Arama dizesi (birebir):
  `TITLE_ABS:(emulsifier OR carrageenan OR "carboxymethylcellulose" OR polysorbate OR "food additive") AND TITLE_ABS:(trend OR "time series" OR consumption OR NHANES OR "ultra-processed") AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(emulsifier%20OR%20carrageenan%20OR%20%22carboxymethylcellulose%22%20OR%20polysorbate%20OR%20%22food%20additive%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20consumption%20OR%20NHANES%20OR%20%22ultra-processed%22)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=core`
- Sorgu tarihi: 2026-11-04; hitCount: 145; ilk 25 kayıt tarandı (döküm aşağıda)
- Web tamamlayıcı: NHANES-emülgatör-maruziyet paneli (Shah-2017) + UPF/satış-paneli + arz-içerik notu için ayrı web taraması yapıldı
- T342 OMURGA KİLİDİ: H-kartı omurgası yeniden okundu (TUR-342 §0 operasyonel tanımlar + §2.1-L1 sorgusu); bu kayıt yalnızca L1 arama çıktısına dayanır, omurgadan yeni çıkarım yazılmadı
- EKLEMLİ≠AYRI KURALI uygulandı (TUR-342 §0: maruziyet-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse kısmi/AYRI; ayrı-trendlerin yan-yana-konması eklemli değil)

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST + web); tam-metin Fig/Tab doğrulaması yalnızca açık-erişim 1 adayda özet-düzeyde, kapalı 3 adayda abstract-düzeyde
- Katman: Mekanizma-dışı bağlam katmanı (emülgatör-tüketim-trendi × kilo-serisi eklemlilik kontrolü); VA-172 (NNS) ve VA-171 (reçete) ile karıştırılmaz
- H (hüküm): EKLEMLİ YOK — `bulunamadı` (sorgu-iz + sayı ile)
- Rakip (alternatif-açıklama): AYRI-yayınlar var (emülgatör-maruziyet kesiti ayrı, UPF-trend ayrı, katkı-satınalma-trend ayrı, hayvan/RKÇ ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (145 vuruş, ilk-25) + web (Shah-NHANES-maruziyet, Steele-NHANES-UPF, Nielsen-Homescan, UK-arz, EFSA-Avrupa, Şili/İsrail-kesitleri)
- Tarama mantığı: Dönen/isabit ayrımı için emülgatör-tüketim yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) maruziyet-kaynağı adı, 2) obezite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; BMI-tabakalı katkı-prevalansı veya kesitsel BMI-farkı trend×trend sayılmaz; kesit-içi korelasyon eklemli-seri değildir
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n): Aşağıdaki tüm sayılar mutlak + baz + dönem + n dörtlüsüyle verildi; dörtlüden biri yoksa sayı alıntılanmadı, eksik yazıldı
- Erişilemeyen: TASLAK + K12f (bu taramada ilk-25 dışı 120 kayıt açılmadı → TASLAK sayılmaz, yalnızca `taranmadı` notu; açılan adaylardan tam-metni kapalı olanlar için Fig/Tab-id histogramı yok)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem + n): 145 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04)
- İlk-25 dökümü (sıralama: varsayılan relevance; kaynak | PMID/ID | yıl | başlık-kırpıntı):
  1. MED | 41739765 | 2026 | The associations of dietary exposure to selected food additives with dietary patterns and overweight (aday-A1, kesit → AYRI)
  2. MED | 42507279 | 2026 | Effect of Ultra Processed Foods on Cancer Risk and Strategies for Risk Mitigation (derleme, trend-seri yok)
  3. MED | 42909331 | 2026 | Global research landscape ... ultra-processed food intake and cardiometabolic health (bibliyometrik, seri yok)
  4. MED | 42939200 | 2026 | Effects of Grain Source and Emulsifier Supplementation ... (hayvan-yem, insan-trend yok)
  5. PPR | PPR1258995 | 2026 | Food additive exposure associated with reduction in gut microbiota diversity (preprint, kilo-trend yok)
  6. MED | 42095189 | 2026 | Safety of acute exposure to food additive glycerol E422 from beverages (akut-maruziyet, kilo-seri yok)
  7. MED | 41807089 | 2026 | Exposure to Food Additives, Dietary Indicators, and Adiposity in Chilean Preschool Children (aday-A2, kesit → AYRI)
  8. MED | 39593091 | 2024 | Carrageenan and insulin resistance in humans randomised double-blind cross-over (akut-RKÇ, trend yok)
  9. MED | 37616199 | 2023 | Maternal emulsifier consumption programs offspring metabolic health in mice (hayvan, trend yok)
  10. MED | 42968325 | 2026 | Triacetin suppresses fat accumulation in high-fat diet-fed mice (hayvan, trend yok)
  11. MED | 41667009 | 2026 | Clean-label approaches slowly digestible rice flour (gıda-teknoloji, seri yok)
  12. AGR | IND609224463 | 2025 | Review maternal monosodium glutamate offspring health (derleme, konu-dışı)
  13. MED | 40651333 | 2025 | Review maternal monosodium glutamate offspring health (derleme, konu-dışı)
  14. PPR | PPR1120713 | 2025 | Egg White Rice-Shaped Analogue Satiety Hormones (akut-RKÇ, emülgatör-trend yok)
  15. MED | 36704802 | 2022 | Impact of food ingredients and additives on estimation of UPF (yöntem, seri yok)
  16. MED | 39980420 | 2025 | Food-grade titanium dioxide exposure age groups global regions SR-MA (maruziyet-SR, kilo-seri yok)
  17. MED | 38423749 | 2024 | Artificial food additives hazardous to long-term health (derleme, seri yok)
  18. MED | 39446275 | 2024 | Bacterial Nanocellulose Consumption ... Rats (hayvan, trend yok)
  19. MED | 38945596 | 2024 | Edible hydrogel dual network weight management (materyal, trend yok)
  20. AGR | IND608496959 | 2024 | Edible hydrogel ... (tekrar-kayıt, trend yok)
  21. MED | 34353196 | 2022 | Association of Emulsifier and Highly Processed Food Intake with Circulating Markers ... (aday-A3, kesit-biyobelirteç → AYRI)
  22. MED | 38259509 | 2024 | Oxidized konjac glucomannan ... gut microbiota (hayvan, trend yok)
  23. MED | 38541649 | 2024 | Sucralose: From Sweet Success to Metabolic Controversies (derleme, emülgatör-trend yok)
  24. MED | 39226266 | 2024 | Urinary metabolic profile after MSG consumption in rat (hayvan, trend yok)
  25. MED | 39528115 | 2025 | Toxicological analysis ... secoxyloganin (toksikoloji, trend yok)
- Eklemli-aday eleme (Fig/Tab-düzeyi, TUR-342 §0 dörtlü):
  - A1 PMID 41739765 (Atary-Sheetryt 2026, PLoS One): Tel-Hai kohortu kesit; katkı-maruziyeti + BMI-farkı var, tüketim-trend-serisi yok, örtüşme-penceresi yok, aynı-Fig/Tab'da iki-seri yok → AYRI
  - A2 PMID 41807089 (Zancheta 2026, Pediatr Obes): Şili-okulöncesi kesit n=941; katkı-örüntüsü + BMI var, trend-serisi yok, örtüşme-penceresi yok → AYRI
  - A3 PMID 34353196 (Um 2022, Nutr Cancer): CPS-3 alt-çalışma n=588 kesit; emülgatör-g/gün + yüksek-işlenmiş-%kcal/gün + geçirgenlik/inflamasyon belirteci var, obezite-trend-serisi yok → AYRI
  - A0-web PMID 28346062 (Shah 2017, FDA): NHANES 1999–2002 vs 2003–10 iki-dönem emülgatör-maruziyet var (isabit), obezite-kaynağı + örtüşme-pencereli birlikte-sonuç yok → AYRI (ana-dizede başlıkta obezite terimi geçtiği hâlde ilk-25'e girmedi; web-tamamlayıcıda yakalandı)
- PMID doğrulama (Europe PMC REST `EXT_ID:... AND SRC:MED`, `resultType=core`):
  - PMID 41739765 → doğrulandı: Atary-Sheetryt I et al., PLoS One 2026;21(2):e0341825, DOI 10.1371/journal.pone.0341825, PMCID PMC12935198, açık-erişim, geri-çekilme işareti yok
  - PMID 41807089 → doğrulandı: Zancheta C et al., Pediatr Obes 2026;21(3):e70098, DOI 10.1111/ijpo.70098, kapalı-erişim özet, geri-çekilme işareti yok
  - PMID 34353196 → doğrulandı: Um CY et al., Nutr Cancer 2022;74(5):1701–1711, DOI 10.1080/01635581.2021.1957947, kapalı-erişim özet, geri-çekilme işareti yok
  - PMID 28346062 → doğrulandı: Shah R et al., Food Addit Contam Part A 2017;34(6):905–917, DOI 10.1080/19440049.2017.1311420, kapalı-erişim özet, geri-çekilme işareti yok
- Geri-çekilme notu: Yukarıdaki 4 doğrulanmış kayıtta Europe PMC `retraction`/`isRetracted` alanı yok; webde geri-çekme duyurusu bulunamadı (2026-11-04)
- NHANES-maruziyet-paneli notu (dönem + analit):
  - Shah-2017 (1999–2002 vs 2003–10, baz: ABD ≥2 yaş, NHANES 1/2-gün + NPD 10–14-gün, n abstractta yok → K8-n-eksik): lesitin ~60 + MDG ~80 mg/kg/gün, CMC lesitin/MDG'nin 1/2–1/3'ü, P80 CMC'nin ~1/2'si; iki-dönem arasında önemli artış-kanıtı yok (isabit)
  - Steele-UPF 2007–2012 (n=23.847 ≥2 yaş, 1×24h-recall, baz: NHANES 2007–2012): %57,6 (2007–2008) → %59,7 (2011–2012), ~+1 puan/dalga, P<0,05 (dönen; emülgatör-özgül değil, UPF-vekil)
- Satış/arz-paneli notu (dönem + analit):
  - Nielsen-Homescan 2001→2019 (baz: ABD-hanehalkı satınalma, n=355.870 ürün 2001 / 414.629 ürün 2019): katkı-içeren hacim %49,6→%59,5 (p<0,001); ortalama katkı-sayısı 3,7→4,5; katkı-özgül emülgatör-tonajı yok (dönen-vekil)
  - UK-arz 2008–14-örneklem/2023-online (baz: NDNS-kategorileri, n=32.719 taranan / 12.844 uygun): emülgatör-içeren %51,7 (6.642/12.844); medyan 2 emülgatör/ürün; lesitin %23,4 + MDG %14,5 (kesit, trend-seri yok)
  - EFSA-Avrupa (baz: 22 ülke, dönem: ülke-anket yılları): UPF-enerji-payı %14–44; zaman-yönü karma: çoğu −%2–15, Finlandiya/İspanya/İngiltere +%3–9 (dönen/isabit karışık; emülgatör-özgül değil)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - Shah 2017 (1999–2002 vs 2003–10, ABD ≥2 yaş): lesitin ~60 + MDG ~80 mg/kg/gün (mutlak + baz + dönem tam, n eksik); CMC daha düşük, P80 en-düşük; "no evidence exposure levels have substantially increased" (isabit; mutlak + baz + dönem tam)
  - Steele 2018-kesiti (NHANES 2007–2012, n=23.847 ≥2 yaş): UPF-enerji %57,6→%59,7 (mutlak + baz + dönem + n tam; emülgatör-özgül değil)
  - Nielsen 2023 (2001→2019, 355.870→414.629 ürün): katkı-içeren hacim %49,6→%59,5, p<0,001; ortalama 3,7→4,5 katkı/ürün (mutlak + baz + dönem + n tam; emülgatör-tonajı yok)
  - Zancheta 2026 (Şili 2016-kohortu, n=941, 4–6 yaş): 45,5 maruziyet/gün + 24,7 farklı/gün; flavouring %99; meyve+soft-drink %24,4 kaynak; 5 örüntü, 2'si BMI-ilişkili (mutlak + baz + dönem + n tam, kesit-trend yok)
  - Atary-Sheetryt 2026 (Tel-Hai, n=924, 19–65 yaş): normal 622 (%67,3) vs fazla 302 (%32,7); fazla-kilo sorbat/nitrit + karragenan/sülfat + asesülfam/aspartam daha yüksek, p<0,05 (mutlak + baz + dönem + n tam, kesit-trend yok)
  - Um 2022 (CPS-3, n=588, 6×24h + 2 açlık-kan 6-ay-arayla): emülgatör-g/gün GlycA P-trend=0,02; yüksek-işlenmiş-%kcal anti-LPS P-trend=0,001 (mutlak + baz + dönem + n tam, trend-seri yok)
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - EKLEMLİ-sayım = 0: İlk-25 + daraltılmış-adaylar (A1/A2/A3/A0) içinde maruziyet-kaynağı + obezite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab-birlikte-sonuç dörtlüsünü taşıyan kayıt yok; en-yakın kesitler (A1/A2) trend-boyutu taşımaz, en-yakın trend (A0/Shah) kilo-serisi taşımaz → AYRI sayıldı
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için emülgatör-tüketim-trendinin kilo-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri (Shah-isabit, Steele-dönen, Nielsen-dönen, EFSA-karma) eklemlilik-kanıtı sayılmaz
  - K8-eksik notu: Shah-NHANES için NHANES-dalga-n bu kayda alınmadı (özet-n-eksik); UK-arz için emülgatör-tonaj-serisi yok (prevalans-vekil); tam-sayı alıntısı yok

## YAZAR İDDİASI
- Shah vd. (2017): Mevcut kullanım-düzeylerinde JECFA-ADI ışığında güvenlik-kaygısı doğmadı; iki-dönemde maruziyet önemli-ölçüde artmadı
- Atary-Sheetryt vd. (2026): Katkı-tüketimi güvenlik-limitini aşmasa da obeziteyle ilişkisi halk-sağlığı-kaygısıdır; kılavuzlar UPF'yi kalori-dışı da değerlendirmeli
- Zancheta vd. (2026): Şili-okulöncesinde katkı-maruziyeti yüksek; örüntüler kötü-diyet + yüksek-BMI ile bağlı; izleme/düzenleme gerekir
- Um vd. (2022): Emülgatör + yüksek-işlenmiş-tüketim geçirgenlik/inflamasyon-belirteçleriyle bağlı olabilir; ek-çalışma gerekir
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, emülgatör→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönemli eklemli-etki verilemedi; yukarıdaki sayılar AYRI-kaynaklara aittir, birleştirilemez
- K12f: İlk-25 dışı 120 kayıt açılmadı (kapsam-dışı, TASLAK değil); A2/A3/A0 kapalı-erişim tam-metrik Fig/Tab-id bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir
- Erişim: Doğrulanmış 1 PMID açık-erişim (PMC12935198); 3 özet-düzeyi (41807089, 34353196, 28346062); erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (145 vuruşun çoğu hayvan/materyal/derleme); başlıkta `trend` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Europe PMC + web taramasında geri-çekme bulunamadı; yokluk-kanıtı değil, arama-notudur

## BAĞLANTILAR
- Europe PMC sorgu (145 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- PMID 41739765 (Atary-Sheetryt 2026, Tel-Hai-kesit): https://europepmc.org/articles/PMC12935198 — DOI 10.1371/journal.pone.0341825
- PMID 41807089 (Zancheta 2026, Şili-okulöncesi): https://doi.org/10.1111/ijpo.70098 — DOI 10.1111/ijpo.70098
- PMID 34353196 (Um 2022, CPS-3): https://doi.org/10.1080/01635581.2021.1957947 — DOI 10.1080/01635581.2021.1957947
- PMID 28346062 (Shah 2017, NHANES-maruziyet-isabit): https://doi.org/10.1080/19440049.2017.1311420 — DOI 10.1080/19440049.2017.1311420
- Arz/vekil-bağlam: UK-arz %51,7 (PMC10641632) + Nielsen-2001-2019 %49,6→%59,5 (PMC10200736) + Steele-NHANES %57,6→%59,7 (PMC5855172) + EFSA-Avrupa %14–44 (PMC8921104)
- Hüküm-yineleme: EKLEMLİ≠AYRI kuralıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
