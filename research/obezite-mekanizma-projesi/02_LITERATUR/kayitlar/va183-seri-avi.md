# ÇALIŞMA KAYDI — va183-seri-avi (T425 VA-183: kesintisiz-metal-obezite-serisi avı)

> **Bu kayıt tek-sorguluk bir seri-varlık avıdır (kurşun/kadmiyum/cıva/"heavy metal" × trend/NHANES/biomonitoring × obesity/BMI, figür düzeyi).**
> Kural K1 gereği: sayılar yalnızca Figür/Tablo/tam-metin-gövde (figüre bağlı) veya registry-kaydından gelir; abstract cümlesi veri değildir.
> Tam metnine erişilemeyen bulgu TASLAKTIR, iddia üretmez. Bu kayıt D4/E3 tavanını aşmaz (abstract-hüküm yasak).

---

## KÜNYE
- **Başlık:** Kesintisiz ağır-metal-obezite zaman-serisi var mı? (Europe PMC + web, 2026-11-06 damgalı, T425 VA-183)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın seri/aday VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** kısmi (yalnızca Europe PMC REST başlık/metadata + web özetleri tarandı; hiçbir Fig/Tab yeniden-digitize edilmedi; açık-erişim gövde-iz açılmadı) → **kayıt TASLAK, iddia üretmez**
- **Supplement okunmadı:** uygulanmaz (seri bulunamadı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T425 VA-183 altoturumu

## SINIFLANDIRMA
- **D kodu:** D4 (tavan) — Fig/Tab yeniden-digitize edilmedi; tüm sayılar özet/başlık/metadata düzeyinde, iddia üretmez
- **E kodu:** E3 (tavan) · **Gerekçe:** kullanılan doz = yok (maruziyet yok, tarama) ; insanda ölçülen aralık = yok ; oran = kurulamaz
- **İlgili katman(lar):** ana oturum eşleştirir (bu turda katman okunmadı; VA-183 ağır-metal ekseni)
- **İlgili hipotez kartı/kartları:** ana oturum eşleştirir (bu turda kart okunmadı)
- **Rakip model bağlantısı:** ana oturum eşleştirir (ikame/karıştırıcı açıklamaları — sigara, balık-tüketimi, kreatinin-metrik, kemik-kurşun salınımı — kayıtta tutuldu, aşağıda)

## TASARIM (arama protokolü)
- **Model sistemi:** Europe PMC REST (resultType=core/lite) + web araması; damga tarihi 2026-11-06
- **n:** ana sorgu 644 isabet (core = lite = 644, 2026-11-06); ilk-25 başlık tek-tek okundu; tamamlayıcı web ~20 tekil aday
- **Süre:** tek-günlük kesit (2026-11-06)
- **Maruziyet / müdahale:** ana sorgu (değiştirilmeden, aynen):
  `TITLE_ABS:(lead OR cadmium OR mercury OR "heavy metal") AND TITLE_ABS:(trend OR NHANES OR biomonitoring) AND TITLE_ABS:(obesity OR BMI)`
- **Kontrol grubu:** PMID doğrulama (Europe PMC EXT_ID: 42384012, 36235691, 24099784, 20948927) + başlık-üç-kavram eşleşme kontrolü + web (tamamlayıcı sorgular)
- **Randomizasyon:** uygulanmaz · **Körleme:** uygulanmaz
- **Birincil sonlanım (önceden belirlenmiş):** UYGUNLUK KRİTERİ (önceden): (a) kurşun/kadmiyum/cıva/"heavy metal" etiketi + trend/NHANES/biyomonitoring + obesity/BMI eş-zamanlı ölçümü (ulusal-kayıt, NHANES, sentinel-ağ; ≥2 zaman noktası Fig/Tab), (b) K8 (mutlak + baz + payda) Fig/Tab/tam-metin-gövdeden, (c) KESİTSEL ≠ SERİ (tek-dönem NHANES kesiti seri sayılmaz), (d) PREPRINT SERİ SAYILMAZ (Fig doğrulanmadan joint sayılmaz)
- **Ölçüm yöntemi:** başlık taraması (üç bloğun başlıkta birlikte taşınması = strict) + aday özet kontrolü + PMID Europe PMC doğrulaması; Fig açılmadı (figür düzeyi hüküm yok → D4/E3 tavan)
- **Kayıt (registry) no ve protokol uyumu:** uygulanmaz

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (Arama kaydı — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ana-sorgu isabeti (tam) | — | 644 kayıt (2026-11-06 Europe PMC REST, resultType=core ve lite, `pageSize=25`) — REST URL aşağıda; hitCount şişik (TITLE_ABS başlık+abstract arar) | — | — | — | Europe PMC REST (hitCount=644) |
| Ana-sorgu ilk-25 başlık-strict taraması | — | 25/25 başlık tek-tek okundu; üç bloğu (metal + trend/NHANES/biyomonitoring + obesity/BMI) başlıkta birlikte taşıyan **1** kayıt (Fu 2026, aşağıda; kesit, seri değil) | 1/25 | — | — | Europe PMC lite başlık listesi 2026-11-06 (aşağıda 25'li döküm) |
| Uygun kesintisiz-metal-obezite-serisi (≥2 zaman + metal-trend + obesity/BMI eş-ölçümü, Fig/Tab) | beklenen ≥1 | 0 (sıfır) | − | − | — | bu kayıt (tarama) |
| En yakın strict-başlık adayı (trend VAR-görünümlü, seri DEĞİL) | — | Fu ve ark. Pediatr Res 2026 (PMID 42745016, Europe PMC lite; inEPMC=N, inPMC=N): "blood and urinary heavy metals with obesity risk among children: NHANES 2015-2020". 3 NHANES döngüsü havuzlanmış kesit; zaman×obezite eş-seri Figi YOK → SERİ DEĞİL, TASLAK | — | — | — | başlık/metadata (Fig yok) |
| En yakın seri-1 (metal-trend VAR, obezite YOK) | — | NCHS Vital Health Stat Ser 3 No 49 (Nisan 2023): ABD kan kurşun/kadmiyum/cıva 1999-2000→2017-2018 + Kanada CHMS 2007-2009→2016-2017; joinpoint APC. Yön: kurşun+kadmiyum ABD+Kanada düşüş; cıva ABD düşüş. Obezite/BMI eş-seri Figi YOK | kurşun GM 1999-2000 ~1,68 → 2016 ~0,82 (web-özet); 1999-2004 ~1,76 → 2017-2020 ~0,93, BL<1 µg/dL %19,2→%63,0 (web-özet) | kurşun ~−%41 ila −%51 bandı (özet) | APC/GM web-özet (Fig açılmadı → D4) | web-özet (NCHS raporu + Am J Prev Med 2021 + De-Wei 2024; Fig açılmadı) |
| Seri-1 tamamlayıcı metal-trend notları | — | İdrar kurşun ≥45y NHANES 1999-2000 1,203 (1,083-1,322) → 2017-2018 0,478 (0,433-0,523) µg/L (web-özet). Kadın 16-49 kan cıva GM 1999-2000 ~1,02 → 2017-2018 ~0,623 µg/L dalgalı (web-özet). Hepsi obezite-kolsuz | düşüş beyanı (sayı Fig açılmadı) | — | %95 GA yukarıda (özet, TASLAK) | web-özet (Front Nutr 2024; EPA ROE; Fig yok) |
| En yakın ekolojik Fig (joint-Görünümlü, seri SAYILMAZ) | — | Padilla ve ark. IJERPH 2010 (PMID 20948927, PMCID PMC2954548, doğrulanmış 3/3): NHANES 99-02 kesiti (idrar Ba/Tl pozitif; Cd/Co/Cs/Pb negatif BMI/WC) + Fig 1: kan-kurşun 1977→2000 düşüş × obezite artışı ekolojik overlay. Yazar uyarısı: Fig 1 kesitsel-popülasyon eğrileri, zamansal çıkarım yok | yön: kurşun ↓ × obezite ↑ (sayı Fig açılmadı) | — | — | özet + Fig başlığı (Fig açılmadı → TASLAK) |
| Aleyhte veri-1 (invers kesit, en güçlü) | — | Scinicariello ve ark. Toxicol Appl Pharmacol 2013 (PMID 24099784, PMCID PMC8158151, doğrulanmış): NHANES 1999-2006, ≥3y. En-yüksek vs en-düşük kurşun kuartili: çocuk/adölesan BMI-Z −0,33 (0,07); obezite OR 0,42 (0,30-0,59); fazla-kilo OR 0,67 (0,52-0,88). Erişkin BMI −2,58 (0,25); obezite OR 0,42 (0,35-0,50). Tek-dönem kesit, ≥2 zaman YOK → seri DEĞİL | −0,33 Z; −2,58 kg/m² | OR 0,42 | p<0,001 beyanı (özet, TASLAK) | özet (Fig açılmadı) |
| Aleyhte veri-2 (invers kesit, büyük-n) | — | Li ve ark. Nutrients 2022 (PMID 36235691, PMCID PMC9571327, doğrulanmış): NHANES 2007-2018, n=15.959 (obez 5.799). IQR-artış OR: HEI-2015 0,65 (0,60-0,70); Pb 0,89 (0,82-0,98); Cd 0,91 (0,87-0,96); Hg 0,85 (0,82-0,89). Metal↑ → obezite↓ + diyet-fayda attenüasyonu. Kesit → seri DEĞİL | OR'lar yukarıda | −%11/−%9/−%15 | GA yukarıda (özet, TASLAK) | özet (Fig açılmadı) |
| Aleyhte veri-3 (adipozite-karıştırma + ters-nedensellik bayrağı) | — | Zhang ve ark. J Clin Lab Anal 2026 (PMID 42384012, PMCID PMC13399798, core-doğrulanmış, OA): NHANES 2021-2023, n=3.042. Kan Pb/Cd/Hg tekil+WQS-karışım HOMA-IR ile invers (Pb β=−0,259); BMI+sigara düzeltmesi etkiyi ~yarıya indirir; hs-CRP aracılığı %25-43→%10-30. Kesit + BMI-attenüasyonu → joint-seri yorumu yasaklar | β −0,259 (Pb) | ~−%50 attenüasyon | — (özet, TASLAK) | Europe PMC core özet (Fig yok) |
| Ters-yön karışım-uyarısı (kesit, yöntem-bağımlı) | — | Wang ve ark. Environ Int 2018 (NHANES 2003-2014, n=9.537, 6 döngü, 18 metal, AENET-ERS): ERS 10.→90. persentil +4,50 kg/m² BMI (4,06-4,94); WC-tabanlı ERS diğer adipozite + HT + T2DM ile ilişkili. Döngü havuzlu kesit; zaman×obezite eş-seri Figi YOK → seri DEĞİL; tekil inverslerle çelişir (karışım-model bağımlılığı) | +4,50 kg/m² | — | %95 GA yukarıda (özet, TASLAK) | web-özet/PMC6268112 (Fig açılmadı) |
| İlk-25 başlık dökümü (strict-kontrol) | — | [1] 42384012 Zhang 2026 (trend/obesity başlıkta yok) · [2] 41230156 Li 2025 (trend-blok başlıkta yok) · [3] 42745016 Fu 2026 ✅ strict-üçlü (kesit, seri değil) · [4] AGR Katagiri 2025 (trend-blok yok) · [5] 42403446 Gonuguntla 2026 (trend/obesity yok) · [6] 41106239 Ock 2025 (NHANES/biyomonitoring kelimesi yok; KoNEHS) · [7] 41844457 Ilincic 2026 (obesity/BMI yok) · [8] PPR1140469 Dominguez-Vargas 2026 (preprint + trend/obesity kelimesi yok) · [9] 42141206 Yi 2026 (obesity/BMI yok) · [10] 40373995 Katagiri 2025 (trend-blok yok) · [11] 39967945 Yao 2024 (obesity/BMI yok) · [12] 41558105 Ito 2026 (trend/obesity yok) · [13] 41707730 Li 2026 (trend/obesity yok) · [14] 40482805 Packull 2025 (metal/trend kelimesi yok) · [15] 42103259 Morais 2026 (metal kelimesi yok) · [16] 41987245 Guo 2026 (trend-blok yok) · [17] 41154955 Nyavor 2025 (üçlü yok) · [18] 40491714 Yuting 2025 (obesity/BMI yok) · [19] 40687585 Gu 2025 (trend/obesity yok) · [20] 41460779 Li 2025 (trend-blok başlıkta yok) · [21] 42426543 Ibibama 2026 (üçlü yok) · [22] 41425302 Tang 2025 (obesity/BMI başlıkta yok) · [23] 41210696 Zhong 2025 (obesity/BMI yok) · [24] 40687130 Zhang 2025 (obesity/BMI başlıkta yok) · [25] 42362119 Mathew 2026 (metal/trend yok) — strict-üçlü 1/25, seri 0/25 | 1/25 strict; 0/25 seri | — | — | Europe PMC lite başlık listesi 2026-11-06 |
| Tamamlayıcı web araması | — | `NHANES blood lead/cadmium/mercury trend biomonitoring` + `lead cadmium mercury obesity BMI NHANES association` + `heavy metal trend obesity BMI joint time series` (deep, 2026-11-06) — dönen tekil adaylar yukarıdakilerle aynı (NCHS Ser 3-49, Padilla 2010 Fig 1, Scinicariello 2013, Li 2022, Wang 2018, Zhang 2026, EPA cıva/kurşun gösterge raporları); metal-trend × obezite/BMI eş-zamanlı Fig/Tab serisi web'de de YOK | — | — | — | web (2026-11-06) |
| PMID doğrulama | 4/4 bulundu | 42384012 (core, inEPMC=Y, inPMC=Y, OA) · 36235691 (lite, inEPMC=Y, inPMC=Y, OA) · 24099784 (lite, inEPMC=Y, inPMC=Y) · 20948927 (lite, inEPMC=Y, inPMC=Y, OA) — geri-çekilme bayrağı görülmedi (tam retraction taraması yok) | — | — | — | Europe PMC REST 2026-11-06 |

- **Dağılım ölçüsü:** uygulanmaz (ortak seri yok; kesit OR/β'ları özet düzeyinde taşındı, iddia üretilmiyor)
- **Baz değer (baseline) ve mutlak ölçek (K8):** Ortak (metal-trend × obezite) K8 YOK (payda + baz + mutlak üçlüsü kurulamadı). Metal-tekil K8 yalnızca seri-1'de kısmi (baz 1999-2000 + dönem →2017-18 + döngü n'leri + GM/APC eğrileri) ancak obezite kolu olmadığı için üçlü-kritere girmez.
- **Doz–yanıt (K4):** uygulanmaz (seri yok; kesit kuartil/kuantil gradyanları seri-doz olarak okunamaz)
- **Zaman seyri:** ≥2 zaman-noktalı metal-obezite/BMI eş-serisi 644+web taramasında YOK. Metal-tekil seriler 6-10 NHANES döngüsü taşır (1999-2018/2020) ancak obezite eş-ölçüm Figi taşımaz; obezite-tekil ulusal seri (2001-2018 artış) bu kayıtta yeniden-açılmadı.
- **Etki büyüklüğü (standardize):** hesaplanamaz (ortak seri yok)
- **Dropout / kayıp veri:** tarama kısmi (644 isabetin 25'i başlık-strict okundu, kalan 619 cursor'da bırakıldı — tek-sorgu/ilk-25 kuralı; tam-metin madenciliği yapılmadı — başlığında sinyal taşımayan eş-seri kaçmış olabilir)
- **Raporlanan ama tabloda olmayan veriler:** yok (figür okunmadı kuralı gereği tablo-dışı sayı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, iddia değildir)
- **Ne gösteriyor:** 2026-11-06 itibarıyla, bu sorgu kapsamında kesintisiz (≥2 zaman-noktalı) ağır-metal-obezite/BMI eş-serisi YOK. İlk-25 strict-üçlü 1/25 (Fu 2026, havuzlanmış kesit). En yakın trend serisi (NCHS Ser 3-49, 1999-2018) gerçek NHANES-biyomonitoring zaman-serisidir ancak obezite/BMI kolu taşımaz. En yakın ekolojik Fig (Padilla 2010 Fig 1) iki ulusal eğrinin overlay'idir, eş-zamanlı bireysel eş-ölçüm değildir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** yokluk = "metal-obezite ilişkisi yoktur" DEĞİLDİR; yalnızca eş-zamanlı seri-kanıt yok. Metal düşüşü × obezite artışı "metal obeziteyi önler" olarak OKUNAMAZ (ekolojik yanılgı + Scinicariello/Zhang'da BMI-attenüasyonu + kemik-kurşun salınımı + sigara/balık/kreatinin karıştırıcıları). Scinicariello OR 0,42 / Li OR 0,85-0,91 inversleri prospektif-seri kanıtı olarak OKUNAMAZ (tek-dönem kesit + ters-nedensellik). Wang ERS +4,50 kg/m² seri-etki olarak OKUNAMAZ (havuzlanmış kesit + karışım-model bağımlılığı, tekil inverslerle çelişir). 644 hitCount tek başına kanıt değildir (TITLE_ABS abstract'ı da arar).
- **Nedensellik etiketi (K6):** uygulanamaz (eş-seri yok) · **Gerekçe:** zaman-önceliği kurulabilecek tekrarlı eş-ölçüm yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz; ayrıştırıcı veri yok. NOT: kilo-kaybı→kemik-kurşun salınımı + kreatinin-metrik yanlılığı + sigara (Cd) / balık (Hg) ortak-kaynakları joint okumada sınıflama-kayması riski not edilir, veri olmadan yön iddia edilmez.
- **İnsana çeviri mesafesi:** uygulanmaz (ortak seri yok)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** NCHS: kurşun+kadmiyum (ABD+Kanada) ve cıva (ABD) düşüş eğiliminde; izlem sürmeli (nedensel atıf yok). Padilla: Ba/Tl pozitif, Cd/Co/Cs/Pb negatif; prospektif çalışma gerekir (nedensellik iddiası yok; Fig 1 kesitsel-uyarılı). Scinicariello: BLL düşük-vücut-ağırlığı ile ilişkili; hipotez-üretici (HPA-aksı spekülasyonu). Li: diyet-kalitesi + metaller ters-yönlü; metal diyet-faydasını attenüe eder (kesitsel). Zhang: invers + BMI-attenüasyonu + hs-CRP aracılığı; prospektif gerekir. Wang: kümülatif karışım obezite+komorbidite ile ilişkili; boyuna doğrulama gerekir.
- **Veriyle uyumlu mu:** değerlendirilemedi (taslak — Fig açılmadı) · **Fark nerede:** tam-metin Fig/Tab okunmadan uyum hükmü verilemez (D4/E3 tavan)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-günlük tarama; yalnızca Europe PMC TITLE_ABS + web; 644 isabetin 619'u başlık-düzeyinde bile okunmadı (ilk-25 kuralı); tam-metin madenciliği yapılmadı (başlığında sinyal taşımayan eş-seri kaçmış olabilir); Figler yeniden-digitize edilmedi (D4 tavan); tek-spot kan/idrar tavanı + kreatinin tavanı + kemik-depo salınımı joint yorumu yasaklar.
- **İstatistik sorunları:** uygulanamaz (ortak seri yok); kesit OR/β/APC'ler özet düzeyinde taşındı, iddia üretilmiyor.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** arama kaydının kendisi için fon beyanı yok; Padilla: NIH R01AR052658/T32HL007457/P30DK056336/P30ES06639/ES012933/CA105349/R01ES012933/R01CA105349 (web-özet). Adayların fon beyanı bu turda sistematik okunmadı.
- **Tekrarlanabilirlik (K10):** sorgu dizesi + tarih (2026-11-06) + hitCount (644) + ilk-25 ID dökümü + PMID-doğrulamalar (4/4) bu kayıtta; Europe PMC REST ile tekrarlanabilir (indeks zamanla değişir).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (ortak seri bulunamadı; ana oturum doldurur)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (ana oturum doldurur; NOT: "kesintisiz metal-obezite serisi var" tipinde atıfsız seri iddialarına karşı fren kaydı olarak kullanılabilir)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** NCHS Vital Health Stat Ser 3 No 49 (2023) — metal-tekil trend Fig/Tab K8 adayı (obezite kolu YOK, bu turda Fig açılmadı); Padilla ve ark. 2010 (PMID 20948927, PMCID PMC2954548, OA) — ekolojik Fig 1 + kesitsel Fig adayı (seri değil); Scinicariello ve ark. 2013 (PMID 24099784, PMCID PMC8158151) — BLL-BMI kesit Fig adayı (seri değil); Li ve ark. 2022 (PMID 36235691, PMCID PMC9571327, OA) — metal-obezite kesit Fig adayı (seri değil); Wang ve ark. 2018 (Environ Int 121:683-694, PMC6268112) — 6-döngü karışım Fig/Tab adayı (seri değil).
- **Açtığı veri açığı:** NHANES-döngüleri üzerinde metal (Pb/Cd/Hg) + BMI/obezite eş-zamanlı ulusal seri (≥2 zaman noktası, K8'li, sigara/balık/kreatinin-tavansız metrik + tekrarlı-ölçüm) YOK; bu açık kapatılmadan VA-183 kırılma-hükmü kurulamaz. (Bu satır yalnızca açık-tanımıdır; harici dosyaya yazılmadı.)

---

*Arama-kaydı notu (dosyada): Europe PMC REST `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(lead%20OR%20cadmium%20OR%20mercury%20OR%20%22heavy%20metal%22)%20AND%20TITLE_ABS:(trend%20OR%20NHANES%20OR%20biomonitoring)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=core` — hitCount=644, 2026-11-06. Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı (toplama-only). Omurga va183 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı.*
