# VA-171 — Psikotrop-reçete-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-171 reçete
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/senteze dokunulmadı
- Arama dizesi (birebir):
  `TITLE_ABS:(antipsychotic OR antidepressant OR psychotropic) AND TITLE_ABS:(prescription OR trend OR "time series") AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(antipsychotic%20OR%20antidepressant%20OR%20psychotropic)%20AND%20TITLE_ABS:(prescription%20OR%20trend%20OR%20%22time%20series%22)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=core`
- Sorgu tarihi: 2026-11-04; hitCount: 238; ilk 25 kayıt tarandı (detay aşağıda)
- Web tamamlayıcı: MEPS/NHANES-ilaç-paneli + CPRD/Danimarka-kayıtları notu için ayrı web taraması yapıldı
- T255 OMURGA KİLİDİ: yeniden okuma yapılmadı; bu kayıt yalnızca yeni arama çıktısına dayanır
- EKLEMLİ≠AYRI KURALI uygulandı

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST + web); tam-metin Fig/Tab doğrulaması yalnızca açık-erişim 3 adayda özet-düzeyde
- Katman: Mekanizma-dışı bağlam katmanı (reçete-trend × kilo-serisi eklemlilik kontrolü); VA-170 (çevresel-kimyasal) ile karıştırılmaz
- H (hüküm): EKLEMLİ YOK — `bulunamadı` (sorgu-iz + sayı ile)
- Rakip (alternatif-açıklama): AYRI-yayınlar var (reçete-trendi ayrı, kilo-sonucu ayrı, birey-düzeyde bağlı kohortlar ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim + web (NHSBSA, Truveta, Lancet Psychiatry multinational, CPRD, Danimarka, NHANES/MEPS)
- Tarama mantığı: Dönen/isabit ayrımı için reçete-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) reçete-kaynağı adı, 2) obezite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; birey-düzeyde reçete-maruziyeti + kilo-sonucu bağlantısı (Gafoor/Heald tipi) EKLEMLİ-trend sayılmaz
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem): Aşağıdaki tüm sayılar mutlak + baz + dönem üçlüsüyle verildi; üçlüden biri yoksa sayı alıntılanmadı, eksik yazıldı
- Erişilemeyen: TASLAK + K12f (bu taramada ilk-25 dışı 213 kayıt açılmadı → TASLAK sayılmaz, yalnızca `taranmadı` notu; açılan 3 aday erişilebilirdi, TASLAK yok)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem): 238 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04)
- İlk-25 dökümü (kaynak | PMID/ID | yıl | başlık-kırpıntı):
  1. PPR | PPR1323097 | 2026 | Antipsychotic use and metabolic syndrome: NHANES 2005–2018 cross-sectional (preprint)
  2. MED | 42594759 | 2026 | GLP-1 prescribing for schizophrenia-spectrum (safety-net)
  3. MED | 42501649 | 2026 | Antidepressant fetal-development ultrasound (konu-dışı)
  4. MED | 42834562 | 2026 | Infection after hysterectomy (konu-dışı)
  5. MED | 42623271 | 2026 | Paliperidone 6-mo vs 3-mo weight/metabolic (post-hoc)
  6. PPR | PPR1067886 | 2025 | Antidepressant acceptability genetics (preprint)
  7. MED | 40536599 | 2025 | Heald et al. Early antipsychotic choice → 5-y weight (aday-A)
  8. MED | 41378657 | 2025 | Pharmacotherapy for obesity management (derleme)
  9. MED | 42714565 | 2026 | Oxytocin free-T3/T4 + QoL obesity (konu-dışı)
  10. MED | 39662387 | 2025 | REAP-BD long-acting injectable (trend-yok)
  11. MED | 42578538 | 2026 | Bipolar prescription trends Global Bipolar Cohort (reçete-trend var, kilo-serisi yok → AYRI)
  12. MED | 42722435 | 2026 | CPAP adherence-depression OSA (konu-dışı)
  13. MED | 40250326 | 2025 | Prozac adolescence-pain (konu-dışı)
  14. MED | 42869415 | 2026 | Oral-fluid biomarkers BMI (konu-dışı)
  15. MED | 41274552 | 2025 | BMI-z change antidepressant youth (aday-B)
  16. MED | 40491244 | 2025 | Adjunctive antidepressant Asian consortium (trend-yok)
  17. MED | 40830362 | 2025 | Pharmacogenetic antipsychotic lipid/BMI GWAS (trend-yok)
  18. MED | 39323217 | 2024 | Trajectories daily antipsychotic use + weight first-episode psychosis (aday-C)
  19. MED | 38127310 | 2023 | Metformin for antipsychotic weight children (müdahale)
  20. MED | 40801228 | 2025 | Cardiometabolic monitoring antipsychotics Australian primary care 2011–2017 (aday-D)
  21-25: konu-dışı (liraglutide-psychiatric, psychosis-risk calculator, QI obesity-identification, Xiaoyaosan-rat, ketamine-SERT)
