# VA-179 — Makrozomi Trendi + Eklemli-Seri Taraması

## KÜNYE (2026-11-04 / VA-179 trend)
- Arama-dizesi (tek görev): `TITLE_ABS:("birth weight" OR macrosomia OR "large for gestational age") AND TITLE_ABS:(trend OR "time series" OR prevalence) AND TITLE_ABS:(obesity OR "body weight" OR BMI OR adulthood)`
- Sorgu-iz: Europe PMC REST `webservices/rest/search?query=TITLE_ABS...&format=json&pageSize=25&resultType=core` (2026-11-04 çalıştırıldı; dönen küme heterojen — kuyrukta MoBa/NHANES/Tuvalu/Rostock gibi trend-dışı kayıtlar elendi) + web tamamlayıcı (Thieme/Cureus/PMC/PubMed özetleri).
- Kapsam: makrozomi-trendi + ulusal-doğum-kayıtları + eşik-değişimi-notu + eklemli-seri (eşik + dönem + n + eklemli-birlikte-sonuç dörtlüsü, Fig/Tab düzeyi).
- PMID doğrulama (Europe PMC REST, `resultType=core`): 19840289 DOĞRULANDI / 28780501 DOĞRULANDI (PMC5916100) / 37551073 DOĞRULANDI (PMC10415649) / 42256826 DOĞRULANDI (PMC13236005) / 22977440 DOĞRULANDI (PMC3433564). ABD-Natality 2004–2022 (DOI:10.1055/a-2696-3320, Thieme özeti) Europe PMC'de bulunamadı → TASLAK + K12f.
- Geri çekilme notu: Yukarıdaki 5 Europe PMC kaydında `pubType` içinde retraction/retraction-notu YOK; `citedByCount` ve `hasReferences` normal. ABD-2025 özeti için retraction taraması web-özet düzeyinde temiz.
- OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı; bu kayıt yalnızca trend-kanıtı ekler, omurgayı değiştirmez.
- K1: Bu kayıt tek iddia taşır → eklemli makrozomi-trend serisi Fig/Tab düzeyinde YOK (bulunamadı).
- Dil: Türkçe. Kayıt yolu: `02_LITERATUR/kayitlar/va179-makrozomi-trend.md`.

## SINIFLANDIRMA (D+E+katman+H+rakip)
- D (tasarım): Ekolojik / kayıt-tabanlı zaman-serisi (ulusal doğum kayıtları, Joinpoint/log-binomial/lojistik trend).
- E (kanıt): Düzey E — popülasyon insidans/prevalans trendi; birey-düzeyi nedensellik yok.
- Katman: Doğum-ağırlığı dağılımı → makrozomi prevalansı; yetişkin-obezite eklemi YOK.
- H: H-kartı omurgasıyla çelişmez; yalnızca baz-oran/dönem çerçevesi sağlar (kilitli omurga aynen korunur).
- Rakip: "Makrozomi artıyor, yetişkin obezitesini sürüklüyor" anlatısına karşı — 5 ulusal serinin 4'ünde düşüş, 1'inde ılımlı artış; eklemli-birlikte-sonuç kaydı yok.
- EKLEMLİ≠AYRI KURALI: Ayrı makrozomi-prevalans eğrisi + ayrı obezite-kesiti = eklemli sayılmaz. Dörtlü (eşik + dönem + n + eklemli-birlikte-sonuç) Fig/Tab'da aynı analizde olmalıydı — hiçbir adayda yok.

