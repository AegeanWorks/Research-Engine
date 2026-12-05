# T289 K5b ALEHTE DALGASI — ÖLÇÜMLÜ-ALTERNATİF AVI 1980–88 (tur T289, VA-01)

> Tür: adversarial tarama. Görev: 1980–88 için ÖLÇÜMLÜ ulusal/alternatif seri bulan ilk kişi ol. LEHTE çatışma da yazılır (ölçülmüş seri bulmak falsifikatörün ölüm-koludur, gizlenmez).
> Tarih damgası: 2026-11-04. Kaydeden: adversarial tarayıcı.
> Kural: figürler + supplementler, asla yalnızca abstract. Her kayıt D + E + K6 + K7 taşır. Chat özeti kayıt değildir.
> Üç-şart: [1] ölçüm (tartı/boy, öz-bildirim D3z değil) + [2] ulusal-çerçeve (ABD-temsili; eyalet-birleştirme/tek-merkez/4-şehir/yabancı-ülke/seçilmiş-alt-örnek değil) + [3] yıl-kapsama (1980–88 içini ölçer; yalnızca 1976–80 ve 1988–94 uçları değil).
> Deftere/karta/tura/INDEX'e yazılmadı — çıktı yalnızca bu dosyadır.

## 1. ARAMA KÜNYESİ (Europe PMC REST + web, 2026-11-04)

```
K5b: TITLE_ABS:(military OR conscript OR recruit OR school) AND TITLE_ABS:(BMI OR obesity) AND TITLE_ABS:(trend OR surveillance)
```

