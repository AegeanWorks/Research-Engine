# VA-173 cozum3 — güncel-pestisit (glyphosate / neonicotinoid) idrar/serum-serisi + prospektif-obezite-kohortu avı

> T400 işçi kaydı (tek-görev avı) · VA-173 güncel-pestisit kolu · Europe PMC + web · **2026-11-06 damgalı**
> Şablon: `99_SABLONLAR/calisma-kaydi.md` · figures+supplements only → tam metin/Fig açılmadı → **D4/E3 tavanı**, abstract-hüküm YOK
> ledger / Z-skor / sentez / chunk / INDEX / peer / trap işlem YOK (görev yasağı).

---

## KÜNYE

- **Başlık:** VA-173 cozum3 güncel-pestisit avı — glyphosate/neonicotinoid idrar-serum serisi + prospektif-obezite kohortu (Europe PMC + web, 2026-11-06)
- **Tarama tarihi / kaydeden:** 2026-11-06 / T400 VA-173-cozum3
- **Kapsam:** YALNIZCA av-kaydı. (i) güncel-pestisit idrar/serum zaman-serisi VAR mı; (ii) güncel-pestisit × prospektif-BMI/adipozite kohortu VAR mı. Ortak-seri (aynı popülasyonda pestisit-serisi × obezite joint-modeli) arandı.
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (+ seçili PMID'de `core`) başlık/özet düzeyi; Fig/Tab açılmadı → bu kayıt **taslak-av**, iddia üretmez
- **Supplement okundu mu:** hayır
- **Web kanalı:** denendi 2026-11-06 (3 sorgu: NHANES-glyphosate-trend; glyphosate-prospektif-obezite; ESPINA-longitudinal) → sağlayıcı kotası tükendi (`402 Exa free allowance exhausted`) → web-tamamlayıcı **yapılamadı**, başarısızlık kayıtlı. Av Europe PMC-birincildir.
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA

- **Tür:** Literatür av-kaydı (idrar/serum-serisi + prospektif-kohort taraması; birincil veri üretmez).
- **D kodu:** D4 (tarama/av-kaydı; Fig/Tab düzeyinde kilo-sayısı çıkarılmadı; K12f tavanı)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = ___ (çıkarılmadı) ; insanda ölçülen aralık = ___ (çıkarılmadı) ; oran = kurulamadı — maruziyet = arama-izi; Fig-düzeyi yön/büyüklük bu kayıtta yok
- **İlgili katman(lar):** L1 (insan kohort-avı) / L2 (idrar/serum biyomonitoring-serisi)
- **İlgili hipotez kartı:** VA-173 (güncel-pestisit kolu; legacy-POP omurgası yeniden okunmadı, yalnızca bağ)
- **Rakip model bağlantısı:** yok (av-kaydı)

## TASARIM

- **Model sistemi:** Literatür avı; güncel-pestisit (glyphosate/AMPA + neonicotinoid kuşağı: imidacloprid, clothianidin, thiamethoxam, acetamiprid, dinotefuran, thiacloprid) × (a) idrar/serum zaman-serisi, (b) prospektif BMI/adipozite kohortu.
- **n:** Tarama-n = aşağıda her sorguda `hitCount`; Fig/Tab düzeyine inen = 0 (kural gereği açılmadı).
- **Süre / dönem:** Sorguda tarih filtresi yok; aday dönemler 2015–2026 (aşağıda iz).
- **Maruziyet / müdahale:** yok (gözlemsel av).
- **Kontrol grubu:** yok. **Randomizasyon / körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** (S1) ≥2-noktalı insan idrar/serum güncel-pestisit serisi (dönem + n + matriks + yöntem dörtlüsü) + (S2) aynı-popülasyonda pestisit-serisi × adipozite joint-analizi + (S3) güncel-pestisit × prospektif-BMI/adipozite kohortu (maruziyet-penceresi + sonlanım + izlem-süresi üçlüsü).
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + ilk-25 başlık/özet taraması; adaylarda PMID `EXT_ID` tekil-doğrulama + `PUB_TYPE:"Retraction"` taraması; Fig/Tab dörtlü-kontrolü YAPILMADI (D4/E3 tavanı).
- **Kayıt no / protokol uyumu:** VA-173 cozum3; **omurga kilidi:** legacy-POP H-kartı/iddia omurgası yeniden okunmadı; ledger/Z/sentez/INDEX'e dokunulmadı.
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan idrar-trendleri ile ayrı-yayınlanan pestisit×obezite kesitsel asosiasyonlarının yan-yana-konması eklemli-analiz DEĞİLDİR. Kesitsel-sinyal prospektif-kanıt DEĞİLDIR (kesitsel≠prospektif).

### Av-sorguları (verbatim, tekrar-üretilebilir)

- **Q1 (glyphosate-adipozite):** `(glyphosate) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity)` → **`hitCount=1052`** (`resultType=lite`, `pageSize=25`, ilk-25 tarandı). URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(glyphosate)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)&format=json&pageSize=25&resultType=lite`
- **Q2 (neonic-adipozite):** `(neonicotinoid OR imidacloprid OR clothianidin) AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity)` → **`hitCount=846`** (ilk-25 tarandı). URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(neonicotinoid%20OR%20imidacloprid%20OR%20clothianidin)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)&format=json&pageSize=25&resultType=lite`
- **Q3 (güncel-pestisit biyomonitoring):** `(glyphosate OR neonicotinoid) AND TITLE_ABS:(trend OR biomonitoring OR NHANES OR serum OR urine)` → **`hitCount=1416`** (ilk-25 tarandı). URL: yukarıdaki kalıpla `query=(glyphosate%20OR%20neonicotinoid)%20AND%20TITLE_ABS:(trend%20OR%20biomonitoring%20OR%20NHANES%20OR%20serum%20OR%20urine)`
- **Q4 (prospektif-kohort çekirdeği):** `(glyphosate OR neonicotinoid OR imidacloprid OR chlorpyrifos) AND TITLE_ABS:(prospective OR cohort OR longitudinal) AND TITLE_ABS:(BMI OR obesity OR adiposity OR overweight)` → **`hitCount=50`** (ilk-25 tarandı). URL: yukarıdaki kalıpla üçlü-TITLE_ABS.
- **Q5 (glyphosate idrar/NHANES):** `(glyphosate OR AMPA) AND TITLE_ABS:(NHANES OR biomonitoring OR urine OR trend)` → **`hitCount=1093`** (ilk-25 tarandı).
- **Q6 (neonic idrar/NHANES/kohort):** `(neonicotinoid OR imidacloprid) AND TITLE_ABS:(NHANES OR biomonitoring OR urine OR trend OR cohort)` → **`hitCount=625`** (ilk-25 tarandı).
- **Q7 (glyphosate temporal-gürültü kontrolü):** `(glyphosate) AND TITLE_ABS:(temporal OR time trend OR ESB OR HBM4EU OR GerES)` → **`hitCount=2565`** (çevre/toksikoloji gürültülü; insan idrar-serisi adayı ilk-25'te yok — ekoloji/preparat ağırlıklı).
- **PMID doğrulama (tekil `EXT_ID`, core/lite):** 41441279 ✓ / 40701380 ✓ / 42262496 ✓ / 41846904 ✓ / 39793286 ✓ / 38346638 ✓ / 37229902 ✓ (her biri `hitCount=1` döndü; `pubType` içinde retraction/geri-çekme işareti yok).
- **Retraction-iz:** `EXT_ID:41441279 OR EXT_ID:40701380 OR EXT_ID:42262496 OR EXT_ID:41846904 OR EXT_ID:39793286 OR EXT_ID:38346638 AND PUB_TYPE:"Retraction"` → **`hitCount=0`**. Seçili kayıtlarda geri-çekilme notu arandı, bulunamadı.
- **Limit:** Başlık/özet düzeyi; tam-metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1). Web-tamamlayıcı kota-nedeniyle eksik (yukarıda kayıtlı).

