# ÇALIŞMA KAYDI — va184-seri-avi (T426 VA-184: kesintisiz-BPA-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (bisphenol/BPA × trend/NHANES/biomonitoring × obesity/BMI, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).

---

## KÜNYE
- **Başlık:** Kesintisiz BPA-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T426 VA-184)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri/aday VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** kısmi (yalnızca Europe PMC REST başlık/metadata + web özetleri tarandı; hiçbir Fig/Tab yeniden-digitize edilmedi; açık-erişim gövde-iz açılmadı) → **kayıt TASLAK, iddia üretmez**
- **Supplement okunmadı:** uygulanmaz (ortak eklemli-trend Fig/Tab bulunamadı; tek uygun seri özet-düzeyinde)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T426 VA-184 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık/metadata düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; VA-184 BPA-obezite ekseni)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (ikame/karıştırıcı açıklamaları — BPS/BPF-ikamesi, kreatinin-metrik, tek-spot-tavan, ters-nedensellik — kayıtta tutuldu, aşağıda)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core/lite) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu 88 isabet (core = lite = 88, 2026-11-06); ilk-25 başlık tek-tek okundu; tamamlayıcı web ~20 tekil aday
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(bisphenol OR BPA) AND TITLE_ABS:(trend OR NHANES OR biomonitoring) AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 31364316, 31528831, 39432449, 41232288) + başlık-üç-kavram eşleşme kontrolü + web (tamamlayıcı sorgular)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) bisphenol/BPA etiketi + trend/NHANES/biyomonitoring + obesity/BMI eş-zamanlı ölçümü (ulusal-kayıt, NHANES, sentinel-ağ; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (c) KESİTSEL ≠ SERİ (tek-dönem NHANES kesiti seri sayılmaz), (d) MODEL/SENTETİK SERİ SAYILMAZ (PAF-yükü projeksiyonu, sentetik kohort ölçülmüş eş-seri değildir), (e) PREPRINT SERİ SAYILMAZ
- **Ölçüm yöntemi:** başlık taraması (üç bloğun başlıkta birlikte taşınması = strict) + aday özet kontrolü + PMID Europe PMC doğrulaması; Fig açılmadı (figür düzeyi hüküm yok → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam) | — | 88 kayıt (2026-11-06 Europe PMC REST, resultType=core ve lite, `pageSize=1/25`) — REST URL aşağıda; hitCount 88, metal-sorgusundaki 644 şişkinliğine göre dar | — | — | — | Europe PMC REST (hitCount=88 core=lite) |
| Ana-sorgu ilk-25 başlık-strict taraması | — | 25/25 başlık tek-tek okundu; üç bloğu (bisphenol/BPA + trend/NHANES/biyomonitoring + obesity/BMI) başlıkta birlikte taşıyan **0** kayıt (en yakınlar aşağıda; örn. Zhu-OAB NHANES var/obesity yok; Jaskulak temporal var/başlıkta obesity yok) | 0/25 | — | — | Europe PMC lite başlık listesi 2026-11-06 (aşağıda 25'li döküm) |
| Ölçülmüş kesintisiz BPA-obezite eş-analizi (≥2 zaman + BPA-trend + obesity eş-ölçümü) | beklenen ≥1 | 1 (tek): Okubo ve ark. Pediatr Obes 2019 (PMID 31364316, doğrulanmış 1/1): NHANES 2003–2014, 6 döngü, 6–19 yaş seri-kesitsel; BPA düşüş-trendi VAR + döngü-bazında BPA×obezite OR tutarsız (2003–2008 pozitif, 2009–2014 tutarsız; kreatinin-düzeltmesine bağımlı) → YÖN-TUTARSIZ/NULL, aleyhte-hanede | — | — | — | başlık/metadata + core özet (Fig açılmadı → TASLAK) |
| Eklemli-trend Fig/Tab (BPA-eğrisi × obezite-eğrisi aynı Fig/Tab) | beklenen ≥1 | 0 (sıfır) — Okubo döngü-bazında OR verir, iki eğrinin ortak Fig/Tab eş-serisi YOK; Jaskulak model-projeksiyon Fig'i ölçülmüş eş-seri DEĞİL | − | − | — | bu kayıt (tarama) |
| En yakın BPA-tekil trend (obezite YOK) | — | Knox ve ark. EHP 2024 (PMID 39432449, PMCID PMC11493239, doğrulanmış): NHANES biyomonitoring, 37 kimyasal; medyan BPA listeleme-sonrası −%15, BPS aynı pencerede +%20 (ikame). Obezite/BMI eş-seri Figi YOK → seri DEĞİL, trend-VAR | BPA −%15; BPS +%20 (medyan) | — | — | özet + PMCID (Fig açılmadı → TASLAK) |
| En yakın model-yük projeksiyonu (joint-SAYILMAZ) | — | Jaskulak & Zorena Sci Total Environ 2025 (PMID 41232288, doğrulanmış): 2000→2024 Configurable model; bisfenol-atfedilebilir metabolik yük 68M→127M vaka (obezite 72M + T2D 24M + MetS 31M); maliyet >$1,1T (2024); BPA −%33 (p<0,01), BPS +%47, BPF +%22; yükün %76'sı BPS/BPF'e atfedildi; 50.000 sentetik birey + PAF. Ölçülmüş NHANES eş-seri DEĞİL → joint-SAYILMAZ | +59M vaka (+%87); obezite-hane 72M | — | p<0,001 (trend-regresyon beyanı, özet) | özet (Fig açılmadı → TASLAK) |
| Aleyhte veri-1 (seri-içi tutarsızlık, en güçlü) | — | Okubo 2019 (yukarıda): idrar BPA 2003→2014 düşüş-trendi; BPA×obezite ilişkisi anket-yılına + kreatinin-düzeltmesine bağımlı tutarsız; obez çocuklarda idrar-kreatinin pozitif ama kreatinin-düzeltmeli modelde ilişki YOK; yüksek-BPA×obezite OR yalnızca 2003–2008'de yüksek, 2009–2014'te tutarsız (cubic-spline). 6-döngü seri-null | yön: dönem-bağımlı (erken-pozitif → geç-tutarsız) | — | — (özet, TASLAK) | core özet (Fig yok) |
| Aleyhte veri-2 (BPA-null + ikame-pozitif, büyük-n kesit) | — | Jacobson ve ark. J Endocr Soc 2019 (PMID 31528831, PMCID PMC6735733, doğrulanmış): NHANES 2013–16, n=1831, 6–19y. ln-BPS → genel-obezite OR 1,16 (1,02–1,32), abdominal-obezite OR 1,13 (1,02–1,27); BPF-saptanma → abdominal-obezite OR 1,29 (1,01–1,64), BMI-z β +0,10 (0,01–0,20). BPA + toplam-bisfenol null (hiçbir sonlanımda anlamlı değil). Tek-dönem kesit → seri DEĞİL | BPS OR 1,16; BPF OR 1,29; BPA null | — | GA yukarıda (özet, TASLAK) | özet (Fig açılmadı) |
| Aleyhte veri-3 (BPA-null + BPS-pozitif, erişkin kesit) | — | Zhang ve ark. ESPR 2024 (PMID 38172318, doğrulanmış-lite): NHANES 2011–16, n=2669 erişkin. BPS-üst-kuartil → BMI +1,63 (0,61–2,65), WC +3,19 (0,64–5,73), kadınlarda daha güçlü; BPA/BPF null. Kesit → seri DEĞİL | BMI +1,63 kg/m²; WC +3,19 cm (BPS-Q4) | — | GA yukarıda (özet, TASLAK) | web-özet/PubMed (Fig yok) |
| Ters-yön kesit-uyarısı (yaş-etkileşimli invers) | — | JMIR Public Health 2023 (NHANES kesit, n özet-dışı): BPA×BMI yaş-etkileşimi (p=0,02); ≤20y BPA-Q4 vs Q1 BMI −1,11 (−1,61–−0,62, p<0,001, trend p<0,001 invers); 20–50y doz-yanıt pozitif. Kreatinin-metrik + diyet ters-nedensellik notu. Kesit → seri DEĞİL | −1,11 kg/m² (≤20y Q4) | — | GA/p yukarıda (özet, TASLAK) | web-özet (Fig yok) |
| İlk-25 başlık dökümü (strict-kontrol) | — | [1] 42361671 Zhu 2026 OAB (trend/obesity yok) · [2] 41232288 Jaskulak 2025 temporal-burden (obesity/BMI başlıkta yok) · [3] 40641007 Zhu 2025 mixture-metabolic (trend/NHANES yok; obesity yok) · [4] 42103002 Su 2026 growth-trajectory (trend/NHANES/obesity yok) · [5] 40246489 Lu 2025 adipose-tissue (bisphenol/trend kelimesi yok) · [6] 41232908 Jiang 2026 phenols-obesity CNHBM (bisphenol/BPA yok) · [7] 39823870 Li 2025 sperm-DNA (trend/obesity yok) · [8] 39846546 Luque 2025 microbiota-childhood-obesity (trend/NHANES yok) · [9] 42426543 Ibibama 2026 PCOS-review (üçlü yok) · [10] PPR919847 Ripon phthalate-BMI (bisphenol yok + preprint) · [11] 37188933 Chen 2023 substitutes-childhood-obesity (trend/NHANES yok) · [12] 41944766 Liu 2026 asthma (üçlü yok) · [13] 39203725 Li 2024 BPA-PSA NHANES (obesity/BMI yok) · [14] 42532220 Zhang 2026 CVD-mixture (üçlü yok) · [15] 40355584 Lyu 2025 incontinence (trend/obesity yok) · [16] 42123808 Tuzimski 2026 pericardial-CAD (üçlü yok) · [17] 38172318 Zhang 2024 body-fat NHANES (obesity/BMI başlıkta yok) · [18] 41544356 Wang 2026 GWAS-metabolic (üçlü yok) · [19] PPR1249740 Jobe inflammation-NHANES (preprint + bisphenol/obesity yok) · [20] 40393323 Zhang 2025 mouse-adipogenesis (üçlü yok) · [21] 37569562 Moreno 2023 endothelium (trend/NHANES/obesity yok) · [22] 37542835 Borghese 2023 MIREC-analogues (trend/obesity yok) · [23] 39058155 Bigambo 2024 sleep-NHANES (bisphenol/obesity yok) · [24] 36870620 Chen 2023 CVD-metabolic (trend/NHANES yok) · [25] 35208241 Carli 2022 DEHP-BPA-cardiometabolic (trend/NHANES yok) — strict-üçlü 0/25, seri 0/25 | 0/25 strict; 0/25 seri (ilk-25) | — | — | Europe PMC lite başlık listesi 2026-11-06 |
| Tamamlayıcı web araması | — | `NHANES bisphenol BPA trend obesity BMI time series biomonitoring` + `urinary bisphenols obesity prevalence NHANES children` + `EHP Prop65 NHANES biomonitored BPA BPS` (deep/fast, 2026-11-06) — dönen tekil adaylar yukarıdakilerle aynı (Okubo 2019 seri-kesitsel, Jacobson 2019, Knox 2024 Prop65, Jaskulak 2025 model, Zhang 2024, EPA-ACE B10/B11 2003–2016 medyan-trend notu, CDC exposure-report tabloları); ölçülmüş BPA×obezite eklemli-trend Fig/Tab web'de de YOK | — | — | — | web (2026-11-06) |
| PMID doğrulama | 4/4 bulundu | 31364316 (core, inEPMC=N, inPMC=N) · 31528831 (lite, inEPMC=Y, inPMC=Y, OA, citedBy 109) · 39432449 (lite, inEPMC=Y, inPMC=Y, OA, citedBy 8) · 41232288 (lite, inEPMC=N, inPMC=N, citedBy 6) — geri-çekilme bayrağı görülmedi (tam retraction taraması yok) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (ortak eklemli-trend yok; uygun tek seri özet-düzeyinde taşındı, iddia üretilmiyor; kesit OR/β'ları özet düzeyinde)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (BPA-trend × obezite) K8 YOK (payda + baz + mutlak üçlüsü Fig/Tab'dan kurulamadı). BPA-tekil K8 yalnızca kısmi: Okubo'da baz 2003 + dönem →2014 (6 döngü) + düşüş-yönü var ancak döngü-n'leri + GM/medyan mutlak izi bu kayıtta çıkarılmadı (Fig kapalı → TASLAK); Knox'ta BPA −%15 / BPS +%20 medyan-iz var ancak obezite kolu yok; Jaskulak'ta 68M→127M mutlak-yük var ancak sentetik-PAF, ölçülmüş-K8 değil.
- **Doz–yanıt (K4):** uygulanamaz (eklemli seri yok; kesit kuartil gradyanları seri-doz olarak okunamaz; Okubo'da cubic-spline dönem-bağımlı tutarsız)
- **Zaman seyri:** ≥2 zaman-noktalı ölçülmüş BPA-obezite eş-serisi 88+web taramasında 1 adet (Okubo 2003–2014, 6 NHANES döngüsü) ancak eklemli-trend Fig'i taşımaz ve sonuç tutarsız/null. BPA-tekil seriler 6–10 NHANES döngüsü taşır (2003–2016/2018) ancak obezite eş-ölçüm Fig'i taşımaz.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak eklemli seri yok; Okubo OR'ları Fig açılmadan standartlaştırılamaz)
- **Dropout / kayıp veri:** tarama kısmi (88 isabetin 25'i başlık-strict okundu, kalan 63 cursor'da bırakıldı — tek-sorgu/ilk-25 kuralı; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir; Okubo ilk-25 dışı sıralamadan web-tamamlayıcıyla yakalandı)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, bu sorgu kapsamında ölçülmüş kesintisiz BPA-obezite eş-analizi 1 adettir (Okubo 2019, NHANES 2003–2014, 6 döngü, 6–19 yaş seri-kesitsel): BPA düşüş-trendi + döngü-bazında BPA×obezite OR tutarsızlığı (2003–2008 pozitif, 2009–2014 tutarsız, kreatinin-düzeltmesine bağımlı). Eklemli-trend Fig/Tab (BPA-eğrisi × obezite-eğrisi aynı Fig/Tab) 88+web taramasında YOK. İlk-25 strict-üçlü 0/25. En yakın BPA-trend (Knox 2024, BPA −%15 / BPS +%20) obezite-kolsuz; en yakın yük-projeksiyonu (Jaskulak 2025, 68M→127M, obezite-hane 72M) sentetik-PAF, ölçülmüş eş-seri değil.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** tek uygun serinin varlığı = "BPA-obezite sürekliliği kanıtlandı" DEĞİLDİR (sonuç tutarsız/null + kreatinin-bağımlı). BPA düşüşü × obezite artışı "BPA obeziteyi önler/artırır" olarak OKUNAMAZ (ekolojik yanılgı + Okubo'da kreatinin-ilişkisi + tek-spot-tavan + Jacobson'da BPA-null/BPS-pozitif ayrışması). Jaskulak 72M obezite-yükü ölçülen seri-etki olarak OKUNAMAZ (model-PAF + sentetik kohort). 88 hitCount tek başına kanıt değildir (TITLE_ABS abstract'ı da arar). Kesit OR'ları (Jacobson BPS 1,16 / BPF 1,29; Zhang BPS-Q4 BMI +1,63) prospektif-seri kanıtı olarak OKUNAMAZ (tek-dönem kesit + ters-nedensellik + ikame-karışımı).
- **Nedensellik etiketi (K6):** uygulanamaz (eklemli-trend yok; tek uygun seri zaman-önceliği kuramaz — tekrarlı-kesitsel, birey-takibi yok) · **Gerekçe:** tekrarlı eş-ölçümde yön-tutarlılığı yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: obez-çocukta daha-fazla BPA'lı-gıda alımı / yağ-deposu (Trasande-tartışması) + idrar-seyreltme/kreatinin-metrik yanlılığı + BPS/BPF-ikame karışımı joint okumada sınıflama-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanamaz (ortak eklemli seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Okubo: BPA×obezite ilişkisi anket-yılına ve kreatinin-düzeltmesine göre değişir; daha-fazla çalışma gerekir (nedensellik iddiası yok). Jacobson: BPS/BPF çağdaş-çocuk obezitesiyle ilişkili; BPA ikamesi zararı gidermez (kesitsel-uyarılı). Knox: listeleme-sonrası BPA düşüşü + BPS artışı ikameyi düşündürür; maruziyet ülke-çapında düştü (nedensel atıf yok, piyasa-ikame hipotezi). Jaskulak: BPA-kısıtları BPA'yı düşürdü (−%33) ama BPS (+%47)/BPF (+%22) arttı; yükün %76'sı ikamelerde; politika-etki iddiası model-tabanlı. Zhang: BPS yağ-birikimiyle ilişkili, kadınlarda güçlü; prospektif kohort gerekir.
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — Fig açılmadı) · **Fark nerede:** tam-metin Fig/Tab okunmadan uyum hükmü verilemez (D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + web; 88 isabetin 63'ü başlık-düzeyinde bile okunmadı (ilk-25 kuralı); tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir — Okubo nitekim ilk-25 dışında yakalandı); Figler yeniden-digitize edilmedi (D4 tavan); tek-spot idrar tavanı + kreatinin tavanı + kemik-depo/yağ-depo salınımı joint yorumu yasaklar.
- **İstatistik sorunları:** uygulanamaz (ortak eklemli seri yok); seri-içi OR tutarsızlığı / kesit OR/β/PAF'lar özet düzeyinde taşındı, iddia üretilmiyor; Jaskulak sentetik-PAF belirsizliği Fig açılmadan değerlendirilemez.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama kaydının kendisi için fon beyanı yok; Jacobson: NIEHS-destekli (web-özet); Knox: California Breast Cancer Research Program Grant #23QB-1881 + Prop65-dava ödemeleri (web-özet). Adayların fon beyanı bu turda sistematik okunmadı.
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount (88 core=lite) + ilk-25 ID dökümü + PMID-doğrulamalar (4/4) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (eklemli-trend bulunamadı; tek uygun seri aleyhte/tutarsız; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur; NOT: "kesintisiz BPA-obezite serisi var ve yön tutarlı" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir — Okubo tutarsızlığı + BPA-null'lar notuyla)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Okubo ve ark. 2019 (PMID 31364316) — 6-döngü seri-kesitsel Fig/Tab K8 adayı (tutarsız/null; bu turda Fig açılmadı); Jacobson ve ark. 2019 (PMID 31528831, PMCID PMC6735733, OA) — BPA-null/BPS-BPF-pozitif kesit Fig adayı (seri değil); Knox ve ark. 2024 (PMID 39432449, PMCID PMC11493239, OA) — BPA-trend Fig/Tab K8 adayı (obezite kolu YOK); Jaskulak & Zorena 2025 (PMID 41232288) — model-yük Fig adayı (ölçülmüş eş-seri DEĞİL); Zhang ve ark. 2024 (PMID 38172318) — BPS-adipozite kesit Fig adayı (seri değil).
- **Açtığı veri açığı:** NHANES-döngüleri üzerinde BPA (+BPS/BPF) + BMI/obezite eş-zamanlı ulusal seri (≥2 zaman noktası, K8'li, kreatinin-tavansız metrik + tekrarlı-ölçüm + ikame-ayarlı) YOK (Okubo tutarsız/null dışında); bu açık kapatılmadan VA-184 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

*Arama-kaydı notu (dosyada): Europe PMC REST `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(bisphenol%20OR%20BPA)%20AND%20TITLE_ABS:(trend%20OR%20NHANES%20OR%20biomonitoring)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=core` — hitCount=88 core=lite, 2026-11-06. Doğrulamalar: `EXT_ID:31364316` (1/1 core), `EXT_ID:31528831 OR EXT_ID:39432449 OR EXT_ID:41232288` (3/3 lite). Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı (toplama-only). Omurga va184 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