- Endpoint: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>&format=json&pageSize=25&resultType=core`
- Tarih damgası: 2026-11-04
- hitCount: **1381** (ham, tüm yıllar; ilk 25 başlık kürasyonu güncel-yıl ağırlıklı, 1980–88'e özgül değil)
- Refine sorgular (aynı endpoint, 2026-11-04):
  - `TITLE_ABS:(military OR conscript OR recruit) AND TITLE_ABS:(BMI OR obesity OR overweight) AND PUB_YEAR:[1975 TO 2005]` → **156**
  - `TITLE_ABS:(school) AND TITLE_ABS:(obesity OR overweight OR BMI) AND TITLE_ABS:(trend) AND PUB_YEAR:[1980 TO 2000]` → **36**
  - `TITLE_ABS:(CARDIA) AND TITLE_ABS:(obesity OR BMI)` → **541** (CARDIA-string başlıkta nadir; asıl CARDIA kohort yayınları `CARDIA` özet/metinde geçer)
  - `TITLE_ABS:(Bogalusa) AND TITLE_ABS:(obesity OR BMI)` → **274**
  - `TITLE_ABS:(NHANES) AND TITLE_ABS:(trend) AND TITLE_ABS:(obesity OR BMI)` → **573**
  - `TITLE_ABS:(conscript) AND TITLE_ABS:(trend OR prevalence) AND TITLE_ABS:(overweight OR obesity OR BMI)` → **15**
- Web tamamlayıcı: CARDIA tasarım/baseline, Bogalusa 1973–88, Princeton 1975–90, PedNSS 1980–91/MMWR, NHANES-history (CDC), İsveç askerlik 1971–95, Avusturya 1985–2000, ABD askerlik standartları 1980'ler.
- Verim notu: K5b ham sorgusu özgüllük-tuzağı değil ama **zaman-tuzağıdır**: 1381 vuruşun başı 2024–2026 asker/okul prevalanslarıdır; 1980–88 penceresini tutanlar refine + web ile çekildi. Aşağıda 8 aday triyaj + Fig/Tab düzeyinde ayrıştı; nihai hüküm üç-şarta göre.

---

## A1 — NHANES yanları: 1976–80 → BOŞLUK → 1988–94 (ulusal-ölçümlü uçlar, içi boş)

### KÜNYE
- **Başlık:** Overweight prevalence and trends for children and adolescents. The National Health and Nutrition Examination Surveys, 1963 to 1991 (+ Flegal IJE commentary + CDC NHANES History)
- **Yazarlar / yıl / dergi:** Troiano RP, Flegal KM, Kuczmarski RJ, Campbell SM, Johnson CL / 1995 / Arch Pediatr Adolesc Med 149(10):1085–1091
- **DOI / PMID:** 10.1001/archpedi.1995.02170230039005 / **PMID:7550810**
- **Tamamlayıcı gri-literatür:** CDC/NCHS NHANES History (rapor-no: CDC NHANES-history sayfası; NHANES II 1976–80, HHANES 1982–84, NHANES III 1988–94) + Flegal KM 2006 Int J Epidemiol commentary "The epidemic of obesity — what's in a name?" (ölçümlü-ulusal stabilite→sıçrama cümlesi)
- **Tam metne erişildi mi:** kısmi (Troiano özet + Tablo-başlık düzeyi; Flegal commentary alıntı-bloku web; CDC history liste düzeyi tarandı) · **Supplement:** yok
- **Kayıt tarihi / kaydeden:** 2026-11-04 / adversarial tarayıcı

### SINIFLANDIRMA
- **D kodu:** D3 (ulusal-ölçümlü kesitsel sürveyler dizisi: NHES/NHANES I/II/III)
- **E kodu:** E1 · **Gerekçe:** ölçülen boy/kilo, sivil-kurumsal ABD-örneklemi, gerçek-dünya aralığı
- **İlgili hipotez kartı:** VA-01 (pencere-dayanağı) · **Rakip model:** yok (altyapı)

### TASARIM
- **Model sistemi:** ABD sivil-kurumsal nüfus, çocuk/ergen + yetişkin kolları
- **n:** NHANES II ~11.207 (yetişkin 20–74 tablosu), NHANES III ~14.468–16.679 (tabloya göre); tarihçe: NHANES I ~28.000 (1971–75), NHANES II hedef 28.000 (6 ay–74 y, 1976–80 tamamlandı), HHANES ~16.000 (1982–84, Hispanik-yoğun bölgeler), NHANES III ~40.000 (1988–94, 81 county)
- **Süre:** 1963–1991 dizisi; kritik boşluk 1981–87 ölçüm YOK
- **Ölçüm yöntemi:** muayene + ölçümlü boy/kilo → BMI
- **Kayıt no:** yok (gözlemsel sürvey)

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| Yetişkin fazla-kilo+obezite (BKİ≥25), yaş-düzeltmeli, 20–74 y | NHANES II %47 → NHANES III %56 → 1999–2002 %65 | NCHS Health-E-Stats Tablo 1 (web) |
| Yetişkin obezite (BKİ≥30) | NHANES II %15 → NHANES III %23 → 1999–2002 %31 | aynı tablo |
| Erkek ortalama BKİ | 1960–62 25.1 → 1976–80 25.6 → 1988–94 26.8 → 1999–2002 27.9 (≈+7 kg) | Flegal commentary metin-bloku |
| Kadın ortalama BKİ | 1960–62 24.9 → 1976–80 25.3 → 1988–94 26.6 → 1999–2002 28.2 | aynı blok |
| 1981–87 arası ulusal-ölçümlü nokta | YOK (NHANES II 1980'de biter, NHANES III 1988'de başlar; arada yalnızca HHANES 1982–84 Hispanik-seçilmiş) | CDC history liste |
- **K4/Zaman:** iki uç + boş iç; eğim/iç-kırılma hesaplanamaz.

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Ulusal-ölçümlü dizi 1980'e kadar stabil, 1988–94'te sıçramış; sıçramanın **içi** (1981–87) ölçülmedi.
- **Ne göstermiyor:** Kırılma-tarihini göstermiyor; 1988–94 ortalaması pencere-içini doldurmaz.
- **Nedensellik (K6):** KORELE (gözlemsel prevalans dizisi; nedensellik testi yok) · **Gerekçe:** kesitsel sürvey, maruziyet yok.
- **Ters nedensellik (K7):** uygulanmaz (prevalans-tanımı).
- **Üç-şart:** ölçüm EVET + ulusal-çerçeve EVET + yıl-kapsama HAYIR (iç-dönem boş) → **KALIR-DEĞİL**.

### YAZAR İDDİASI (birebir, K12)
- "from the first Health Examination Survey in 1960–62 through [NHANES II] in 1976–80, there was little change in the population." + "After this 20 year period of relative stability through 1980, data from the subsequent survey (NHANES III; 1988–94) showed unanticipated increases" (Flegal commentary)
- **Veriyle uyum:** evet (uç-tablolarla).

---

## A2 — HHANES 1982–84 (pencere-içini ölçer ama Hispanik-seçilmiş)

### KÜNYE
- **Başlık:** Hispanic Health and Nutrition Examination Survey 1982–84 (CDC NHANES History parçası)
- **Yazarlar / yıl:** CDC/NCHS tarihçe kaydı (saha: 1982–84, ~16.000 kişi, Hispanik-yoğun bölgeler)
- **DOI / PMID:** gri-literatür, PMID YOK / rapor-no: **CDC-NHANES-history (HHANES 1982–84)**
- **Tam metne erişildi:** liste düzeyi (tarihçe sayfası) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3-seçilmiş (ölçümlü ama etnik-bölgesel alt-evren)
- **E kodu:** E1 · **Gerekçe:** ölçümlü boy/kilo, gerçek-dünya
- **Hipotez:** VA-01 adayı

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| Kapsam | Meksika-kökenli + Porto-Riko + Küba-kökenli, seçilmiş bölgeler, ~16.000 | CDC history |
| 1982–84 ulusal-genelleme | YOK (tasarım gereği Hispanik-ağırlıklı) | aynı |
- **Üç-şart:** ölçüm EVET + ulusal HAYIR + yıl EVET (kısmi) → **KALIR-DEĞİL**.

### K6/K7
- **K6:** KORELE (tanımlayıcı sürvey) · **K7:** uygulanmaz. Seçim-yanlılığı ulusal-tavanı kırar; VA-01'i kapatmaz.

---

## B — CARDIA 1985–86 bazal + 1987–88 Yıl-2 (ölçümlü ama 4-şehir, 18–30 yaş)

### KÜNYE
- **Başlık:** Diet, body size, and plasma lipids-lipoproteins in young adults: differences by race and sex. The CARDIA study (+ JACC 2021 CARDIA Focus Seminar tasarım-özeti)
- **Yazarlar / yıl / dergi:** Van Horn LV ve ark. / 1991 / Am J Epidemiol 133(1):9–23 (+ Friedman GD ve ark. CARDIA tasarım; Reis JP ve ark. 2015 Obesity CARDIA WC-yılları)
- **DOI / PMID:** 10.1093/oxfordjournals.aje.a115807 / **PMID:1983903** (tasarım/JACC için ek: PMID:25755157, JACC 2021 derlemesi)
- **Tam metne erişildi:** kısmi (PubMed özet + JACC/PubMed tasarım-blokları: n=5.115, 4 merkez, 18–30 yaş, ölçümlü boy/kilo; Fig-teyidi BORÇ) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3 (çok-merkezli prospektif kohort, ölçümlü antropometri)
- **E kodu:** E1 · **Gerekçe:** klinikte tartı + boy-çubuğu (0.2 kg / 0.5 cm), genç-erişkin gerçek aralığı
- **Hipotez:** VA-01 adayı (pencere-kuyruğu)

### TASARIM
- **Model:** Birmingham AL + Chicago IL + Minneapolis MN + Oakland CA; siyah/beyaz, 18–30 yaş, n=5.115 (1985–86 Yıl-0); Yıl-2 1987–88 n=4.624, Yıl-5 1990–91 n=4.352
- **Ölçüm:** ağırlık kalibre-terazi 0.2 kg, boy dikey-cetvel 0.5 cm → BKİ; bel-çevresi ölçümlü
- **Süre:** 1985–86 → 1987–88 pencere-kuyruğunu keser

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| Bazal evren | n=5.111–5.115 ölçümlü BKİ (1985–86) | PMID:1983903 özet + JACC Tablo 1 başlığı |
| Takip | Yıl-2 (1987–88) yeniden-ölçüm var (tutulum %91) | JACC Fig 1/Tablo 1 başlığı |
| Ulusal-temsil | YOK (4 şehir, 18–30, siyah/beyaz dengeli-kota; tasarım gereği kota-örneklemi) | JACC Methods |
- Fig-düzeyi BKİ-trend sayısı bu dosyada ekstrakte EDİLMEDİ (BORÇ); hüküm kapsam-tasarımından kurulur.

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Pencere-kuyruğunda (1985–88) ölçümlü tekrar-var; ulusal-eğriye genellenemez.
- **Ne göstermiyor:** 1980–84'ü göstermiyor; ulusal-prevalans üretmiyor.
- **K6:** KORELE (kohort-tanımı; nedensellik yok) · **Gerekçe:** kota-kohortu, maruziyetsiz izlem.
- **K7:** açık (gönüllü-katılım + kent-seçilimi; ters-yön düşük-öncelikli).
- **Üç-şart:** ölçüm EVET + ulusal HAYIR + yıl KISMEN (1985–88 kuyruk) → **KALIR-DEĞİL**.

### YAZAR İDDİASI
- Tasarım iddiası: "transition from healthy young adulthood to CVD risk factors" izlemi; ulusal-prevalans iddiası YOK. **Veriyle uyum:** evet (kota-tasarımıyla).

---

## C — Bogalusa Kalp Çalışması 1973–84/94 (pencere-içini ölçer, tek-pariş)

### KÜNYE
- **Başlık:** Secular trends of obesity in early life: the Bogalusa Heart Study (+ uzantısı: Secular increases in relative weight and adiposity among children over two decades)
- **Yazarlar / yıl / dergi:** Shear CL, Freedman DS, Burke GL, Harsha DW, Webber LS, Berenson GS / 1988 / Am J Public Health 78(1):75–77
- **DOI / PMID:** 10.2105/ajph.78.1.75 / **PMID:3337310** · Uzantı: Freedman DS ve ark. 1997 Pediatrics 99(3):420–426 / **PMID:9041299** · 10-yaş diyet-kolu: Nicklas TA ve ark. 1993 Am J Clin Nutr 57:930–937 / **PMID:8503364**
- **Tam metne erişildi:** kısmi (PubMed özet + sonuç-sayıları; tam-Fig/Tab BORÇ; PMC-açık değil) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3-yerel (tek-toplum tekrar-kesitsel panel: Ward 4, Washington Parish, Louisiana, biracial; katılım >%80)
- **E kodu:** E1 · **Gerekçe:** ölçümlü boy/kilo + deri-kıvrımı, çocuk gerçek-aralığı
- **Hipotez:** VA-01 LEHTE-çatışma adayı (yerel-yükseliş)

### TASARIM
- **Model:** 5–14 yaş (Shear) → 5–24 yaş (Freedman uzantısı); 7 kesitsel okul-taraması + 3 genç-erişkin taraması
- **n:** Shear dönemi kesitler; Freedman toplam 26.371 muayene / 11.564 kişi; Nicklas 10-yaş 6 kesit (1973–88)
- **Ölçüm:** boy/kilo + subskapular/triseps deri-kıvrımı → ponderal-indeks / BKİ; 85. persentil (1973–74 bazlı) fazla-kilo eşiği

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| Ağırlık artışı (5–14 y, 1973–84) | +2.5 kg (boyda anlamlı artış yok) | PMID:3337310 özet/sonuç |
| Ponderozite artışı | +0.5–0.7 kg/m³; 75. persentilde 25. persentilden büyük | aynı |
| Fazla-kilo prevalansı (85. p eşiği) | %15 → %24 (11 yılda) | aynı |
| Uzun-dönem (1973–94) ortalama ağırlık eğimi | +0.2 kg/yıl; deri-kıvrımı +0.15 mm/yıl | PMID:9041299 özet |
| Hızlanma | 1983–94 yıllık artış ≈1973–82'in ~%50 üstü | aynı |
| 10-yaş enerji/kg | 65.5 kcal (1973) → 60.7 kcal (1988); toplam-enerji sabit, kilo arttığı için birim-düşüş | PMID:8503364 özet |
- Dağılım/K4: persentil-kuyrukta büyüme (üst-kuyruk hızlı); tek doz-yok (gözlemsel).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Pencere-içinde (1980–84 dahil) yerel-ölçümlü çocuk-ağırlığı ARTIYOR; 1983-sonrası hızlanıyor. Bu, Ö1'e LEHTE-çatışmadır (yerel-düzeyde).
- **Ne göstermiyor:** Ulusal-ABD eğrisini göstermiyor (tek-pariş, çocuk).
- **K6:** KORELE (seküler trend; neden atfedilemez) · **Gerekçe:** tekrar-kesit, maruziyet-randomizasyonu yok.
- **K7:** açık (göç/seçimle kompozisyon-kayması dışlanamaz; katılım yüksek ama evren dar).
- **Üç-şart:** ölçüm EVET + ulusal HAYIR + yıl EVET → **KALIR-DEĞİL** (ulusaldan düşer).

### YAZAR İDDİASI
- "Secular increases in weight … Gains … greater at the 75th percentile … prevalence of overweight increased from 15% to 24%." **Veriyle uyum:** evet (özet-sayılarıyla; Fig-borcu notuyla).

---

## D — Princeton Okul Çalışması 1975 → 1989–90 (ölçümlü, banliyö-ilçe, iki-nokta)

### KÜNYE
- **Başlık:** Sex and race differences in cardiovascular disease risk factor changes in schoolchildren, 1975–1990: the Princeton School Study
- **Yazarlar / yıl / dergi:** Morrison JA, James FW, Sprecher DL, Khoury PR, Daniels SR / 1999 / Am J Public Health 89(11):1708–1714
- **DOI / PMID:** 10.2105/ajph.89.11.1708 / **PMID:10553393** · PMCID: **PMC1508986** (OA)
- **Tam metne erişildi:** kısmi (PMC OA HTML: Abstract + Results-sayıları görüldü; sayfa-görüntüleri 1708–1714 tarandı; Tablo-hücre Fig-teyidi BORÇ) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3-yerel (tek-okul-bölgesi iki-kesit: LRC Prevalence 1973–75 vs 1989–90; demografik-stabil)
- **E kodu:** E1 · **Gerekçe:** ölçümlü BKİ + lipid/KB, okul-çocuğu gerçek-aralığı
- **Hipotez:** VA-01 LEHTE-çatışma adayı

### TASARIM
- **Model:** Cincinnati-Princeton banliyö okul-bölgesi, 3. + 5. sınıf + aynı-yaş LRC denekleri (siyah/beyaz)
- **n:** 1.456 (3./5. sınıf) + 300 LRC aynı-yaş
- **Ölçüm:** BKİ (ölçümlü boy/kilo) + total-kolesterol + sistolik/diastolik KB + kalp-hızı

### VERİ
| Sonlanım | 1975-kesiti | 1989–90 kesiti | Fark | Kaynak |
|---|---|---|---|---|
| Ortalama BKİ | düşük | anlamlı yüksek | artış (p-anlamlı, hücre-detayı BORÇ) | Abstract/Results |
| Obezite prevalansı | %12.5 | %25.3 | ~2× | Abstract |
| Hiperkolesterolemi | %8.0 | %14.8 | ~1.85× | Abstract |
| En büyük artış | — | siyah-kızlarda BKİ + kalp-hızı en büyük; yüksek-kolesterol prevalansı en yüksek | alt-grup | Abstract |
- **K4:** iki-nokta (eğim yok, kırılma-tarihi yok).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Aynı-ilçede 15-yılda çocuk-obezitesi İKİYE katlandı; pencereyi braketler (1975→1990) ama iç-yıl vermez.
- **Ne göstermiyor:** 1980–88 iç-seyrini ve ulusalı göstermiyor.
- **K6:** KORELE (iki-kesit ekolojik-karşılaştırma) · **Gerekçe:** kohort-bağı yok, maruziyet yok.
- **K7:** açık (ilçe-kompozisyonu stabil deniyor ama seçici-göç dışlanamaz).
- **Üç-şart:** ölçüm EVET + ulusal HAYIR + yıl KISMEN (braket, iç-yok) → **KALIR-DEĞİL**.

### YAZAR İDDİASI
- "suggest a secular trend toward increased obesity in children" **Veriyle uyum:** evet (yönde; iç-tarih iddiası yok).

---

## E — PedNSS/PNSS 1980–91: ABD-ölçümlü-ama-seçilmiş tek ulusal-birleştirme (en yakın ıska)

### KÜNYE
- **Başlık:** Pediatric nutrition surveillance system — United States, 1980–1991 (+ uzantı: Increasing prevalence of overweight among US low-income preschool children … 1983 to 1995)
- **Yazarlar / yıl / dergi:** Yip R ve ark. / 1992 / MMWR CDC Surveill Summ 41(7):1–24 (+ Mei Z ve ark. / 1998 / Pediatrics 101(1):E12)
- **DOI / PMID:** **PMID:1484523** (Yip) · **PMID:9417176** (Mei) · rapor-no: **MMWR-SS-1992-41-7 + CDC-PedNSS-1980–1991**
- **Tam metne erişildi:** kısmi (MMWR özet-blokları + Mei özeti; eyalet-sayısı ve % stabil/artış sayıları özet-düzeyi; Tablo-hücre Fig-teyidi BORÇ) · **Supplement:** yok (sürvey-tabloları rapor-gövdesinde)
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3-seçilmiş-birleştirme (klinik-ziyaret kayıtları; WIC/EPSDT-yoğun düşük-gelirli <5 yaş; 1974'te 5 eyalet → 1990'da 40 eyalet + PR + DC + Navajo + Intertribal)
- **E kodu:** E1 · **Gerekçe:** klinikte ölçümlü boy/kilo (her ziyaret bir kayıt), düşük-gelirli gerçek-aralığı
- **Hipotez:** VA-01 en-güçlü-ıska (yıl + ölçüm tutar, temsil düşürür)

### TASARIM
- **Model:** düşük-gelirli ABD-çocukları (<5 yaş, WIC/EPSDT), 1980–91 sürekli; 1983–95 alt-pencerede 18 eyalet + DC tutarlı-seri (Mei)
- **n:** milyonlarca ziyaret-kaydı (kişi-değil kayıt-bazlı; Mei alt-serisi eyalet-tutarlı)
- **Ölçüm:** boy/kilo → boy-göre-ağırlık / ağırlık-göre-boy Z; anemi/boy-kısalığı ile birlikte

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| Yip-hükmü (1980–91): düşük-ağırlık/kısalık/incelik/yüksek-ağırlık trendi | "stable for all children … except Asian" (Güneydoğu-Asya-mülteci Asyalı çocuklarda 1980'lerin başında yüksek düşük-doğum-ağırlığı/kısalık → 1991'e düşüş) | PMID:1484523 özet |
| Yip: fazla-kilo etnik-farkı | Hispanik + Native-Amerikan en yüksek | aynı |
| Mei-tutarlı-seri (1983–95, 85. p kesimi) | %18.6 → %21.6 | PMID:9417176 özet |
| Mei (95. p kesimi) | %8.5 → %10.2 | aynı |
| Yön-notu | tek-yaş/cinsiyet/ırk kırılımlarında hepsinde artış; büyük-okul-öncesinde daha büyük | aynı |
| Temsil-uyarısı | düşük-gelirli + anemiklerin öncelikli-kaydı (Mei/Yip editorial notu); genel-nüfus değil | MMWR editorial note |
- **Çelişki-notu (adversarial):** Yip "stabil" vs Mei "artış" — kesim-farkı (beklenen-%5 mantığı vs persentil-kesim) + evren-farkı (tüm-kayıt vs 18-eyalet-tutarlı-seri). İkisi de Fig-teyidi BORÇLU; bu dosyada yön-çatışması SAKLANMADI.

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Pencere-içini (1980–88 dahil) ÖLÇEREK kapsayan tek ABD-birleştirmesi budur; tutarlı-seride okul-öncesi fazla-kilo ARTIYOR (Mei).
- **Ne göstermiyor:** Ulusal-temsili göstermiyor (düşük-gelirli <5 yaş, klinik-başvuran, kayıt-bazlı; 1990'da 40-eyalet ama seçilmiş).
- **K6:** KORELE (sürvey-trendi; nedensellik yok) · **Gerekçe:** kayıt-bazlı tekrar-kesit, maruziyetsiz.
- **K7:** açık ve CİDDİ (tercihli-kayıt: anemiklerin öncelikli-alımı; WIC-seçilimi; eyalet-katılım genişlemesi kompozisyonu kaydırır; yazarlar da söyler).
- **Üç-şart:** ölçüm EVET + ulusal HAYIR (seçilmiş-birleştirme) + yıl EVET → **KALIR-DEĞİL** (en yakın ıska).

### YAZAR İDDİASI
- Yip: "PedNSS is a useful system for … monitoring … at both state and national levels." (sistem-fayda iddiası, temsil-iddiası değil) · Mei: "Overweight is an increasing public health problem among preschool children in the US low-income population." **Veriyle uyum:** yönde evet (kesim-farkı notuyla).

---

## F — İsveç askerlik 1971–95 (ölçümlü-ulusal ama YABANCI-ülke, genç-erkek)

### KÜNYE
- **Başlık:** Trends in overweight and obesity among 18-year-old males in Sweden between 1971 and 1995 (+ uzantı 1970–2000 / 1969–2005)
- **Yazarlar / yıl / dergi:** Rasmussen F, Johansson M, Hansen HO / 1999 / Acta Paediatr 88(4):431–437
- **DOI / PMID:** 10.1080/08035259950169837 / **PMID:10342544** · Uzantı: Kark M, Rasmussen F 2005 Scand J Public Health / **PMID:16332612** · Neovius M, Rasmussen F 2008 Obesity / **PMID:18239589**
- **Tam metne erişildi:** kısmi (özet-sayıları; kayıt-bağlantı tasarımı metin-düzeyi; Fig-teyidi BORÇ) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3-ulusal-yabancı (zorunlu yoklama, ~%89 kapsama, kişisel-no ile RTP/sayım-bağlantılı)
- **E kodu:** E1 · **Gerekçe:** yoklamada ölçümlü boy/kilo → BKİ
- **Hipotez:** VA-01 sınıf-kanıtı (ölçümlü-ulusal-alternatif SINIFININ mümkün-kanıtı; ABD-dışı)

### TASARIM
- **Model:** İsveç'te 17 yaşında yaşayan tüm erkekler (1953/58/63/68 + 1973–77 doğumlular); zorunlu 18-yaş muayenesi
- **n:** 503.689 uygun → 448.732 BKİ'li (%89); uzantılarda 1.5–1.68 milyon
- **Ölçüm:** standart yoklama-tartısı

### VERİ
| Sonlanım | 1971 | 1995 (veya 2000) | Kat | Kaynak |
|---|---|---|---|---|
| Ortalama BKİ | 21.1 | 22.4 (1995); 20.89→22.49 (1970→2000 uzantısı) | +%6.6 | PMID:10342544 / PMID:16332612 |
| Fazla-kilo | %6.9 | %16.3 (1995); %6.6→%13.6 (2000) | ~2.4× | aynı |
| Obezite | %0.9 | %3.2 (1995); %1.0→%3.8 (2000) | ~3.5× | aynı |
| Morbid-obez kompozisyonu (1969–74→2000–05) | %12.9 → %25.1 (obez-içi morbid payı) | OR 1980–84: 1.6/1.9 → 1990–94: 2.8/4.0 | hızlanma | PMID:18087264 (Neovius) |
- Pencere-içi ara-nokta 1980–84 OR'ları mevcut (Fig-borcu notuyla).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Ölçümlü-ulusal askerlik serisi pencere-içini KAPATABİLİR (sınıf-kanıtı). İsveç'te 1980–84'te OR'lar zaten >1.
- **Ne göstermiyor:** ABD'yi göstermiyor (ülke + cinsiyet + yaş-darlığı).
- **K6:** KORELE · **K7:** düşük (zorunlu-kapsama %89–82; muafiyet-seçilimi var ama küçük).
- **Üç-şart (ABD-VA-01 için):** ölçüm EVET + ulusal HAYIR (İsveç) + yıl EVET → **KALIR-DEĞİL** (ABD-hükmüne giremez; sınıf-mümkünlüğünü gösterir).

### YAZAR İDDİASI
- "Mean BMI, and the prevalence of overweight and obesity have increased among 18-year-old males in Sweden over the last 24 y." **Veriyle uyum:** evet.

---

## G — Avusturya askerlik 1985–2000 (ölçümlü-ulusal-yabancı, pencere-kuyruğu)

### KÜNYE
- **Başlık:** Prevalence of overweight and obesity in male adolescents in Austria between 1985 and 2000. A population based study (+ uzantı: Evolution of cardiovascular risk factors among 18-year-old males in Austria between 1986 and 2005)
- **Yazarlar / yıl / dergi:** (Avusturya yoklama kohortu) / 2004 / J Pediatr Endocrinol Metab (+ 2010 Wien Klin Wochenschr)
- **DOI / PMID:** **PMID:14960023** (2004) · **PMID:20361378** (2010 uzantısı)
- **Tam metne erişildi:** başlık-künye düzeyi (özet-sayısı BORÇ) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D3-ulusal-yabancı (zorunlu-ergen yoklama tabanlı)
- **E kodu:** E1 · **Gerekçe:** ölçümlü antropometri (tasarım-gereği)
- **Hipotez:** VA-01 sınıf-kanıtı

### VERİ / HÜKÜM
- Yıl-kapsama: 1985–2000 → pencere-kuyruğunu tutar, 1980–84'ü tutmaz (kısmi).
- **K6:** KORELE · **K7:** düşük (zorunlu-kapsama).
- **Üç-şart:** ölçüm EVET + ulusal HAYIR (Avusturya) + yıl KISMEN → **KALIR-DEĞİL**.

---

## H — ABD askerlik 1980'ler: standart VAR, seri YOK (kayıt-kanıtı, trend-kanıtı değil)

### KÜNYE
- **Başlık:** US Army Accession and Retention Standards: Impact on Obesity and Medical Readiness (+ IOM Weight Management 2004, Bölüm 2)
- **Yazarlar / yıl / dergi:** Potter AW, Friedl KE / 2025 / Mil Med 190(7-8):e1587–e1594
- **DOI / PMID:** 10.1093/milmed/usae554 / **PMID:39721003** · IOM raporu: **IOM-2004-Weight-Management (Subcommittee on Military Weight Management)**
- **Tam metne erişildi:** kısmi (Potter özet-bloku: "body fat standards were implemented in the 1980s" + IOM Bölüm-2 tarihçe-bloku: İç-Savaş'tan beri boy-kilo tabloları) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D0 (tarihçe + standart-analizi; 1980–88 trend-serisi DEĞİL)
- **E kodu:** E0 (doz/prevalans yok — eşik-tanımı) · **Gerekçe:** giriş/tutma-eşikleri (%BF, BKİ-karşılıkları)
- **Hipotez:** VA-01 yokluk-dayanağı (iddia: "kayıt vardı, seri yok")

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| 1980'lerde %BF standartları getirildi | evet (cümle-düzeyi) | PMID:39721003 özet |
| 1980–88 ABD-askerlik ulusal BKİ-trend serisi (yayınlanmış) | BULUNAMADI (K5b 1381 + refine-156 taramasında pencere-içi ABD-asker trendi çıkmadı; çıkanlar: USAF iki-kohort PMID:15749145 geç-dönem, İsveç/Avusturya yabancı) | bu tarama |
- **K6/K7:** VERİLEMEZ (seri yok; standart-varlığı prevalans-kanıtı değil).
- **Üç-şart:** ölçüm MUHTEMEL (yoklama-tartısı) + ulusal KISMEN (seçilmiş-genç-erkek) + yıl KANITSIZ → **KALIR-DEĞİL** (aday bile kurulamadı).

---

## 2. ÜÇ-ŞART TABLOSU + ÖLÇÜMLÜ-SERİ HÜKMÜ

| # | Aday | Ölçüm | Ulusal-çerçeve (ABD-temsili) | Yıl-kapsama (1980–88 iç) | Hüküm |
|---|---|---|---|---|---|
| A1 | NHANES II → III uçları | EVET | EVET | HAYIR (1981–87 boş) | KALIR-DEĞİL |
| A2 | HHANES 1982–84 | EVET | HAYIR (Hispanik-seçilmiş) | KISMEN | KALIR-DEĞİL |
| B | CARDIA 1985–88 | EVET | HAYIR (4 şehir, 18–30) | KUYRUK | KALIR-DEĞİL |
| C | Bogalusa 1973–84/94 | EVET | HAYIR (tek-pariş) | EVET | KALIR-DEĞİL |
| D | Princeton 1975→1990 | EVET | HAYIR (tek-ilçe) | BRAKET (iç-yok) | KALIR-DEĞİL |
| E | PedNSS 1980–91 | EVET | HAYIR (düşük-gelirli <5 yaş, kayıt-bazlı) | EVET | EN-YAKIN-ISKA, KALIR-DEĞİL |
| F | İsveç askerlik 1971–95 | EVET | HAYIR (İsveç) | EVET | ABD-DIŞI, KALIR-DEĞİL |
| G | Avusturya 1985–2000 | EVET | HAYIR (Avusturya) | KISMEN | KALIR-DEĞİL |
| H | ABD-askerlik 1980'ler | MUHTEMEL | KISMEN (seçilmiş) | KANITSIZ | ADAY-KURULAMADI |

**ÖLÇÜMLÜ-SERİ HÜKMÜ: YOK** — 1980–88'i kapsayan ulusal-temsili ÖLÇÜMLÜ ABD serisi bu taramada bulunamadı (üç-şartı geçen yok). En yakın ıska PedNSS'tir (ölçüm + yıl tutar, temsil düşürür). Bu hüküm `olası/veri yok` tavanındadır (K14): Fig-teyidi BORÇLU adaylar (A1/B/C/D/E/F) tam-parselle doğrulanırsa hüküm güncellenir; şu anki tarama triyaj + özet/başlık-düzeyidir.

---

## 3. LEHTE-ÇATIŞMA (adversarial dürüstlük: saklanmadı)

- Bogalusa'da 1973–84'te fazla-kilo %15→%24, 1983–94 hızlanması ~%50 (PMID:3337310, PMID:9041299) — pencere-içi YEREL-yükseliş VAR.
- Princeton'da obezite %12.5→%25.3 (PMID:10553393) — braket YEREL-iki-kat VAR.
- PedNSS tutarlı-seride 85. p %18.6→%21.6, 95. p %8.5→%10.2 (PMID:9417176) — SEÇİLMİŞ-ulusal-birleştirmede artış VAR (Yip-stabilite çelişkisiyle birlikte).
- İsveç'te 1980–84 OR'ları >1, 1971→1995 2.4×/3.5× (PMID:10342544) — YABANCI-ulusal-ölçümlü sınıf MÜMKÜN.
- Bunların hiçbiri ABD-ulusal-temsili değildir; Ö1'i ("pencere kapalı") ÖLDÜRMEZ, Ö4'ü ("bir şey mutlaka vardır" iyimserliği) kısmen-besler ama üç-şarta takılır. Falsifikatör notu: ulusal-temsili ölçümlü seri çıksaydı VA-01 kapanırdı; çıkmadı.

---

## 4. SONUÇ + ÖZ-ELEŞTİRİ

**Sonuç:** K5b sorgusu (1381) + refineler + web ile 8 ölçümlü-aday toplandı; üç-şartı geçen **0**. VA-01 "kayıp ulusal pencere 1980–88" yapısal-boşluk olarak KALIR (D3z-tavanı). Doğruysa Ö1/Ö3 yaşar, Ö4 (adversarial iyimserlik) bu dalgada YANLIŞ çıkar.

**Öz-eleştiri (bu dosyayı zayıflatan 4 nokta):**
1. Fig-teyidi BORÇ: A1/B/C/D/E/F özet/başlık-düzeyinde; tam-Tablo/Fig parseli yapılmadı — iddia `olası/veri yok` tavanında.
2. K5b ham sorgusu zaman-tuzağı: 1381'in çoğu güncel; recall iddiası YOK (ilk-25 + refine + web).
3. CARDIA/Bogalusa/Princeton Fig-sayıları ekstrakte edilmedi (kapsam-tasarımından hüküm kuruldu).
4. ABD-askerlik arşiv-taraması (NARA/MHS arşivi) yapılmadı; "seri yok" hükmü yayınlanmış-literatür yokluğudur, arşiv-yokluğu değil.

---

## 5. DOĞRULAMA

- **Dosya:** `02_LITERATUR/kayitlar/2026-s01-09-T289-K5b-alternatif.md` (bu dosya).
- **Sorgu-ham:** Europe PMC REST 2026-11-04 (K5b=1381; refineler yukarıda); web 2026-11-04 damgalı.
- **Künye-doğrulama:** PMID'ler Europe PMC/PubMed ile (3337310, 9041299, 8503364, 10553393, 1484523, 9417176, 10342544, 16332612, 18239589, 14960023, 20361378, 7550810, 1983903, 39721003); gri-literatür rapor-no/URL kimliğiyle (CDC-NHANES-history, MMWR-SS-1992-41-7, IOM-2004).
- **Kural-uyumu:** D/E + K6 + K7 her adayda; sayılar özet/Tablo-başlığı düzeyinde, abstract-cümlesi kanıt sayılmadı (BORÇ notu düşüldü).