## VERİ ⟵ *yalnızca Fig/Tab sayıları; özet sayıları tabloya girmez (K1)*

| Aday | Fig/Tab VA-173-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| Zhang 2025 Sheyang prospektif idrar-serisi — PMID 41441279, *Toxics* 13:1058, n=643 (7/10/14y, 12 NNI + 6 metabolit, UPLC-HRMS, linear-mixed) | **yok — çıkarılmadı** (seri-VAR/sonlanım-YOK Fig-adayı; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Deng 2026 Guangzhou 2018–2024 idrar-neonic trendi — PMID 42262496, *Environ Sci Technol* 60:17136-17146, n=3077 tekrarlı-kesitsel | **yok — çıkarılmadı** (trend-VAR/joint-YOK Fig-adayı; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Elliott 2025 ESPINA glyphosate×BMI/yağ — PMID 40701380, *Environ Res* 285:122378, n=507 ergen, kesitsel-concurrent | **yok — çıkarılmadı** (aleyhte-iz adayı; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Ou 2026 Guangxi idrar-neonic×obezite — PMID 41846904, *Diabetes Metab Syndr Obes* 19, n=862 (35–74y), kesitsel | **yok — çıkarılmadı** (kesitsel; prospektif değil; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Su 2025 NHANES 2015–2016 neonic×obezite — PMID 39793286, *Ecotoxicol Environ Saf* 289, çocuk/ergen, kesitsel-karışık | **yok — çıkarılmadı** (kesitsel; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Wu 2024 Çin-ergen idrar-neonic×obezite — PMID 38346638, *Environ Pollut* 345, n=524 idrar, kesitsel-karışık | **yok — çıkarılmadı** (kesitsel; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Lu 2023 Laizhou Wan 7y idrar-neonic×adipozite — PMID 37229902, *Int J Hyg Environ Health* 251, n=380, kohort-takibi ama analiz kesitsel | **yok — çıkarılmadı** (üçlü-taşımaz; Fig açılmadı) | — | Europe PMC lite 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Parajuli 2025 ESPINA 2016+2022 idrar-pestisit veri-makalesi — PMID 40777557, *Data Brief* 61, longitudinal veri-altyapısı | **yok — çıkarılmadı** (seri-altyapı VAR, obezite-joint bu kayıtta yok) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Schultz 2026 Wisconsin longitudinal glyphosate/AMPA/2,4-D — preprint PPR1308910 (medRxiv) | **yok — çıkarılmadı** (preprint; Fig açılmadı; hakem-dışı) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Parks 2026 AHS pestisit×insidan-diyabet — PMID 41579675, *Environ Int* 208, Agricultural Health Study 1993–2021 prospektif | **yok — çıkarılmadı** (sonlanım diyabet; obezite-joint değil; ayrı-satır) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Ulrich 2026 pestisit×hipertansiyon/obezite sistematik-derleme — PMID 42249321, çiftlik-çalışanı | **yok — çıkarılmadı** (derleme-bağlam; Fig çıkarımı yok) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Gáll 2026 NHANES 2013–2018 glyphosate×vit-D — PMID 42737944, kesitsel | **yok — çıkarılmadı** (tek-pencere kesitsel; seri değil) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Ramírez-Vargas 2026 herbisit-obesojenik scoping — PMID 42783616, *J Xenobiot* 16:173 | **yok — çıkarılmadı** (boşluk-derlemesi; veri değil) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| **ORTAK-SERİ satırı (ayrı tutulur):** aynı-popülasyonda güncel-pestisit idrar/serum-trendi × obezite-prevalans/adipozite joint-modeli (aynı kohortta iki-serili analiz) | **0 (bulunamadı)** — eklemli≠ayrı kuralı | — | Q1–Q7 + ilk-25 taramaları, 2026-11-06 | Yokluk-hükmü |
| **PROSPEKTİF-KOHORT satırı (ayrı tutulur):** güncel-pestisit × prospektif-BMI/adipozite insidans kohortu (üçlü: maruziyet-penceresi + sonlanım + izlem) | **0 (bulunamadı)** — en-yakın Zhang 2025 seri-var/sonlanım-yok; Elliott kesitsel-ters | — | Q4 (`hitCount=50`, ilk-25) + Q1/Q2/Q6, 2026-11-06 | Yokluk-hükmü |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok (Fig açılmadı)
- **Zaman seyri:** kurulamadı (ülke-düzeyi güncel-pestisit × obezite ortak-serisi yok)
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca özet-düzeyinde kalan iz (K1 gereği tablo-dışı, hükümsüz):** Deng 2026 özetinde yıllık-%değişimler (thiacloprid +%3,4; imidacloprid +%4,6; acetamiprid +%5,0; thiamethoxam +%32,2; clothianidin +%39,9; dinotefuran +%95,1; n=3077, 2018–2024) + Zhang 2025 özetinde ΣNNI saptanma %98,8–100 ve HI medyan/üst-sınır yaşla-artışı + Elliott 2025 özetinde glyphosate-BMI negatif β'ları + Ou 2026 özetinde CLO/NACE/IMI pozitif OR'ları — tümü özet-izdir, Fig-doğrulanmadan etki-kanıtı sayılmaz; Fig-çıkarımı yapacak kişi tam-metin Tab/Fig'den N, bazal BMI/kilo, Δkg/ΔBMI, izlem-süresi, ayar-kümesini çıkarsın.

## ALEYHTE-VERİ İZİ ⟵ *özet-düzeyi, dolu tutulur; Fig-hükmü YOK (D4/E3)*

> Kural: ortak-seri YOK-ise yokluk-hükmü + aleyhte-veri dolu. Aşağıdaki yönler yalnızca özet-izidir; hiçbiri Fig-doğrulanmış etki değildir.

- **Elliott 2025 ESPINA (40701380, n=507 ergen, concurrent-kesitsel):** idrar-glyphosate 2-kat artış başına BMI-yaş-z β −0,06 SD (%95 GA −0,12,−0,02) + %vücut-yağı β −%0,31 (%95 GA −0,58,−0,04) yönünde NEGATİF özet-bildirim; ETU da BMI-z'de negatif; 4-kimyasal karışımı (WQS) BMI-z'de −0,10 SD/desil — obesojen-yönün TERSİNE iz. Yazarlar "longitudinal warranted / exploratory" ihtiyatı koyar.
- **Su 2025 NHANES 2015–2016 çocuk/ergen (39793286, kesitsel):** clothianidin β −0,29 + N-desmethyl-acetamiprid β −0,19 (VFI-z'de NEGATİF); 5-hydroxy-imidacloprid yalnızca erkek-alt-grupta genel-obezite OR 2,24 (pozitif-alt-grup) — aynı veri-setinde yön-KARIŞIK + cinsiyet-bağımlı.
- **Wu 2024 Çin-ergen (38346638, n=524 idrar, kesitsel):** imidacloprid OR 0,35 + thiacloprid OR 0,28 (genel-obezitede NEGATİF) karşısında nitenpyram BMI-z β +0,170 / OR 2,46 + clothianidin abdominal-obezite OR 2,06 (POZİTİF) — aynı çalışmada analit-yönü ÇELİŞİR; karışım-eşik üstü pozitifleşir.
- **Lu 2023 Laizhou Wan 7y (37229902, n=380, kohort-takibi/kesitsel-analiz):** N-DMA %vücut-yağı/FMI ile NEGATİF karşısında IMI overweight/obezite OR 1,556 + abdominal OR 1,478 (POZİTİF) — yön-KARIŞIK; 8-iso-PGF2α aracılık yüzdeleri özet-iz; DIN-cinsiyet-etkileşimi (kızda-negatif/erkekte-null-eğilim).
- **Ou 2026 Guangxi 35–74y (41846904, n=862, kesitsel):** CLO/NACE/IMI Grup-4 (OWO+ABO) ile POZİTİF özet-bildirim + karışım (Qgcomp/BKMR) pozitif — ancak tasarım kesitsel (zaman-sırası yok) + idrar-tek-nokta; prospektif-haneye giremez.
- **Derleme-bağlam (veri değil):** Ulrich 2026 (42249321) çiftlik-çalışanı pestisit×obezite sistematik-derlemesi + Ramírez-Vargas 2026 (42783616) herbisit-obesojenik scoping-derlemesi ("translasyonel-boşluk" çerçevesi) — yön-hükmü taşımaz, yalnızca arama-bağlamı.
- **Aleyhte-özet:** En-güçlü ters-yön iz Elliott-negatifi + NHANES/ergen serilerindeki imidacloprid/thiacloprid/N-DMA negatifleridir; pozitif izler (Ou, Wu-alt-analitleri, Lu-IMI) kesitsel + analit/cinsiyet-seçicidir. Prospektif üçlüyü taşıyan güncel-pestisit kaydı bu avda YOKTUR.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** 2026-11-06 avı güncel-pestisit kolunda boş-değil ama EKLEMLİ-değil: (S1) idrar-serisi VAR — Deng 2026 Guangzhou 2018–2024 neonic-trendi (n=3077, tekrarlı-kesitsel) + Zhang 2025 Sheyang 7/10/14y prospektif idrar-serisi (n=643, 12 NNI + 6 metabolit) + ESPINA 2016/2022 veri-altyapısı (40777557) + Wisconsin-longitudinal preprint-adayı (PPR1308910). (S3) güncel-pestisit × prospektif-adipozite kohortu YOK — en-yakın adaylar ya seri-var/sonlanım-yok (Zhang 2025) ya kesitsel-ters/karışık (Elliott 2025 negatif; Ou/Su/Wu/Lu kesitsel-karışık).
- **Ortak-seri yokluk-hükmü:** Aynı-popülasyonda güncel-pestisit idrar/serum-trendi × obezite-prevalans/adipozite joint-modeli **BULUNAMADI (0)**. Ayrı-trendlerin (Deng/Zhang idrar-serileri) + ayrı-kesitsellerin (Ou/Wu/Su/Lu) yan-yana-konması eklemli-analiz DEĞİLDİR. NHANES-glyphosate tarafında sürekli-seri izi de çıkmadı (tek-döngü kesitsel bağlamlar: Gáll 2026 2013–2018 vit-D; Su/Vuong 2015–2016 neonic); ABD-sürekli-idrar-serisi bu avda YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Q1 `hitCount=1052` / Q3 `1416` / Q5 `1093` "kilo-sinyali" DEĞİLDİR (toksikoloji/ekoloji/hayvan/bitki gürültüsü + başlık-dışı glyphosate-geçişi taşır); (ii) kesitsel idrar-neonic pozitiflikleri (Ou/Wu/Lu-alt) prospektif-obesojen-kanıtı değildir (tek-idrar + zaman-sırası-yok + lipofilik-olmayan-kısa-yarı-ömür maruziyet-yanlış-sınıflandırması + ters-yön: diyet-kaynaklı maruziyet ↔ adipozite-diyeti karışması); (iii) Zhang/Deng idrar-trendleri maruziyet-artışıdır, adipozite-etkisi demek DEĞİLDİR; (iv) preprint (Schultz) hakemli-kanıt sayılmaz.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (av) · **Gerekçe:** Fig/Tab düzeyinde sayı çıkarımı yapılmadı; prospektif üçlü + joint-seri yokluğunda K6 işletilemez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri-çıkarımı yok (kısa-yarı-ömürlü idrar-analitlerinde tek-nokta + diyet-kaynak karışması tavanı korunur; Elliott-yazarlarının longitudinal-ihtiyatı not edilir).
- **İnsana çeviri mesafesi:** kurulamaz — veri yok.
- **Kesitsel≠prospektif notu:** kesitsel-sinyal (Ou/Su/Wu/Lu) çıksaydı dahi kohort-kanıtı sayılmayacaktı; Elliott-negatifi de kesitsel-tavanında kalır.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*

- Elliott 2025 (40701380): Glyphosate/ETU ergen-BMI/yağ ile negatif-ilişkili iddiası (özet-düzeyi; longitudinal-gerekir ihtiyatıyla).
- Zhang 2025 (41441279): Kırsal-çocuk idrar-NNI kalıcı-ama-dönüşen-risk iddiası (imidacloprid-azalışı + clothianidin/thiamethoxam/dinotefuran-yükselişi; maruziyet-trendi, adipozite-iddiası YOK).
- Deng 2026 (42262496): Yeni-kuşak neonic-idrar-maruziyeti artıyor iddiası (yıllık-%ler özet-iz; sağlık-riski-değerlendirmesi-gerekir).
- Ou 2026 (41846904): CLO/NACE/IMI + karışım obeziteyle pozitif-ilişkili iddiası (kesitsel-tavan; cinsiyet-katmanlı; özet-düzeyi).
- Su 2025 (39793286) / Wu 2024 (38346638) / Lu 2023 (37229902): Karışık/cinsiyet-özgül neonic-adipozite ilişkisi iddiaları (aracılık: seks-steroidleri / oksidatif-stres 8-iso-PGF2α; özet-düzeyi).
- Parks 2026 (41579675): AHS-özel-aplikatör pestisit × insidan-diyabet iddiası (sonlanım diyabet; obezite-iddiası taşımaz; ayrı-satır).
- T257-legacy omurga yazar-cümleleri yeniden-okunmadı (kilit).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Q1/Q3/Q5/Q7 glyphosate-kısaltmasız ama konu-gürültülü (bitki/ekoloji/hayvan-toksikoloji taşması); `TITLE_ABS` tam-metinde geçen serileri kaçırır; idrar-analitleri kısa-yarı-ömürlü → tek-nokta-idrar maruziyet-yanlış-sınıflandırması dışlanamaz; diyet (meyve/sebze) hem maruziyet-kaynağı hem adipozite-belirleyicisidir (Zhang 2025'te meyve/sebze-pozitif, tahıl/kümes-negatif iz).
- **İstatistik sorunları:** Fig yokluğunda CI/p/etki verilemez; `hitCount`lar sorgu-anlık izdir, kanıt-sayısı değildir; karışım-modelleri (WQS/BKMR/SHAP) özet-düzeyinde kaldı.
- **Tasarım tavanı:** Prospektif-üçlü + joint-seri yokluğunda nedensellik kurulamaz; preprint (PPR1308910) hakem-dışı adaydır.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılar):** taranmadı (Fig-dışı; K12f tavanı).
- **Tekrarlanabilirlik (K10):** 7 sorgu-dizesi + tarih (2026-11-06) + `hitCount`lar (1052 / 846 / 1416 / 50 / 1093 / 625 / 2565) + PMID tekil-doğrulamalar (41441279 / 40701380 / 42262496 / 41846904 / 39793286 / 38346638 / 37229902) + retraction-iz `hitCount=0` verildi; Europe PMC REST ile tekrarlanabilir. Web-3-sorgu kota-başarısızlığı kayıtlı.
- **Kapsam sınırı:** T257/legacy omurga yeniden-okunmadı; ledger/sentez/Z-skor/INDEX işlem YOK (görev yasağı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (av-kaydı; özet-izi iddia üretmez; VA-173 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, Fig-düzeyinde okunacak adaylar (öncelik-sırasız, TASLAK):** 41441279 (Sheyang seri + diyet-belirleyiciler, Tab/Fig + HI hesabı), 42262496 (Guangzhou 2018–2024 trend-Tab/Fig + yıllık-%), 40701380 (ESPINA concurrent-Tab/Fig + WQS; longitudinal-takip çıktısı geldiğinde üçlü-tamamlanır), 41846904 (Guangxi Tab/Fig + karışım-modelleri), 40777557 (ESPINA 2016/2022 veri-makalesi; seri-altyapı), PPR1308910 (Wisconsin preprint; hakem-sonrası yeniden-değerlendir).
- **Açtığı veri açığı:** NHANES/HBM4EU-sürekli glyphosate-idrar-serisi + aynı-popülasyonda güncel-pestisit × obezite-prevalans joint-serisi + güncel-pestisit × prospektif-BMI insidans-kohortu hâlâ YOK; VA-173 güncel-pestisit kolu AÇIK kalır.
- **Europe PMC doğrulama bağlantıları:**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41441279&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40701380&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42262496&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41846904&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39793286%20OR%20EXT_ID:38346638%20OR%20EXT_ID:37229902&format=json&resultType=core`

---

- **Birim:** av-kaydı (doğrudan Fig yok) · **Evren:** Europe PMC güncel-pestisit × adipozite/seri (Q1–Q7) · **Dönüm:** seri-VAR (Deng 2018–2024 + Zhang 7/10/14y + ESPINA-altyapı) / prospektif-kohort-YOK / ortak-seri-YOK (0/0)
- **Arama damgası:** 7 sorgu-dizesi verbatim + `hitCount`lar + EXT_ID-doğrulamalar + retraction-iz (`hitCount=0`) + web-kota-başarısızlığı notu, 2026-11-06
