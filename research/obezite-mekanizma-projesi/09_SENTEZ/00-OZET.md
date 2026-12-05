# SENTEZ — OBEZİTE MEKANİZMA PROJESİ

**Sürüm:** 2026-10-24 · **Kanonik durum:** T234 / iddia 885 · **Kapsam:** 00–09
**Üretici:** `python 08_ARACLAR/sentez_uret.py` · **Kayıt:** `iddia-register.csv` · **Sayılar:** `kanit-ozeti.csv`

> Bu dosya bir **giriş ve sıralama** katmanıdır; hüküm kaynağı değildir. Her hüküm bir iddia
> numarasına ve birincil dosyaya bağlanır. Bir özeti kullanmadan önce defterdeki satıra bak
> (K12/K-T7). Sayılar defterden üretilir; elle güncellenmez.

---

## 1. Tek bakışta

1. **Soru:** Obezite artışını üreten **spesifik, tarihlenebilir** değişiklikleri bulmak. Proje
   "daha çok ye / daha az hareket et" çerçevesini Z1–Z7 ile sınıyor; yorum değil veri arıyor.
2. **Pencere:** ABD'de artış hızı **0.094 → 0.631 puan/yıl** (1976–80 → 1988–94 arası, **6.7×**)
   [iddia 1–2]. Dağılım rijit kaymadı, **genişledi**; kuyruk hareketi ortalamadan büyük
   [iddia 3–4; `07_ANALIZ/VA02-RAPOR.md`].
3. **Harcama tarafı:** TEE düştü ama **aktivite artmadı**; düşüş **BEE** tarafında. M-NEAT
   çürüdü; kalan kol H24 (termonötralite) + H32 (bazal hız) + mitokondriyal sızıntı/organ
   kompozisyonu [S00.5; iddia 830–838].
