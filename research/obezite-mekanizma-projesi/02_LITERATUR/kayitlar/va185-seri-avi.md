# VA-185 seri-avı — kesintisiz-pestisit-obezite-serisi (DDE/HCB/PCB/OP karışımı: DDE/HCB/PCB/OP + longitudinal kohortlar)

> T427 işçi kaydı (tek-görev avı) · VA-185 pestisit-karışımı kolu (analitler: DDE / HCB / PCB / OP) · Europe PMC + web · **2026-11-06 damgalı**
> Görev sorgusu (verbatim): `TITLE_ABS:(pesticide OR "endocrine disruptor" OR mixture) AND TITLE_ABS:(trend OR biomonitoring) AND TITLE_ABS:(obesity OR BMI)`
> Beklenen PMID civarı: 28934091 / 32415255 (longitudinal kohort çekirdeği) — bu kayıtta doğrulandı.
> Şablon: `99_SABLONLAR/calisma-kaydi.md` · figures+supplements only → tam metin/Fig açılmadı → **D4/E3 tavanı**, abstract-hüküm YOK
> ledger / Z-skor / sentez / chunk / INDEX / peer / trap işlem YOK (görev yasağı).

---

## KÜNYE

- **Başlık:** VA-185 kesintisiz-pestisit-obezite-serisi avı — DDE/HCB/PCB/OP karışımı × trend/biyomonitoring × obezite/BMI (Europe PMC + web, 2026-11-06)
- **Yazarlar / yıl / dergi:** — (arama kaydı; dahil edilen birincil makale yok; en yakın kohortlar VERİ tablosunda)
- **DOI / PMID:** — (adaylar VERİ tablosunda; kritik PMID Europe PMC EXT_ID ile doğrulandı, geri çekilme bayrağı yok)
- **Tam metne erişildi mi:** hayır — Europe PMC REST `resultType=lite` (+ seçili PMID'de `core` başlık/özet düzeyi); Fig/Tab açılmadı → bu kayıt **taslak-av**, iddia üretmez
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T427 VA-185
- **Kayıt dili:** Türkçe

## SINIFLANDIRMA

- **Tür:** Literatür av-kaydı (biyomonitoring-serisi + longitudinal-kohort taraması; birincil veri üretmez).
- **D kodu:** D4 (tarama/av-kaydı; Fig/Tab düzeyinde kilo-sayısı çıkarılmadı; K1 tavanı)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = ___ (çıkarılmadı) ; insanda ölçülen aralık = ___ (çıkarılmadı) ; oran = kurulamadı — maruziyet = arama-izi; Fig-düzeyi yön/büyüklük bu kayıtta yok
- **İlgili katman(lar):** L1 (insan kohort-avı) / L2 (serum/idrar/adipoz-doku biyomonitoring-serisi)
- **İlgili hipotez kartı:** VA-185 (DDE/HCB/PCB/OP pestisit-karışımı kolu)
- **Rakip model bağlantısı:** yok (av-kaydı)

## TASARIM

- **Model sistemi:** Literatür avı; (a) DDE / HCB / PCB / OP karışımı insan biyomonitoring zaman-serisi (dönem + n + matriks + yöntem dörtlüsü), (b) DDE/HCB/PCB/OP × prospektif-BMI/adipozite longitudinal kohortu (maruziyet-penceresi + sonlanım + izlem-süresi üçlüsü).
- **n:** Tarama-n = aşağıda her sorguda `hitCount`; Fig/Tab düzeyine inen = 0 (kural gereği açılmadı).
- **Süre / dönem:** Sorguda tarih filtresi yok; aday dönemler 1959–2026 (CHDS 1959–1967 kayıt → 2026 MIREC-OPE'ye uzanan iz).
- **Maruziyet / müdahale:** yok (gözlemsel av).
- **Kontrol grubu:** yok. **Randomizasyon / körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** (S1) ≥2-noktalı insan DDE/HCB/PCB/OP biyomonitoring serisi + (S2) aynı-popülasyonda pestisit-serisi × obezite joint-analizi (iki-serili model) + (S3) DDE/HCB/PCB/OP × prospektif-BMI/adipozite kohortu (maruziyet-penceresi + sonlanım + izlem üçlüsü).
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + ilk-25 başlık/özet taraması; adaylarda PMID `EXT_ID` tekil-doğrulama + `PUB_TYPE:"Retraction"` taraması; Fig/Tab dörtlü-kontrolü YAPILMADI (D4/E3 tavanı).
- **Kayıt no / protokol uyumu:** T427 VA-185; ledger/Z-sentez/INDEX'e dokunulmadı.
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan serum-trendleri ile ayrı-yayınlanan pestisit×obezite asosiasyonlarının yan-yana-konması eklemli-analiz DEĞİLDİR. Kesitsel-sinyal prospektif-kanıt DEĞİLDİR (kesitsel≠prospektif). Diyetten-alınan PCB maruziyeti (E3N-diyet) serum-biyomonitoring serisi DEĞİLDİR (maruziyet-vekil≠biyomonitoring).

### Av-sorguları (verbatim, tekrar-üretilebilir)

- **Q0 (görev sorgusu):** `TITLE_ABS:(pesticide OR "endocrine disruptor" OR mixture) AND TITLE_ABS:(trend OR biomonitoring) AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=95`** (`resultType=lite`, `pageSize=25`, ilk-25 tarandı). URL: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(pesticide%20OR%20%22endocrine%20disruptor%22%20OR%20mixture)%20AND%20TITLE_ABS:(trend%20OR%20biomonitoring)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)&format=json&pageSize=25&resultType=lite`
- **Q1 (DDE/HCB/PCB/OP longitudinal çekirdek):** `(DDE OR HCB OR PCB OR "organochlorine pesticide") AND TITLE_ABS:(obesity OR BMI OR adiposity OR overweight) AND TITLE_ABS:(longitudinal OR cohort OR prospective)` → **`hitCount=325`** (ilk-25 tarandı; çekirdek kohortlar buradan).
- **Q2 (DDE/HCB/PCB trend+biyomonitoring × obezite):** `(DDE OR HCB OR PCB) AND TITLE_ABS:(trend OR biomonitoring OR NHANES) AND TITLE_ABS:(obesity OR BMI)` → **`hitCount=92`** (ilk-25 tarandı; PREDIMED-temporal-trend adayı buradan).
- **Q3 (HCB/OP geniş-tavan):** `(HCB OR hexachlorobenzene OR "organophosphate" OR OP) AND TITLE_ABS:(obesity OR BMI OR adiposity) AND TITLE_ABS:(longitudinal OR cohort OR prospective OR trend OR biomonitoring)` → **`hitCount=1690`** (gürültülü; OP-kanadı MIREC-OPE 42826875 buradan izlendi).
- **Q4 (pestisit-karışım biyomonitoring × DDE/HCB/PCB/DDT):** `(pesticide OR mixture) AND TITLE_ABS:(biomonitoring OR trend OR NHANES) AND TITLE_ABS:(DDE OR HCB OR PCB OR DDT)` → **`hitCount=509`** (çevre/ekoloji gürültülü; insan-seri adayı ilk-25'te yok).
- **PMID doğrulama (tekil `EXT_ID`, core):** 28934091 ✓ / 32415255 ✓ / 37850789 ✓ / 37672941 ✓ / 39893912 ✓ / 38515392 ✓ (her biri `hitCount=1` zincirinde doğrulandı; `pubType` içinde retraction işareti yok).
- **Retraction-iz:** `EXT_ID:32415255 OR EXT_ID:28934091 OR EXT_ID:37850789 OR EXT_ID:37672941 OR EXT_ID:35702503 OR EXT_ID:39893912 OR EXT_ID:38515392 AND PUB_TYPE:"Retraction"` → **`hitCount=0`**.
- **Web kanalı:** denendi 2026-11-06 (2 sorgu: `DDE HCB PCB pesticide mixture longitudinal cohort obesity BMI`; `CHDS La Merrill DDT DDE maternal obesity daughters midlife cohort`) → sağlayıcı kotası (`429`) → web-tamamlayıcı **yapılamadı**, başarısızlık kayıtlı. Av Europe PMC-birincildir.
- **Limit:** Başlık/özet düzeyi; tam-metin etkisi, risk-oran havuzlama, Fig ölçümü yapılmadı (K1).

## VERİ ⟵ *yalnızca Fig/Tab sayıları; özet sayıları tabloya girmez (K1)*

| Aday | Fig/Tab VA-185-verisi | Baz + mutlak (K8) | Kaynak | Erişim |
|---|---|---|---|---|
| La Merrill 2020 CHDS maternal-DDT/DDE → kızlarda 44–53y obezite — PMID 32415255, *Int J Obes* 44:1723-1732, n=511 anne-kız çifti (1959–1967 gebelik serumu, GC-MS/MS; 53-yıla-varan izlem) | **yok — çıkarılmadı** (longitudinal-VAR/Fig-açılmadı; Fig-adayı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Cano-Sancho 2017 p,p'-DDT/p,p'-DDE × obezite sistematik-derleme + meta-analiz — PMID 28934091, *Environ Health Perspect* 125:096002 (7 prospektif EPI + 2 primer in-vivo + destekleyici akımlar) | **yok — çıkarılmadı** (derleme-bağlam; Fig-çıkarımı yok) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Montazeri 2023 INMA prenatal-karışım × çocukluk BMI-trajektori — PMID 37850789, *Environ Health Perspect* 131:107006, n=1911 (HCB + DDE + PCB-138/150/180 + PFAS + ftalat/fenol; BWQS-karışım; doğum–9y) | **yok — çıkarılmadı** (karışım-longitudinal-VAR/Fig-açılmadı; DDE/HCB/PCB katkılı Fig-adayı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Svensson 2023 SELMA prenatal-karışım × 5,5y BMI/overweight (cinsiyet-özgül) — PMID 37672941, *Environ Int* 179:108176, n=1105 (WQS, 100 holdout; kız/erkek ters-yön) | **yok — çıkarılmadı** (aleyhte-iz adayı; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Warner 2025 CHAMACOS-MCS OCP × kardiyometabolik (Latina, orta-yaş) — PMID 39893912, *Environ Int* 196:109302, n=468 (2009–2011 serum → 2022–2024 izlem; BHM; DDT + β-HCH + trans-nonachlor) | **yok — çıkarılmadı** (10+ yıl izlem-VAR/Fig-açılmadı; Fig-adayı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Rubbo 2024 Teen-LABS visseral-adipoz DDE × kilo-kaybı — PMID 38515392, *Obesity* 32:1023-1032, n=63 ergen (cerrahide visseral-yağ 4,4'-DDE + 0,5/1/3/5y BMI; in-vitro preadiposit) | **yok — çıkarılmadı** (ters-yön-konfounder adayı; bariatrik-özel; Fig açılmadı) | — | Europe PMC core 2026-11-06 doğrulandı | Başlık/özet düzeyi |
| Henríquez-Hernández 2021 PREDIMED/PREDIMED-Plus yaşlı-Kanarya POP temporal-trend — PMID 33248780, *Sci Total Environ* 758:143637 (pre/post-tanı plazma; temporal-trend-VAR/obezite-joint-YOK) | **yok — çıkarılmadı** (biyomonitoring-seri-VAR/joint-YOK Fig-adayı) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Phiri 2026 MIREC gebelik-OPE (OP-kanadı) × orta-çocukluk adipozite — PMID 42826875, *Environ Res* 309 (gestasyonel organofosfat-ester × adipozite kohortu) | **yok — çıkarılmadı** (OP-kohort-VAR/Fig-açılmadı; ayrı-satır) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Chetrit 2024 E3N-diyet PCB × kadınlarda kilo-alımı — PMID 39566616, *Sci Total Environ* 957 (diyet-PCB prospektif; serum-seri değil) | **yok — çıkarılmadı** (vekil-maruziyet; seri-değil; ayrı-satır) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Gbemavo 2026 MIREC prenatal-POP × çocukluk adipozite + Costet 2026 POP × 0–13y BMI-trajektori (41966243 / 42134438, *Environ Res*) | **yok — çıkarılmadı** (longitudinal-VAR/Fig-açılmadı; iz-adayı) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Colicino 2022 multi-OC × çocukluk BMI (Rhea) + Stratakis 2022 prenatal-POP × çocukluk-obezite meta-derlemesi (35702503 / 34766696) | **yok — çıkarılmadı** (karışım/meta-bağlam; Fig-çıkarımı yok) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| Grant-Alfieri 2024 adipoz-doku × dolaşan-POP değişimi (orta-yaş kadın) + Díaz-González 2024 bariatrik-kohort pollutant-yükü (38660427 / 39104810) | **yok — çıkarılmadı** (seyreltme/mobilizasyon-konfounder bağlamı; Fig yok) | — | Europe PMC lite 2026-11-06 iz | Başlık/özet düzeyi |
| **ORTAK-SERİ satırı (ayrı tutulur):** aynı-popülasyonda DDE/HCB/PCB/OP serum/idrar-trendi × obezite-prevalans/adipozite joint-modeli (aynı kohortta iki-serili analiz) | **0 (bulunamadı)** — eklemli≠ayrı kuralı | — | Q0 (`hitCount=95`, ilk-25) + Q2 (`92`) + Q4 (`509`), 2026-11-06 | Yokluk-hükmü |
| **PROSPEKTİF-KOHORT satırı (ayrı tutulur):** DDE/HCB/PCB/OP × prospektif-BMI/adipozite kohortu üçlüsü (maruziyet-penceresi + sonlanım + izlem) | **VAR (aday-düzeyi, Fig-tavanında):** CHDS (32415255) + INMA (37850789) + SELMA (37672941) + CHAMACOS-MCS (39893912) + Teen-LABS (38515392) + MIREC-OPE (42826875) — Fig-açılmadığı için kohort-hükmü YOK, aday-listesidir | — | Q1 (`hitCount=325`, ilk-25) + core-doğrulamalar, 2026-11-06 | Aday-hükmü (Fig yok) |

- **Dağılım ölçüsü:** yok (Fig verisi yok)
- **Baz değer (K8):** verilemedi — K8 karşılanamadı, D4/E3 tavanı korunur
- **Doz–yanıt (K4):** yok (Fig açılmadı)
- **Zaman seyri:** kurulamadı (ülke-düzeyi DDE/HCB/PCB/OP × obezite ortak-serisi yok; kohort-izlemler ayrı-satırlar)
- **Etki büyüklüğü (standardize):** yok
- **Raporlanan ama tabloda olmayan / yalnızca özet-düzeyinde kalan iz (K1 gereği tablo-dışı, hükümsüz):** La Merrill özetinde maternal o,p'-DDT β +0,59 kg/m² (ln-ng/ml başına) + bel-çevresi β +1,19 cm + overweight/obezite risk-artışı %26–31 + Cano-Sancho özetinde p,p'-DDE β +0,13 BMI-z (log-artış başına) + INMA özetinde DDE RRR 1,19 + karışım OR 1,70/kantil + SELMA özetinde kızlarda β −0,19 / OR 0,72 (sınırda-negatif) + CHAMACOS özetinde DDT β +1,26 / β-HCH β +1,56 (10-kat artış başına BMI) — tümü özet-izdir; Fig-doğrulanmadan etki-kanıtı sayılmaz. Fig-çıkarımı yapacak kişi tam-metin Tab/Fig'den N, bazal BMI/kilo, Δkg/ΔBMI, izlem-süresi, ayar-kümesini çıkarsın.

## ALEYHTE-VERİ İZİ ⟵ *özet-düzeyi, dolu tutulur; Fig-hükmü YOK (D4/E3)*

> Kural: ortak-seri YOK-ise yokluk-hükmü + aleyhte-veri dolu. Aşağıdaki yönler yalnızca özet-izidir; hiçbiri Fig-doğrulanmış etki değildir. Analit adları DDE/HCB/PCB/OP ile tutulur (DDT yalnızca DDE'nin ana-bileşiği olarak anılır).

- **Svensson 2023 SELMA (37672941, n=1105, WQS-karışım, 5,5y):** prenatal-karışım kızlarda BMI β −0,19 (%95 GA −0,40,0,01) + overweight OR 0,72 (%95 GA 0,48,1,04) yönünde NEGATİF (sınırda-anlamlı); erkeklerde anlamsız-null. WQS×cinsiyet etkileşimi anlamlı, yönler zıt. Karışımda öne-çıkanlar ftalat/plastifiyan/bisfenol/PAH/PFAS (OCP/PCB ağırlığı kız-karışımında DEĞİL) — DDE/HCB/PCB-obesojen yönünün TERSİNE iz + analit-özgüllük uyarısı.
- **Rubbo 2024 Teen-LABS (38515392, n=63, bariatrik-ergen):** düşük-DDE grubunda ilk-yıl BMI-azalması daha-büyük + sonraki geri-alım daha-küçük (özet-düzeyi doz-yanıt ters-gradyanı). Yön obesojen-le-uyumlu görünse de tasarım TERSİNE-çevrilebilir: visseral-adipoz DDE-deposu kilo-kaybıyla mobilize olur (dolaşan-DDE↑), bazal-adipozite maruziyet-ölçümünü şişirir; n=63 + bariatrik-özel + in-vitro-preadiposit tamamlayıcısı prospektif-popülasyon kanıtı DEĞİLDİR.
- **Grant-Alfieri 2024 (38660427) + Díaz-González 2024 (39104810) seyreltme/mobilizasyon tavanı:** orta-yaş-kadın adipoz-doku×dolaşan-POP değişimi + morbid-obez bariatrik-kohort pollutant-yükü-longitudinali — kilo-değişimi serum-OCP'yi mekanik-olarak oynatır (yağ-kütlesi seyreltmesi + hızlı-kilo-kaybı salınımı). Tek-nokta serum-OCP × BMI pozitiflikleri bu tavanda nedensel-okunamaz; ortak-seri-YOKluğunun mekanik-gerekçesidir.
- **Warner 2025 CHAMACOS-MCS (39893912, n=468, 10+ yıl izlem):** DDT/β-HCH × BMI/bel-çevresi pozitif özet-bildirimi VAR, ancak aynı özet içinde kan-basıncı + insülin-direnç ilişkilerinde credible-aralıklar null-kesişimli (tutarlı-pozitif ama güvensiz) + trans-nonachlor yalnızca trigliseritte + β-HCH inflamasyon-belirteçlerinde — sonlanım-seçici, karışım-içi heterojen iz. Prospektif-üçlüyü taşır ama Fig-tavanında kalır.
- **INMA-içi heterojenlik notu (37850789, n=1911):** tekli-modellerde HCB/DDE/PCB/PFNA düşük-doğum + hızlanmış-BMI-trajektorisiyle pozitif (örn. DDE RRR 1,19; karışım OR 1,70/kantil) — ancak aynı kohortta yüksek-doğum + hızlanmış-kazanç trajektorisi de HCB/DDE ile taşınır (trajektori-tanım-bağımlılık) + BWQS-ağırlıkları HCB/DDE/PCB-lehine (ftalat/fenol geri-planda) — SELMA-karışımıyla analit-ağırlığı ÇELİŞİR (kohort/yaş-penceresi bağımlılık uyarısı).
- **Derleme-bağlam (veri değil):** Cano-Sancho 2017 (28934091) p,p'-DDT/p,p'-DDE "presumed-obesogen" (orta-insan + orta-in-vivo + destekleyici-in-vitro) + Stratakis 2022 (34766696) prenatal-POP × çocukluk-obezite meta-derlemesi + Ulrich 2026 (42249321) çiftlik-çalışanı pestisit×obezite sistematik-derlemesi — yön-hükmü taşımaz, yalnızca arama-bağlamı.
- **Aleyhte-özet:** En-güçlü ters-yön iz SELMA-kız-negatifi + erkek-null'udur; en-güçlü metodolojik-fren Teen-LABS/bariatrik-mobilizasyon + adipoz-seyreltme tavanıdır. Pozitif izler (CHDS, INMA, CHAMACOS) longitudinal-üçlüyü taşır ama Fig-tavanında kalır ve analit/cinsiyet/trajektori-seçicidir.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** 2026-11-06 avı DDE/HCB/PCB/OP kolunda boş-değil ama EKLEMLİ-değil: (S1) insan POP-biyomonitoring serisi VAR — PREDIMED/PREDIMED-Plus yaşlı-Kanarya temporal-trendi (33248780, pre/post-tanı plazma) + Beijing-2017 serum-kesiti + Marmara-adipoz-kesiti bağlamları (biyomonitoring-altyapısı). (S3) DDE/HCB/PCB/OP × prospektif-adipozite kohortu VAR (aday-düzeyi): CHDS 1959–1967→44–53y (32415255, n=511, en-uzun izlem) + INMA doğum–9y trajektori (37850789, n=1911, BWQS-karışım, DDE/HCB/PCB-ağırlıklı) + SELMA 5,5y cinsiyet-özgül (37672941, n=1105, WQS) + CHAMACOS-MCS 10+ yıl (39893912, n=468, BHM) + Teen-LABS 5y kilo-trajektori (38515392, n=63, visseral-DDE) + MIREC-OPE OP-kanadı (42826875) + MIREC-POP/E3N-diyet izleri. (S2) ortak-seri YOK.
- **Ortak-seri yokluk-hükmü:** Aynı-popülasyonda DDE/HCB/PCB/OP serum/idrar-trendi × obezite-prevalans/adipozite joint-modeli **BULUNAMADI (0)**. Ayrı-trendlerin (PREDIMED-temporal + NHANES-kesitleri) + ayrı-kohortların (CHDS/INMA/SELMA/CHAMACOS) yan-yana-konması eklemli-analiz DEĞİLDİR. Diyet-PCB (E3N) serum-seri yerine geçmez (vekil≠biyomonitoring).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Q1 `hitCount=325` / Q3 `1690` / Q4 `509` "kilo-sinyali" DEĞİLDİR (konu-dışı OP/ekoloji/bitki/HBM-gürültüsü + başlık-dışı pestisit-geçişi taşır); (ii) tek-nokta serum-OCP × BMI pozitiflikleri (CHAMACOS/INMA-alt) adipoz-seyreltme + ters-nedensellik (yağ→serum) dışlanmadan obesojen-kanıtı sayılmaz; (iii) bariatrik-kohort DDE-gradyanları (Teen-LABS/Díaz) popülasyon-insidans kanıtı değildir; (iv) Cano-Sancho "presumed" sınıflaması bu kaydın hükmü değil, derleme-yazar-iddiasıdır; (v) OP-kanadı (MIREC-OPE) ayrı-satırdır, OC-karışımına eklenemez.
- **Nedensellik etiketi (K6):** DOĞRULANMADI (av) · **Gerekçe:** Fig/Tab düzeyinde sayı çıkarımı yapılmadı; joint-seri yokluğunda K6 işletilemez.
- **Ters nedensellik kontrolü (K7):** uygulanamaz — veri-çıkarımı yok (lipofilik DDE/HCB/PCB'de yağ-kütlesi→serum-konsantrasyonu mekanik-bağı + hızlı-kilo-kaybı mobilizasyonu tavanı korunur; Teen-LABS/Grant-Alfieri/Díaz bu tavanın adaylarıdır).
- **İnsana çeviri mesafesi:** kurulamaz — veri yok.
- **Kesitsel≠prospektif notu:** kesitsel-adipoz kesitleri (Marmara/Beijing) çıksaydı dahi kohort-kanıtı sayılmayacaktı.

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*

- La Merrill 2020 (32415255): Maternal o,p'-DDT kızlarda 44–53y BMI/bel-çevresi + overweight/obezite-riskiyle pozitif-ilişkili iddiası (özerine-malaria-vektör-politika-maliyet notuyla; özet-düzeyi).
- Cano-Sancho 2017 (28934091): p,p'-DDT/p,p'-DDE "presumed-obesogen" (orta-kanıt üçgeni) iddiası (derleme-sentezi; özet-düzeyi).
- Montazeri 2023 (37850789): Prenatal HCB/DDE/PCB-ağırlıklı karışım hızlanmış-BMI-trajektorisi olasılığını artırır iddiası (BWQS OR 1,70/kantil; özet-düzeyi).
- Svensson 2023 (37672941): Prenatal-karışım kızlarda düşük-BMI/düşük-overweight ile ilişkili (sınırda), erkeklerde null iddiası (WQS×cinsiyet; özet-düzeyi).
- Warner 2025 (39893912): DDT/β-HCH 10+ yıl-sonra BMI/bel-çevresiyle pozitif + KB/insülin-direnç/inflamasyonda yeni-kanıt iddiası (BHM; CrI-kesişim ihtiyatıyla; özet-düzeyi).
- Rubbo 2024 (38515392): DDE ergen-bariatrik kilo-trajektorisine katkıda-bulunabilir (adipogenez-aracılı) iddiası (n=63 + in-vitro; özet-düzeyi).
- VA-173/legacy omurga yazar-cümleleri yeniden-okunmadı (kilit).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Q3/Q4 konu-gürültülü (OP kısaltması operon/osteopontin/optik taşması; bitki/ekoloji/toksikoloji taşması); `TITLE_ABS` tam-metinde geçen serileri kaçırır; lipofilik-analitlerde tek-serum maruziyet-yanlış-sınıflandırması + diyet-kaynak (balık/süt-yağı) ↔ adipozite-diyeti karışması dışlanamaz; CHDS-serumu 1960'lar-yüksek-maruziyet dönemidir (güncel-düşük-doz genellenebilirliği tavanı).
- **İstatistik sorunlar:** Fig yokluğunda CI/p/etki verilemez; `hitCount`lar sorgu-anlık izdir, kanıt-sayısı değildir; karışım-modelleri (BWQS/WQS/BHM) özet-düzeyinde kaldı; trajektori-tanımları (INMA-latent-sınıf) kohort-bağımlıdır.
- **Tasarım tavanı:** Prospektif-üçlü aday-düzeyinde VAR ama joint-seri YOKluğunda nedensellik kurulamaz; bariatrik-özel kohortlar (Teen-LABS/Díaz) popülasyon-tavanı dışındadır.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (Fig-dışı; D4 tavanı).
- **Tekrarlanabilirlik (K10):** 5 sorgu-dizesi + tarih (2026-11-06) + `hitCount`lar (95 / 325 / 92 / 1690 / 509) + PMID tekil-doğrulamalar (28934091 / 32415255 / 37850789 / 37672941 / 39893912 / 38515392) + retraction-iz `hitCount=0` verildi; Europe PMC REST ile tekrarlanabilir. Web-2-sorgu kota-başarısızlığı kayıtlı.
- **Kapsam sınırı:** ledger/sentez/Z-skor/INDEX işlem YOK (görev yasağı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (av-kaydı; özet-izi iddia üretmez; VA-185 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, Fig-düzeyinde okunacak adaylar (öncelik-sırasız, TASLAK):** 32415255 (CHDS Tab/Fig + o,p'-DDT/p,p'-DDE + BMI/bel + %26–31 risk), 37850789 (INMA Tab/Fig + BWQS-ağırlıklar + trajektori-RRR'leri), 37672941 (SELMA Tab/Fig + WQS×cinsiyet + kız-negatifi), 39893912 (CHAMACOS-MCS Tab/Fig + BHM-β'lar + 10-yıl-izlem), 38515392 (Teen-LABS Tab/Fig + visseral-DDE × 5y-trajektori), 42826875 (MIREC-OPE OP-kanadı Tab/Fig), 33248780 (PREDIMED temporal-trend Tab/Fig; joint-YOK teyidi için), 39566616 (E3N-diyet-PCB; vekil-tavan teyidi için).
- **Açtığı veri açığı:** DDE/HCB/PCB/OP serum/idrar-sürekli-serisi + aynı-popülasyonda obezite-prevalans joint-serisi + güncel-düşük-doz DDE/HCB/PCB × prospektif-BMI insidans-kohortu hâlâ YOK; VA-185 pestisit-karışımı kolu AÇIK kalır.
- **Europe PMC doğrulama bağlantıları:**
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:28934091&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32415255&format=json&resultType=core`
  - `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:37850789%20OR%20EXT_ID:37672941%20OR%20EXT_ID:39893912%20OR%20EXT_ID:38515392&format=json&resultType=core`

---

- **Birim:** av-kaydı (doğrudan Fig yok) · **Evren:** Europe PMC DDE/HCB/PCB/OP × adipozite/seri (Q0–Q4) · **Dönüm:** ortak-seri-YOK (0) / longitudinal-kohort-VAR (aday-düzeyi: CHDS + INMA + SELMA + CHAMACOS-MCS + Teen-LABS + MIREC-OPE) / prospektif-hüküm-YOK (Fig-tavanı)
- **Arama damgası:** 1 görev-sorgusu + 4 tamamlayıcı-dize verbatim + `hitCount`lar + EXT_ID-doğrulamalar + retraction-iz (`hitCount=0`) + web-kota-başarısızlığı notu, 2026-11-06
