# ÇALIŞMA KAYDI — Luo 2015, fruktoz vs glukoz beyin-ödül + iştah + WTP-karar (S01.9 fruktoz-matriks)

> Tur 283 (S01.9) Dalga-A/L1 kaydı · şablon: `99_SABLONLAR/calisma-kaydi.md` · kural: figürler + supplementler, asla abstract. Sayılar yalnızca Fig/Tab/Results-ölçümünden; abstract-direction alıntılanmaz. Supplement-PDF makine-okunamadı (PDF yasağı) → supplement-özel sayı uydurulmadı.

---

## KÜNYE

- **Başlık:** Differential effects of fructose versus glucose on brain and appetitive responses to food cues and decisions for food rewards
- **Yazarlar / yıl / dergi:** Luo S, Monterosso JR, Sarpelleh K, Page KA / 2015 / Proc Natl Acad Sci U S A 112(20):6509–6514
- **DOI / PMID:** DOI 10.1073/pnas.1503358112 / PMID 25941364 / PMCID PMC4443321
- **Europe PMC doğrulaması:** `TITLE:"Differential effects of fructose versus glucose on brain and appetitive responses"` sorgusu hitCount=1; `inEPMC:Y, inPMC:Y, hasPDF:Y, hasSuppl:Y, isOpenAccess:N`, `citedByCount:74` (sorgu-anı); fullTextIdList `["PMC4443321"]` (sorgu 2026-11-04 damgalı)
- **Tam metne erişildi mi:** evet (PMC tam metin HTML, 2026-11-04 doğrulandı; Fig 1–3 + Methods/Results okundu; PDF İNDİRİLMEDİ/açılmadı)
- **Supplement okundu mu:** hayır — Europe PMC `hasSuppl:Y`; PMC sayfası ek dosyayı listeler (`pnas.201503358SI.pdf`, 255.5KB: Tablo S1–S4 + Fig S1–S2 + detay). PDF-yasağı nedeniyle supplement-doğrudan-okuma yapılmadı; Tablo S1/S2/S3/S4'e atıflı sayılar bu kayda ALINMADI
- **Kayıt tarihi / kaydeden:** 2026-11-04 / Tur-283 Dalga-A (tek makale kaydı)

## SINIFLANDIRMA

- **D kodu:** D1 · **Gerekçe:** insan, randomize, çift-kör, sıra-random çapraz-geçişli kontrollü-challenge; maruziyet gözetimli içirim; sonlanımlar objektif-ölçüm (BOLD-fMRI cue-reaktivitesi + laboratuvar hormon/metabolit + teşvik-uyumlu karar-titrasyonu) + VAS iştah. Page-2013 kaydındaki emsal D1-çapraz-geçiş sınıflamasıyla tutarlı
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 75 g şeker / 300 mL su + vişne-aroması (tek içim, ~300 kcal) ; insanda ölçülen aralık = aynı (standart OGTT-yükü + şekerli-içecek aralığı) ; oran = ~1 kat (doz-dışı çıkarım yok)
- **İlgili katman(lar):** L2 (merkezi regülasyon: görsel-korteks + OFC/striatum cue-reaktivitesi), L3 (ödül/davranış: in-scanner açlık/yeme-isteği kompoziti + WTP-gecikmeli karar), L4 (periferik sinyaller: insülin/glukoz/fruktoz/laktat EAA; PYY/GLP-1/leptin/ghrelin null-EAA)
- **İlgili hipotez kartı/kartları:** S01.9 Ö2 (Page/Luo yönü: beyin-ödül + iştah + WTP ayrışması); G03 (fruktoz-geri-açma, aday-5 matriks rakibi); H03 (T272 izokalorik-null hattı — karşı-kutup)
- **Rakip model bağlantısı:** M-EBM (alım-baskısı okuması için fon) / M-CIM (insülin-merkezli okuma için fon) / M-UPF (matriks-kontrolden yoksun olduğu için matriks-lehine kullanılamaz — bu turun eksen-1 ayrıştırmasında kritik sınır)

## TASARIM

