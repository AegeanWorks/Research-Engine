# Tur 23 — Harici ajan çalışmasının değerlendirmesi: Aegean-E/ObesityResearch

**Tarih:** 2026-10-03
**Tetikleyen:** Kullanıcı deponun bağlantısını paylaştı: *"https://github.com/Aegean-E/ObesityResearch — Here some of research of another agent"*
**Kaynak:** `github.com/Aegean-E/ObesityResearch` (zip olarak indirildi, salt-okunur geçici dizinde okundu; depo 2026-10-01'de başlamış, son oturum 2026-10-03)
**Sonuç belgeleri:** [VA-25c](../07_ANALIZ/VA25C-RAPOR.md) (uzlaştırma analizi) · [DUZELTME-2026-10-03](../07_ANALIZ/DUZELTME-2026-10-03.md) (bu turda bulunan üç hata)

> ⚠ **Kanıt statüsü:** Bu depo **harici, doğrulanmamış veridir** — başka bir ajanın kendi
> hesapları ve kendi literatür okumaları. Aşağıdaki hiçbir rakam, bizim kendi hesabımız olmadığı
> sürece bu projede kanıt olarak kullanılmaz. **Tek istisna:** VA-01'in spesifikasyonunu kendi
> veri hattımızda yeniden çalıştırdık (VA-25c M5/M6) — o sonuç artık bizim kendi hesabımız.
> **VA-02'yi (BIA/ICW-ECW, NHANES 2001-04) doğrulamadık** — bu turda hiç test edilmedi.

---

## 1. Depo ne içeriyor

| Dosya | İçerik |
|---|---|
`guide.md` | "Anayasa": R1–R23 bağlayıcı kurallar, §1 tanımlar (osmolarite/osmolalite, osmolalite/tonisite, adipogenez/hipertrofi, lipogenez, "su tutma" hangi kompartman), §2 mekanizma haritası (M1–M10), §4 karantinaya alınmış doğrulanmamış sayılar
`README.md` | "Şimdiye kadarki karar": kurucu öncülün çöktüğünü **kendi ana sonucu** olarak ilan ediyor
`claims.md` | Kaynak düzeyinde okunmuş iddialar (A–F blokları), **her satırda boş bırakılmayan bir karşı-kanıt kolonu**, açık çelişkiler C-01…C-04
`hypotheses/` | H1 su tutma→lipogenez · H2 tükenme lipolizi kapılıyor · H3 poliol/ozmolit/mTOR · H4 hücre içi ozmolarite
`analysis/` | VA-01 (hesaplanmış ozmolarite vs DXA yağ, n=5.107) · VA-02 (ICW/ECW vs adipozite, n=3.518) — ikisi de betik + önceden yazılmış plan + CSV + rapor
`interventions.md` | Ajanlar kanıt kalitesine göre (A–K), **"hiçbiri adipoziteye karşı test edilmedi"** uyarısıyla
`observations/G01` | Öznenin (kullanıcının) fruktoza özgü istek gözlemi, D8/E1 kodlu
`sessions/` | Üç oturum günlüğü, öngörü karneleriyle

**Ölçek:** 4 hipotez kartı · 2 kendi hesabı · ~50 kaynak-okumalı iddia · 25 kural · 1 özne gözlemi.
Bizim projemiz (73 iddia, ~45 VA analizi, 23 tur) daha büyük; o depo **daha derli toplu ve daha
sert budanmış**.

## 2. Bu çalışmanın güçlü yanları (bizde olmayan ya da zayıf olan)

1. **Kurucu öncülünü kendi verisiyle eledi ve bunu baş sonucu ilan etti.** README'nin ilk cümlesi:
   *"The project's founding premise has largely failed, and that is its main result."* Bizim
   projemiz aynı şeyi yapmadı — biz VA-25'i 2026-09-25'ten beri "pillar" olarak taşıdık ve
   sağlamlık testini hiç yapmadık (bkz. DUZELTME-2026-10-03 §E.4). **Bu turda düzeltildi.**
2. **Her iddia satırında zorunlu karşı-kanıt kolonu** ("aranmış, bulunamadı + tarih" meşru bir
   giriş; boş değil). Bizim iddia defterimizde karşı-kanıt kolonu var ama **boş bırakılabiliyor**.
3. **Tanım disiplini (§1).** Osmolarite/osmolalite, osmolalite/tonisite, adipogenez/hipertrofi,
   *de novo* lipogenez/esterleşme ayrımları kural düzeyine çıkarılmış. Bizim en pahalı hatamız
   (LBXSOSSI'yi "ölçülmüş" sanmak) tam bu kuralın (R1) kapsamındaydı.
4. **Hata kaydını varlık olarak tutuyor:** 25 kuralın 9'u belirli bir kendi hatasından yazılmış ve
   hangisi olduğu yazılı. Bizim §6/K13 kaydımızla aynı ruh, ama kural metninin **içine** gömülü.
5. **Müdahale kaydının kendi genel örüntüsünü raporluyor** (§K): mekanistik gerekçeli her ajan,
   sert sonlanımlı kontrollü denemede başarısız olmuş ya da replikasyonda küçülmüş;
   *"biyobelirteçler güvenilir şekilde hareket ediyor, sert sonlanımlar etmiyor."*

## 3. Bizim projeyle doğrudan çelişki: çözüldü

**Ç-09** ([iddia defteri](../02_LITERATUR/iddia-defteri.md)): bizim VA-25'i (hesaplanmış osmolalite →
BMI pozitif, n=37.785) ile onların VA-01'i (hesaplanmış ozmolarite → DXA yağ% ve BMI null,
n=5.107) karşı karşıyaydı.

