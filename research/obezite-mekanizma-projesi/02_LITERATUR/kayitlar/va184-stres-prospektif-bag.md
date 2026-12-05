# VA-184 Kronik-Stres × Prospektif-Adipozite Taraması

## KÜNYE
- Tarih: 2026-11-04 / VA-184 prospektif-bağ, tek arama-dizesi görevi
- Arama: Europe PMC REST `TITLE_ABS:("hair cortisol" OR "chronic stress" OR "job strain") AND TITLE_ABS:(BMI OR obesity OR adiposity OR "weight gain") AND TITLE_ABS:(prospective OR cohort OR longitudinal)`
- Hit: 194 (2026-11-04, `resultType=core`, `pageSize=25` ile ilk 25 dilimlendi; dönen/isabit)
- Doğrulama: PMID'ler Europe PMC REST `search?query=EXT_ID:<pmid>` ile tekil çekildi; `commentCorrectionList` tarandı — bu kayıttaki PMID'lerde geri çekme (retraction) yok (28229550'de `Comment in: MED:28229549`, retraction değil yorum)
- Kapsam: Yalnızca maruziyet-türü + izlem-süresi + sonlanım üçlüsünü taşıyanlar Fig/Tab düzeyinde alındı. Stalder-saç-kortizol, Whitehall-II, ELSA/ELSA-Brasil, Steptoe zinciri dahil.

## SINIFLANDIRMA
- Prospektif-bağ taraması (kronik-stres → sonraki BMI/adipozite/bel-trajektori). Kesitseller elendi.
- KESİTSEL≠PROSPEKTİF KURALI geçerli: başlıkta `cohort/longitudinal` geçip yöntemi kesitsel olanlar (ELSA Wave-6, ELSA-Brasil-kesit, Stalder-2012) insidans-hanesine yazılmaz.
- ÖLÇÜM-TAVANI: tükürük-tek-nokta ≠ kronik-maruziyet; saç-kortizol (HairF/HairE) ayrı-satırda tutuldu, tek-nokta tükürük bu kayda alınmadı.

## TASARIM
- Kaynak: Yukarıdaki tek dize. Omurga yeniden okunmadı.
- Dahil (prospektif kohort, üçlüyü taşıyan):
  1. van der Valk-2021 NESDA — PMID 34666286 — saç HairF/HairE → 3-yıllık BMI/WC değişimi
  2. Brunner-2006 Whitehall-II — PMID 16418750 — job-strain → BMI kazanç/kayıp (bidirectional)
  3. Heraclides-2012 Whitehall-II — PMID 21593804 — work-stress → obezite/T2D riski (cinsiyet-spesifik bidirectional)
- Ayrı-satır (üçlü var ama prospektif-insidans değil / sonlanım dışı):
  A. Jackson-2017 ELSA — PMID 28229550 — saç-kortizol + adipozite, 2527 kişi 54-87y (kohorttan kesitsel analiz)
  B. Jackson-2018 ELSA — PMID 30118922 — obezite/algılanan-ayrımcılık + saç-kortizol (kesit)
  C. Stalder-2012 — PMID 22476032 — saç-kortizol + BMI + stres-ölçümleri (kesit, saç-ayrı-satır)
  D. ELSA-Brasil-2024 — PMID 38654925 — saç-kortizol + overweight/obezite (kohorttan kesitsel analiz)
  E. Qin-Steptoe-2026 ELSA — PMID 42621331 — saç-kortizol/kortizon + psikolojik-iyi-oluş (kesit, sonlanım adipozite değil)

## VERİ
- van der Valk-2021 NESDA (DAHİL, abstract-matris, Europe PMC core): n=1604, bazal HairF/HairE → 3-yıl sonra BMI/WC. Kesitsel: HairF-BMI β=2,06 kg/m2 (%95 GA 1,22-2,90), HairE-BMI β=2,84 (1,75-3,93); WC HairF β=5,36 cm (3,09-7,62), HairE β=8,54 (5,60-11,48), tümü p<0,001. Longitudinal adj: yüksek HairF → yıllık BMI artışı %0,58 (%95 GA 0,14-1,01, p=0,009); yüksek HairE → yıllık WC artışı %0,84 (0,02-1,69, p=0,049). Bazal IL-6/lökosit adj sonrası değişmedi. Tam-metin Tab/Fig gerekir.
- Whitehall-II job-strain (DAHİL, başlık/kohort düzeyi): Brunner-2006 PMID 16418750 bidirectional job-strain↔BMI; Heraclides-2012 PMID 21593804 work-stress→obezite/T2D cinsiyet-spesifik bidirectional. Bu kayıtta effect-size dökümü yok; tam-metin Tab/Fig gerekir.
- Ayrı-satırlar (Tab/özet düzeyi): Jackson-2017 n=2527 ELSA kesit; Stalder-2012 saç-BMI kesit; ELSA-Brasil-2024 kohort-kesit; Qin-Steptoe-2026 ELSA kesit + sonlanım psikolojik-iyi-oluş. İzlem-üçlüsü yok → insidans-hanesine yazılmaz.
- Europe PMC doğrulama: 34666286 + 16418750 + 21593804 + 28229550 + 30118922 + 22476032 + 38654925 + 42621331 tekil-döndü; `commentCorrectionList` boş (28229550'deki `Comment in` hariç); retraction bayrağı yok.

## VERİDEN ÇIKARDIĞIMIZ
- Üçlüyü taşıyan prospektif çekirdek: NESDA 3-yıllık saç-glukokortikoid→BMI/WC artışı + Whitehall-II job-strain↔BMI/obezite izlemleri. Yön tutarlı-pozitif ama etki küçük (yıllık <%1) ve tek-dize özetinden çıkar; tam-metin Tab/Fig çekimi gerekir.
- Saç-kortizol satırı (Stalder-2012, Jackson-2017/2018, ELSA-Brasil-2024) kesitsel-adipozite ilişkisi taşır; insidans-kanıtı DEĞİL — ayrı tutuldu.
- Qin-Steptoe-2026 ELSA sonlanımı adipozite değil (depresyon/anksiyete/yaşam-memnuniyeti); stres-adipozite hanesine yazılmaz.

## YAZAR İDDİASI
- van der Valk-2021: "Yüksek uzun-dönem glukokortikoid (HairGC) gelecekteki obezite için ilgili bir risk-faktörü olabilir; nedensellik henüz kanıtlanmadı." (İmmün-aracılık adj sonrası değişmedi.)
- Brunner-2006: "Job-strain BMI üzerinde çift-yönlü etki gösterir (kazanç + kayıp)." (Bu kayıt skorlamaz, yalnızca üçlüyü doğrular.)
- Heraclides-2012: "Work-stress→obezite/T2D ilişkisi cinsiyet-spesifik ve çift-yönlüdür." (Bu kayıt skorlamaz.)
- Kesit yazarları (Jackson/Stalder/ELSA-Brasil/Qin-Steptoe): saç-kortizol-adipozite/iyi-oluş ilişkisi raporluyor; bu kayıt yazar-iddiasını skorlamaz.

## ZAYIFLIKLAR
- Tek-dize + ilk-25 dilim: 194 isabetin tamamı Fig/Tab düzeyinde taranmadı; başlıkta üç-blok geçmeyen prospektifler kaçmış olabilir.
- Effect-size boşluğu: Whitehall-II çiftinde bu kayıtta sayı dökülmedi; tam-metin Tab/Fig teyidi yapılmadı.
- Ölçüm heterojenliği: saç-HairF vs HairE vs job-strain-anketi birleştirilemez; saç-yıkama/boyama + iş-sınıfı karıştırıcıları adj-set dışı kalabilir.
- Küçük-etki + kalıntı-karıştırma: NESDA yıllık %0,58/%0,84 artışlar depresyon/anksiyete-kohortu seçilimi + bazal-BMI bağımlılığı taşır.
- Kesitsel-bulaşma riski: ELSA/ELSA-Brasil Wave-kesitleri kohort-adıyla prospektif sanılmamalı; bu kayıtta ayrı-satırda tutuldu.

## BAĞLANTILAR
- VA-184 prospektif-bağ hanesi: bu kayıt yalnızca tarama-kanıtıdır; defter/ledger/Z-skor/senteze dokunulmadı.
- KESİTSEL≠PROSPEKTİF + ÖLÇÜM-TAVANI (tükürük-tek-nokta ≠ kronik; saç-kortizol ayrı-satır) uygulandı.
- Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=` (yukarıdaki dize + `EXT_ID:34666286` / `EXT_ID:16418750` / `EXT_ID:21593804` / `EXT_ID:28229550` / `EXT_ID:22476032` / `EXT_ID:38654925` tekil-doğrulama; retraction taraması `commentCorrectionList`).
