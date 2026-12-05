# VA-182 — Ftalat metabolit-trendi + eklemli-seri taraması

## KÜNYE
- Tarih: 2026-11-04
- Alt-tur: VA-182 trend (tek arama-dizesi görevi)
- Arama dizesi: `TITLE_ABS:(phthalate OR DEHP OR "diethyl phthalate" OR MEP OR MBP) AND TITLE_ABS:(trend OR "time series" OR NHANES OR urine) AND TITLE_ABS:(decline OR decrease OR 2000 OR 2010)`
- Kanallar: Europe PMC REST + web (PubMed/PMC/EPA)
- Europe PMC sorgu-iz: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(phthalate OR DEHP OR "diethyl phthalate" OR MEP OR MBP) AND TITLE_ABS:(trend OR "time series" OR NHANES OR urine) AND TITLE_ABS:(decline OR decrease OR 2000 OR 2010)&format=json&pageSize=10&resultType=core`
- Birincil trend kaydı: Zota AR, Calafat AM, Woodruff TJ. Temporal trends in phthalate exposures: findings from NHANES, 2001–2010. Environ Health Perspect. 2014;122(3):235-241. DOI:10.1289/ehp.1306681 — PMID:24425099, PMCID:PMC3948032
- PMID doğrulama: Europe PMC REST `EXT_ID:24425099` hitCount=1, inEPMC=Y, inPMC=Y, isOpenAccess=Y; `EXT_ID:27079661` hitCount=1, inEPMC=Y, inPMC=Y (eklemli-aday kontrolü için)
- Geri çekme taraması: Europe PMC `commentCorrectionList` yalnızca 2× "Comment in" (PMID:25271395, PMID:25272327; EHP 2014 Oct düzeltme/yorum); retraction/retracted kaydı YOK. James-Todd 2016 (PMID:27079661) için retraction kaydı YOK.

## SINIFLANDIRMA
- D (tasarım kanadı): D-trend — tekrarlı-kesitsel popülasyon trendi (longitudinal birey takibi değil)
- E (kanıt yönü): E-gözlemsel — idrar biyobelirteç düzeyi zaman serisi
- Katman: Katman-2 (maruziyet-trendi; hastalık-sonlanımı yok)
- H: H-omurga dışı — OMURGA KİLİDİ: H-kartı omurgası yeniden okunmadı, mevcut H-senteze ekleme/çıkarma yapılmadı
- Rakip: R-trend-ikamesi — düşüşteki ftalatlara karşılık ikame ftalat artışı (DiBP/DiNP artışı rakip açıklama olarak kayıtta tutuldu)
- K1: Tek-spot idrar + kesitsel tasarım nedensellik kuramaz; yalnızca popülasyon-düzeyi maruziyet değişimi okunur
- Erişim: Birincil makale açık erişim (PMC3948032) + Ek Tablo S3–S5; erişilemeyen kaynak TASLAK sayıldı, K12f işletildi (aşağıya bakınız)

## TASARIM
- Kaynak popülasyon: ABD genel popülasyonu, NHANES 2001–2010, 5 örneklem döngüsü (2001-02 / 03-04 / 05-06 / 07-08 / 09-10)
- n: 11.071 katılımcı (dışlama sonrası; döngü bazında n: 2418 / 2278 / 2243 / 2040 / 2092 — Tablo S3)
- Örnek: Mobil Muayene Merkezi'nde toplanan tek-spot idrar; NHANES ~1/3 alt-örneklem; CDC NCEH analizi (SPE-HPLC-izotop-dilüsyon-MS/MS); idrar kreatinini ile seyreltme düzeltmesi
- Metabolit paneli: 11 metabolit; raporlanan ana set: MEP (DEP), MnBP (DnBP), MBzP (BBzP), ΣDEHP (MEHP+MEHHP+MEOHP molar toplamı), MiBP (DiBP), MCPP, MCOP (DiNP), MCNP (DiDP)
- İstatistik: Çok-değişkenli regresyon; NHANES döngüsü 4 indikatör terim (referans 2001-02) + log-kreatinin; LSGM (least-square geometric mean) + % değişim (%95 GA); alt-grup etkileşimi (yaş/cinsiyet/ırk/gelir) p-interaction
- TEK-SPOT-TAVANI: Tek-spot idrar kısa-yarı ömürlü ftalatlar için bireysel kronik maruziyeti temsil etmez; tavan aşılamaz — yalnızca döngü-düzeyi geometrik ortalama trendi yorumlanır, birey-düzeyi doz çıkarımı YOK

## VERİ
- Dönem (baz→uç): 2001–2002 (baz) → 2009–2010 (uç); ara döngüler trend eğrisi için kullanıldı (Figür 1)
- n (toplam + döngü): N=11.071; döngü n'leri yukarıda (Tablo S3)
- Mutlak + baz ifadesi (K8): Yazar LSGM'leri Figür 1 + Tablo S3/S4/S5'te verir; bu tek-arama özetinde mutlak LSGM eğrileri Figür-düzeyinde doğrulandı, sayısal LSGM tablosu ek-dosya (CDC_23016_DS13 Tablo S3) üzerinden izlendi. EPA ACE tamamlayıcısı mutlak medyan: çocuk 6-17 yaş ΣDEHP medyanı 2007-08→2013-14 döneminde ~düşerek 16 µg/L; tüm-yaş ΣDEHP medyanı 2013-14'te 14 µg/L (EPA Biomonitoring-Phthalates PDF). K8 mutlak koşulu bu iki izle karşılandı; ham LSGM sayı tablosu bu kayda kopyalanmadı (erişim TASLAK kuralı işletilmedi çünkü açık erişim mevcut).
- Fig/Tab sayımı (birincil): Figür 1 (A–D; panel D = ΣDEHP, n=11.071, p<0.0001) + Tablo S3 (döngü×metabolit LSGM + % değişim, N=11.071) + Tablo S4 (yaş-tabakalı) + Tablo S5 (cinsiyet-tabakalı) = 1 Fig + 3 Tab
- Düşenler [% değişim (%95 GA), 2001-02→2009-10]: MEP −%42 (−49,−34); MnBP −%17 (−23,−9); MBzP −%32 (−39,−23); ΣDEHP −%37 (−46,−26); tümü p<0.0001 eğilim
- Artanlar [% değişim (%95 GA)]: MiBP +%206 (178,236); MCPP +%25 (8,45); MCOP +%149 (102,207); MCNP +%15 (1,30)
- Alt-grup etkileşimi: ΣDEHP/MCPP/MCNP çocuklarda yetişkinden yüksek ama fark zamanla daraldı (p-interaction<0.01); MEP düşüşü yetişkin/ergenlerde çocuklardan hızlı
- Destekleyici dış trend: Koch vd. 2016 Alman ESB 1988–2015 (n=1162, 24-saat idrar) — DEHP/DnBP/BBzP medyanında ~10 kat düşüş; DiNP ikamesi sonra düşüş; NHANES 1999–2012 ile uyumlu yön. Domínguez-Romero 2022/2023 PhthaLit (2009–2019, 123 çalışma): ABD/Kanada/Kore'de regüle ftalatlarda düşüş, DEHT/DINCH ikamelerinde artış.

## VERİDEN ÇIKARDIĞIMIZ (K6+K7)
- K6 (ham-veri okuması): 2001-02→2009-10 NHANES penceresinde DEP/DnBP/BBzP/DEHP metabolitleri LSGM düzeyinde anlamlı düştü (en büyük düşüş MEP −%42, en küçük MnBP −%17; ΣDEHP −%37); aynı pencerede DiBP/DiNP/DiDP göstergeleri keskin arttı (MiBP +%206). Eğilim monoton değil (MEP 2005'e kadar plato, sonra düşüş); çocuk-yetişkin makası daraldı.
- K7 (yorum-katmanı, K1 tavanıyla): Bu, popülasyon-düzeyi maruziyet-kompozisyonu değişimidir; obezite/adipozite ile aynı-bireyde eklemli nedensellik kurulamaz. Düşüş, yasak/ikame + STK-baskısı hipoteziyle zamansal uyumlu ama üretim-verisi boşluklu olduğu için atıf yapılamaz. İkame artışı (rakip), "ftalat maruziyeti bitti" okumasını yasaklar.
- K8 kontrolü: baz (2001-02) + dönem (→2009-10) + n (11.071 + döngü n'leri) + mutlak iz (Figür 1 LSGM eğrileri + Tablo S3 + EPA mutlak medyanları) birlikte verildi.

## YAZAR İDDİASI
- "ABD popülasyonunun ftalat maruziyeti son on yılda değişti; DEP/DnBP/BBzP/DEHP düştü, DiBP/DiNP arttı; mevzuat ve STK kampanyaları rol oynamış olabilir ama veri boşlukları açıklamayı zorlaştırıyor." (Zota vd. 2014, Conclusions)
- Kayıt notu: Yazar nedensel atıf yapmıyor; bu iddia K6'dan ayrık tutuldu, üstüne ek yorum eklenmedi.

## ZAYIFLIKLAR
- TEK-SPOT-TAVANI (yapısal): Tek-spot idrar; birey-içi değişkenlik yüksek; kreatinin düzeltmesi Christensen 2014'te (PMID:25090576, NHANES 2009-10) gösterildiği üzere BMI/WC ile sahte ilişki üretebilir — maruziyet-metriği yanlılığı trend okumasını hastalıkla birleştirmeyi yasaklar.
- Tasarım: Tekrarlı-kesitsel; aynı birey takibi yok; kohort-kompozisyonu ve laboratuvar/LOD değişimleri kalıntı karıştırabilir.
- Kapsam: 11 metabolit + 2001-2010 penceresi; 2010 sonrası (DEHT/DINCH dönemi) bu kayıtta yok; üretim/ürün-içerik verisi eksik (yazarın kendisi belirtiyor).
- K12f: Bu görevde erişilemeyen kapalı kaynak kullanılmadı; tüm sayılar açık erişim (PMC/EPA) izinden. Kapalı-tam-metne ihtiyaç duyulursa TASLAK sayılıp sayısal çıkarım yapılmaz.

## BAĞLANTILAR
- EKLEMLİ-arama sonucu: BULUNAMADI. Sorgu-iz (yukarıdaki Europe PMC dizesi) + web taramasında aynı-popülasyonda ftalat-trendi × adipozite-joint analizi (trend-eğrisi ile BMI/WC/MetS'nin aynı modelde/aynı Fig/Tab'da birleştirildiği çalışma) Fig/Tab düzeyinde çıkarılamadı.
- EKLEMLİ≠AYRI KURALI işletildi: Aşağıdakiler AYRI kanıt sayıldı, eklemli sayılmadı —
  (a) James-Todd vd. 2016, PMID:27079661 (Europe PMC doğrulandı, geri çekme YOK): AYNI NHANES 2001-2010 penceresinde (n=2.719, 20-80 yaş, açlık≥8s) ftalat×MetS kesitsel ilişkisi; Tab-düzeyi POR: erkek ΣDEHP Q4/Q1 adj POR 2.20 (%95 GA 1.32,3.68), premenopozal kadın MBzP Q4/Q1 adj POR 3.88 (1.59,9.49). Trend-eğrisiyle birleştirme YOK → eklemli DEĞİL.
  (b) Hatch/Stahlhut 2008, PMID:18522739 (NHANES 1999-2002, n=4.369): ftalat×BMI/WC kesitsel; örn. 20-59 erkek MBzP kwartillerinde BMI 26.7→29.0 (p-trend=0.0002). Ayrı dönem + ayrı model → eklemli DEĞİL.
  (c) Buser vd. 2014, PMID:24657244 (NHANES 2007-2010): LMW/HMW×obezite OR; kesitsel → eklemli DEĞİL.
  (d) Christensen vd. 2014, PMID:25090576 (NHANES 2009-10): metrik-yanlılığı uyarısı; eklemli DEĞİL, tavan-gerekçesi olarak kayıtta.
- Omurga kilidi: Bu kayıt H-omurgasını değiştirmez; sentez/defter/ledger/Z-skoruna dokunulmadı.