4. **Diyet tarafı:** En güçlü popülasyon adayları **ultra-işlenmiş gıda/matriks (H01)** ve
   **emülgatörler (H30)**. Palmitat **sürücü değil, modülatör** (H36'nın Z1'i `−`'ye çekildi);
   LA sürücü değil; fruktoz tek başına yetersiz [iddia 448–455, 606–607, 769–771, 874;
   `03_HIPOTEZLER/aday-mekanizma-envanteri.md`].
5. **Mekanizma:** Hipotalamik kapı modeli öne çıkıyor: **ARC–ME tanisit bariyeri** →
   HFD'de sıkı bağlantı kısalması/sızıntı → glioz → **POMC susturulması (nöron ölümü değil)** →
   melanokortin çıkışı ↓ → savunulan ağırlık ↑. AgRP çevresindeki PNN kalınlaşması insülin
   erişimini kısıyor; GDF15 ise hipotalamusta değil **AP/NTS → lPBN → PVH** üzerinden çalışıyor
   [iddia 847–856, 869–885].
6. **Klinik:** Sabit doz GLP-1/GIP agonistleri **erozyon göstermiyor** (semaglutid 104/208 hafta;
   tirzepatid SURMOUNT-4); ilaç kesilince kayıp büyük ölçüde geri dönüyor, ama bir kısmı kalıcı
   (**plasebo kolu 1 yıl sonra başlangıcın ~%9.9 altında; kaybın ~%53'ü**) [iddia 747, 780–789,
   809–811].

---

## 2. Sayılarla envanter

| Ölçü | Değer | Not |
|---|---:|---|
| Defter kayıt satırı | **3049** | 1–481 + 482–597 + 600–3051 (T828'de yenilendi) |
| Doğrulanmış içerik | **2935** | kanit-ozeti.csv (T828) |
| Backfill yer tutucusu | **114** bekleyen | aralık 482–597 = 116 satır; içerik doğrulanmadı |
| Yanmış kimlik | **2** | 598–599 yok |
| `kanıtlı` | 1317 | normalize edilmiş |
| `olası/spekülatif` | 950 | normalize edilmiş |
| `çelişkili` | 44 | normalize edilmiş |
| `çürütüldü` | 17 | normalize edilmiş |
| `diğer` | 607 | sınıflandırılamayan serbest metin |
| D1/E1 | 1117 | insan/ölçümlü ağırlıklı |
| D2/E2 · D3/E3 | 389 · 173 | gözlemsel · dolaylı |
| Derece alanı sınıflanamayan | 1256 | serbest metin borcu |
| Kaynak kimliği taşıyan doğrulanmış iddia | **1961 / 2935** | PMID/DOI/PMC veya proje içi VA/S kimliği (T828'de yenilendi) |
| 7 yıldız · 6 yıldız | 69 · 120 | yüksek güven işaretleri |
| Analiz raporu | 53 | `07_ANALIZ/*RAPOR*.md` |
| Gözlem dosyası | 21 G + 1 rehber | G00–G21 + `KLINIK-TAMIR-REHBERI.md` |
| Hipotez | 36 tekil | H01–H36; envanterde ikinci ek tablo var |
| Soru | 37 tekil | S00–S01 + S19; tablo satırı 46 (mükerrer var) |

**Okuma uyarısı:** Bu sayılar *satır* sayısıdır; "kanıt gücü" değildir. 536 `kanıtlı` satırın
yalnızca 446'sı çözümlenebilir kaynak kimliği taşıyor. 116 backfill satırı **kanıt değildir**.
Tam kayıt ve ham hüküm metni `iddia-register.csv` içinde.

---

## 3. Sıralı ana model

### 3.1 Tetikleyici pencere ve büyüklük

- Kırılma **1980–1988** penceresine oturuyor; daha dar tarihlendirme ölçümlü ulusal veriyle
  mümkün değil [iddia 1–2].
- Fazla kilolu bandı sabit kalırken obezite **2.85×**, şiddetli obezite **6.86×** arttı
  [iddia 3].
- Kütle kayması **+8.7 kg** (boy düzeltmeli); sürdürme için gereken kalıcı açık **~200–265
  kcal/gün** olarak kayıtlı [S00.3]. ⚠ Bu sayının dayanağı denetimde tartışıldı: H36'nın
  "+240" kolu geri çekildi, Hall 2009'da "+220" yok ve aritmetik bozuk [iddia 769–770, 600].
  **Kesin sayıyı değil, büyüklük mertebesini kullan.**
- Dağılımın şekli önemli: rijit kayma reddedildi; duyarlı alt gruplar/kuyruk genişlemesi
  [S00.2; VA02/VA02D].

### 3.2 Harcama tarafı

- TEE düştü; **AEE/PAL artmadı, hafifçe arttı** → M-NEAT çürüdü [S00.5].
- Düşüşün ana kolu **BEE**. Tiroid kolu kapalı (TSH/FT3 düz), sempatik/β3 zayıf
  [S00.5; VA20A].
- Kalan mekanizma: termonötralite (H24) + mitokondriyal proton kaçağı + organ kompozisyonu
  (H32). Adaptif termogenez **sabit bir mutlak enerji** gibi davranıyor, sabit bir oran değil;
  ortam sıcaklığı yalnız paydayı değiştiriyor [iddia 831].
- REE bir **akış**, vücut sıcaklığı düzenlenen bir **durum**: harcama kolunun girdisi vagus
  değil **leptin**, ve integrasyon **TRH promotorunda** [iddia 832, 838].

### 3.3 Diyet ve maruziyet

- **H01 (ultra-işlenmiş/matriks):** en güçlü çok eksenli aday; palmitat + rafine nişasta/şeker
  ME kapısından sızıp POMC K-ATP çift kilidini (UCP2 + mTORC1) vuruyor. ⚠ Klimentidis 2011'in
  Z7 atfı içerik uydurması olarak düzeltildi [H01; iddia 791].
- **H30 (emülgatörler):** 5 Batı ülkesinde emülgatör sıklığı × obezite **r=+0.90**; P80
  prevalansı ABD'de Fransa'nın 52×'i; lif eşiği tampon. Mekanizma: mukus yıkımı → Area
  Postrema gliozisi [H30; VA39].
- **H36 (palmitat çift kilit):** Z3, Z4, Z6 ve Z5'in Hebert kolu ayakta; ama **Z1 `−`**:
  hiçbir tek diyet lipidi 1976–80 kırılmasını açıklamıyor. Z2'nin "+240 kcal" dayanağı geri
  çekildi, Z7'nin Klimentidis atfı düzeltildi. Palmitat **modülatör**, sürücü değil
  [iddia 448–455, 769–771].
- **H02 (LA):** doku LA serisi yükseliyor (%9.1 → %21.5) ama bu **stok**, maruziyet değil;
  sürücü adaylığından düştü, izin verici bileşen olarak kalabilir [iddia 606–607, 769–771].
- **H03 (fruktoz):** tek başına yetersiz; izin verici bileşen olarak güçlü [H03; VA43].
- **Üç eksen (H31):** aşağı çekme · yukarı sürükleme · **koruma**. Eksenler tanımlı; her
  eksenin kanıt düzeyi farklı. Ajan/doz seçimi §A.4 dışıdır [H31; iddia 399/407/421].

### 3.4 Hipotalamik kapı ve hücresel mekanizma

- **Kapı nerede:** ARC nöron gövdeleri BBB'li; BBB'siz olan **median eminens**. Asıl kapı
  ARC–ME difüzyon bariyeri ve bekçisi **tanisitler** [iddia 847].
- **HFD kapıyı yapısal bozuyor:** tanisit sıkı bağlantıları kısalıyor, pasif sızıntı artıyor
  [iddia 869–870].
- **HFD monolitik değil:** D12492 (lard/palmitat) gliozis yapıyor; D12331 (hindistan cevizi/MCFA
  + sükroz) yapmıyor. Tetikleyici **yağ asidi zincir uzunluğu** olabilir [iddia 874].
- **POMC ölümü değil, susturulması:** DIO ve kilo döngüsünde apoptoz **0**, soy sayısı sabit;
  nöronlar "ghost" durumuna giriyor ve 4 haftalık kilo kaybıyla geri dönüyor [iddia 884].
  "Kalıcı nöron hasarı" tezi çürüdü; eski POMC kaybı iddiası **antikor körlüğü** [iddia 876].
- **Gliozisin yönü hâlâ açık:** insan MBH T2 sinyali doğumda var, yağ kazanımını öngörüyor ve
  cerrahi sonrası geri dönüyor; ama farede kronik obezitede ARC gliozu kontrolden farksız
  çıkabiliyor ve derin kilo kaybı astrogliozu artırabiliyor [iddia 841–843, 857, 860–863].
  Bu, **Ç-15**'in neden merkezî olduğunu gösterir.
- **PNN:** AgRP çevresinde kalınlaşma AgRP'ye özgü (%45 → >%75), POMC'ta sıfır; matriks yıkımı
  insülin erişimini açarak kilo kaybı yapıyor. ChABC'nin hiperfaji yaptığı iddiası çürüdü
  (gıda/ağırlık p ≥ 0,6) [iddia 880–881].
- **GDF15/GFRAL:** GFRAL beyin sapı **AP/NTS**'de; hipotalamik c-Fos doğrudan değil,
  **AP/NTS → lPBN → PVH** çok-sinaptik devresi [iddia 882–883].
- **Tanisitik ERK:** ERK ↑ leptin geçidini açıyor; ERK ↓ lokal T3/DIO3 eksenini istiyor.
  Ç-16 kapandı ama hangi hücrede hangi yönün hedefleneceği hâlâ mekanizma sorusu
  [iddia 848, 856; Ç-16].

### 3.5 Ayar noktası ve klinik davranış

- Üç davranış sınıfı ayrıştı: **eriyen** (kontrolörün girdisini değiştiren), **doza bağlı ama
  erimeyen**, **kalıcı** [iddia 780–781].
- Sabit doz semaglutid 104 hafta (STEP-5) ve 208 hafta (SELECT) erozyon göstermedi; tirzepatid
  SURMOUNT-4'te sabit dozda korundu [iddia 787–789, 809].
- Bırakınca geri dönüş var; ama **kısmi kalıcılık** var: plasebo kolu 1 yıl sonra başlangıcın
  ~%9.9 altında, yani kaybın ~%53'ü korunmuş [iddia 810].
- Doğru ayrım "ilaç var mı" değil: **girdi mi değişti, girdiyi üreten sistem mi?** [iddia 811].
- POR blokeri gibi ligand-tüketen müdahaleler, agonistin yapamadığını yapıyor; Kir7.1'i silmek
  nöronu melanokortin sinyaline **her iki yönde sağır** yapıyor [iddia 743–745].

### 3.6 n-of-1 gözlemler (G00–G21)

- **Hafiflik** bir kütle sonucu değil, **metabolik durum öncüsü** (HB′): tirzepatidle −10 kg'da
  hissedilmedi, yüksek yoğunluklu egzersizde <1 saatte açıldı [G01, G06, G13, G14; S01.5].
- **Direnç bantları:** 88–94 kg ve 100–105 kg; iki bağımsız kayıt birbirini doğruluyor
  [G08, G11; S01.12/S01.15].
- **Ketojenik kayıp:** yağ değil, ağırlıklı **su + FFM**; protein ≥%20 tutulmazsa FFM eriyor
  [G04; S01.10; VA40/VA41].
- **Yürüyüş NULL, yüksek yoğunluk etkili:** DXA yağında yürüyüş p=0.118; VPA −1.39% yağ,
  FLI −10.10 [H23; VA42; S01.23].
- **Antioksidan:** fayda yok, muhtemelen adaptasyonu bloke ediyor; C+E mitohormetik ROS
  sinyalini baskılıyor [G10; S01.19].
- **Stevia/G12:** ağda karşılığı yok; ticari karışım (maltodekstrin) karıştırıcısı açık.
- **NAC/GlyNAC:** n-of-1 null [G20/G21].
- ⚠ `KLINIK-TAMIR-REHBERI.md` **§A.4 ihlali**; yalnız §1 mekanistik otopsi geçerli, uygulama
  talimatı değil [iddia 772].

---

### 3.7 Bileşen koşumları bağlantı haritası (T810–T826; 16 koşum)

Bu bölüm, ön-kayıtlı Ç-xxb tasarımlarının yerel NHANES verisiyle koşulan bileşen-A eşdeğerlerini (§3.1-3.6 model yuvalarına) ve birbirlerine bağlar. Her bağlantı defter satırına dayanır; yorum katmanıdır, ham hüküm değildir.

- **Serum-biyobelirteç kirlenmesi ailesi:** PFAS karışımı DXA yağ % ile **ters** bulundu (joint ψ=−0,65) [iddia 3033]; ferritinde kadın ilişkisi CRP düzeltmesiyle silindi, erkekte kaldı [3043]. Ortak ders: yağda çözünen/akutfaz-duyarlı serum ölçümleri sonuçla kirlenir (seyreltme + inflamasyon) — §3.2'deki BEE/serum okumalarının da bu süzgeçten geçmesi gerekir. Havuzlanmış POP ölçümü bireysel bağlantıyı imkansız kıldı [T827 sınıf A].
- **Endikasyon karıştırıcılığı ailesi:** psikotropik farkı PHQ-9 ile yarıya indi [3036]; asit-baskılayıcı farkı GERD ters-nedenselliğiyle baskın [3040]; antibiyotik sıfır [3038]; alerji vekili pozitif ama farmakoloji okumasına kapalı [3046]. Dört koşum da aynı noktaya çıkar: **prevalent-kullanım farkları ilaç etkisini değil endikasyonu izler** — §3.5'in 'girdi mi, girdiyi üreten sistem mi?' ayrımının metodolojik karşılığı; çözüm yeni-kullanıcı tasarımlarıdır (T827 sınıf C).
- **Kesitsel-dinamik yanılsaması ailesi:** sigara bırakma-süresi gradyanı monoton çıkmadı, tüm gruplar hiç-içmeyenlerin altında [3037]; 1-yıl kilo değişimi yarı-mekanik eğim verdi [3048]. İkisi de §3.5'teki GLP-1 kısmi-kalıcılığı [810] ile aynı dersi verir: **anlık görüntüler yörüngeyi yanlış okur; seçim baskındır.** Boylamsal hüküm ancak boylamsal tasarımla (T827 sınıf C) kurulur.
- **Recall-besin zayıflığı ailesi:** karbonhidrat %E sıfır [3042], protein %E eğimi payda-kuplajıyla ayrışamıyor [3044], niasinde DXA/BMI uyumsuzluğu [3045], 18:2 sıfır [3049]. Dört koşum da şunu gösterir: tek 24-saat recall besinleri §3.3'ün diyet adaylarını (H01 ultra-işleme, H30 emülgatör) **sınayamaz** — gıda-düzeyi veri (DR1IFF+FNDDS) bağlayıcı kısıttır (T827 sınıf A).
- **Harcama-tutarlılığı:** GPAQ alanlarında ulaşım (−0,028 puan/1000 MET-dk, p=4e-4) en güçlü ters ilişki; iş sınırda, rekreasyon DXA'da zayıf, sedanter +0,051/saat [3047]. Etki büyüklükleri §3.2'nin BEE-ağırlıklı harcama modeliyle çelişmez (aktivite tarafı küçük kalır) ama ters-nedensellik ve meslek/SES yapısı alan farklarını karıştırır. Makrozomi prevalans serisindeki +1,9 puanlık (anlamlı olmayan) artış [3041], §3.1 penceresine maruziyet-prevalans bağı olarak zayıf eklenir.
- **Üst-tema:** 16 vekil koşum üç desen üretti: ölçüm hatası altında **sıfırlar** (3042/3049/3038), ters-nedensellik altında **işaret çevirmeleri** (3033/3037), karıştırıcı düzeltmesiyle **sönümlemeler** (3036/3043). Bu, tasarımların kendisinin değil vekillerin sınırını gösterir; çözüm yolu T827'deki prospektif/biyobelirteçli tasarımlardır, daha fazla kesitsel vekil değildir.

---
## 4. Elenenler ve zayıflayanlar

| Aday / iddia | Bugünkü durum | Dayanak |
|---|---|---|
| Uyku süresinin kısalması (H08) | **Elendi** | Z1 `−`; T15 |
| LA / n-6 sürücülüğü (H02) | **Sürücü değil**; izin verici olabilir | 606–607, 769–771 |
| Palmitatın Z1 sürücülüğü (H36) | **`+` → `−`**; modülatör | 448–455, 769–771 |
| Fruktoz tek başına (H03) | Yetersiz; izin verici | H03, VA43 |
| Protein seyrelmesi (H04) | Mekanizma var, sürücülük zayıf | VA18 |
| Ftalatlar / BPA (H10–H11) | Z1 başarısız (azalırken obezite arttı) | VA21 |
| NEAT düşüşü (M-NEAT) | **Çürüdü**; AEE arttı | S00.5 |
| Tiroid kolu (BEE) | **Kapalı** | VA20A |
| POMC nöron ölümü | **Çürüdü**; susturulma/ghost | 876, 884 |
| GFRAL'in hipotalamik dağılımı | **Artefakt**; AP/NTS | 882–883 |
| PNN ChABC → hiperfaji | **Çürüdü**; gıda/ağırlık değişmiyor | 880 |
| "Hao 2016" künyesi | Doğrusu Chhabra/Low 2016 | 770 |
| Klimentidis Z7 "+%35–100" | Makalede yok; kısmi doğru | 769–770 |
| "+240 kcal/gün" dayanağı | Geri çekildi; aritmetik bozuk | 769–770, 600 |
| Antioksidan faydası | Yok; adaptasyonu bloke ediyor | G10, S01.19 |

---

## 5. Çelişki kaydı ve uzlaşmalar

Defterin D tablosunda **20 çelişki** formalize edilmiştir (**9 açık**, **11 çözülmüş/kapalı**).
Çelişki borcu T233'te uzlaştırılmış ve tüm katmanlarda senkronize edilmiştir.

> **GÜNCELLEME (T828):** 9 açık çelişki T689–T737 turlarıyla ölçüm/koşul hükümleriyle kapatıldı; INDEX DURUM **0 açık** der. Aşağıdaki tablo tarihsel kayıt olarak kalır; güncel durum defterdedir.

### 5.1 Açık çelişkiler (9)

| ID | Soru | Neden önemli | Ayırt edici test |
|---|---|---|---|
| **Ç-15** | Diyet gliozu nerede: hipotalamus mu, beyin sapı mı, hangi yön? | 3.4'ün merkezî kapı modeli buna bağlı | Bölge+hücre tipi ayrımlı HFD; ARC vs AP/NTS, astrosit vs tanisit |
| Ç-02 | GLP-1/GIP makrobesin tercihini seçici değiştiriyor mu? | G06-b vs faz 1 | Ön-kayıtlı seçici tercih testi |
| Ç-06 | Adipoz makrofaj M1'e mi kayıyor? | İnflamasyon kolu | İnsan ATM paneli, M1/M2 vs LAM fenotipi |
| Ç-07 | Vazopressin reseptörü V1a mı V1b mi? | Ozmotik kol | Reseptör-spesifik KO/agonist (AVPR1A vs AVPR1B) |
| Ç-10 | Hacim–katabolizma işareti yağda ters mi? | Aynı kol | Dokuya özgü osmotik klemp (adiposit büzüşme = lipoliz düşük) |
| Ç-11 | Adiposit şişmesi lipolizi artırıyor mu azaltıyor mu? | SWELL1/LRRC8A | İnsan adiposit, insülin klempi |
| Ç-12 | Yüksek tuz yağı azaltıyor mu artırıyor mu? | Sodyum kolu | Doz-yanıt, dişi/erkek ayrı, kalori-eşleştirmeli |
| Ç-13 | BHB HDAC inhibitörü mü? | Ketozis mekanizması | Baş-başa enzim testi (Shimazu 2013 vs Chriett 2019) |
| Ç-14 | Nrf2'nin yönü: yokluk mu aktivasyon mu koruyor? | Redüktif stres | Doku-spesifik Nrf2 KO + agonist (termonötralite kontrolü) |

### 5.2 Çözülen çelişkiler (11)

- **Ç-01:** Dağılım rijit kayması reddedildi, orantısaldan fazla genişleme (**Dilation, R=3.21**) kanıtlandı [VA-02].
- **Ç-08 / Ç-10:** Häussinger karaciğer kuralı yağda tersine çevrildi (adiposit hiperozmolar ortamda lipoliz azalır, Wada 1976 / Bilz 1999) [Tur 24, iddia 75–76].
- **Ç-09:** VA-25 osmolalite-BMI korelasyonu VA-01 ile uzlaştırıldı, hesaplanmış osmolalite DXA yağında null kaldı, pillar geri çekildi [VA-25c, iddia 70–71].
- **Ç-16:** Tanisitik ERK taşınma (EGF), TSHR sinyali ve LepRb fosfo-Y985 oto-inhibisyonu olarak 3 ayrı havuza ayrıştırıldı [Tur 37–38, iddia 183, 208–217].
- **Ç-17:** Hipotalamik T3 net işareti termonötralite ile çözüldü: alım oreksijenik, kronik harcama anti-obezitedir [Tur 38, iddia 211–213].
- **Ç-23:** HFD NTS vagal nutrient algılamasını köreltirken, Area Postrema kan/BOS fenestre kompartmanı ve GDF15-GFRAL ekseni korunur [Tur 63, iddia 373–374].
- **Ç-24:** Tek doz rapamisin savunulan noktayı >=10 hafta düşürür; POMC vs AgRP hücre tipi-özgül mTOR ayrışmasıyla net anoreksijenik fenotip üretir [Tur 66, iddia 403–404].
- **Ç-28:** Setmelanotid Kir7.1 kanalını doğrudan kapatır (EC50=3.7 µM), Gq/PIP2 sinerjiktir [Tur 120, iddia 614–616].
- **Ç-29:** Linoleik asit doku seviyesi maruziyet değil sekestrasyon tamponudur; serbest NEFA akısı ve OXLAM/4-HNE peroksidasyonu patolojiktir [Tur 189, iddia 775–778].
- **Ç-30:** Léon 2024 POMC apoptozu 0, 4 haftalık kilo kaybıyla labil ghost geri döner; Thaler antikor körlüğü, Zemer yaşlanma senesensidir [Tur 228, iddia 884–885].
- **Ç-31:** AgRP çevresi patolojik C4S nörofibrozisi eksitatör devreyi dondurur; matriks sindirimi insülin duyarlılığını açar, hiperfaji yapmaz [Tur 226, iddia 880–881].

---

## 6. Açık sorular ve sonraki testler (öncelik sırası)

1. **Backfill 482–597 (116 satır):** İçerik doğrulanmadan iddia sayılmaz. En yüksek kayıt borcu.
2. **Kaynak kimliği:** 2935 doğrulanmış iddianın **974**'ü çözümlenebilir PMID/DOI/PMC/VA kimliği taşımıyor (1961/2935; T828'de yenilendi). K12d'nin kodla uygulanması gerekiyor [iddia 801].
3. **S00.4-B:** Doğal seyirde birey içi tekrarlı **DLW+DXA** kohortu yok. Alım trendi model
   tabanlı kalıyor; doğrudan doğrulama yok.
4. **S19.1 / S19.1b:** Seküler mitokondriyal verimlilik ve organ kütlesi trendi ölçülmedi.
   BEE çöküşünün bileşen ayrışımı için gerekli.
5. **HFD yağ asidi zinciri:** D12492 vs D12331 ayrımını mekanistik olarak test et (C16:0 vs
   MCFA+sükroz); gliozisin tetikleyicisi [iddia 874].
6. **POMC ghost geri dönüşü:** 4 haftalık kilo kaybıyla geri dönüşün sınırı ve kalıcılığı;
   GDF15 devresiyle ilişkisi [iddia 883–885].
7. **Ayar noktası kalıcılığı:** SURMOUNT-4'teki ~%53 kalıcılığın hangi bileşende olduğu;
   sabit doz erozyonsuzluğu ile ayrımı [iddia 780–789, 809–811].
8. **Tanisitik ERK/VEGF-A:** Kapıyı açan fizyolojik kol; hücre tipi ve yön [iddia 848, 856].

**Açık çerçeve soruları:** S00.9 (bebek adipozitesi), S00.10 (göçmen kuşakları).
**Kısmi kalanlar:** S00.4 (alım), S01.11 (durağan faz), S01.18 (set-point kalıcılığı),
S19.2 (AC × obezite; vekil değişken).

---

## 7. Nerede ne var — sıralı harita

| Yol | İçerik | Nasıl kullanılır |
|---|---|---|
| `GUIDELINE.md` | Epistemik kurallar, Z1–Z7, kanıt kodları | Önce bu |
| `INDEX.md` | AI protokolü + canlı durum + tuzaklar | Sonra bu; tuzak tablosunu atlama |
| `02_LITERATUR/iddia-defteri.md` | **Kanonik** iddia kaydı (939 satır) | Hükmün kaynağı |
| `03_HIPOTEZLER/aday-mekanizma-envanteri.md` | 36 aday, Z1–Z7 skorları | Aday sıralaması |
| `04_GOZLEMLER/` | G00–G21 n-of-1 kayıtları | Kişisel eksen |
| `01_SORULAR/` | 37 tekil soru, tur dosyaları | Tur başlangıcı |
| `07_ANALIZ/` | 53 rapor, 100 çıktı, 6.42 GB ham veri (git dışı) | Sayısal kanıt |
| `06_MAKALELER/` | 41 dosya (8 tex, 14 md, 7 docx, figürler) | Yayın katmanı |
| `08_ARACLAR/` | `kontrol.ps1`, `pmid.ps1`, `uret.py`, `cokus.py`, `sentez_uret.py` | Elle yazma |
| `09_SENTEZ/` | Bu özet + üretilen kayıtlar | Giriş katmanı |
| `00_ARSIV/DURUM-KAYDI-2026-10-22.md` | Eski README tur günlüğü (birebir) | Tarihsel kayıt |

**Okuma sırası:** `GUIDELINE` → `INDEX` (DURUM + TUZAKLAR) → bu dosya → ilgili iddia
numaraları → birincil tur/rapor. `PROJE_RAPORU_FINAL.md` **denetlenmemiş taslaktır**; özet
hükmü olarak kullanılmaz.

---

## 8. Bakım

```bash
python 08_ARACLAR/sentez_uret.py          # kayıtları defterden yeniden üret
python 08_ARACLAR/sentez_uret.py --check  # kayma var mı
python -m unittest discover -s tests -v   # proje testleri
python aikit.py check obezite-mekanizma-projesi  # Phase 4
```

- Yeni iddia eklendiğinde **yalnız deftere** yazılır; bu dosyadaki sayılar `sentez_uret.py`
  ile yenilenir. `iddia-register.csv`, `kanit-ozeti.csv`, `dosya-envanteri.csv` **elle
  düzenlenmez** (ikinci kaynak olmaz; iddia 804).
- Bu özet, yeni bir turun hükmünü **değiştirmez**; yalnız sıralar ve görünür kılar.