- PMID doğrulama (Europe PMC REST `EXT_ID:... AND SRC:MED`, `resultType=core`):
  - PMID 40536599 → doğrulandı: Heald A et al., Neurol Ther 2025;14:1657–1670, DOI 10.1007/s40120-025-00780-4, PMCID PMC12255610, açık-erişim, geri-çekilme işareti yok
  - PMID 29793997 → doğrulandı: Gafoor R et al., BMJ 2018;361:k1951, DOI 10.1136/bmj.k1951, PMCID PMC5964332, CPRD 2004–14, geri-çekilme işareti yok
  - PMID 34907655 → doğrulandı: Hales CM et al., Obesity 2022;30:229–239, DOI 10.1002/oby.23299, PMCID PMC8842491 (NIHMS1776184), NHANES 1999–2018, geri-çekilme işareti yok
  - Not: İlk sorguda `29789367` yanlış-eşleşme verdi (mBio Laverania-RH5); doğrusu `29793997` web-PubMed çaprazıyla düzeltildi
- Geri-çekilme notu: Yukarıdaki 3 doğrulanmış kayıtta Europe PMC `retraction`/`commentCorrection:Retraction` alanı yok; webde geri-çekme duyurusu bulunamadı (2026-11-04)
- MEPS/NHANES-ilaç-paneli notu (web):
  - NHANES ilaç-paneli: 1999–2018, n=52.340 (Hales 2022); 30-gün reçete-kullanımı + ölçülen BMI; obezojenik-ilaç tanımı 2015 Endocrine Society
  - MEPS psikiyatri-paneli: 1999–2002 / 2006–2009 / 2015–2018 dalgaları; antidepresan/benzodiazepin/ADHD/antipsikotik/duygudurum-düzenleyici kullanıcı-oranları; BMI-eklemli Fig/Tab yok (AYRI)
  - NHANES genç-psikotrop-trend: 2001–2020, 6–24 yaş, psikotrop %5,3→%8,3 (mutlak + baz + dönem tam); kilo-serisi aynı Fig/Tab'de yok (AYRI)
- Ulusal-reçete-veritabanı notu (web):
  - İngiltere-CPRD: Aurum/GOLD, 2000–2022 ~10,5 milyon (BMI-kayıtlı); 2004–14 Gafoor kohortu 136.762 erkek + 157.957 kadın (mutlak + baz + dönem tam); reçete + BMI aynı-kaynakta birey-bağlantılı ama ulusal-reçete-trend-serisi × ulusal-obezite-trend-serisi olarak aynı Fig/Tab'de sunulmuyor → EKLEMLİ-trend değil
  - Danimarka-kayıtları: Ulusal-reçete-kaydı 1997–2018 antipsikotik-kullanım + DNPR/DPCRR bağlantısı; 2001–2009 5-ülke karşılaştırması (UK-THIN/CPRD, İspanya-BIFAP, Danimarka, Almanya, Hollanda) standart-yöntem prevalans/10.000 PY; BMI/obezite-serisi aynı Fig/Tab'de yok → AYRI
  - Finlandiya-tamamlayıcı (Helsinki Health Study + Social Insurance Institution 1995–2009): obezite → psikotrop-satınalma yönü; ters-yön, trend-eklemli değil

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - Hales 2022 (NHANES 1999–2018, n=52.340): 2017–2018'de obezojenik-ilaç kullanımı %20,3 (mutlak + baz + dönem tam); antipsikotik %1,0 (en-düşük); 1999→2018 oransal değişim: antikonvülzan %34,4→%55,0 artış, antidepresan %32,1→%18,8 düşüş, antidiyabetik %82,9→%52,5 düşüş, beta-bloker %83,9→%80,7 düşüş; ağırlık-durumuyla ilişki antipsikotik-dışı null
  - Gafoor 2018 (CPRD 2004–14, 1.836.452 kişi-yılı): reçetesiz ≥%5 kilo-artımı insidansı 8,1/100 kişi-yılı, reçeteli 11,2/100 kişi-yılı (mutlak + baz + dönem tam); ayarlanmış RR 1,21 (%95 GA 1,19–1,22); 2. yıl NNH=27 (25–29); normal→fazla/obez RR 1,29 (1,25–1,34)
  - Heald 2025 (n=17.570, pencere 1998–2023, 5-y izlem): obezite-kategorisi kadın %30→%43, erkek %26→%39 (mutlak + baz + dönem tam); %42 kilo-artırmadı; polifarmasi + genç-kadın risk-etkeni
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - EKLEMLİ-sayım = 0: İlk-25'te reçete-kaynağı + obezite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab dörtlüsünü birlikte taşıyan kayıt yok; en-yakın 4 aday (Heald 40536599, 41274552, 39323217, 40801228) birey-düzeyde maruziyet-sonuç bağlantısı, trend×trend değil → AYRI sayıldı
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için psikotrop-reçete-trendinin obezite-serisiyle eklemli yönü (dönen/isabit) bu sorguda kurulamadı; AYRI-trend yönleri (ör. NHSBSA antidepresan 92,6 milyon kalem 2024–25; Truveta 2018–2024 stabil) eklemlilik-kanıtı sayılmaz
  - K8-eksik notu: Aday-C (39323217) ve aday-D (40801228) için bu kayıtta mutlak-baz-dönem üçlüsü çıkarılmadı (özet-düzeyde bırakıldı); tam-sayı alıntısı yok