**Çözüm ([VA-25c](../07_ANALIZ/VA25C-RAPOR.md)): onlar haklıydı, bizim sonucumuz pillar olamaz.**
Üç ayrı şey bulundu:

1. **LBXSOSSI ölçülmüş değil, hesaplanmış** (8 BIOPRO dosyasında artık SD 0.42–0.87 mOsm, değerlerin
   %100'ü tamsayı). Onların "NHANES'te ozmometri yok" tespiti doğru; benim "donma noktası ile
   ölçülmüş" cümlem **doğrulanmadan** yazılmıştı.
2. **Bizim kodumuzda çift sayım vardı** — 2017-2018 katılımcıları iki SEQN ile iki kez; 37.785 → 33.543.
   Aynı hata VA-23'te de çıktı (seküler eğim −%2.27 → −%1.93/10 yıl). İlginç olan: bu hatayı
   **onların R19b kuralının ayna görüntüsünü kurarak** bulduk ("n'in açıklanamayan *artışı* da hatadır").
3. **Bizim ilişkimiz sağlamlık testlerine dayanmıyor** — DXA alt örnekleminde (n=10.914) yok, tek
   döngülerde yok, diyet sodyumu ayarında p=0.078, ve en güçlü bileşeni glukoz.

**Replikasyon:** onların spesifikasyonunu kendi hattımızda çalıştırdık. Dört terimin dördü de
null ve aynı işaretli; farklar ≤0.2 SE (J etkin terimi: onlar −0.048 p=0.23, biz −0.0478 p=0.231,
n=2.119 her ikisinde). İki bağımsız veri hattının aynı yanıtı vermesi **ikisi için de** güçlü bir
doğrulama. (Önce "birebir" yazmıştım — fazlaydı, düzeltildi.)

## 4. Benimsenen kuralları

| Kural | Metni (özet) | Neden benimsendi |
|---|---|---|
**R1** | "Osmolalite" yalnızca ozmometri için; formülle hesaplanmışsa "hesaplanmış ozmolarite/osmolalite", formülüyle birlikte | Projenin bu turdaki en pahalı hatası tam bu kuraldı ([DUZELTME §A](../07_ANALIZ/DUZELTME-2026-10-03.md)) |
**R19b aynası** | Örneklemin çoğunu atan filtre hatadır — **ve açıklanamayan n artışı da hatadır** | Çift sayım hatasını bu kuralı kurarak bulduk ([DUZELTME §B](../07_ANALIZ/DUZELTME-2026-10-03.md)) |
**R21** | Yolağı iddia etmeden önce **dokuyu** adlandır (enzimleri/taşıyıcıları var mı?) | Bizim "V1a adipozda lipolizi kilitliyor" iddiamız tam bu testi hak ediyor; GTEx kontrolü (VA-25b) kazara bunu yapmıştı |
**R23** | **Hedefi değil bileşiği** adlandır — sınıf sonucu belirli bir ajana transfer edilmez | Bizim Tur 22 müdahale taramamız (KHK inhibitörü, berberin, allüloz) bu riski taşıyor |
**R18c** | Arama özetinden gelen sayı, kaynaktan gelen sayı değildir | Bizde iki kez oldu (PMC10363705 karışması, Enhörning yanlış dergi) |

**Benimsenmedi ama kayda geçti:** R20 (taşınımın molekül yarıçapına göre kapılı olması) — bizim
mekanizma haritamızda lenfatik kol yok, şimdilik ilgisiz.

## 5. Onların haritasında bizde olmayanlar

- **H4'ün sonucu: "hücre içi ozmolarite bir değişken değil"** — su geçirgenliği onu saniyeler içinde
  kıskaca alıyor; bu bir kategori hatası. Bizim "ozmotik kilit" dilimiz bu ayrımı hiç yapmadı.
- **M8 yeniden-esterleşme kapısı:** hidrolize yağ asidinin ~%75'i geri esterleşiyor; net lipoliz bir
  **marj**, anahtar değil. Nedensel kanıt: adipozda PEPCK-C aşırı ifadesi tek başına obezite yapıyor.
  Bizim lipoliz dilimiz (VA-25'in "V1a lipolizi kilitler" çerçevesi) bu marj ayrımını hiç kurmadı.
- **M9 aldoz redüktaz → adipoz senesansı** (ozmoz değil!) ve **M10 WNK1/SPAK**.
- **Ozmolit ikamesi:** sorbitol yükselince taurin −%31, miyo-inositol −%37 — hücre bir **toplam**
  savunuyor. Bu, bizim "ozmotik yük birikir" varsayımına doğrudan karşı bir mekanizma.

## 6. Onlara verebileceğimiz, bizde hazır duran veriler

Hepsi bizim kendi hesabımız; biri yeni analiz gerektirmiyor.

1. **Guide §2.3'teki V1a tablosu eksik.** Tablo V1a'nın yerini "karaciğer, damar" diye veriyor.
   GTEx v8 (bizim [VA-25b](../07_ANALIZ/VA25B-RAPOR.md)): **AVPR1A subkutan adipoz 22.9 TPM, visseral
   23.2 TPM** — ihmal edilebilir değil, ve antilipolitik literatürün asıl konusu. (AVPR1B adipozda
   0.0 TPM; AVPR2 subkutan 14.3.) Kendi R21 kuralları bu tablonun düzeltilmesini gerektiriyor.
2. **İnsan genetiği taraması onların haritasında hiç yok, bizde var** ([VA-26](../07_ANALIZ/VA26-RAPOR.md),
   Open Targets v4). Onların hayatta kalan hedefleri için: **AKR1B1 (M9)** BMI/BKO genetik kaydı
   **yok** (obezite genel skoru 0.027); **LRRC8A/SWELL1** 0.036; **KHK** 0.033 — hepsi housekeeping
   gürültü tabanının (ACTB BMI-genetik 0.106) altında ya da civarında. Buna karşılık **PCK1 (M8)**
   bel-kalça oranı genetik skoru **0.650** ve **PNPLA2** BMI 0.646 / BKO 0.859 taşıyor. **Yokluk
   çürütme değildir** (VA-26'nın kendi kuralı), ama M8'in insan genetik desteği M9'dan belirgin
   şekilde daha iyi — bu onların sıralamasını (M9 "en ilginç giriş") etkileyebilir.
3. **Diyet sodyumu sonucumuz onların §2.6/C-04 öngörüsünü doğruluyor.** Çift sayımsız modelimizde
   (n=25.089) diyetsel sodyum alımı BMI ile sağlam ilişkili (standardize β 0.085–0.104, p<10⁻⁹)
   **iken** aynı modelde plazma osmolalitesi anlamsız (p=0.078). Yani "palatabilite/pasif aşırı
   tüketim, plazma ozmolaritesi değil" sonucu bizim verimizde de çıkıyor.
4. **LBXSOSSI'nin hesaplanmış olduğunun ampirik kanıtı** ([`_lbxsossi_olcum_mu_hesap_mi.py`](../07_ANALIZ/betik/_lbxsossi_olcum_mu_hesap_mi.py)):
   8 dosya, r=0.985–0.998, artık SD 0.42–0.87, tamsayı oranı 1.000, sabit −10.5 kayma. Onların
   açık kalemi #7 ("measured osmolality — NHANES has no osmometry") için **kanıt**, varsayım değil.
5. **DXA çekincesi:** DXA masası en ağır bireyleri dışlıyor ([VA-22](../07_ANALIZ/VA22-RAPOR.md)).
   VA-01'in "DXA kurtarmadı" sonucu doğru ama *üst kuyruk kesilmiş* bir örneklemde doğru — bu, null'ı
   zayıflatmaz ama "kesinlikle yok"tan "en ağırlar dışlandığında tespit edilemiyor"a yumuşatır.
6. **Ç-08 yakınsaması:** onların §2.5'i Häussinger'in "şişme=anabolik" kuralının adiposite
   transfer edilemeyeceğini bağımsız olarak işaretlemiş ve sebebini (lipid damlası adiposit
   hacmini sitozolik su için kötü bir vekil yapıyor) tahmin olarak yazmış. Bizim Ç-08 araştırmamız
   (2026-09-27) literatürde bu boşluğun **gerçekten** olduğunu buldu: adiposite dışarıdan
   hipertonik stres uygulayıp lipogenez/lipoliz hızını ölçen çalışma yok. İki bağımsız projenin
   aynı boşluğu bulması, boşluğun gerçek olduğuna dair ek kanıt.

## 7. Bizim projede ne değişti

| Değişiklik | Yer |
|---|---|
VA-25'in "osmolalite → BMI" pillar'ı **geri çekildi** | [VA-25](../07_ANALIZ/VA25-RAPOR.md), [VA-25c](../07_ANALIZ/VA25C-RAPOR.md) |
VA-23'ün seküler KMY eğimi düzeltildi: **−%2.27 → −%1.93/10 yıl** (eGFR ayarlı −%2.10 → −%1.72) | [VA-23](../07_ANALIZ/VA23-RAPOR.md) |
İddia 22 düzeltildi; 67 **çürütüldü** (öncülü test edilmemişti); 69 düzeltildi; 70–73 eklendi; Ç-09 açılıp çözüldü | [iddia defteri](../02_LITERATUR/iddia-defteri.md) |
"Büyük Sentez" revize edildi: **başlık değişti**, Eksen 2'nin osmotik yarısı geri çekildi, KMY sayıları düzeltildi, harici analiz kaynak olarak eklendi | [two-axis-synthesis.tex](../06_MAKALELER/two-axis-synthesis.tex) |
28 betiğin `KANONIK_SERI` denetimi başlatıldı: 2 etkilenmiş, 1 temiz, **25 denetlenmedi** | [DUZELTME §B](../07_ANALIZ/DUZELTME-2026-10-03.md) |

## 8. Açık kalanlar

1. **25 betiğin çift sayım denetimi** — en büyük açık kalem. Risk ölçütü DUZELTME §B'de yazılı.
2. **Kemik/mekanosensör ekseni (VA-23/VA-27) hâlâ sağlamlık testinden geçmedi** — osmolalite
   pillar'ını düşüren üç testin (DXA alt örneklemi, tek döngü replikasyonu, alternatif maruziyet
   ayarı) karşılığı kemik tarafında hiç uygulanmadı. Aynı kırılganlık orada da olabilir.
3. **Onların M8/M10 hedefleri için bizim genetik/ifade verimizin sistematik taraması** (G0S2, GPD1,
   GPAM, DGAT1/2, WNK1, STK39, OXSR1, WNK4) — planlandı, bu turda **yapılmadı**.
4. **Onların VA-02'si doğrulanmadı.** ICW/ECW sonucu ve "yağsız kütle obezitede daha hidratlı
   (0.75–0.78 vs 0.73)" bulgusu bizim için şu an **harici, doğrulanmamış** statüde.
5. **Onların kaynak-okumalı iddialarının hiçbiri bizim iddia defterimize taşınmadı** — K12 gereği
   her biri birincil kaynaktan okunmadan taşınamaz.