- **Model sistemi:** insan popülasyonu; sağlıklı, diyet-yapmayan genç yetişkin gönüllüler (USC; tarama + 75-g fruktoz-tolerans GI-elemesi sonrası)
- **n:** toplam **24** (14 kadın / 10 erkek); her şeker-koşulunda n=24 (çapraz-geçiş, denek-içi); su-kontrol alt-kümesi **n=18** (10 kadın / 8 erkek); **biyolojik replikat** 24 (su-karşılaştırmalarında 18) / teknik replikat yok
- **Süre:** akut-challenge × 2 ana-oturum (+ alt-kümede 3. su-oturumu); oturumlar-arası **2–30 gün**; her oturum sabahı 12-saat-gece-açlığı sonrası içim → 30. ve 60. dk kan + içim-sonrası fMRI (cue-blokları + karar-görevi)
- **Maruziyet / müdahale:** 75 g fruktoz VEYA 75 g glukoz, 300 mL su + vişne-aroması, oral tek içim; su-kontrolü: 300 mL su + vişne-aroması (n=18); 3T Siemens MAGNETOM Tim/Trio, BOLD-EPI (TR 2 s, TE 30 ms, 32 aksiyel kesit, 30° eğik, OFC-sinyal-odaklı) + T1-MPRAGE
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** her katılımcı kendi-kontrolü (çapraz-geçişin diğer kolu); içecek-tipi dışında matriks eşleşmiş (hacim/aroma aynı); oturumlar-arası diyet/fiziksel-aktivite 24-saat-recall + sabah-tartısı ile stabilite-kontrolü; kadınlar foliküler-fazda çalışıldı
- **Randomizasyon:** var (random-order, oturumlar ayrı-günler) · **Körleme:** çift-kör beyanlı (metinde "double-blinded, random-order"; uygulayıcı/analiz-körlüğü ayrıca ayrıştırılmamış) / analiz — (FSL FEAT v6.00 GLM; analiz-körlüğü ayrıca belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** makalede tek-birincil-sonlanım deklare EDİLMEDİ (üç-eksende hipotez: beyin-cue-reaktivitesi + iştah + gecikmeli-para-vs-acil-yemek kararı); K9 bayrağı aşağıda
- **Ölçüm yöntemi:** BOLD food-vs-nonfood kontrastı (12 blok × 4 foto, 4 s + 1 s bekleme, tekrar-yok; yüksek-kalorili-lezzetli yemek vs nötr-nonfood; blok-sonu 15-s VAS 1–10 açlık + yeme-isteği); karar-görevi: 10 bireyselleştirilmiş yemek × 6 sunum, 1-ay-gecikmeli-para titrasyonu (zayıf/güçlü-tercih %10/%20 veya %25/%50 ayar-kuralı; teşvik-uyumlu: rastgele-1-deneme gerçek-ödeme — yemek hemen / Visa-hediye-kartı 1-ay-sonra; 30-dk sabit-geri-ödeme-oturumu); kan: glukoz-oksidaz + laktat-oksidaz (YSI), fruktoz-kolorimetrik (Abnova), insülin/aktif-GLP-1/total-PYY/leptin/aktif-ghrelin Luminex-multipleks (Millipore); EAA trapezoid; istatistik: tekrarlı-ANOVA + lineer-kontrast + eşli-t (Bonferroni), lmer/glmer (R lme4), Spearman-korelasyon (tanımlayıcı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması) kayıt-no makalede BULUNAMADI (HTML'de arandı, yok) → ön-kayıt doğrulanamadı; tek-birincil-deklarasyonu YOK; sonlanım-kayması değerlendirilemez

### Tasarım kontrol listesi

Hayvan çalışması değil — bu bölüm uygulanamaz (sıçan-santral-fruktoz arka-planı yalnızca YAZAR İDDİASI'nda tutulur, sayısı alınmadı).
Hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

> Dağılım ölçüsü: EAA-farkları + içecek-hoşluğu-farkı + WTP-farkları "mean (±SE)" etiketli → SE; yaş/BMI "mean ±" SD/SE-etiketsiz → "belirtilmemiş" işaretlendi, çeviri yapılmadı. VAS-kompozit = açlık + yeme-isteği ortalaması. Bazal-hormon "fark YOK" değerleri + 60-dk-PYY + whole-brain-küme-detayları + ROI-yüzde-sinyal-mutlakları supplementtedir (Tablo S1/S2, Fig S2) → sayı uydurulmadı.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Katılımcılar: yaş (ana-kohort) | — | 21.6 (± 2, belirtilmemiş) yıl, aralık 16–25 | — | — | — | §Methods Participants |
| Katılımcılar: cinsiyet (ana-kohort) | 14 kadın / 10 erkek | — | — | — | — | §Methods Participants |
| Katılımcılar: BMI (ana-kohort) | — | 29.0 (± 7.4, belirtilmemiş) kg/m², aralık 19.6–45.4 | — | — | — | §Methods Participants |
| Katılımcılar: su-alt-kümesi | 10 kadın / 8 erkek; 21.9 (± 2) yıl, 19–25; BMI 28.5 (± 6.8), 21.6–40.0 | — | — | — | — | §Methods Protocol |
| Tarama-elemesi (GI-rahatsızlık) | — | 2 kişi 75-g-fruktoz-tolerans-sonrası dışlandı (şişkinlik/bulantı/ishal anketi 1-saat) | — | — | — | §Methods Protocol |
| İçecek-hoşluğu (n=18, 1–10) | — | fruktoz-glukoz farkı −0.389 (± 0.325 SE) | −0.389 | — | t(1,17)=−1.197; p=.248 (ns) | §Results Appetite p1 |
| Plazma glukoz EAA-farkı (glukoz-fruktoz) | — | 960.47 (± 172.17 SE) mg/dL (glukoz-yüksek) | 960.47 | — | **p<.001** | §Results Hormones + **Fig 1** (insülin-figürü; glukoz-eğrisi metinde) |
| Plazma insülin EAA-farkı (glukoz-fruktoz) | — | 1931.44 (± 421.16 SE) µU/mL (glukoz-yüksek) | 1931.44 | — | **p<.001** | §Results Hormones + **Fig 1** |
| Plazma fruktoz EAA-farkı (fruktoz-glukoz) | — | 104.00 (± 48.68 SE) mg/dL (fruktoz-yüksek) | 104.00 | — | **p<.05** | §Results Hormones |
| Plazma laktat EAA-farkı (fruktoz-glukoz) | — | 108.39 (± 38.83 SE) mg/dL (fruktoz-yüksek) | 108.39 | — | **p<.01** | §Results Hormones |
| Plazma PYY/GLP-1/leptin/ghrelin EAA | — | fruktoz-vs-glukoz fark YOK | — | — | ns (değer verilmemiş) | §Results Hormones (null; sayılar Tablo S1-supplementte) |
| Plazma PYY 60-dk nokta-karşılaştırma | — | fruktoz > glukoz (yön) | — | — | değer verilmemiş (Tablo S1-supplementte) | §Results Hormones (sayı ALINMADI) |
| Bazal (içim-öncesi) glukoz/fruktoz/insülin/GLP-1/PYY/leptin/ghrelin/laktat | — | koşullar-arası fark YOK | — | — | ns (değerler Tablo S1-supplementte) | §Results Hormones p1 (null; sayı ALINMADI) |
| Bazal VAS açlık/yeme-isteği (günler-arası) | — | fark YOK | — | — | ns (değer verilmemiş) | §Results Appetite p1 (null) |
| İn-scanner iştah-kompoziti, içecek-ana-etkisi (2×2 ANOVA) | — | fruktoz > glukoz | — | — | F(1,23)=5.851; **p=.024** | §Results Appetite + **Fig 2-sol** |
| İn-scanner iştah-kompoziti, koşul-ana-etkisi | — | yemek-görüntüsü > nonfood | — | — | F(1,23)=12.393; **p=.002** | §Results Appetite |
| İn-scanner iştah-kompoziti, içecek×koşul-etkileşimi | — | fruktozda yemek-nonfood-ayrışması-yönünde ama | — | — | F(1,23)=2.609; p=.12 (ns) | §Results Appetite |
| İştah-kompoziti vs su (n=18) | glukoz-vs-su: azalma | fruktoz-vs-su: azalma | — | — | glukoz t(1,17)=−3.198, p=.005; fruktoz t(1,17)=−2.203, p=.042 | §Results Appetite |
| Açlık + yeme-isteği ayrı-analizleri | — | kompozitle-benzer-patern (yön) | — | — | değerler Fig S1-supplementte (ALINMADI) | §Results Appetite (sayı ALINMADI) |
| Karar-görevi WTP-gecikmeli (fruktoz-glukoz, ana-model) | — | 1.45 (± 0.45 SE) dolar (fruktoz-yüksek) | 1.45 $ | — | Z=2.305; **p=.015** | §Results Decision + **Fig 2-sağ** |
| Karar-görevi WTP-gecikmeli (lojistik-karışık-model) | — | 1.23 (± 0.24 SE) dolar (fruktoz-yüksek) | 1.23 $ | — | Z=2.278; **p<.0227** | §Results Decision |
| Karar-görevi WTP vs su (n=18) | glukoz-vs-su: azalma (Z=−2.245, p=.025) | fruktoz-vs-su: fark YOK (Z=−0.346, p>.05) | — | — | yukarıda | §Results Decision |
| Whole-brain içecek×cue-etkileşimi | — | görsel-korteks: yemek-vs-nonfood-artışı fruktozda > glukozda | — | — | Z>2.3, küme-p<0.05-düzeltmeli | §Results Whole-brain + **Fig 3** |
| Whole-brain küme-detayı (boyut/MNI/z) | — | — | — | — | sayılar Tablo S2-supplementte (ALINMADI) | §Results Whole-brain (sayı ALINMADI) |
| ROI-ANOVA içecek×bölge (8 ROI) | — | — | — | — | F(7,161)=2.698; **p=.011** | §Results ROI |
| ROI-ANOVA bölge-ana-etkisi | — | — | — | — | F(7,161)=7.113; **p<.001** | §Results ROI |
| ROI sol-OFC (yemek-vs-nonfood, fruktoz-glukoz) | — | fruktoz > glukoz | — | — | t(1,23)=2.909; **p=.008** | §Results ROI (+ Fig S2-supplementte) |
| ROI sol-ventral-striatum | — | fruktoz > glukoz (marjinal) | — | — | t(1,23)=2.070; p=.050 | §Results ROI (+ Fig S2-supplementte) |
| ROI diğer 6 bölge (amigdala/hipokampus/ant-insula/mid-insula/prekuneus/postsantral) | — | benzer-şeker-farkı YOK (orta-insula + prekuneusta ters-yön, anlamsız) | — | — | ns (değer verilmemiş) | §Results ROI + Discussion (null) |
| Cinsiyet-etkisi (nörogörüntü/hormon/davranış) | — | gözlenmedi | — | — | değer verilmemiş | §Discussion |
| BMI-korelasyonu (nörogörüntü/davranış) | — | anlamlı-ilişki YOK (güç-düşük beyanlı) | — | — | değerler Tablo S4-supplementte (ALINMADI) | §Results Correlation + §Discussion |

- **Dağılım ölçüsü:** ana-metin EAA/iştah-dışı/WTP-farkları SE-etiketli (yukarıda); yaş/BMI ± etiketsiz → çeviri YOK; fMRI eşik-değerleri Z/küme-p (yukarıda)
- **Baz değer (mutlak ölçek) (K8):** içecek-hoşluğu mutlakları YOK (yalnızca fark); VAS bazal-mutlakları YOK (yalnızca günler-arası-null + kompozit-etkiler); hormon/metabolit bazal-mutlakları Tablo S1-supplementte (ALINMADI); insülin-zaman-eğrisi mutlakları Fig 1-grafiğinde (nokta-değerleri metinde YOK, grafikten okuma yapılmadı)
- **Doz–yanıt (K4):** doz seviyesi 1 (75 g tek-bolus) → eğri YOK
- **Zaman seyri:** kan 0/30/60-dk; fMRI içim-sonrası tek-pencere (blok-tasarım cue + karar); etki-günü/saati YOK (akut)
- **Etki büyüklüğü (standardize):** yazar hesaplamaz; güç-hesabı raporlanmamış
- **Dropout / kayıp veri:** taramada 2/26 elendi (GI); ana 24/24 iki-şeker-oturumunu tamamladı; su-oturumu 18/24 (alt-küme, eksik-veri-ele-alınışı ITT/per-protocol belirtilmemiş); titrasyonda çapraz-noktası-olmayan öğeler dışlandı (oran verilmemiş)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 insülin-eğri-şekli (nokta-değerleri metinde YOK); Fig 2-sol kompozit-dağılım-noktaları + Fig 2-sağ WTP-dağılım-noktaları (bireysel-nokta değerleri YOK, yalnızca grup-ortalaması + fark-istatistiği); Fig 3 kesit-haritası (küme-koordinatları Tablo S2-supplementte); Fig S1 (açlık/istek-ayrı) + Fig S2 (8-ROI-sinyal) + Tablo S3 (ROI-pik-voxel) + Tablo S4 (korelasyon) supplementte (ALINMADI)
- **Supplement:** hasSuppl:Y doğrulandı; içerik PMC sayfasında listeli; PDF-yasağı nedeniyle AÇILMADI; supplement-özel hiçbir sayı bu kayda yazılmadı

## DAĞILIM HÜKMÜ (S01.9 — bu kaydın kilit cümlesi)

- **dağılım raporlanmadı.** Bireysel kompozit-iştah-Δ, bireysel WTP-Δ veya bireysel ROI-sinyal-Δ waterfall/saçılım-dağılımı makalede YOKTUR (Fig 2'deki bireysel-nokta-bulutlarının sayısal-değerleri YOKTUR, yalnızca grup-ortalaması + fark-istatistiği vardır).
- Grup-düzeyi fark-istatistikleri vardır (yukarıda); bireysel heterojenite (unimodal-null mu, zıt-yönlü kuyruklar mı) bu veriden ÇIKARILAMAZ.
- Sonuç: S01.9 Ö2 (izole-fruktoz beyin/istek/WTP-ayrışması) bu makaleyle ORTALAMA-düzeyde desteklenir, BİREYSEL-düzeyde NE doğrulanır NE çürütülür — bireysel-dağılım **veri açığı** olarak işlenir (K12f: "null" değil "veri açığı" yazılır).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** (a) Aynı-kalorili 75-g izole-şeker challenge'da EAA-insülin/glukoz glukozda daha yüksek (insülin-EAA-farkı 1931.44 ± 421.16, p<.001, Fig 1; n=24 çapraz-geçiş). (b) İn-scanner iştah-kompoziti ORTALAMADA fruktozda daha yüksek (içecek-ana-etkisi F(1,23)=5.851, p=.024; etkileşim ns p=.12). (c) Teşvik-uyumlu WTP-gecikmeli ORTALAMADA fruktozda daha yüksek (1.45 ± 0.45 $, Z=2.305, p=.015, Fig 2-sağ; lojistik-modelde 1.23 ± 0.24 $, p<.0227); suya-karşı glukoz WTP'yi düşürür (p=.025), fruktoz düşürmez (ns) → fruktoz-glukoz-farkı tokluk-azalması + ödül-değeri-artışı bileşimi olarak okunabilir. (d) Whole-brain içecek×cue-etkileşimi YALNIZCA görsel-kortekste (Z>2.3, küme-p<0.05-düzeltmeli, Fig 3). (e) 8-ROI içecek×bölge-etkileşimi anlamlı (p=.011), sürükleyici sol-OFC (p=.008) + marjinal sol-ventral-striatum (p=.050); diğer 6 ROI null. (f) EAA-PYY/GLP-1/leptin/ghrelin null (60-dk-PYY-nokta-yönü hariç, sayısı supplementte).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) "Fruktoz fazla yedirir / kilo aldırır" GÖSTERMEDİ — alım (intake) ölçülmedi (yalnızca VAS + laboratuvar-WTP); wanting+intake-birlikteliği YOK (T281 dersi). (ii) Hipotalamik-CBF-ayrışması GÖSTERMEDİ — Page-2013'ün birincil-ROI'si bu çalışmada cue-kontrastında anlamlı-hipotalamus-bulmadı (Discussion'da tutarsızlık-kabulü var). (iii) GLP-1-altı etkileşim GÖSTERMEDİ — ilaç YOK, NCT03500484-terminated boşluğu kapatmaz; ilaç-altı-matrikse taşınamaz. (iv) Matriks-kontrollü DEĞİL — izole-sıvı-şeker vs izole-sıvı-şeker; G03 aday-5 matriks-rakibi bu makaleyle test EDİLEMEZ (matriks-sütunu boş). (v) Bireysel-dağılım GÖSTERMEDİ — yukarıdaki DAĞILIM HÜKMÜ.
- **Nedensellik etiketi (K6):** KORELE (beyin/WTP-sonlanımı için) + KATKILI (hormon-EAA için) · **Gerekçe:** randomize çift-kör çapraz-geçiş nedensel-karşılaştırma sağlar, fakat BOLD dolaylı-göstergedir + n-küçük (24/18) + ROI-seçimi meta-analize-bağımlı + ön-kayıt yok + tek-bolus/tek-pencere + alım yok
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (akut-challenge; obezite→beyin-yanıt yönü test edilmedi; BMI-aralığı geniş 19.6–45.4 ama BMI-ilişkisi güçsüz-null)
- **İnsana çeviri mesafesi:** doz E1 (75 g), tür mesafesi YOK (insan), bağlam-mesafesi VAR: 12-saat-açlığı + laboratuvar-içimi + sıvı-izole-şeker ≠ serbest-yaşam matriksli-gıda; GLP-1-ilaç-bağlamı YOK; genç-dar-yaş (16–25) + sağ-el + sigara-içmeyen + diyetsiz-örneklem; küçük-n nörogörüntüleme (n=24/18)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "fruktoz-vs-glukoz daha-küçük insülin-artışı + görsel-korteks ve sol-OFC'de daha-büyük yemek-cue-reaktivitesi + daha-büyük açlık/yeme-isteği + uzun-vadeli-parasal-ödülden daha-büyük vazgeçme (WTP) üretir; fruktoz dikkat/ödül-bölgelerini aktive eder ve beslenme-davranışını teşvik edebilir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** insülin-EAA + iştah-ana-etkisi + WTP-farkı + görsel-korteks + OFC + striatum-marjinali veriyle uyumlu; "beslenmeyi teşvik" alım-ölçümü-olmadan KÖPRÜDÜR (yazar da model-olarak çerçeveler); insülin-mekanizması KORELASYONEL-tartışmadır (bu çalışmada insülin-beyin-korelasyonu test EDİLMEDİ — Page-2013 Fig 4'teki korelasyon bu makalede YOK); tatlılık-hoşluk-farkı dışlandı (p=.248); hipotalamus-null'u yazar-tartışmasında açıkça kabul edilir.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** n=24 (su-karşılaştırmaları n=18; nörogörüntüleme-küçük); tek-bolus, tek-fMRI-penceresi; alım-ölçümü YOK; VAS bazal-mutlakları YOK; kayıt-no YOK (K9 değerlendirilemez; tek-birincil-deklarasyonu YOK); analiz-körlüğü belirtilmemiş; 8-ROI meta-analiz-seçimi + 3-bölge kesit-kapsama-dışı (fusiform/oksipital/lingual); titrasyonda çapraz-noktası-olmayan-öğe-dışlama-oranı verilmemiş; su-oturumu alt-kümede (seçim-mekanizması belirtilmemiş); fruktoz-malabsorpsiyon-elemesi (2-dışlama) genellenebilirliği daraltır
- **İstatistik sorunları:** ROI-katmanında 8-bölge-eşli-t (OFC p=.008 + striatum p=.050-marjinal) için bölümler-arası çoklu-test-düzeltmesi ayrıca raporlanmadı (ANOVA-etkileşimi p=.011 var); hormon-EAA Bonferroni-düzeltmeli (güçlü-yan) ama beyin + davranış + hormon katmanları-arası çoklu-test-kontrolü YOK; alt-grup (cinsiyet/BMI) güçsüz (yazar-beyanlı); Fig 2-bireysel-noktalarının sayısal-değerleri YOK
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Doris Duke Charitable Foundation 2012068 + American Heart Association + SC-CTSI UL1TR000130; çıkar-çatışması-yok beyanlı
- **Tekrarlanabilirlik (K10):** bu doz+sürede bağımsız-fMRI-tekrarı bu kayda GİRMEDİ (Page-2013 tamamlayıcı-öncül olarak BAĞLANTILAR'da; bu kayıt tekrar-iddiası YAZMAZ)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — ana-oturum Stage 3'te işlenir; bu kayda numara yazılmaz) → aday: S01.9-Ö2 yönü (görsel-korteks + sol-OFC + iştah-kompoziti + WTP-gecikmeli ORTALAMA-ayrışması, Fig 2/Fig 3/ROI)
- **Bu çalışmanın zayıflattığı iddia(lar):** "izole-fruktoz tokluk-hormon-EAA'sını (PYY/GLP-1/leptin/ghrelin) glukozdan-farklı düşürür" EAA-iddiası zayıflar (dördü de ns); "hipotalamus-cue-ayrışması" beklentisi zayıflar (bu çalışmada hipotalamik-cue-bulgu YOK); "beyin-ayrışması = alım-ayrışması" köprüsü kurulamaz (alım YOK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Page 2013 JAMA (tolerans-öncülü; kaydı mevcut); Stanhope 2009 JCI (uzun-süreli fruktoz-vs-glukoz-içecek) + Teff 2004/2009 (ghrelin/leptin-kökeni) — ana-metin referanslarından, S01.9'a uygunluk ana-oturumca değerlendirilir
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı Stage 3'te numaralanır) → "izole-fruktoz vs matriksli-fruktoz (ED-eşleşmiş, sıvı-vs-katı) cue-reaktivite + wanting-Δ-dağılımı + intake-birlikteliği; GLP-1-altı fruktoz-challenge (NCT03500484-terminated sonrası boşluk); insülin-beyin-korelasyon-köprüsü (Luo'da test-edilmedi)"
