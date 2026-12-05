# 06_MAKALELER — projenin bulgularından yazılan makaleler

> **Yeni bir makale mi yazacaksın?** Önce [REHBER.md](REHBER.md)'yi oku — aday seçiminden yayına kadar tüm süreç, gerçek hatalardan çıkarılan derslerle birlikte orada.

**Amaç:** Projenin kendi hesapladığı bulguları (D1/D3/D4/D6, E1) akademik makale formatında, kullanıcının kendi preprint tarzıyla (bkz. [reductive-stress preprinti](https://doi.org/10.5281/zenodo.18407561)) yazmak. Kaynak formatı **LaTeX** (`.tex`) — derlenip (Overleaf, Prism AI, `pdflatex`) PDF'e çevrilebilir.

**Kural:** Her makale yalnızca projede zaten üretilmiş, raporlanmış bulguları kullanır. Yeni bir sayı üretilmez; kaynak her zaman ilgili `VA-XX-RAPOR.md` dosyasıdır.

---

## 01 — Dilation, Not Shift

**Dosya:** [dilation-heterogeneous-susceptibility.tex](dilation-heterogeneous-susceptibility.tex)
**Konu:** BMI dağılımının rijit kaymadığı, genişlediği (dilation); bu genişlemenin heterojen duyarlılık gerektirdiği; ve bu heterojenliğin yapısal karşılıklarının (visseral depo, ADRA2A, GDF15-GFRAL) taranması.
**Kaynak raporlar:** [VA02-RAPOR](../07_ANALIZ/VA02-RAPOR.md) · [VA04-RAPOR](../07_ANALIZ/VA04-RAPOR.md) · [VA22-RAPOR](../07_ANALIZ/VA22-RAPOR.md) · [VA25B-RAPOR](../07_ANALIZ/VA25B-RAPOR.md) · [VA26-RAPOR](../07_ANALIZ/VA26-RAPOR.md) · [VA03E-RAPOR](../07_ANALIZ/VA03E-RAPOR.md) · [VA21-RAPOR](../07_ANALIZ/VA21-RAPOR.md) · [VA17-RAPOR §A](../07_ANALIZ/VA17-RAPOR.md)
**Durum:** taslak, akran değerlendirmesinden geçmemiş. Derleme doğrulaması sözdizimsel (brace/math-mode dengesi elle kontrol edildi) — ortamda LaTeX derleyicisi yok; ilk gerçek derlemede küçük düzeltmeler gerekebilir.

---

## 02 — Obesogen Temporality Test

**Dosya:** [obesogen-temporality-test.tex](obesogen-temporality-test.tex)
**Konu:** 13 obezojen kimyasalın (ftalatlar, BPA, parabenler, ağır metaller) 1999-2022 seküler eğilimi × obezite epidemisiyle zamanlama uyuşmazlığı; kurşun iç doğrulama çapası; MiBP tek istisna.
**Kaynak:** [VA21-RAPOR](../07_ANALIZ/VA21-RAPOR.md) (ham CSV: `va21_sekuler.csv`, `va21_kesitsel.csv` — 2026-09-25'te tekrar tam hassasiyetle doğrulandı)
**2026-09-25 genişletme:** Yöntem bölümü detaylandırıldı (ağırlık hiyerarşisi, P\_/KANONIK\_SERI değişken-bazlı kural, kreatinin formülü, LOD/√2 kuralı, regresyon denklemleri); Tablo 1'e %95 GA eklendi; tam 13-analitli kesitsel tablo (Tablo 2) eklendi. **Doğrulama iki gerçek hata buldu ve düzeltti:** (1) metin "13 analitten 12'si anlamlı azaldı" diyordu, ama benzofenon-3 kendi tablosunda p=0.92 (anlamsız) — doğrusu **11/13**; (2) kesitsel ilişki "8/13 anlamlı" değil **9/13** anlamlı (2 pozitif, 7 negatif yönde). Ayrıca ΣDEHP'nin "log-unit başına" ifadesi yanlıştı, doğrusu "BMI birimi (kg/m²) başına"ydı.
**Özgünlük notu (güçlendirildi):** Zota/Calafat/Woodruff 2014 (EHP, NHANES 2001-2010) zaten ftalat-özel seküler düşüşü ve MiBP/DiBP ikame artışını göstermiş — bu makalenin katkısı ilk gözlem değil; panelin genişliği (13 analit, fenol+paraben+metal dahil), dahili doğrulama çapası (kurşun, Wang ve ark. 2021 ile karşılaştırıldı) ve açık "sürücü olma" zamanlama testi çerçevesi. Jaskulak ve ark. 2025 (Ecotoxicol Environ Saf, 2014-2024 sistematik derleme) gerçek bir atıfla, alanın hâlâ kesitsel/gelişimsel-pencere odaklı olduğunu doğruluyor — artık "gayri resmi kontrol" değil, atıflı bir doğrulama.
**Durum:** taslak, akran değerlendirmesinden geçmemiş. Brace/math/cite-bibitem dengesi PowerShell ile tekrar doğrulandı (166/166 brace, 190 çift $, 7/7 begin-end, 9/9 atıf-bibitem eşleşmesi).

---

## 03 — A Silent Duplicate-Counting Risk in Pooled Continuous NHANES Analyses

**Dosya:** [nhanes-p-file-duplication.tex](nhanes-p-file-duplication.tex)
**Konu:** NHANES "2017-2018" ve "2017-March 2020" (P\_) dosyalarının birlikte havuzlanması, katılımcıların ~%8'ini sessizce çift sayıyor — çünkü P\_ dosyası 2017-2018 katılımcılarını, gizlilik amacıyla kasıtlı olarak yeniden atanmış (kesişimsiz) SEQN'lerle zaten içeriyor. Standart "SEQN benzersizliği" kontrolü bunu **yakalamaz**, çünkü kasıtlı yeniden-atama aralıkları kesişimsiz kılıyor. Kısa teknik not formatında; kendi VA-02f bulgumuzu (n=56.859→52.323 düzeltme, %8.0 mükerrer, yüzdelik-gradyan trendinde 0.094-0.103 BMI/10yıl sapma) genelleştirilmiş bir tanı/düzeltme önerisiyle sunuyor.
**Kaynak:** [VA02-RAPOR §3b](../07_ANALIZ/VA02-RAPOR.md), `va02f_mukerrer_kontrol.py` (2026-09-26'da yeniden çalıştırılıp `va02_bmi_dagilim.py`'ye kalıcı olarak taşındı — bkz. [INDEX §6h](../INDEX.md))
**Özgünlük notu:** CDC'nin kendi analitik rehberi ([overviewbrief.aspx?Cycle=2017-2020](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2017-2020)) SEQN'lerin "iki döngüyü ayırmayı önlemek için" kasıtlı değiştirildiğini belirtiyor — ama bunun çok-döngülü bir havuzlama işleminde sessiz çift sayıma yol açtığını **açıkça belirtmiyor**. Makale bu spesifik bağlantıyı (belgelenmiş bir gizlilik önleminin, öngörülemeyen bir veri-kalitesi sonucu) kurup niceliyor — WebSearch ile doğrulandı, 2026-09-26.
**Durum:** taslak, akran değerlendirmesinden geçmemiş. Brace/math/cite-bibitem dengesi doğrulandı (92/92 brace, 136 çift $, 7/7 begin-end, 3/3 atıf-bibitem eşleşmesi).

---

## 04 — Not the 1941 Package: Niacin Specificity Collapse

**Dosya:** [niacin-specificity-collapse.tex](niacin-specificity-collapse.tex)
**Konu:** H34/niasin hipotezinin dört parçalı yeniden testi: (1) 1909-2010 ERS arz verisi — niasin 2 kat arttı ama tiamin de eşit oranda arttı (özgül değil); (2) 2003-2023 NHANES modern pencere — niasin artık paketteki TEK ARTAN besin (tiamin/riboflavin/folik asit hepsi düşüyor) — ayrışma; (3) DR1IFF besin-kalemi kaynak izleme — modern artış tahılda değil, enerji içeceklerinde (9531x kodu, FDC API ile doğrulandı); (4) triptofan-düzeltmeli toplam niasin eşdeğeri — modern trend (zaten sınırda p=0.0499) düzeltme sonrası anlamlılığını kaybediyor (p=0.11-0.20).
**Kaynak:** [VA17-RAPOR §A (VA-17a)](../07_ANALIZ/VA17-RAPOR.md), [VA17-RAPOR §1-3 (VA-17b)](../07_ANALIZ/VA17-RAPOR.md), [VA17D-RAPOR](../07_ANALIZ/VA17D-RAPOR.md), [VA17E-RAPOR](../07_ANALIZ/VA17E-RAPOR.md)
**Özgünlük notu:** Bu aday daha önce ("1941 zenginleştirme paketi: niasin özgüllüğü") "Zhou 2010 ve sonraki NHANES B-vitamini çalışmaları örtüşüyor" gerekçesiyle elenmişti. VA-17d (enerji içeceği kaynağı) ve VA-17e (triptofan düzeltmesi) o elemeden SONRA üretildi — bu ikisi olmadan makale mevcut değildi. 2026-09-26'da tazelenmiş WebSearch: Zhou 2010'un kendi takip çalışması (BMC Public Health, arz verisiyle) niasin özgüllüğünü test ETMEMİŞ (tiamin/riboflavin ile birlikte korelasyon kuruyor, ayrım yapmıyor); hiçbir yayın NHANES DR1IFF besin-kalemi düzeyinde enerji içeceği kaynağını izlememiş; hiçbir yayın triptofan-düzeltmeli toplam niasin eşdeğeri ile seküler trend tekrarlamamış. Elemeye dayanak olan iddia bu üç spesifik adım için doğrulanmadı — makale şimdi yazılabilir.
**Durum:** taslak, akran değerlendirmesinden geçmemiş. Brace/math/cite-bibitem dengesi doğrulandı (107/107 brace, 144 çift $, 11/11 begin-end, 3/3 atıf-bibitem eşleşmesi). Zhou 2010'un gerçek atıf bilgisi (yazar sırası, sayfa aralığı) ilk taslakta yanlıştı, WebSearch ile düzeltildi — ayrıca orijinal hipotezin **çocuklarla ilgili** olduğu, bu makalenin §3.2-3.4'ünün **yetişkin** NHANES verisiyle test ettiği açıkça sınırlama olarak belirtildi.

## 05 — Büyük Sentez: Toward an Integrated Model of Obesity Set-Point Drift

> **⛔ 2026-10-03 REVİZYONU — Eksen 2'nin osmotik yarısı geri çekildi, başlık değişti** (bkz. [DUZELTME-2026-10-03](../07_ANALIZ/DUZELTME-2026-10-03.md), [VA-25c](../07_ANALIZ/VA25C-RAPOR.md)). Kullanıcının paylaştığı harici bir ajan analizinin (null) tetiklediği uzlaştırma üç şey buldu: (1) NHANES osmolalitesi **hesaplanmış**, ölçülmüş değil; (2) VA-25 ve VA-23'te 2017-18 katılımcıları **çift sayılmıştı**; (3) osmolalite→BMI ilişkisi DXA alt örnekleminde, tek döngülerde ve diyet-sodyumu ayarında (p=0.078) **dayanmıyor**. Değişenler: **başlık** ("Vasopressin/Osmotic Axis" → "Skeletal Mechanosensory Axis ... with Explicit Non-Confirmations Including Plasma Osmolality as an Adiposity Exposure"); özet; Yöntem (hesaplanmış değişken + çift sayım notu); Tablo 2 (osmolalite satırı "geri çekildi", KMY eğimi **−%1.93/−%1.72**); §3.3'e geri çekme gerekçesi ve düzeltilmiş Bolhuis paragrafı (önceki p=0.019 → **p=0.078**); §4.1, §4.2, Sınırlamalar 7-8, ürik asit köprüsü "geçici" olarak işaretlendi; Sonuç; revizyon teşekkürü + harici analiz kaynağı. Yapısal denge: 156/156 brace, 268 çift $, 7/7 begin-end, 17/17 atıf-bibitem. (Aynı gün ek düzeltme: harici analizin "exactly reproduces" ifadesi "closely reproduces" yapıldı — 4 terimden yalnızca biri raporlanan hassasiyette aynıydı, diğer üçü null/aynı işaretli/≤0.2 SE farklı.) **Başlık değişikliği yazarın kararıdır — eski başlık bu satırda kayıtlı, istenirse geri alınabilir:** "...Population Evidence for a Vasopressin/Osmotic Axis Alongside a Reductive-Stress Axis, with Explicit Non-Confirmations".

**Dosya:** [two-axis-synthesis.tex](two-axis-synthesis.tex)
**Konu:** Kullanıcının reductive-stress preprintini (Axis 1) ve bu projenin osmolalite/vazopressin+gravitostat bulgularını (Axis 2) tek bir dürüst çerçevede birleştiren merkezi sentez makalesi. **Yazılmadan önce**, sentezin omurgasını oluşturan 5 analiz eGFR (CKD-EPI 2021) ile yeniden test edildi (2026-09-26, bkz. [INDEX §6i](../INDEX.md)): osmolalite→BMI ve sodyum→kemik yoğunluğu (gravitostat) **hayatta kaldı** (küçüldü ama p<0.0001 kaldı); osmolalite→GGT (redüktif stres köprüsü) **yön olarak zaten yanlış çıktı** (negatif); sodyum→insülin (SWELL1) **null kaldı**. Makale bu ikisini açıkça "desteklenmedi" olarak raporluyor, pillar olarak KULLANMIYOR.
**Kaynak:** [VA02](../07_ANALIZ/VA02-RAPOR.md)/[VA04](../07_ANALIZ/VA04-RAPOR.md)/[VA22](../07_ANALIZ/VA22-RAPOR.md) (dilation), [VA03](../07_ANALIZ/VA03-RAPOR.md)/[VA03E](../07_ANALIZ/VA03E-RAPOR.md) (HbA1c), [VA25](../07_ANALIZ/VA25-RAPOR.md)/[VA23](../07_ANALIZ/VA23-RAPOR.md)/[VA27](../07_ANALIZ/VA27-RAPOR.md) (eGFR-kontrollü pillar'lar), [VA26-OSM](../07_ANALIZ/VA26-OSM-RAPOR.md)/[VA29](../07_ANALIZ/VA29-RAPOR.md) (desteklenmeyen bağlantılar), [VA20A](../07_ANALIZ/VA20A-RAPOR.md) (tiroid elendi), [VA26](../07_ANALIZ/VA26-RAPOR.md)/[VA25B](../07_ANALIZ/VA25B-RAPOR.md)/[VA26C](../07_ANALIZ/VA26C-RAPOR.md) (genetik/GTEx yakınsama), [VA17C](../07_ANALIZ/VA17C-RAPOR.md) (ATLAS RKÇ), [VA26B](../07_ANALIZ/VA26B-RAPOR.md) (ürik asit, zayıf GGT-yerine-köprü kanıtı, 2026-09-28 eklendi), + Makale 02 ve 04'ün kendi sonuçları (obezojen ve niasin Z1 başarısızlıkları)
**Özgünlük notu:** Bu bir sentez makalesidir — her bir bileşen bulgu zaten kendi makalesinde/raporunda ayrı ayrı doğrulanmıştı; katkısı bunları **tek bir dürüst iki-eksen çerçevede**, hangi bağlantıların hayatta kaldığını hangilerinin kalmadığını açıkça ayırarak bir araya getirmektir.
**Durum:** taslak, akran değerlendirmesinden geçmemiş. **2026-09-28'de iki turda güncellendi (bkz. [INDEX §6ze, §6zf](../INDEX.md)):** (1) osmolalite→BMI pillar'ı, Bolhuis 2016'nın (insan RKÇ) tat/palatabilite karıştırıcısına karşı da test edildi ve zayıflayarak hayatta kaldı (β 0.042→0.031, p=0.019); (2) VA-26B'nin ürik asit bulgusu (zayıf, eGFR-kontrollü, doğru yönde) GGT'nin yerini alacak bir köprü kanıtı olarak §4.4'e eklendi; (3) Johnson ve ark.'ın "fructose survival hypothesis"i ve AVPR1B insan genetiği (Enhörning 2016) §4.2'ye kaynak olarak eklendi; (4) **kollajen VI/endotrofin için ilk kez insan genetik kanıtı (Yoshiji ve ark., Nat Genet 2025, proteom-genişliğinde MR) bulundu ve §3.5/§4.4/Sınırlamalar'a eklendi — ama yön ters**: bu kanıt BMI'ın endotrofini artırdığını gösteriyor, farenin kendi mekanizmasının (endotrofin/kollajen VI → kısıtlı yağ dokusu genişleyebilirliği → obezite) gerektirdiği yönü değil; makale bu farkı açıkça belirtiyor, "boşluk kapandı" demiyor, "daraldı" diyor. Brace/math/cite-bibitem dengesi yeniden doğrulandı (140/140 brace, 198 çift $, 7/7 begin-end, 16/16 atıf-bibitem eşleşmesi).

## 06 — Cross-National Divergence in Food Emulsifiers and the Transatlantic Obesity Gap

**Dosya:** [emulsifier-gradient-area-postrema.tex](emulsifier-gradient-area-postrema.tex)
**Konu:** Open Food Facts veri tabanında >3.2 milyon gıda ürününde hedef emülgatör prevalansı (Polisorbat 80, CMC, mono/digliseritler) × NCD-RisC obezite oranları. 5 Batı ülkesinde $r = +0.9048$ ($p = 0.0347$); ABD'de Polisorbat 80 Fransa'ya göre 52 kat, İspanya'ya göre 67 kat daha yaygın. NHANES 2003–2023 ($n = 81.979$) lif yoğunluğu analizi: $\beta = -0.1406$ kg/m$^2$ ($p < 10^{-15}$), non-lineer eşik/plato savunması ($Q_1$ $27.72$ vs $Q_2$--$Q_5$ $26.84$--$27.02$ BMI). Seküler lif trendi $+5.82\%$/10yıl artış göstererek lif düşüşü hipotezini dışlıyor; mekanizma kan-beyin bariyeri olmayan Area Postrema / DVC tokluk sensörünün sızıntı kaynaklı gliozisi olarak çerçeveleniyor.
**Kaynak:** [VA39-RAPOR](../07_ANALIZ/VA39-RAPOR.md), [tur-27-tamir-protokolu.md](../02_LITERATUR/kayitlar/tur-27-tamir-protokolu.md)
**Özgünlük notu:** Open Food Facts emülgatör verilerini Fransa kohortu (NutriNet-Santé) içinde kullanan çalışmalar (Sellem 2023) mevcuttur; ancak ABD ve Avrupa arasındaki ürün-düzeyi emülgatör uçurumunu NCD-RisC obezite prevalansıyla doğrudan eşleştiren ve NHANES lif eşik korumasıyla birleştiren ilk uluslararası analizdir.
**Durum:** taslak, akran değerlendirmesinden geçmemiş. PowerShell sözdizimsel doğrulamasından tam geçti (243/243 brace, 332 çift $, 22/22 begin-end, 18/18 atıf-bibitem tam eşleşmesi). Barkholt 2019 (diyet bileşimi vs kalori kısıtlaması gliozis çözünmesi), Waise 2015 (1 günlük HFD nodoz/hipotalamus yangısı), Wilding 2022 (STEP-1 GLP-1 bırakılma aşımı), Desai 2016 (lif yoksunluğunda mukus hasadı), Hall 2016 (izokalorik ketojenik FFM kaybı) ve Dulloo 1997 (kollateral yağlanma aşımı) entegre edildi.

---

## 07 — Exercise Intensity as a Selective Gate for Adiposity, Hepatic Steatosis, and Lean Mass Preservation: Resolving the Moderate-Activity Inefficiency Paradox in NHANES

**Dosya:** [exercise-intensity-gate-nhanes.tex](exercise-intensity-gate-nhanes.tex)
**Konu:** Serbest yaşayan yetişkinlerde (NHANES 1999–2018) orta yoğunluklu egzersiz (yürüyüş) ile yüksek yoğunluklu egzersiz (VPA) arasındaki anatomik ve biyokimyasal ayrışma. Tüm-vücut DXA taramalarında ($n = 10.895$), orta yoğunluklu yürüyüşün vücut yağ yüzdesi ($\beta = -0.122\%, p = 0.118$) ve yağsız kütle indeksi (FFMI: $\beta = +0.039, p = 0.071$) üzerinde **tamamen etkisiz (NULL)** kalması; buna karşılık VPA'nın DXA yağını $-\%1.394$ ($p = 4.20 \times 10^{-58}$) düşürmesi ve $+0.385\text{ kg/m}^2$ kas kütlesi kazandırması ($p = 3.55 \times 10^{-58}$). Bel çevresinde $11.5\times$ ($-1.628\text{ cm}$ vs $-0.141\text{ cm}$), Bedogni Yağlı Karaciğer İndeksinde (FLI, $n = 35.612$) $3.4\times$ ($-10.10$ vs $-2.97$ puan) ve HOMA-IR'da ($n = 17.654$) $2.6\times$ daha güçlü etki. Beslenme matriksi ile etkileşim: Şeker/Lif oranının bağımsız sistemik enflamasyon (hs-CRP: $\beta = +0.00201, p < 10^{-10}$) ve dislipidemi (TG/HDL: $p = 0.0002$) üretmesi; Dulloo aşımına karşı Protein Kalkanı etkileşimi ($\beta = +0.000204, p = 0.0465$, yüksek proteinle $+0.28\text{ kg/m}^2$ kas koruması); dengesiz ketojenik kısıtlamada tübüler URAT1 yarışmasıyla ürik asit retansiyonu ($5.99$ vs $5.30\text{ mg/dL}, p < 10^{-21}$) ve GGT sıçraması ($+39.7\%, p < 10^{-10}$).
**Kaynak:** [VA40-RAPOR](../07_ANALIZ/VA40-RAPOR.md), [VA41-RAPOR](../07_ANALIZ/VA41-RAPOR.md), [VA42-RAPOR](../07_ANALIZ/VA42-RAPOR.md), [G13](../04_GOZLEMLER/G13-yuksek-yogunluk-egzersiz-kilit.md), [G14](../04_GOZLEMLER/G14-diyet-yogunluk-etkilesim.md)
**Özgünlük notu:** NHANES egzersiz ve DXA verilerini inceleyen genel çalışmalar mevcuttur; ancak kalori alımı ve sosyoekonomik kovaryatlar kontrol edildiğinde orta yoğunluklu aktivitenin (yürüyüş) tüm-vücut DXA yağ ve kas kütlesinde kesin NULL kalmasını, VPA'nın 11.5 katlık bel ve 3.4 katlık Bedogni FLI üstünlüğünü ve Dulloo kollateral yağlanma protein kalkanı ile hücresel redüktif stres/glikojen eşiğini tek bir entegre biyolojik modelde açıklayan ilk makaledir.
**Durum:** taslak, akran değerlendirmesinden geçmemiş. Python sözdizimsel doğrulamasından tam geçti (306/306 brace, 326 çift $, 21/21 begin-end, 9/9 atıf-bibitem tam eşleşmesi). Pontzer 2016 (kısıtlı enerji harcaması), Church 2011 (mesleki aktivite eğilimleri), Hall 2016 (izokalorik ketojenik FFM kaybı), Dulloo 1997 (kollateral yağlanma aşımı), Bedogni 2006 (FLI), Barkholt 2019 (diyet gliozis çözünmesi), Chassaing 2015/2022 (emülgatör bariyer hasarı) ve Thaler 2012 (hipotalamik hasar) entegre edildi.

---

## Değerlendirilip elenen adaylar

| Aday başlık | Neden elendi |
|---|---|
| Sabit BMI'de HbA1c'nin bağımsız yükselişi | "Metabolically unhealthy obesity" literatürü kalabalık (Ç Corcoran ve benzeri seriler) |
| ~~1941 zenginleştirme paketi: niasin özgüllüğü~~ | ~~Zhou 2010 (BMC Public Health) ve sonraki NHANES B-vitamini çalışmaları örtüşüyor~~ → **2026-09-26'da eleme geri alındı, makale 04 olarak yazıldı** (bkz. yukarı) — VA-17d/VA-17e'nin eleme sonrası üretilmesi konuyu yeterince farklılaştırdı |
| Küresel BMI dispersiyonu × GDP/gıda arzı | Costa-Font/Subramanian ekolü (PLOS One 2014, 2017) zaten bu alanı işliyor |
| ADRA2A / GDF15-GFRAL aday genler | Långberg 2013 (ADRA2A) ve Karhunen 2021 MR (GDF15) zaten mevcut — makale 1'de düzeltildi |
| ~~Gravitostat–FGF21–GDF15 beyin sapı yakınsaması~~ | **2026-10-03'te Makale 06 içine entegre edildi** — Area Postrema circumventricular organ modeli, emülgatör bariyer hasarıyla birleştirildi |

## Sıradaki adaylar (yazılmadı, düşük öncelik)

| Aday başlık | Kaynak |
|---|---|
| Depozisyon kapısı ve depo kimliği (dış belge + GTEx doğrulaması) | [VA25B-RAPOR](../07_ANALIZ/VA25B-RAPOR.md), [dış belge](../02_LITERATUR/dis-belgeler/depot-identity-haritasi.md) — özgünlük kontrolü yapılmadı |

