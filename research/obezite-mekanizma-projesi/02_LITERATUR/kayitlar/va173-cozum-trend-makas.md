# VA-173 — POP trend-makas + eklemli-seri taraması (tek arama-dizesi)

## KÜNYE
- Tarih: 2026-11-04
- Alt-tur: VA-173 trend-makas (tek arama-dizesi görevi, T364)
- Atanmış sorgu (verbatim, tek dize): `TITLE_ABS:(("POP" OR "persistent organic pollutant" OR DDT OR PBDE) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI))`
- Kanallar: Europe PMC REST only (bu turda web genişletmesi YOK; zincir genişletilmedi)
- Europe PMC sorgu-iz (REST URL): `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22POP%22%20OR%20%22persistent%20organic%20pollutant%22%20OR%20DDT%20OR%20PBDE%29%20AND%20TITLE_ABS%3A%28trend%20OR%20%22time%20series%22%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20BMI%29%29&format=json&pageSize=25&resultType=core`
- Dönen / isabit: **hitCount=31** (tam dize, `resultType=core`, 2026-11-04); ilk-25 REST kaydı tarandı (`n_results=25`)
- Tam metne erişildi mi: hayır — REST başlık/meta taraması only; Fig/Tab doğrulanmadı → **TASLAK**
- Supplement okundu mu: hayır → **TASLAK + K12f** (Fig/Tab sayıları çıkarılmadı)
- Kaydeden: T364 VA-173 trend-makas taraması
- Omurga kilidi: VA-173 omurga kayıtları YENİDEN OKUNMADI; sentez/defter/ledger/Z-skoru/INDEX'e dokunulmadı

## SINIFLANDIRMA
- D kodu: D0 (tarama/kayıt; bu dosya etki tahmini üretmez; trend sayıları alıntı değildir, REST-izdir)
- E kodu: E-gözlemsel-taslak (insan-serum/süt POP serisi adayları VAR, ancak Fig-düzeyi doğrulama YOK)
- İlgili katman(lar): L2 (maruziyet-trendi / biyomonitoring)
- İlgili hipotez kartı/kartları: H-omurga dışı — OMURGA KİLİDİ: H-kartı yeniden okunmadı, ekleme/çıkarma yapılmadı
- Rakip model bağlantısı: R-trend-ikamesi (legacy-OKP düşüşü vs PBDE/ikame artışı makası; aşağıda MAKAS-TAVANI)
- K1: Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi
- Kural izi: MAKAS-TAVANI + EKLEMLİ≠AYRI + İKAME-TAVANI (BPS/BPF) işletildi (aşağıda)
- Kanıt kuralı: figür+supplement only, never abstract — bu kayıtta abstract-cümle kanıt sayılmadı; tarama başlık/REST-meta düzeyindedir, Fig/Tab hükmü YOK

## TASARIM
- Model sistemi: Literatür taraması; POP serum/süt zaman-serisi + aynı-popülasyonda POP×adipozite eklemli-analiz arandı
- n: Tarama n = 31 isabet (ilk-25 başlık/meta tarandı); Fig/Tab düzeyine inen aday = 0 (doğrulanmış Fig YOK — TASLAK)
- Süre / dönem: Sorguda tarih filtresi yok; aday dönemler REST-başlıktan izlenir (2011–2013, 2006–2009, PREDIMED elderly, İsveç anne-sütü serisi — Fig-dışı TASLAK iz)
- Maruziyet / müdahale: yok (gözlemsel tarama)
- Kontrol grubu: yok
- Randomizasyon / körleme: uygulanamaz
- Birincil sonlanım (önceden belirlenmiş): POP Fig-trend (düşüş-% + dönem + n + mutlak baz) + EKLEMLİ-analiz (aynı-popülasyonda POP-trendi × BMI/obezite joint-model/Fig/Tab) var mı?
- Ölçüm yöntemi: Europe PMC REST `hitCount` + ilk-25 başlık/meta taraması; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü YAPILAMADI → TASLAK
- Kayıt no / protokol uyumu: VA-173; T-omurgası YENİDEN OKUNMADI
- EKLEMLİ≠AYRI KURALI: Ayrı-yayınlanan trendlerin + ayrı-yayınlanan POP×obezite asosiasyonlarının yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu

## VERİ
| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **31 isabet (hitCount=31)** | Europe PMC REST, 2026-11-04, `resultType=core`, `pageSize=25` |
| İlk-pencere taraması | 25 başlık/meta | aynı gün, REST `resultList.result[0:25]` |
| Fig/Tab düzeyinde doğrulanmış POP serum/süt-trendi | **0 (TASLAK — Fig okunmadı)** | bu turda Fig çıkarımı YOK |
| Aynı-popülasyonda POP×adipozite joint-model (aynı Fig/Tab/model) | **0 (bulunamadı)** | ayrı-satır, eklemli≠ayrı kuralı — joint-count=0 |

### İlk-25 ekran (REST başlık/meta; Fig-hükmü YOK, TASLAK)
- Sınıf etiketleri: `POP-YANLIŞ` = pelvik-organ-prolapsusu (bare-"POP" kısaltma çarpması); `POP-AYRI` = POP×obezite/diyabet asosiasyonu (trend-eğrisiyle birleştirme YOK); `POP-TREND-ADAY` = temporal/trend başlıklı POP biyomonitoring (Fig-doğrulamasız aday); `İLGİSİZ` = sorgu-gürültüsü
- 01 | PPR1286337 (2026, preprint) — pelvik-organ-prolapsus pilot — `POP-YANLIŞ`
- 02 | PPR1077566 (2025, preprint) — pelvik-organ-prolapsus GBD 1990–2021 trend+projeksiyon — `POP-YANLIŞ` (trend kelimesi prolapsus-trendi, kimyasal POP DEĞİL)
- 03 | PMID:40187397 (2025) — organoklorin pestisit kullanımı + Y-kromozom mozaik kaybı, çiftçi — `POP-AYRI` (trend YOK, obezite-joint YOK)
- 04 | PMID:41579675 (2026, OA) — pestisit + insidan diyabet, Agricultural Health Study 1993–2021 — `POP-AYRI` (kohort asosiasyon, serum-trend eğrisi YOK)
- 05 | PMID:39432077 (2024) — laparoskopik vs robotik sakrokolpopeksi, pelvik-organ-prolapsus — `POP-YANLIŞ`
- 06 | PMID:34302515 (2022) — vajinal gevşeklik/pelvik-organ-prolapsus — `POP-YANLIŞ`
- 07 | PPR784605 (2024, preprint) — DDE + diyabet-riski + FTO-etkileşimi, Pro-Saude Brezilya — `POP-AYRI` (DDE×diyabet, trend YOK)
- 08 | PMID:32780173 (2021) — BMI + prolapsus-reoperasyon riski, Danimarka kohort 2010–2016 — `POP-YANLIŞ`
- 09 | PMID:35081303 (2022, OA) — düşük-doz POP + mitokondriyal fonksiyon (insan+in-vitro) — `POP-AYRI` (mekanistik, trend YOK)
- 10 | PMID:33333402 (2021) — PBDE serum, alev-geciktirici üretim-bölgesi, tiroid/karaciğer — `POP-AYRI` (kesit, trend-eğrisi YOK)
- 11 | PMID:30685785 (2019) — pelvik-organ-prolapsus epidemiyoloji, kırsal Çin — `POP-YANLIŞ`
- 12 | PMID:29477570 (2018) — POP + T2D prospektif, Nurses' Health Study II — `POP-AYRI` (prospektif asosiasyon, trend YOK)
- 13 | PMID:30532576 (2018, OA) — semptomatik pelvik-organ-prolapsus obez Çin-kadın — `POP-YANLIŞ`
- 14 | PMID:23512307 (2013, OA) — in-utero DDT/DDE + 7-yaş obezite, CHAMACOS — `POP-AYRI` (prospektif kohort asosiasyon; trend-eğrisiyle birleştirme YOK → eklemli DEĞİL)
- 15 | PMID:25173983 (2014) — birikmiş POP + serum-lipid/obezite, Güney-İspanya erişkin kohort — `POP-AYRI` (kesit asosiasyon; trend YOK → eklemli DEĞİL)
- 16 | PMID:33248780 (2021) — Kanarya-Adaları yaşlı PREDIMED/PREDIMED-Plus POP temporal-trend — `POP-TREND-ADAY` (başlıkta temporal-trend VAR; Fig/n/dönem doğrulanmadı → TASLAK; joint Fig YOK)
- 17 | PMID:33823189 (2021) — İsveç anne-sütü organoklor/organobrom temporal-trend yavaşlıyor mu? — `POP-TREND-ADAY` (Fig-doğrulamasız aday → TASLAK; joint Fig YOK)
- 18 | PMID:22681243 (2012) — kan POP + prediyabet/diyabet, Katalonya genel-popülasyon — `POP-AYRI` (kesit, trend YOK)
- 19 | PMID:25155891 (2014) — Şanghay anne-sütü/infant-formula polibromlu-bifenil-eter temporal-trend + alım/risk — `POP-TREND-ADAY` (Fig-doğrulamasız aday → TASLAK; joint Fig YOK)
- 20 | PMID:28432626 (2017) — Danimarka nullipar gebe serum lipofilik-POP temporal-trend 2011–2013 — `POP-TREND-ADAY` (Fig-doğrulamasız aday → TASLAK; joint Fig YOK)
- 21 | PMID:21975164 (2012) — Aşağı-Saksonya anne-sütü PBDE time-trend 2006–2009 — `POP-TREND-ADAY` (Fig-doğrulamasız aday → TASLAK; joint Fig YOK)
- 22 | PMID:24759782 (2014) — diyet-PCB alımı + obezite-riski, SUN projesi — `POP-AYRI` (prospektif asosiasyon, trend YOK → eklemli DEĞİL)
- 23 | PMID:24191194 (2013, OA) — obezite/diyet/aktivite vs astım, kırsal çocuk — `İLGİSİZ` (POP-kimyasal YOK)
- 24 | PMID:18707752 (2008) — prenatal dioksin + kız-meme-gelişimi gecikmesi, longitudinal — `POP-AYRI` (gelişim-sonlanımı, trend YOK)
- 25 | PMID:23857032 (2013) — İtalyan genel-popülasyon 8 öncelikli organoklor pestisit serum — `POP-AYRI` (kesit maruziyet-envanteri, trend YOK)
- Özet: `POP-YANLIŞ`=7/25 (%28 bare-"POP" kısaltma gürültüsü); `POP-TREND-ADAY`=5/25 (No.16,17,19,20,21 — hepsi Fig-doğrulamasız TASLAK); `POP-AYRI`=12/25; `İLGİSİZ`=1/25