## TASARIM
- Birim: canlı doğum kayıtları (tekil/singleton ağırlıklı; ABD: singleton; İngiltere-Galler: tekil canlı; Queensland: singleton canlı; Yunanistan: tüm + singleton alt-grup; Japonya: singleton 5-yıllık dilimler; Kore: toplam canlı + hastane serisi).
- Yöntem: Joinpoint regresyon (ABD, Yunanistan; APC/AAPC +%95 GA), çoklu lineer/lojistik regresyon (İngiltere-Galler), yıllık artış hızı (Queensland), log-binomial (Japonya).
- Eşikler (dönem-içi sabit): ≥4000 g (tümü); şiddetli ≥4500 g (ABD-Grade2/3, Yunanistan, Kore dağılımı); Grade1 4000–4499 / Grade2 4500–4999 / Grade3 ≥5000 g (ABD, Yunanistan).
- Eşik-değişimi-notu: Hiçbir seride dönem-içi eşik değişimi yok. Ülkeler-arası baz farkı (%1 Japonya vs %8-9 ABD) popülasyon/kayıt farkıdır, eşik kayması değildir.
- Erişim: 5 kayıt tam-metin/özet açık (PMC veya DOI); ABD-2025 tam-metin Europe PMC-dışı → TASLAK + K12f (yalnızca özet sayıları alınır).

## VERİ
- K8 kuralı: aşağıda her adayda mutlak + baz + dönem + n verilir. Fig/Tab atfı özet-düzeyidir (tam Fig numaraları açık-kaynaklarda mevcut).
- 1) ABD Natality 2004–2022 | n=72.879.544 singleton | eşik 4000 g (+G1/G2/G3) | baz %8,85 (2004) → %7,42 (2022), AAPC −%0,89; G1 %7,53→%6,42 (AAPC −0,80), G2 %1,13→%0,84 (AAPC −1,50), G3 %0,20→%0,16 (AAPC −0,85) | dönem 19 yıl | erişim: Thieme özeti → TASLAK + K12f.
- 2) İngiltere-Galler 1986–2012 (ONS) | n=17,2 milyon tekil canlı | eşik ≥4000 g | baz: ortalama +43 g (K, %95 GA 42–44) / +44 g (E, 43–45); yüksek-DA riski +%10 (K) / +%8 (E); düşük-DA riski azaldı | dönem 27 yıl | PMID 28780501, PMC5916100 açık.
- 3) Queensland 1988–2005 | n=831.375 singleton canlı | eşik ≥4000 g | baz: +1,9 g/yıl; yüksek-DA oranı +%0,8/yıl; term +4,2 g/yıl, preterm +1,8 g/yıl | dönem 17 yıl | PMID 19840289 (özet; tam-metin abonelik).
- 4) Yunanistan 1980–2023 (Hellenic Statistical Authority) | n=4.593.229 canlı | eşik ≥4000 g / ≥4500 g (+G1/G2/G3) | baz %7,66 (1980) → %2,85 (2023), −%63, AAPC −2,3; şiddetli 10,17→1,95/1000, AAPC −3,9; G1 AAPC −2,2 / G2 −3,4 / G3 −6,2 | dönem 44 yıl | PMID 42256826 açık.
- 5) Kore 1993–2010 (Statistics Korea) + 1960–2010 hastane | n=ulusal toplam (yıllık canlılar; oran raporu) | eşik HBWI (≥4000 g) | baz %6,7 (1993) → %3,5 (2010); HBWI-içi 2000: %90,3 (4,0–4,4 kg) / %8,8 (4,5–4,9) / %0,8 (5,0–5,4); 2009: %92,2 / %7,2 / %0,6 | dönem 17 + 50 yıl | PMID 22977440 açık.
- 6) Japonya 1995–2020 (Vital Statistics, 5-yıllık) | n=6.180.787 singleton | eşik makrozomi (ulusal vital-eşik) | baz %1,43 (1995) → %0,88 (2020), tüm milliyet-alt gruplarında düşüş | dönem 25 yıl | PMID 37551073 açık.
- Eklemli-birlikte-sonuç sütunu: 6 adayın hiçbirinde Fig/Tab'da makrozomi-trend × yetişkin/obezite-birlikte-sonucu YOK.

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (doğrudan): Ulusal kayıtlarda makrozomi prevalansı ABD/Yunanistan/Japonya/Kore'de düşüyor; İngiltere-Galler/Queensland'da yükseliyor — yön tek değil, dönem-bağımlı. Eşikler dönem-içi sabit olduğundan eğriler karşılaştırılabilir.
- K7 (türetim — etiketli): Eklemli-seri (trend içinde obezite/BMI/erişkin-sonuç) aranan dörtlüyü taşıyan aday BULUNAMADI. En yakın ayrı-kanıt (He ve ark., NHANES 1999–2020, n=6867, HBW→genel-obezite OR 2,629, PMID 42175443) kesitsel olup dönem-trendi içermez → EKLEMLİ≠AYRI gereği elenir.
- Sonuç cümlesi: VA-179 için Fig/Tab düzeyinde eklemli makrozomi-trend kanıtı yoktur; yalnızca ayrı prevalans-trendleri vardır.

