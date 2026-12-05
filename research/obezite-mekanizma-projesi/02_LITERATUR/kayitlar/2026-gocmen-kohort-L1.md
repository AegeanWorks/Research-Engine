# ÇALIŞMA KAYDI — Batch-A L1 (lehtte tarama A1)

## KÜNYE
- **Başlık:** Ethnic differences in overweight and obesity and the influence of acculturation on immigrant bodyweight: evidence from a national sample of Australian adults
- **Yazarlar / yıl / dergi:** Menigoz K, Nathan A, Turrell G / 2016 / BMC Public Health 16(1):932
- **DOI / PMID:** DOI 10.1186/s12889-016-3608-6 / PMID 27595743 / PMCID PMC5011908
- **Tam metne erişildi mi:** evet (PMC açık erişim; 2026-11-03 tarihinde tam metin + Tablo 1–5 okundu)
- **Supplement okundu mu:** hayır — makalede ek dosya (Additional file) bölümü yok; veri Tablo 1–5'tedir, figür yok
- **Kayıt tarihi / kaydeden:** 2026-11-03 / Batch-A L1 (bağımsız tarama; Europe PMC damgası 2026-11-03)

## ARAMA KANITI (Batch-A A1 protokolü)
- **Arama dizesi:** TITLE_ABS:(migrant OR migrants OR migration OR immigrant) AND TITLE_ABS:(obesity OR overweight OR "body mass index" OR BMI OR adiposity) AND TITLE_ABS:(acculturation OR "length of stay" OR generation OR "second generation")
- **Kaynak:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...&format=json`), `resultType=core`, `pageSize=25`
- **Dönen sonuç sayısı:** hitCount = **433** (2026-11-03 damgalı; ilk 25 kayıt çekildi)
- **Seçim gerekçesi:** 433 sonuç içinden süre/kuşak ayrımı + büyük örneklem + süre gradyanı olan EN GÜÇLÜ açık-erişim kohortu budur: ulusal HILDA Wave 11 (2011), toplam analitik n = 13.047, göçmen alt-örneklemi n = 2.997, süre kesitleri <5 / 5–9 / 10–14 / ≥15 yıl (protokolün 0-4/5-14/≥15 bandına birebir uyar) + varış yaşı (erişkin/genç-erişkin/ergen/çocuk). Ölçülmüş BMI tercihine rağmen seçildi: boy/kilo **öz-bildirime** dayanır → bu kayıt D3 tavanına takılır (D3z) ve bu durum açıkça işaretlenmiştir.

## SINIFLANDIRMA
- **D kodu:** D3z (tavan). **Gerekçe:** Maruziyet (göç/süre) anket-öz-bildirimi + sonlanım (boy/kilo → BMI) öz-bildirimdir; "ölçülmüş BMI kohort = D3" kuralı sağlanamadığı için D3'e yükseltilemez.
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gerçek göç maruziyeti (Avustralya'da kalış süresi; referans <5 yıl, en yüksek doz ≥15 yıl) ; insanda ölçülen aralık = aynı kohort içi süre gradyanı ; oran = süre dozu yaklaşık ≥3 kat (≥15 yıl vs <5 yıl); kuşak dozu = çocuk-varış vs erişkin-varış
- **İlgili katman(lar):** L1 (göç maruziyeti → obezite epidemiyolojisi; Batch-A L1 dosyası)
- **İlgili hipotez kartı/kartları:** Batch-A taramasında kart eşleşmedi (M-DEV göç maruziyeti; kart no bu kayda işlenmedi)
- **Rakip model bağlantısı:** M-DEV (göç/yerleşme-süresi doğal deneyi: varışta düşük BMI → süreyle ev-sahibi profile yakınsama)

## TASARIM
- **Model sistemi:** insan popülasyonu; Avustralya ulusal hanehalkı paneli (HILDA) Wave 11 (2011); yetişkinler ≥18 yaş (gebe-son-1-yıl ve <18 dışlandı); erkek/kadın ayrı modellendi (cinsiyet × etnisite etkileşimi BMI'da p<0,001, %owt/ob'da p=0,004)
- **n:** toplam **13.047** (erkek 6.216, kadın 6.831; Avustralya doğumlu ~%77) ; göçmen alt-örneklemi **2.997** (erkek 1.457, kadın 1.540) ; süre grupları (yaklaşık, Tablo 3 yüzdelerinden): erkek <5y ~98 / 5–9y ~90 / 10–14y ~114 / ≥15y ~1.155; kadın <5y ~140 / 5–9y ~89 / 10–14y ~142 / ≥15y ~1.170 ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** kesitsel (2011 dalgası); süre = 2011 − ilk-varış-yılı; varış-yaşı = ilk-varış-yılı − doğum-yılı; boylamsal takip YOK
- **Maruziyet / müdahale:** (i) Avustralya'da kalış süresi: <5 (referans, en az akültüre) / 5–9 / 10–14 / ≥15 yıl; (ii) varış yaşı: ≥25 erişkin (referans) / 18–24 genç-erişkin / 12–17 ergen / 0–11 çocuk
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** süre analizinde kontrol = <5 yıl göçmenler; varış-yaşı analizinde kontrol = erişkin-varış (≥25); etnik analizde referans = Avustralya doğumlular. Diyet kontrolü YOK (diyet/fiziksel aktivite ölçülmedi).
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (gözlemsel epidemiyoloji)
- **Birincil sonlanım (önceden belirlenmiş):** ortalama BMI (sürekli) + fazla-kilo/obezite prevalansı (BMI >25, WHO kesimi; ikili)
- **Ölçüm yöntemi:** öz-bildirim boy/kilo (İngilizce self-completion anketi) → BMI = kg/m²; aykırı değerler çıkarıldı; WHO >25 kesimi. Tartı/DXA/BIA YOK.
- **Kayıt (registry) no ve protokol uyumu:** (K9) ön-kayıt/registry YOK (kesitsel epidemiyoloji); sonlanım kayması değerlendirilemez; analiz iki aşamalı kademeli modelleme olarak raporlanmış (Model 1 ham → Model 2 yaş → Model 3 yaş+SES+uzaklık → Model 4 +nativite).

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (insan)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş — uygulanamaz
- [ ] Işık döngüsü / beslenme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — EVET (ayrı modellendi)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Erkek BMI, ≥15y vs <5y (tanımlayıcı) | <5y: 25,3 (SD 4,1), n~98 | ≥15y: 27,3 (SD 5,1), n~1155 | +2,0 kg/m² | +7,9 % | ham Model 1 β +2,05 (0,96; 3,14), p<0,05 | Tablo 3 + Tablo 4 |
| Erkek BMI, ≥15y vs <5y (tam ayarlı, Model 4d) | <5y referans | ≥15y β +1,27 | +1,27 kg/m² | — | 95 % CI 0,10–2,44, p<0,05 | Tablo 4 Model 4d |
| Erkek %owt/ob, ≥15y vs <5y (tanımlayıcı) | <5y: %49,0 | ≥15y: %67,6 | +18,6 puan | +38 % (göreli) | ham OR 2,20 (1,53; 3,16), p<0,05 | Tablo 3 + Tablo 4 |
| Erkek OR owt/ob, ≥15y (tam ayarlı Model 4d) | <5y referans (OR 1) | OR 1,33 | — | — | 95 % CrI 0,86–2,08, n.s. | Tablo 4 Model 4d |
| Kadın BMI, ≥15y vs <5y (tanımlayıcı) | <5y: 23,2 (SD 4,2), n~140 | ≥15y: 26,4 (SD 5,8), n~1170 | +3,2 kg/m² | +13,8 % | ham Model 1 β +2,86 (1,81; 3,91), p<0,05 | Tablo 3 + Tablo 4 |
| Kadın BMI, ≥15y (tam ayarlı Model 4d) | <5y referans | β +0,77 | +0,77 kg/m² | — | 95 % CI −0,40–1,93, n.s. | Tablo 4 Model 4d |
| Kadın OR owt/ob, ≥15y (tam ayarlı Model 4d) | <5y referans (OR 1) | OR 1,59 | — | — | 95 % CrI 1,04–2,46, p<0,05 | Tablo 4 Model 4d |
| Erkek BMI, ergen-varış (12–17) vs erişkin-varış (Model 4d) | ≥25 varış referans | β +2,01 | +2,01 kg/m² | — | 95 % CI 1,03–3,06, p<0,05 | Tablo 5 Model 4d |
| Erkek OR owt/ob, ergen-varış (Model 4d) | erişkin-varış OR 1 | OR 2,09 | — | — | 95 % CrI 1,38–3,18, p<0,05 | Tablo 5 Model 4d |
| Erkek BMI, çocuk-varış (0–11) vs erişkin-varış (Model 4d) | ≥25 varış referans | β +1,27 | +1,27 kg/m² | — | 95 % CI 0,59–1,95, p<0,05 | Tablo 5 Model 4d |
| Erkek OR owt/ob, çocuk-varış (Model 4d) | erişkin-varış OR 1 | OR 1,65 | — | — | 95 % CrI 1,26–2,16, p<0,05 | Tablo 5 Model 4d |
| Kadın BMI, çocuk-varış (0–11) vs erişkin-varış (Model 4d) | ≥25 varış referans | β +1,67 | +1,67 kg/m² | — | 95 % CI 0,92–2,42, p<0,05 | Tablo 5 Model 4d |
| Kadın OR owt/ob, çocuk-varış (Model 4d) | erişkin-varış OR 1 | OR 1,45 | — | — | 95 % CrI 1,12–1,86, p<0,05 | Tablo 5 Model 4d |
| Ara doz (erkek BMI Model 4d): 5–9y β +0,61 (−0,82; 2,05); 10–14y β +0,95 (−0,47; 2,37) — ikisi de n.s. | <5y referans | — | — | — | n.s. | Tablo 4 Model 4d |
| Ara doz (kadın OR Model 4d): 5–9y OR 1,17 (0,66; 2,06); 10–14y OR 1,43 (0,87; 0,42 — BASIM HATASI, üst sınır alt sınırdan küçük) | <5y referans | — | — | — | n.s.; 10–14 hücresi kullanılamaz | Tablo 4 Model 4d |

- **Dağılım ölçüsü:** SD (tablolarda "Mean BMI (SD)" olarak verildi; SEM/IQR değil) ← SEM'e çevirme gerekmedi
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Erkek <5y baz BMI 25,3 (sınırda fazla-kilo), kadın <5y baz 23,2 (normal). Mutlak ölçek: erkek ≥15 +2,0 kg/m² (tanımlayıcı) / ayarlı +1,27; kadın ≥15 +3,2 (tanımlayıcı) / ayarlı +0,77 n.s. Prevalans: erkek 49,0→67,6; kadın 25,7→52,4.
- **Doz–yanıt (K4):** 4 süre seviyesi; tanımlayıcı ortalamalar monotonik artar (erkek 25,3→25,8→26,7→27,3; kadın 23,2→24,9→24,7→26,4 — kadında 5–9/10–14 mini-dalgalı). Ayarlı tahminler monotonik: erkek β 0,61/0,95/1,27; kadın OR 1,17/1,43*/1,59. Eşik görünümü: anlamlılık yalnızca ≥15 yılda (erkek BMI, kadın OR).
- **Zaman seyri:** kesitsel — etki "görülme günü" yok; süre-etkisi ≥15 yılda anlamlı (10–15 yıl eşiği literatürüyle uyumlu, yazarlar da böyle tartışır).
- **Etki büyüklüğü (standardize):** tanımlayıcı fark / SD: erkek 2,0/4,1–5,1 ≈ 0,4–0,5 SD; kadın 3,2/4,2–5,8 ≈ 0,6–0,8 SD (ham); ayarlı erkek β 1,27 / SD~5 ≈ 0,25 SD.
- **Dropout / kayıp veri:** kapsam-dışı 1.751 (<18/gebe) + analiz-dışı 2.814 (anketsiz/eksik-olanaksız BMI) = ~4.565; dışlanma yordayıcıları: genç yaş (18–34, p<0,001) ve Okyanusya/Güney-Doğu Avrupa/MENA/Güney-Doğu Asya doğum (İngilizce-anket yanlılığı); ele alış: tam-vaka analizi (ITT/per-protocol yok).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** figür YOK; tüm sayılar Tablo 3–5'ten alındı. Tablo 4 kadın 10–14y Model 4d CrI "(0,87; 0,42)" basım hatalı — bu hücre kullanılmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı ulusal kohortta kalış süresi uzadıkça BMI ve fazla-kilo/obezite sistematik yükselir; tam ayarlı (yaş+SES+uzaklık+nativite) tahminde erkeklerde BMI +1,27 kg/m² (≥15y, anlamlı), kadınlarda obezite-olasılığı OR 1,59 (anlamlı) kalır. Çocuk/ergen varış, erişkin-varışa göre daha yüksek erişkin BMI/olasılığıyla ilişkilidir (erkek ergen-varış OR 2,09; kadın çocuk-varış OR 1,45). Doz gradyanı monotoniktir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Kesitsel tasarım kohort-etkisini (farklı yıllarda gelen farklı gruplar) süre-etkisinden AYIRAMAZ; "15 yıl kalmak X kg ALDIRIR" okuması yapılamaz — boylamsal insidans yok. Kadın BMI (ayarlı, n.s.) ve erkek OR (ayarlı, n.s.) anlamlı değildir; tek ölçüte bakıp genelleme yapılamaz. Diyet/aktivite ölçülmediği için mekanizma (diyet-akültürasyonu) bu veriden ÇIKMAZ.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesitsel gözlem; zaman-sırası (süre→kilo) birey-içi gösterilmedi; ters-nedensellik ve kohort-karışması dışlanmadı; ayarlamaya rağmen kalıntı-karıştırma (diyet, aktivite, dil, ayrımcılık, mahalle) var.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kesitsel; ayrıştırıcı veri yok). Sağlıklı-göçmen seçilimi İŞARETLENDİ: yazarlar giriş/vize sağlık şartları + öz-seçim (sağlıklı/eğitimli/zengin göçebilir) mekanizmalarını açıkça tartışır; yeni-varış düşük BMI'ı seçilimle de açıklanabilir. SES/diyet konfounderı İŞARETLENDİ: 6 SES+uzaklık değişkeni + nativite ayarlandı; DİYET ve FİZİKSEL AKTİVİTE hiç ölçülmedi → ayarlı-ham farkı: erkek ≥15y ham β 2,05 → ayarlı 1,27; kadın ≥15y ham OR 3,17 → ayarlı 1,59 (ayarlamayla ~%40–50 sönümlenme ama sinyal kaldı).
- **İnsana çeviri mesafesi:** Doğrudan insan epidemiyolojisi (doz türü sorunu yok); ancak (i) öz-bildirim BMI (ölçüm hatası, etnik gruplarda yönü bilinmiyor), (ii) tek ülke (Avustralya) + İngilizce-anket seçim yanlılığı, (iii) kesitsellik → nedensel doz çıkarımı yapılamaz. WHO >25 kesimi Asyalı gruplarda riski küçümser (yazarlar da not eder).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Greater acculturation may negatively impact immigrant bodyweight"; yeni-varışlılar ile çocuk/ergen-varışlılara hedefli obezite-önleme politikası gerekir; bulgular "uluslararası literatüre, göçmen akültürasyonunun obeziteye olumsuz etkisinin yaygınlığını" ekler; K. Afrika/Orta-Doğu + Okyanusya erkekleri özellikle savunmasızdır.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** (i) "akültürasyon zararlıdır" genellemesi için maruziyet vekili yalnızca süre/varış-yaşıdır; ölçek-akültürasyon ölçülmedi. (ii) Kadın BMI tam-ayarlıda ANLAMSIZ (+0,77, n.s.) ve erkek OR tam-ayarlıda ANLAMSIZ (1,33, n.s.) iken özet cümle bu ayrımı yumuşatır. (iii) "Hızlı yakınsama" dili boylamsal veri olmadan kurulmuştur.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) BMI öz-bildirim (D3z tavanı; etnik gruplarda bildirim yanlılığının yönü bilinmiyor — yazarlar da "further research needed" der). (2) Kesitsel: kohort-etkisi/süre-etkisi ve yaşlanma/seküler trend ayrışmaz; yazarlar boylamsal çalışmayı "further research" olarak ister. (3) Anket yalnızca İngilizce → İngilizce-bilmeyen göçmen dışlanması (Okyanusya/GDA/MENA/GDA doğumlularda anlamlı dışlanma) → seçim yanlılığı. (4) Ülke-bölge gruplaması heterojeniteyi maskeler. (5) WHO kesimi Asyalılarda riski küçültür. (6) Ek dosya/figür yok; Tablo 4'te basım hatası (kadın 10–14y Model 4d CrI üst sınırı).
- **İstatistik sorunları:** çoklu karşılaştırma düzeltmesi YOK (9 bölge × 2 cinsiyet × 2 sonlanım + süre/varış-yaşı katmanları); alt-grup hücreleri küçük (<5y erkek n~98, 5–9y n~90 → geniş CI'lar, örn. erkek 5–9y BMI CI −0,82; 2,05); MCMC CrI + klasik CI karışık raporlama; grafiklerde dağılım yok (figür zaten yok).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** GT, Avustralya NHMRC Senior Research Fellowship (ID 1003710) ile desteklenir; yazarlar "no competing interests" beyan eder; veri Melbourne Institute lisanslı (herkese açık değil).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıt değildir; ancak bulgu yönü Portekiz ulusal kesitseli (≥15y OR 1,274) ve HSE-İngiltere kuşak çalışmasıyla (Hint OR 1,76; Çin OR 3,65, 2. kuşak) aynı yöndedir; etki büyüklüğü bağlama göre değişir (Avustralya kadın OR 1,59 vs Portekiz 1,27).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — Batch-A'da deftere yazılmadı; L1 dosyası tek kayıttır)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Göçmenler varış kilolarını korur" iddiası zayıflar (süre gradyanı tersini gösterir — kesitsel sınırlarla).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (İKİNCİ ADAY — ayrı kayıt açılmadı) 1) Smith NR, Kelly YJ, Nazroo JY (2012) Eur J Public Health 22(4):508–513, DOI 10.1093/eurpub/ckr070, PMID 21697245 — HSE-İngiltere 1999+2004 ethnic-boost (Hint n=1580, Pakistan n=1858, Bangladeş n=1549, Karayip n=1472, Afrika n=587, Çin n=1559, İrlanda n=889): ÖLÇÜLMÜŞ BMI (hemşire ölçümü), G1/G2 karşılaştırması; Hint 2. kuşak OR 1,76 (1,14–2,71), Çin 2. kuşak OR 3,65 (1,37–9,78); erişim kapalı (abonelik; LSHTM deposunda tam metin yok) → ölçüm-kaliteli tamamlayıcı aday. 2) Henriques et al. (2017) BMC Public Health (Portekiz ulusal, n=31.685, ≥15y OR 1,274) — süre-eşiği tekrar adayı. 3) Delavari et al. (2013) BMC Public Health 13:458 — akültürasyon-obezite sistematik derlemesi (9 çalışma; erkeklerde pozitif, kadınlarda tutarsız).
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — Batch-A'da deftere yazılmadı) Ölçülmüş-BMI + boylamsal + süre-kuşak ayrımlı göç kohortu (öz-bildirimsiz, diyet/aktivite ölçümlü) açığı sürer; bu kayıt D3z'de kalır.