### EKLEMLİ-satır (ayrı tutulur) — joint-count=0
- Aynı-popülasyonda POP-trendi × BMI/obezite joint-model (aynı kohortta serum/süt-trend + adipozite sonlanımını birlikte modelleyen analiz, aynı Fig/Tab/model): **bu 25'lik pencerede 0; aday-trendlerin (No.16,17,19,20,21) + ayrı-asosiasyonların (No.14,15,12,22) yan-yana-konması eklemli sayılmaz**
- MAKAS-TAVANI: Legacy-OKP (DDT/DDE) düşüşü + PBDE/ikame artışı makası REST-başlıktan okunamaz; net-POP-yükü çıkarımı YASAK — tavan aşılamaz (mutlak baz + dönem + n + Fig-eğrisi olmadan makas-kapanışı hükmü YOK)
- İKAME-TAVANI (BPS/BPF): Bu POP kaydı bisfenol-tavanını KALDIRMAZ — "DDT/PBDE düştü → BPA-free güvenli" okuması YASAK; BPS/BPF östrojenik+adipojenik sinyal tavanı VA-183'te tutulur, buraya taşınamaz

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (ham-veri okuması): Atanmış dize 31 dönüyor; ilk-25'te Fig-düzeyinde doğrulanmış POP-trend YOK (5 trend-adayı TASLAK). POP×adipozite joint-analiz 0. K6 bu turda yalnızca `tanımlayıcı-taramа` düzeyinde işletilir; adipozite-etkisi için `hüküm yok`.
- K7 (yorum-katmanı, K1 tavanıyla): Ters-nedensellik (obezite→lipofilik-POP dağılım-hacmi/sequestrasyon) + tek-spot/tek-matris tavanı trend kaydında dışlanamaz; joint-model yokluğunda nedensellik kurulamaz. Komorbidite-altgrup farkları varsa hastalık→POP ters-yönü açık bırakılır.
- K8 kontrolü: VERİLEMEDİ — baz + dönem + n + mutlak iz Fig/Tab'dan alınmadı (REST-meta only) → TASLAK; ham LSGM/GM/medyan tablosu bu kayda kopyalanmadı
- Ne gösteriyor: Sorgu POP-kısaltma çarpması nedeniyle %28 prolapsus-gürültüsü taşıyor; gerçek-kimyasal POP-trend adayları (No.16,17,19,20,21) Fig-doğrulamasız aday olarak izde tutulur
- Ne göstermiyor: POP-trend varlığı maruziyet-azalışı demek DEĞİLDİR (makas-tavanı); trend varlığı adipozite-etkisi demek DEĞİLDİR (eklemli-yokluğu)