## YAZAR İDDİASI
- ABD: 20 yılda dalgalı düşüş (2004–07 keskin düşüş, 2007–15 ılımlı artış, 2015–22 düşüş); şiddetli formlarda daha belirgin.
- İngiltere-Galler: Dağılım ağır doğumlara kaydı; maternal yaş/etnisite/deprivasyon + maternal obezite/sigara-bırakma kısmi açıklama.
- Queensland: Ilımlı artış, yalnızca non-Indigenous yenidoğanlarda; gestasyonel-yaş ve maternal-yaş modifiye eder.
- Yunanistan: 1980'den beri %63 düşüş, tarihi dip (2023); şiddetli formda %81 düşüş.
- Kore: 50 yılda düşüş; ileri maternal yaş hem HBWI hem LBWI riskini artırır.
- Japonya: 1995–2020 düşüş tüm ebeveyn-milliyetlerinde; Japon ebeveynlerde oran en düşük.

## ZAYIFLIKLAR
- K8 eksikliği: ABD tam-metin Fig/Tab doğrulanamadı → TASLAK + K12f; bu adayda GA dışındaki mutlak-n alt-kırılımları özetle sınırlı.
- Kayıt heterojenliği: singleton/tüm-doğum, preterm-dahil/hariç, gestasyon-düzeltmesi ülkeden ülkeye farklı; ham birleştirme yapılamaz.
- Ekolojik yanlılık: prevalans eğrisi birey-düzeyi makrozomi→obezite geçişini göstermez; eklemli çıkarım yapılamaz.
- Erişim: Queensland tam-metin abonelik-dışı doğrulanamadı (özet + PMID meta-verisi kullanıldı).
- Sorgu-sınırlılığı: TITLE_ABS üçlü-kesişimi daraltıcıdır; LGA-eşik varyantları (persentil-tabanlı) başlık/özette geçmiyorsa kaçmış olabilir — bulunamadı hükmü bu sorgu-izine bağlıdır.

## BAĞLANTILAR
- Europe PMC REST doğrulama: `EXT_ID:19840289` → PMID 19840289; `"Birth weight trends in England and Wales"` → PMID 28780501; `"Analysis of the Incidence of Macrosomia in Japan by Parental Nationalities"` → PMID 37551073; `"Trends in the Prevalence of Macrosomia Among Live Births in Greece"` → PMID 42256826; `PMC3433564` → PMID 22977440.
- DOI/PMC: 10.1055/a-2696-3320 (ABD-özet) / PMC5916100 / 10.1111/j.1365-3016.2009.01075.x / 10.7759/cureus.110245 / 10.3345/kjp.2012.55.8.280 / 10.3961/jpmph.23.133.
- Yakın-ayrı-kanıt (eklemli sayılmaz): He J ve ark. 2026, PMID 42175443, NHANES 1999–2020 — HBW→obezite kesitsel OR, trend-seri değil.
- Omurga: H-kartı kilitli; bu kayıt bağımsız trend girdisidir, sentez/ledger/Z-skoruna dokunulmadı.
