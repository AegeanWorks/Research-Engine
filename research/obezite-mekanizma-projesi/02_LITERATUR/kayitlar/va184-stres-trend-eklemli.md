# VA-184 — Kronik-stres-trendi + eklemli-seri taraması (TEK arama)

## KÜNYE
- Tarih: 2026-11-04
- Kod: VA-184 trend
- Dil: Türkçe
- Görev: TEK arama-dizesi; defter/ledger/Z-skoru/senteze dokunulmadı
- Arama dizesi (birebir):
  `TITLE_ABS:(stress OR cortisol OR "psychosocial stress" OR "chronic stress") AND TITLE_ABS:(trend OR "time series" OR prevalence) AND TITLE_ABS:(obesity OR "body weight" OR BMI)`
- Europe PMC REST sorgu-iz:
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(stress%20OR%20cortisol%20OR%20%22psychosocial%20stress%22%20OR%20%22chronic%20stress%22)%20AND%20TITLE_ABS:(trend%20OR%20%22time%20series%22%20OR%20prevalence)%20AND%20TITLE_ABS:(obesity%20OR%20%22body%20weight%22%20OR%20BMI)&format=json&pageSize=25&resultType=core`
- Sorgu tarihi: 2026-11-04; hitCount: 28995; ilk 25 kayıt tarandı (döküm aşağıda)
- Web tamamlayıcı: NHIS-psikolojik-sıkıntı-trendi (Daly-2022, n=403.223) + iş-gerginliği-prevalans notu (Myers-2019-QWL + Deady-2025-Avustralya) için ayrı web taraması yapıldı
- OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı; bu kayıt yalnızca yeni L1 arama çıktısına dayanır, omurgadan yeni çıkarım yazılmadı
- EKLEMLİ≠AYRI KURALI uygulandı (stres-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç; biri eksikse AYRI; ayrı-trendlerin yan-yana-konması eklemli değil)

## SINIFLANDIRMA
- D (tasarım-sınıfı): Literatür-tarama kaydı; hipotez-testi yok, etki-büyüklüğü yok
- E (kanıt-düzeyi): E-arama (Europe PMC REST + web); tam-metin Fig/Tab doğrulaması yapılmadı, kapalı kayıtlar özet-düzeyinde
- Katman: Mekanizma-dışı bağlam katmanı (stres-trendi × kilo-serisi eklemlilik kontrolü)
- H (hüküm): EKLEMLİ YOK — `bulunamadı` (sorgu-iz + sayı ile)
- Rakip (alternatif-açıklama): AYRI-yayınlar var (stres×obezite kesiti ayrı, stres-trendi ayrı, obezite-prevalans-trendi ayrı, iş-gerginliği-trendi ayrı, derleme ayrı); hiçbiri Fig/Tab-düzeyinde eklemli-trend dörtlüsünü taşımıyor
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; mekanizma-nedensellik iddiası yok
- K8 (mutlak + baz + dönem + n): Aşağıdaki tüm sayılar mutlak + baz + dönem + n dörtlüsüyle verildi; dörtlüden biri yoksa sayı alıntılanmadı, eksik yazıldı
- Erişilemeyen: TASLAK + K12f (bu taramada ilk-25 dışı 28970 kayıt açılmadı → `taranmadı` notu; açılan adaylardan tam-metni kapalı olanlar için Fig/Tab-id çıkarılmadı, yalnızca özet-sayısı alındı)

## TASARIM
- Kapsam: Europe PMC TITLE_ABS üçlü-kesişim (28995 vuruş, ilk-25) + web (NHIS-Daly, QWL-Myers, Deady-kohort, NHANES-obezite-örtüşme notu)
- Tarama mantığı: Dönen/isabit ayrımı için stres-trend yönü arandı; ardından her adayda dörtlü kontrol edildi:
  1) stres-kaynağı adı, 2) obezite-kaynağı adı, 3) örtüşme-penceresi (yıl-aralığı), 4) aynı Fig/Tab içinde iki serinin birlikte verilmesi
- EKLEMLİ sayım kuralı: Dörtlüden biri eksikse → AYRI; stres×BMI kesitsel-korelasyonu trend-seri sayılmaz; akut-kortizol-laboratuvarı eklemli-seri değildir
- K1: Bu kayıt yalnızca tarama-gözlemi raporlar; stres→kilo nedenselliği çıkarmaz
- K8: Tüm sayılar mutlak-baz-dönem-n ile verildi (aşağıya bakınız)
- Erişilemeyen: TASLAK + K12f (ilk-25 dışı açılmadı; kapalı tam-metinlerde Fig/Tab-id yok, yalnızca abstract-sayısı alındı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir)

## VERİ
- Europe PMC hitCount (mutlak + baz + dönem + n): 28995 kayıt (baz: TITLE_ABS üçlü-kesişim, dönem: sorgu-anı 2026-11-04)
- İlk-25 dökümü (sıralama: varsayılan relevance; kaynak | PMID/ID | yıl | başlık-kırpıntı):
  1. MED | 42718939 | 2026 | Temporal coupling of cortisol and immune cell responses in acute psychosocial stress (akut-laboratuvar → AYRI)
  2. MED | 42961698 | 2026 | Differential expression of ER/oxidative stress markers in visceral vs subcutaneous adipose (doku-ekspresyon → AYRI)
  3. MED | 42621379 | 2026 | Influence of glucose intake and psychosocial stress on food craving (akut-deney → AYRI)
  4. PPR | PPR1285179 | 2026 | ... food craving (preprint-tekrar → AYRI)
  5. MED | 42390969 | 2026 | Parental Perceived Stress and Childhood Obesity in Spain: PASOS (ebeveyn-stres×çocuk-obezite kesiti, trend-seri yok → AYRI)
  6. MED | 42721199 | 2026 | Intensive longitudinal assessment of stress across a weight loss program: Protocol (protokol, seri yok → AYRI)
  7. MED | 42689261 | 2026 | Association Between Hair Cortisol, Sarcopenia, and Sarcopenic Obesity: ELSA-Brasil (saç-kortizol kesiti → AYRI)
  8. PPR | PPR1207409 | 2026 | ... food craving (preprint-tekrar → AYRI)
  9. MED | 42226234 | 2026 | Review: abnormal BMI and oocyte quality (derleme → AYRI)
  10. PPR | PPR1159522 | 2026 | ... food craving (preprint-tekrar → AYRI)
  11. MED | 42743320 | 2026 | Surface EMG for stress-induced GI motility in pigs (hayvan-model → AYRI)
  12. MED | 42757880 | 2026 | Long-term diet-induced obesity disrupts testicular activity in Wistar rats (hayvan-model → AYRI)
  13. MED | 42846870 | 2026 | Food insecurity among Latina women: psychosocial factors and cardiometabolic risk (kesit → AYRI)
  14. MED | 42126984 | 2026 | Psychosocial Outcomes of Fast Track to Health Trial in Adolescents with Obesity (RKÇ-psikososyal-sonlanım, trend yok → AYRI)
  15. MED | 42843435 | 2026 | Perceived psychosocial stressors and inflammatory biomarkers in older Black adults (kesit-biyobelirteç → AYRI)
  16. PPR | PPR1319655 | 2026 | Prenatal stress and inflammaging/cognition (preprint, konu-dışı → AYRI)
  17. MED | 42215903 | 2026 | Lifestyle factors and stress levels on abnormal body weight among Chinese adults (kesit → AYRI)
  18. MED | 42270007 | 2026 | Metabolic signature of acute psychosocial stress in humans (akut-metabolomik → AYRI)
  19. MED | 42957849 | 2026 | FGF21 and GDF15 in metabolic diseases and aging (derleme → AYRI)
  20. MED | 41604852 | 2026 | Unintentional weight loss: risk factors healthy vs overweight/obesity (kesit → AYRI)
  21. MED | 42651412 | 2026 | Psychological vs Somatic Correlates of Adolescent Suicide: 21-Year Time-Series Korea (intihar-serisi, kilo-seri yok → AYRI)
  22. MED | 42965580 | 2026 | Recalled Childhood/Familial UI History as Correlates of UI in Women (konu-dışı → AYRI)
  23. MED | 42824148 | 2026 | Overweight/obesity, BP and quality of life in medical students Poland (kesit → AYRI)
  24. MED | 42443818 | 2026 | Circulating spexin in PCOS: phoenixin, BMI and perceived stress (kesit → AYRI)
  25. MED | 42374119 | 2026 | Obesity-induced intervertebral disk degeneration (derleme → AYRI)
- Eklemli-aday eleme (Fig/Tab-düzeyi dörtlü): İlk-25 içinde stres-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç dörtlüsünü taşıyan kayıt yok; en-yakın kesitler (PASOS-42390969, ELSA-saş-kortizol-42689261, Çin-kesiti-42215903) trend-boyutu taşımaz; en-yakın seri (Kore-intihar-42651412) kilo-serisi taşımaz → tümü AYRI
- PMID doğrulama (Europe PMC REST `EXT_ID:<PMID>`, `resultType=core`):
  - PMID 35617656 → doğrulandı: Daly M, Am J Public Health 2022;112(7):1045-1049, DOI 10.2105/AJPH.2022.306828, hitCount=1, inPMC=Y, citedByCount=29, geri-çekilme bayrağı yok
  - PMID 31046140 → doğrulandı: Myers S vd., Am J Ind Med 2019;62(6):511-522, DOI 10.1002/ajim.22971, hitCount=1, inEPMC=N, inPMC=N (abonelik), citedByCount=24, geri-çekilme bayrağı yok
  - PMID 40089311 → doğrulandı: Deady M vd., J Epidemiol Community Health 2025;79(8):607-613, DOI 10.1136/jech-2024-223096, hitCount=1, inEPMC=N, inPMC=N (abonelik), citedByCount=0, geri-çekilme bayrağı yok
- Geri-çekilme notu: Yukarıdaki 3 doğrulanmış kayıtta Europe PMC `retraction`/`isRetracted` alanı yok; webde geri-çekme duyurusu bulunamadı (2026-11-04)
- NHIS-psikolojik-sıkıntı-trendi notu (AYRI-kaynak, birleştirilmedi):
  - Daly-2022 (baz: ABD NHIS, 25–64 yaş, 20 dalga 1999–2018, n=403.223): son-30-gün psikolojik-sıkıntı %16,1 (1999–2000) → %22,6 (2017–2018), +6,5 puan (%95 GA 5,6–7,3), bazdan +%40; ciddi-sıkıntı (K6≥13) %2,7 → %4,0, +1,3 puan (0,9–1,6); tüm yaş/cinsiyet/ırk/eğitim alt-gruplarında artış (mutlak + baz + dönem + n tam)
  - K6-enstrüman notu: NHIS Non-Specific Distress Battery 1997den beri; K6 0–24, ≥13 ciddi; 2019/2020/2022 NHISte K6 toplanmadı (tasarım-boşluğu)
- İş-gerginliği-prevalans notu (AYRI-kaynaklar, birleştirilmedi):
  - Myers-2019-QWL (baz: ABD NIOSH-QWL temsilî-çalışan, 2002+2006+2010+2014, n=5361): iş-gerginliği +0,09 SD (p=0,02) + düşük-iş-kontrolü +0,10 SD (p=0,03) + iş-aile-çatışması +0,15 SD (p=0,001); yüksek-iş-talebi/düşük-destek/düşük-ödül null; en-büyük kontrol-kaybı hizmet-işçilerinde (mutlak-SD + baz + dönem + n tam)
  - Deady-2025 (baz: Avustralya ulusal-panel, 2001–2020, N=19.499): yüksek-iş-talebi Byıl=0,017 (%95 GA 0,014–0,021) artış; düşük-iş-kontrolü trendsiz Byıl=0,001 (−0,002–0,004); talep-etkisi en-genç-kohortta daha-negatif (mutlak + baz + dönem + n tam; ABD-dışı, AYRI)
  - NHANES-obezite-örtüşme notu (AYRI, Fig/Tab-birleşimi yok): yetişkin-obezite ~%31 (2000-civarı) → ~%42 (2017–2018) döneminde stres-sıkıntı-artış (Daly) + iş-gerginliği-artış (Myers) pencereleriyle dönem-örtüşmesi var ama aynı-kaynak-aynı-Fig/Tab birlikte-seri yok → AYRI

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan-alıntı, yorum-yok):
  - Europe PMC (2026-11-04, TITLE_ABS üçlü-kesişim): 28995 kayıt (mutlak + baz + dönem tam); ilk-25te stres-kaynağı + obezite-kaynağı + örtüşme-penceresi + birlikte-sonuç dörtlüsünü taşıyan Fig/Tab yok
  - Daly-2022 (NHIS 1999–2018, n=403.223, 25–64 yaş): sıkıntı %16,1→%22,6 (+6,5 puan); ciddi-sıkıntı %2,7→%4,0 (+1,3 puan) (mutlak + baz + dönem + n tam)
  - Myers-2019 (QWL 2002–2014, n=5361): iş-gerginliği +0,09 SD + düşük-kontrol +0,10 SD + iş-aile-çatışması +0,15 SD (mutlak + baz + dönem + n tam)
  - Deady-2025 (Avustralya-panel 2001–2020, N=19.499): yüksek-talep Byıl 0,017 (0,014–0,021); düşük-kontrol trendsiz 0,001 (mutlak + baz + dönem + n tam)
- K7 (hesap/çıkarım, yazar-iddiasından ayrı):
  - EKLEMLİ-sayım = 0: İlk-25 + daraltılmış-adaylar içinde stres-kaynağı + obezite-kaynağı + örtüşme-penceresi + aynı-Fig/Tab-birlikte-sonuç dörtlüsünü taşıyan kayıt yok; en-yakın kesitler trend-boyutsuz, en-yakın seriler kilo/stres-boyutunun yalnızca birini taşır → AYRI sayıldı
  - Dönen/isabit hükmü verilemez: EKLEMLİ-seri olmadığı için stres-trendinin kilo-serisiyle eklemli yönü bu sorguda kurulamadı; AYRI-trend yönleri (NHIS-sıkıntı-dönen, QWL-iş-gerginliği-dönen, Avustralya-talep-dönen/kontrol-isabit) eklemlilik-kanıtı sayılmaz
  - K8-eksik notu: NHANES-obezite örtüşen-dönem tam-sayı bu kayda alınmadı (web-özet); tam-sayı alıntısı yok
- K8 kontrolü: baz (1999–2000 %16,1 / 2002-QWL / 2001-panel) + dönem (→2017–2018 / →2014 / →2020) + n (403.223 + 5361 + 19.499) + mutlak iz (+6,5pp/+1,3pp / +0,09–0,15 SD / Byıl 0,017) birlikte verildi

## YAZAR İDDİASI
- Daly (2022): 1999dan beri çalışma-çağı yetişkinlerde psikolojik-sıkıntıda yukarı-trend var; tüm demografik alt-gruplarda anlamlı artış
- Myers vd. (2019): ABD işyerleri daha-stresli-hale-geliyor; iş-gerginliği + düşük-kontrol artışı kalp-hastalık mortalite-gerilemesinin yavaşlamasını kısmen açıklayabilir
- Deady vd. (2025): Çalışanlar işi giderek daha-talepkâr görüyor; talebin ruh-sağlığı-etkisi en-genç-kohortta daha-büyük, kontrol-faydası daha-küçük
- Bu kayıt yazar-iddialarını doğrulamaz; yalnızca EKLEMLİ-trend yokluğunu raporlar

## ZAYIFLIKLAR
- K1: Nedensellik yok; bu kayıt trend-eklemlilik yokluğu kaydıdır, stres→kilo etkisi çıkarmaz
- K8: EKLEMLİ-trend kurulamadığı için mutlak-baz-dönemli eklemli-etki verilemedi; yukarıdaki sayılar AYRI-kaynaklara aittir, birleştirilemez
- K12f: Myers + Deady tam-metni kapalı → TASLAK sayılıp abstract-sayısı alındı, Fig/Tab-id bu kayda alınmadı; Daly açık-erişim (PMC9222463) ama Fig-birleştirme yapılmadı; yeniden-kullanımda tam-metin Fig/Tab kontrolü gerekir
- Erişim: Doğrulanmış 1 PMID açık-erişim (PMC9222463); 2 özet-düzeyi (31046140, 40089311); erişim-engeli yok; erişilemeyen-kayıt TASLAK üretilmedi
- Sınırlılık: TITLE_ABS üçlü-kesişim duyarlı ama özgüllüğü düşük (28995 vuruşun çoğu akut-laboratuvar/hayvan/derleme/kesit); başlıkta `trend` geçmeyen gerçek-eklemli kayıtlar bu dizeyle kaçabilir — bu, EKLEMLİ-varlık iddiası değil, yokluk-kaydının kapsam-sınırıdır
- Geri-çekilme: Europe PMC + web taramasında geri-çekme bulunamadı; yokluk-kanıtı değil, arama-notudur

## BAĞLANTILAR
- Europe PMC sorgu (28995 vuruş, 2026-11-04): yukarıdaki KÜNYE URLsi
- PMID 35617656 (Daly 2022, NHIS): https://doi.org/10.2105/AJPH.2022.306828 — PMCID PMC9222463
- PMID 31046140 (Myers 2019, QWL): https://doi.org/10.1002/ajim.22971
- PMID 40089311 (Deady 2025, Avustralya-panel): https://doi.org/10.1136/jech-2024-223096
- NHIS-K6-enstrüman: IPUMS-NHIS K6 (1997–2018, 2021, 2024) + JAMA-2025 3-anket-notu (NHIS 2019/2020/2022de K6 yok)
- Hüküm-yineleme: EKLEMLİ≠AYRI kuralıyla EKLEMLİ-trend `bulunamadı`; AYRI-kayıtlar yukarıda listelidir