## YAZAR İDDİASI
- Hales vd. (2022): Obezojenik-ilaç kullanımı yaygındır; oransal-farklar obezojenik/obezojenik-olmayan seçeneklerin bulunabilirliğini yansıtıyor olabilir
- Gafoor vd. (2018): Antidepresanların yaygın kullanımı popülasyon-düzeyinde uzun-dönem kilo-artımı riskine katkıda bulunuyor olabilir; nedensellik kanıtlanmadı, kalıntı-karıştırıcı olabilir
- Heald vd. (2025): İlk-yıl antipsikotik-seçimi ve polifarmasi 5-yıllık kilo-artımını modüle ediyor; bazı eski ajanlar yeni ajanlar kadar kilo-aldırıyor; %40'tan fazlası kilo-almıyor
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, reçete→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönemli eklemli-etki verilemedi; yukarıdaki sayılar AYRI-kaynaklara aittir, birleştirilemez
- K12f: İlk-25 dışı 213 kayıt açılmadı (kapsam-dışı, TASLAK değil); aday-C/D tam-metrikleri bu kayda alınmadı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir
- Erişim: Doğrulanmış 3 PMID açık-erişim (PMC5964332, PMC8842491, PMC12255610); erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (238 vuruşun çoğu konu-dışı); başlıkta `trend` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Europe PMC + web taramasında geri-çekme bulunamadı; yokluk-kanıtı değil, arama-notudur

## BAĞLANTILAR
- Europe PMC sorgu (238 vuruş, 2026-11-04): yukarıdaki KÜNYE URL'si
- PMID 40536599 (Heald 2025): https://europepmc.org/articles/PMC12255610 — DOI 10.1007/s40120-025-00780-4
- PMID 29793997 (Gafoor 2018, CPRD): https://europepmc.org/articles/PMC5964332 — DOI 10.1136/bmj.k1951
- PMID 34907655 (Hales 2022, NHANES): https://europepmc.org/articles/PMC8842491 — DOI 10.1002/oby.23299
- CPRD-bağlam: BMJ k1951 (CPRD 2004–14) + CPRD-obezite sağlık-hizmeti-kullanımı onaylı-çalışma kaydı; 5-ülke reçete-karşılaştırma (Nivel 2013: UK-THIN/CPRD, BIFAP, Danimarka, Bavyera, Mondriaan)
- Danimarka-bağlam: Nationwide antipsychotics 1997–2018 (PMC8170176) + Helsinki-linkage (BMC Psychiatry 2016)
- MEPS/NHANES-bağlam: JABFM MEPS 1999–2018 psikiyatri-kullanıcı oranları; JAACAP NHANES 2001–2020 genç-trend; PLOS ONE NHANES 1988–2012 ilaç-sayısı×BMI
- Hüküm-yineleme: EKLEMLİ≠AYRI kuralıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
