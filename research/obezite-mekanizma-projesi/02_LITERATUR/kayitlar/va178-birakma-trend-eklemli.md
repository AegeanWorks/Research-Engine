# VA-178 — Sigara-bırakma-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-178 trend
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/senteze dokunulmadı
- Arama dizesi (birebir):
  `TITLE_ABS:(smoking OR cigarette OR tobacco) AND TITLE_ABS:(cessation OR quit OR decline OR trend) AND TITLE_ABS:(obesity OR "body weight" OR BMI OR "weight gain")`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(smoking%20OR%20cigarette%20OR%20tobacco)%20AND%20TITLE_ABS:(cessation%20OR%20quit%20OR%20decline%20OR%20trend)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI%20OR%20%22weight%20gain%22)&format=json&pageSize=25&resultType=core`
- Sorgu tarihi: 2026-11-04; hitCount: 6714; ilk 25 kayıt tarandı (döküm aşağıda)
- Web tamamlayıcı: NHIS bırakma-hızı paneli (Mendez-2022, JAMA-2023, Surgeon-General-2020) + NHANES obezite-prevalansı + Flegal-PAF-tavanı + BMJ-ko-okürrens notu için ayrı web taraması yapıldı
- OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı; bu kayıt yalnızca yeni L1 arama çıktısına dayanır, omurgadan yeni çıkarım yazılmadı
- EKLEMLİ≠AYRI KURALI uygulandı (bırakma-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse AYRI; ayrı-trendlerin yan-yana-konması eklemli değil)

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST + web); tam-metin Fig/Tab doğrulaması yalnızca açık-erişim 1 adayda özet-düzeyde, kapalı 1 adayda abstract-düzeyde
- Katman: Mekanizma-dışı bağlam katmanı (bırakma-trendi × kilo-serisi eklemlilik kontrolü); VA-177 (emülgatör) ve VA-171 (reçete) ile karıştırılmaz
- H (hüküm): EKLEMLİ YOK — `bulunamadı` (sorgu-iz + sayı ile)
- Rakip (alternatif-açıklama): AYRI-yayınlar var (bırakma-sonrası-kilo birey-kohortu ayrı, bırakma-hızı-trendi ayrı, obezite-prevalans-trendi ayrı, derleme ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (6714 vuruş, ilk-25) + web (NHIS/Mendez, JAMA-NHIS-2011-2022, NHANES-obezite, Flegal-1995-NEJM, BMJ-2006-ko-okürrens, Tian-2015-meta)
- Tarama mantığı: Dönen/isabit ayrımı için bırakma-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) bırakma-kaynağı adı, 2) obezite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; bırakma-sonrası birey-kilo-farkı (PATH/PATH-kohort, prospektif-kohort) trend×trend sayılmaz; kesit-içi ko-okürrens eklemli-seri değildir
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n): Aşağıdaki tüm sayılar mutlak + baz + dönem + n dörtlüsüyle verildi; dörtlüden biri yoksa sayı alıntılanmadı, eksik yazıldı
- Erişilemeyen: TASLAK + K12f (bu taramada ilk-25 dışı 6689 kayıt açılmadı → TASLAK sayılmaz, yalnızca `taranmadı` notu; açılan adaylardan tam-metni kapalı olanlar için Fig/Tab-id histogramı yok)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem + n): 6714 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04)
- İlk-25 dökümü (sıralama: varsayılan relevance; kaynak | PMID/ID | yıl | başlık-kırpıntı):
  1. MED | 42667650 | 2026 | The impact of cessation aids on sustained quitting and weight gain ... PATH study (aday-A1, birey-düzey → AYRI)
  2. MED | 42963567 | 2026 | Socioeconomic, behavioral, psychological correlates of body weight ... 12-year German (korelat-kesit → AYRI)
  3. MED | 42332341 | 2026 | Beyond Tobacco Prevention: Effects of Tobacco 21 Laws on Young Adults' Body Weight (politika-kohort, trend-seri yok → AYRI)
  4. MED | 42160746 | 2026 | Smoking Cessation, Weight Change, and Risk of Dementia: Prospective Cohort (birey-sonuç → AYRI)
  5. MED | 42849341 | 2026 | Combination bupropion-zonisamide ... prevents weight gain during switching (müdahale, trend yok)
  6. MED | 42529623 | 2026 | GLP-1 agonists for smoking cessation and post-cessation weight management: SR-MA (derleme, seri yok)
  7. MED | 42928040 | 2026 | Preventive Effect of Smoking Cessation on Diabetes Onset: Target Trial Emulation (birey-sonuç → AYRI)
  8. MED | 41038391 | 2026 | Impact of smoking reduction on food demand in people with excess weight (akut-talep, trend yok)
  9. MED | 41967661 | 2026 | Therapeutic Potential of GLP-1RAs for Smoking Cessation (derleme, seri yok)
  10. PPR | PPR1114856 | 2025 | Smoking Cessation, Weight Change, and Risk of Dementia (preprint-tekrar, AYRI)
  11. MED | 40438565 | 2025 | Smoking, Obesity, and Post-Cessation Weight Gain: Neurobiological Intersection (aday-A2, derleme → AYRI)
  12. MED | 42030767 | 2026 | Barriers to vape cessation ... adolescents (konu-dışı-trend)
  13. MED | 42069553 | 2026 | Determinants of smoking-cessation intentions ... Thailand (niyet-kesiti, kilo-seri yok)
  14. MED | 42321476 | 2026 | Weight changes after smoking cessation and risk of hip fractures ... nationwide cohort (birey-sonuç → AYRI)
  15. MED | 42757239 | 2026 | Smoking cessation, weight change, and frailty: US Health and ... longitudinal (birey-sonuç → AYRI)
  16. MED | 42068282 | 2026 | Comparing dietary patterns and weight outcomes between smokers and ex-smokers (kesit → AYRI)
  17. MED | 41624192 | 2025 | Inverse relation body weight and phosphate ... lifestyle (konu-dışı)
  18. MED | 41415021 | 2025 | Challenges Overcoming Addiction: Motivation to Quit (niyet, kilo-seri yok)
  19. MED | 41944019 | 2026 | Effectiveness Single Auriculotherapy Session for Smoking Cessation (RKÇ, trend yok)
  20. MED | 41480599 | 2025 | Managing smoking cessation in diabetes (derleme, seri yok)
  21. MED | 41884970 | 2026 | Anxiety Sensitivity and Smoking in Black Adults With Obesity (kesit, trend yok)
  22. MED | 42847408 | 2026 | Race differences effect of obesity on inflammation ... who quit smoking (alt-grup-kesit → AYRI)
  23. MED | 42645731 | 2026 | Smoking cessation and harm reduction in type 2 diabetes: DiaSmokeFree (kılavuz, seri yok)
  24. MED | 42658873 | 2026 | Smoking cessation associated with regression of LVH: 6-year retrospective (birey-sonuç → AYRI)
  25. MED | 41378650 | 2025 | Prevention and harm reduction of obesity (klinik-önleme, seri yok)
- Eklemli-aday eleme (Fig/Tab-düzeyi dörtlü):
  - A1 PMID 42667650 (Murphy 2026, PATH Wave-6, n=2454 bırakma-denemeli): bırakma-yardımı × bırakma-başarısı + yeme/kilo-artışı var, popülasyon bırakma-trend-serisi yok, obezite-prevalans-serisi yok, örtüşme-penceresi yok → AYRI
  - A2 PMID 40438565 (Golden-Davis 2025, derleme): bırakma-sonrası-kilo-engeli + nörobiyoloji + farmakoterapi var, iki-kaynaklı örtüşen yıl-serisi yok, birlikte-Fig/Tab yok → AYRI
  - A0-web Flegal-1995-NEJM (NHANES-III, n=5247, 35+ yaş): bırakma-atfedilebilir-fazla-kilo hesabı var ama tek-pencere PAF-tavanı, çift-serili Fig/Tab-trend değil → AYRI (ana-dizede ilk-25'e girmedi; web-tamamlayıcıda yakalandı)
  - A0-web BMJ-2006 (NHIS-2002, n=29.305): %23,5 obez + %22,7 sigara + %4,7 ikisi-birlikte kesiti var, trend-seri yok → AYRI
- PMID doğrulama (Europe PMC REST `EXT_ID:... AND SRC:MED`, `resultType=core`):
  - PMID 42667650 → doğrulandı: Murphy CM et al., Nicotine Tob Res 2026;ntag189 (aheadofprint), DOI 10.1093/ntr/ntag189, kapalı-erişim özet, geri-çekilme işareti yok
  - PMID 40438565 → doğrulandı: Golden A, Davis JM, J Multidiscip Healthc 2025;18:2889–2900, DOI 10.2147/JMDH.S509971, PMCID PMC12118490, açık-erişim, geri-çekilme işareti yok
- Geri-çekilme notu: Yukarıdaki 2 doğrulanmış kayıtta Europe PMC `retraction`/`isRetracted` alanı yok; webde geri-çekme duyurusu bulunamadı (2026-11-04)
- NHIS/ulusal-anket bırakma-hızı + obezite-prevalansı dönem-örtüşmesi notu (AYRI-kaynaklar, birleştirilmedi):
  - NHIS bırakma-hızı (Mendez-2022, baz: ABD-sivil-kurumsal-dışı NHIS + NSDUH, 6-yıllık dilimler): yıllık bırakma-hızı %4,2 (2008–2013) → %5,4 (2014–2019) NHIS, +%29; NSDUH %4,2→%5,6 (+%33); 1990–2019 monoton artış (%2,4 → %5,4); n dalga-özgül bu kayda alınmadı → K8-n-eksik
  - NHIS sigara-prevalansı (baz: ABD-yetişkin NHIS, n=353.555 birikimli 2011–2022 JAMA-2023): 18–24 yaş %19,2 (2011) → %4,9 (2022); 25–39 yaş %22,4→%11,4; 40–64 yaş %21,2→%15,2; 65+ %8,7→%9,4 isabit (mutlak + baz + dönem + n tam; kilo-serisi aynı Fig/Tab'de yok → AYRI)
  - NHANES obezite-prevalansı örtüşen dönem (web-özet, baz: ABD NHANES): yetişkin-obezite ~%31 (2002-civarı BMJ-atfı) → ~%42 (2017–2018 Hales-atfı-dönem); bırakma-hız-artış penceresi (2014–2019) ile dönem-örtüşmesi var ama aynı-kaynak-aynı-Fig/Tab birlikte-seri yok → AYRI
  - Flegal-PAF-tavanı (Flegal-1995-NEJM, baz: NHANES-II→III 35–74 yaş, n=5247): 10-yıllık bırakma-atfedilebilir kilo-farkı erkek +4,4 kg / kadın +5,0 kg; fazla-kilo-artışının bırakmaya-atfedilen kısmı erkek 2,3/9,6 puan (~%24) + kadın 1,3/8,0 puan (~%16); Baum-Chou genç-yetişkin %2 tamamlayıcı-tavan (mutlak + baz + dönem + n tam; tek-pencere PAF, çift-trend değil → AYRI)
  - Ko-okürrens-kesiti (BMJ-2006, baz: NHIS-2002, n=29.305 ≥18 yaş): obez %23,5 + sigara %22,7 + ikisi-birlikte %4,7 (9 milyon kişi) (mutlak + baz + dönem + n tam; kesit, trend değil → AYRI)

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - Europe PMC (2026-11-04, TITLE_ABS üçlü-kesişim): 6714 kayıt (mutlak + baz + dönem tam); ilk-25'te bırakma-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç dörtlüsünü taşıyan Fig/Tab yok
  - Mendez-2022 (NHIS/NSDUH, 6-yıllık): yıllık bırakma-hızı %4,2 (2008–2013) → %5,4 (2014–2019) NHIS; %4,2→%5,6 NSDUH (mutlak + baz + dönem tam, n eksik)
  - JAMA-2023 (NHIS 2011–2022, n=353.555): 18–24 yaş %19,2→%4,9; 65+ %8,7→%9,4 isabit (mutlak + baz + dönem + n tam)
  - BMJ-2006 (NHIS-2002, n=29.305): obez %23,5 + sigara %22,7 + birlikte %4,7 (mutlak + baz + dönem + n tam; kesit)
  - Flegal-1995 (NHANES-II→III, n=5247, 35+ yaş): bırakma-farkı erkek +4,4 kg / kadın +5,0 kg; atfedilen fazla-kilo-artışı erkek 2,3/9,6 puan + kadın 1,3/8,0 puan (mutlak + baz + dönem + n tam; PAF-tavanı)
  - Tian-2015-meta (35 kohort, 63.403 bırakan + 388.432 içmeye-devam): bırakanlarda ortalama +4,10 kg (%95 GA 2,69–5,51) + BMI +1,14 kg/m2; ayarlanmış-fark +2,61 kg (mutlak + baz + dönem + n tam; birey-düzey, trend değil)
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - EKLEMLİ-sayım = 0: İlk-25 + daraltılmış-adaylar (A1/A2/A0) içinde bırakma-kaynağı + obezite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab-birlikte-sonuç dörtlüsünü taşıyan kayıt yok; en-yakın birey-kohortlar (A1/PATH, 42160746-demans, 42321476-kalça-kırığı) trend-boyutu taşımaz, en-yakın trendler (Mendez-bırakma-hızı, JAMA-prevalans, NHANES-obezite) kilo/bırakma-serisini aynı Fig/Tab'de taşımaz → AYRI sayıldı
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için bırakma-trendinin kilo-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri (bırakma-hızı-artan/dönen, genç-prevalans-dönen, 65+-isabit, obezite-dönen) eklemlilik-kanıtı sayılmaz
  - K8-eksik notu: Mendez-dalga-n bu kayda alınmadı (özet-n-eksik); NHANES-obezite örtüşen-dönem tam-sayı bu kayda alınmadı (web-özet); tam-sayı alıntısı yok

## YAZAR İDDİASI
- Murphy vd. (2026): Gerçek-dünya bırakma-denemelerinde yaygın bırakma-yardımları bırakma-başarısını artırmadı ve kilo-artışını önlemedi; e-sigara-ile-bırakanlar daha az başarılı, kilo-artışı benzer
- Golden-Davis (2025): Bırakma-sonrası-kilo-artışı bırakmayı engeller; nikotin-bağımlılığı + obezite ortak dopaminerjik/POMC-deregülasyonu taşır; naltrekson-bupropion-kombinasyonu iki-yönü de destekler
- Flegal vd. (1995): Bırakma fazla-kilo-artışının küçük-kısmını açıklar (erkek ~1/4, kadın ~1/6); artışın çoğu bırakma-dışı
- Mendez vd. (2022): Bırakma-hızı artmaya devam ediyor (2014–2019 +%29–33); yakın-dönem prevalans-düşüşünün ~%60'ı bırakma-hızına, ~%40'ı başlama-düşüşüne atfedilebilir
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, bırakma→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönemli eklemli-etki verilemedi; yukarıdaki sayılar AYRI-kaynaklara aittir, birleştirilemez
- K12f: İlk-25 dışı 6689 kayıt açılmadı (kapsam-dışı, TASLAK değil); A1 kapalı-erişim tam-metrik Fig/Tab-id bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir
- Erişim: Doğrulanmış 1 PMID açık-erişim (PMC12118490); 1 özet-düzeyi (42667650); erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (6714 vuruşun çoğu birey-kohort/müdahale/derleme); başlıkta `trend` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Europe PMC + web taramasında geri-çekme bulunamadı; yokluk-kanıtı değil, arama-notudur

## BAĞLANTILAR
- Europe PMC sorgu (6714 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- PMID 42667650 (Murphy 2026, PATH): https://doi.org/10.1093/ntr/ntag189 — DOI 10.1093/ntr/ntag189
- PMID 40438565 (Golden-Davis 2025, derleme): https://europepmc.org/articles/PMC12118490 — DOI 10.2147/JMDH.S509971
- NHIS-bırakma-hızı: Mendez-2022 PMC9596994 (NHIS %4,2→%5,4 + NSDUH %4,2→%5,6) + JAMA-2023 NHIS-2011-2022 (n=353.555) + Surgeon-General-2020-CCS
- Obezite-örtüşme: BMJ-2006 NHIS-2002 (n=29.305, %4,7 birlikte) + Flegal-1995-NEJM (n=5247, 2,3/9,6 + 1,3/8,0 puan) + Tian-2015-meta (63.403 bırakan, +4,10 kg)
- Hüküm-yineleme: EKLEMLİ≠AYRI kuralıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