## YAZAR İDDİASI
- Bu tarama-kaydında yazar-iddiası YOK — REST başlık/meta taraması iddia üretmez; abstract-cümleler bilerek alınmadı (figür+supplement-only kuralı)
- Kayıt notu: No.14/15/12/22 gibi ayrı-asosiasyon makalelerin discussion-iddiaları K6'dan ayrık tutulur, bu kayda taşınmadı

## ZAYIFLIKLAR VE UYARILAR
- TEK-SPOT/TEK-MATRİKS-TAVANI (yapısal): Lipofilik-POP'lar için tek-serum/süt + lipid-düzeltme BMI ile sahte ilişki üretebilir; trendi hastalıkla birleştirmeyi yasaklar — joint-model şartı bu yüzden kondu
- Sorgu-duyarlılığı: Bare-`"POP"` tokeni pelvik-organ-prolapsus'u çekiyor (7/25); `TITLE_ABS` tam-metinde geçen serileri kaçırır; Fig/Tab yalnızca REST-izde kontrol edilemedi
- TASLAK + K12f: 5 trend-adayının (No.16,17,19,20,21) tam-metni + supplementi okunmadı; sayısal GM/medyan/deteksiyon-tablosu çıkarılmadı; kapalı-tam-metne ihtiyaç duyulursa TASLAK sayılıp sayısal çıkarım yapılmaz
- İstatistik: `hitCount=31` sorgu-anlık izdir, gün-içi değişebilir; citedByCount/OA bayrakları REST-anlık izdir
- Finansman / çıkar çatışması (K11): taranmadı (tek arama kaydı)
- Tekrarlanabilirlik (K10): Sorgu-dizesi (verbatim) + tarih (2026-11-04) + `hitCount=31` + REST URL verildi; Europe PMC REST ile tekrarlanabilir
- Omurga kilidi: VA-173 omurgası yeniden okunmadı; sentez/defter/ledger/Z-skoru/INDEX'e dokunulmadı

## BAĞLANTILAR
- Bu çalışmanın desteklediği iddia(lar): yok (taslak tarama; REST-izi iddia üretmez; VA-173 hükmü sentezde verilir)
- Bu çalışmanın zayıflattığı iddia(lar): yok
- Kaynak madenciliğinden çıkan, Fig-düzeyinde okunacak adaylar (TASLAK, öncelik-sırasız): PMID:33248780 (Kanarya PREDIMED temporal-trend, Tab/Fig + n/dönem); PMID:33823189 (İsveç anne-sütü temporal-trend); PMID:25155891 (Şanghay süt/formula temporal-trend + alım); PMID:28432626 (Danimarka gebe 2011–2013 serum-trend); PMID:21975164 (Aşağı-Saksonya süt PBDE 2006–2009)
- Açtığı veri açığı: VA-173 falsifikatörüne not — makas: legacy-OKP düşüş-adayları VAR (TASLAK) + PBDE/ikame-makası Fig-dışı; aynı-popülasyonda POP×adipozite **eklemli-analiz YOK (joint-count=0/25)**. TASLAK/Fig bayrağı: TASLAK (Fig+supplement doğrulanmadı).
