# OBEZİTE MEKANİZMA PROJESİ — ÇALIŞMA GUIDELINE'I

**Sürüm:** 0.1 · **Tarih:** 2026-09-21 · **Durum:** taslak, çalıştıkça revize edilecek

> **Uygulama katmanı:** Bu belgedeki kuralların günlük iş akışına çevrilmiş hâli [INDEX.md Bölüm A](INDEX.md)'dadır (tur başlangıç sırası, on bağlayıcı kural, tur sonu kontrol listesi, sınırlar). Proje haritası ve operasyonel bilgi bankası ise [INDEX.md Bölüm B](INDEX.md)'de.
> **Hiyerarşi:** Bu belge üsttedir. Çatışma olursa GUIDELINE kazanır ve çatışma INDEX'e not düşülür.

---

## 0. AMAÇ VE KAPSAM

### 0.1 Projenin hedefi

Dört aşamalı:

1. **Mekanizma haritası:** Adipoz kütlenin regülasyonunu belirleyen fizyolojik düğümleri (node) ve aralarındaki nedensel bağlantıları, ölçülmüş veriye dayanarak çıkarmak.
2. **Tetikleyici tanımlama:** ~1975–1980 sonrası prevalans artışını üreten **spesifik, tarihlenebilir maruziyet değişikliklerini** belirlemek. Genel ifadeler ("beslenme değişti", "hareketsizlik arttı") çıktı değildir; çıktı, tarih/doz/mekanizma üçlüsü ile tanımlanmış değişkenlerdir.
3. **Yeterlilik testi:** Her aday tetikleyicinin gözlenen etki büyüklüğünü **niceliksel olarak** açıklayıp açıklayamadığını sınamak.
4. **Müdahale:** Nedensel, geri döndürülebilir ve erişilebilir düğümleri belirleyip müdahale protokolü tasarlamak.

### 0.2 Kapsam dışı

- Prevalans betimlemesi, "obezite kötüdür" türü sonuçlar, halk sağlığı mesajı üretimi.
- Kilo verme yöntemlerinin karşılaştırılması (ayrı bir soru; ancak bir mekanizma kanıtı ürettiği ölçüde girer).
- Etik/politik tartışma. Veri katmanında kalınır.

### 0.3 Soru çerçevesinin kritik kuralı

Vücut yağ kütlesi **regüle edilen** bir değişkendir. Dolayısıyla sorunun doğru formu:

> "İnsanlar neden fazla yiyor?" **değil**,
> "Hangi değişiklik, organizmanın savunduğu yağ kütlesi seviyesini (defended adiposity level) yukarı kaydırdı, bu kaymayı hangi sinyal üzerinden yaptı, ve kayma hangi tarihte başladı?"

Enerji alımı artışı bir **gözlem** olabilir; mekanizma değildir. Herhangi bir aday açıklama, "daha çok yendi / daha az harcandı" ile sonlanıyorsa henüz mekanizma katmanına inmemiştir. Bu kural, tüm literatür okumalarında ilk filtre olarak uygulanır.

### 0.4 Rakip model tarafsızlığı

Aşağıdaki modeller **rakip hipotezler** olarak eşit muamele görür; hiçbiri başlangıç varsayımı değildir. Veri hangisini destekliyorsa o yükselir:

| Kod | Model | Merkezi iddia |
|---|---|---|
| M-EBM | Energy Balance Model | Alım > harcama; çevresel gıda bolluğu ve enerji yoğunluğu sürücü |
| M-CIM | Carbohydrate–Insulin Model | Postprandiyal insülin yükselmesi → substrat yağ dokusuna partisyon → hücresel açlık |
| M-PLV | Protein Leverage | Protein oranı düşüşü → toplam enerji alımı artışı |
| M-UPF | Ultra-processed Food / food matrix | İşlenmişlik, yeme hızı, doku, tokluk sinyali bozulması |
| M-LA | Lipid kompozisyonu (linoleik asit / PUFA kayması) | Membran ve sinyal lipidleri, endokannabinoid tonusu, adipogenez |
| M-OBS | Obezojen / endokrin bozucu | Adipogenez ve set-point'e ksenobiyotik müdahale |
| M-DEV | Gelişimsel programlama | Perinatal maruziyet → kalıcı regülatör yeniden ayarlanması |
| M-CIRC | Sirkadiyen / uyku / ışık | Zamanlama ve merkezi saat bozulması |
| M-MB | Mikrobiyota | Enerji hasadı, safra asidi, bariyer, immün ton |
| M-NEAT | Aktivite / NEAT / termik ortam | Harcama tarafında yapısal düşüş |

Rakip modeller **birbirini dışlamaz.** Hedef "kazanan model" seçmek değil, her birinin gözlenen artışa **niceliksel katkı payını** ve hangi düğümde birleştiklerini belirlemektir.

---

## 1. EPİSTEMİK KURALLAR (BAĞLAYICI)

Bu bölüm projenin anayasasıdır. Her literatür kaydı bu kurallara uygunluk açısından denetlenir.

### K1 — Veri > yorum
Bir makalenin **abstract'ı, discussion'ı ve conclusion'ı iddiadır, veri değildir.** Kayda geçen şey:
- Figürlerdeki ve tablolardaki sayısal değerler,
- Örneklem büyüklüğü, dağılım (SD/SEM/IQR — hangisi olduğu mutlaka not edilir),
- Ham etki büyüklüğü ve güven aralığı,
- Supplementary materyaldeki veri.

Yazarın cümlesi alıntılanacaksa **"yazar iddiası"** etiketiyle ve veriden ayrı alanda tutulur. Yorumu biz yaparız.

### K2 — Her veri noktası model sistemi ile birlikte taşınır
"X, Y'yi artırır" tek başına anlamsız bir cümledir. Kayıt formatı:
> X (doz, süre, uygulama yolu) → Y (ölçüm yöntemi) — [tür/hücre tipi, n, koşul]

### K3 — Maruziyet gerçekçiliği zorunlu
Her in vitro / in vivo bulgu için **kullanılan doz ile insanda ölçülen fizyolojik/çevresel maruziyet arasındaki oran** hesaplanır ve E-kodu ile etiketlenir (bkz. §3.2). Bu oran hesaplanamıyorsa "E4 — bilinmiyor" yazılır, bulgu mekanizma kanıtı olarak kullanılmaz, yalnızca hipotez üretir.

### K4 — Doz–yanıt aranır
Tek doz / tek maruziyet seviyesi ile gösterilen etki, nedensellik için **zayıf** kabul edilir. Monotonik olmayan doz-yanıt (özellikle endokrin bozucularda) ayrıca not edilir ve reddedilme gerekçesi yapılmaz — ama açıkça işaretlenir.

### K5 — Negatif ve null veri eşit ağırlıkta kaydedilir
Bir hipotezi zayıflatan çalışma, destekleyenle aynı özenle işlenir. Hipotez kartında **"aleyhte veri"** alanı boş bırakılamaz; boşsa "arandı, bulunamadı (tarih, sorgu)" yazılır.

### K6 — Nedensellik dili standartlaştırılır
Her iddia şu dört kategoriden biriyle etiketlenir:
- **GEREKLİ** (necessary): Yokluğunda fenotip oluşmuyor (knockout/blokaj verisi var).
- **YETERLİ** (sufficient): Tek başına verildiğinde fenotipi üretiyor.
- **KATKILI** (contributory): Etki büyüklüğü ölçülmüş, ama tek başına yeterli değil.
- **İZİN VERİCİ** (permissive): Etkiyi doğrudan üretmiyor, başka faktörün etkisini mümkün kılıyor.
- **KORELE** (correlational): Nedensel yön belirsiz. — Bu etiket, mekanizma iddiası için kullanılamaz.

### K7 — Etki yönü ve zamanlaması (ters nedensellik testi)
Gözlemsel her bulguda sorulur: *Obezite bu değişkeni değiştirmiş olabilir mi?* (ör. leptin, insülin, inflamasyon, mikrobiyota, aktivite düzeyi). Cevap "evet" ise, ayrıştırıcı veri (longitudinal öncelik, Mendelian randomizasyon, müdahale ile geri dönüş) aranmadan mekanizma kaydı açılmaz.

### K8 — Mutlak / göreli ayrımı
Göreli risk, kat artışı (fold change), yüzde değişim tek başına kabul edilmez. **Mutlak değer ve baz değer** (baseline) kaydedilir. "3 kat arttı" ifadesi, baz değeri 0.1 ise farklı bir şeydir.

### K9 — Önceden belirlenmiş sonlanım / post hoc ayrımı
Çalışmanın kayıtlı protokolü (registry) ile raporlanan birincil sonlanımı eşleşiyor mu? Eşleşmiyorsa **"sonlanım kayması"** olarak işaretlenir. Alt grup analizleri her zaman hipotez üretici sayılır, kanıt sayılmaz.

### K10 — Tekrarlanabilirlik durumu
Her anahtar bulgu için: bağımsız grup tarafından tekrarlandı mı? Tekrarda etki büyüklüğü nasıl değişti? (Küçülme paterni — winner's curse — not edilir.)

### K11 — Finansman ve çıkar çatışması
Kaydedilir, ama **veriyi geçersiz kılmaz.** Yalnızca (a) tasarım seçimlerini, (b) raporlanmayan sonlanımları, (c) karşılaştırıcı seçimini denetlemek için bir dikkat sinyali olarak kullanılır. "Endüstri fonlu, o yüzden yanlış" geçersiz bir çıkarımdır ve bu projede kullanılmaz.

### K12 — Birincil kaynak zorunluluğu
Bir iddia derlemeden (review) alınamaz. Derleme yalnızca **kaynak madenciliği** için kullanılır; iddianın kendisi orijinal makaleden, tercihen figür/tablo düzeyinde teyit edilir. Bir iddianın kaynak zinciri takip edildiğinde orijinal veriye ulaşılamıyorsa ("citation bankası") bu durum ayrıca kaydedilir — bunlar alanın zayıf noktalarıdır ve kıymetlidir.

### K13 — Kendi öngörümüzü önceden yaz
Bir konuya girerken, literatürü okumadan önce beklentimiz tek cümleyle hipotez kartına yazılır. Okuma sonrası değişip değişmediği kaydedilir. Amaç: onay yanlılığının (confirmation bias) izlenebilir hale gelmesi.

### K14 — Tur sonu çifte doğrulama (Groundedness + Citation verifikasyonu)
Her tur kapatılmadan önce üretilen tüm yeni iddialar ve atıflar için ayrı bir **verifikasyon geçişi** zorunludur:
1. **Groundedness (Zemin) Denetimi:** İddia metnindeki her sayısal değer ve mekanizma basamağı doğrudan birincil kaynağın ölçtüğü veriye dayanmalıdır. Makalede açıkça gösterilmeyen çıkarımlar asla kaynağın bulgusu gibi sunulamaz; modelin kendi sentezi ise açıkça `çıkarım (K9)` veya `öngörü` olarak etiketlenmelidir. İn vitro ve kemirgen bulguları insan/klinik sonlanımı gibi genellenemez.
2. **Citation Doğruluğu (K12 Denetimi):** Atıf künyesi (yazar listesi, yayın yılı, dergi, cilt/sayfa, PMID/DOI) gerçek ve eksiksiz olmalıdır. Arama özetlerindeki conflation (iki ayrı çalışmanın tek künyede birleştirilmesi) veya uydurma kaynaklar kesinlikle ayıklanmalı; gerektiğinde Europe PMC / PubMed ile teyit edilmelidir.

---

## 2. ZAMANSAL FİLTRE — "GÜNCEL ARTIŞI NE TETİKLEDİ?"

Bu projenin ayırt edici testi. Bir mekanizma **doğru** olabilir ama **güncel artışın sebebi olmayabilir.** Aşağıdaki 7 kapıdan geçmeyen aday, "mekanizma" olarak kaydedilir, "sürücü" (driver) olarak kaydedilmez.

### Z1 — Zamanlama uyumu
Maruziyet değişiminin başlangıç tarihi, prevalans eğrisinin kırılma noktasından **önce veya onunla eş zamanlı** mı?
- Referans kırılma: ABD NHANES'te ~1976–1980 → 1988–1994 arası belirgin sıçrama. Ülkeye göre kırılma tarihleri ayrı çıkarılır.
- **Gerekli veri:** maruziyetin yıllara göre nicel zaman serisi (tüketim istatistiği, biyobanka serum ölçümü, gıda arz verisi, reçete verisi vb.).
- Zaman serisi yoksa aday **Z1-veri yok** olarak işaretlenir; en yüksek öncelikli veri açığı olarak kuyruğa alınır.

### Z2 — Büyüklük yeterliliği
Maruziyetin ölçülen etki büyüklüğü, gözlenen ortalama kütle artışını **niceliksel olarak** açıklıyor mu?
- Hesap, popülasyon ortalama vücut kütlesi kayması üzerinden yapılır (yalnızca prevalans yüzdesi üzerinden değil — dağılımın sağ kuyruğunun ne kadar kaydığı ayrı bakılır).
- Sonuç üç kategoriden biri: **yeterli / kısmen yeterli (% pay) / yetersiz (büyüklük açığı X kat)**.
- Yetersizse aday elenmez; "tek başına yetersiz, kombinasyon adayı" olur.

### Z3 — Coğrafi/popülasyon gradyanı uyumu
Maruziyetin ülkeler/bölgeler/sosyoekonomik gruplar arası dağılımı, obezite gradyanı ile örtüşüyor mu? Örtüşmeyen istisnalar (**aday için en değerli veri**) ayrıca listelenir. Bir istisna açıklanamıyorsa hipotez kartında açık kalır.

### Z4 — İnsanda doz–yanıt
Maruziyet biyobelirteci (serum/idrar/doku ölçümü) ile adipozite arasında insan popülasyonunda doz-yanıt var mı? Öz-bildirim (self-report) anketine dayalı maruziyet, **D3-zayıf** olarak etiketlenir.

### Z5 — Kaldırma / geri döndürme verisi
Maruziyet azaltıldığında etki geri dönüyor mu? (İnsanda müdahale, hayvanda washout, doğal deney, yasak/regülasyon sonrası popülasyon verisi.)

### Z6 — Hücresel/dokusal yol tanımlı mı?
Reseptör, transkripsiyon faktörü, metabolit, enzim düzeyinde spesifik bir yol gösterilmiş mi? "İnflamasyon artıyor" yol değildir; hangi sinyal, hangi hücrede, hangi hedef gen?

### Z7 — Modern fenotipin özgül işaretlerini açıklıyor mu?
Adayın açıklaması gereken, salt "kilo artışı"nın ötesindeki gözlemler:
- **Dağılım imzası (kendi hesabımız, [VA-02](07_ANALIZ/VA02-RAPOR.md)):** 1976–2023 arasında en zayıf %5 yalnızca ~3 kg alırken en ağır %5 ~24–30 kg aldı; Δp95/Δp50 oranı her aralıkta **2–3.4**, kırılmadan bugüne sabit. **Herkesi eşit etkileyen bir maruziyet bu imzayı tek başına üretemez** — aday ya heterojen duyarlılık, ya alt-popülasyon maruziyeti, ya pozitif geri besleme içermelidir,
- **İmza küreseldir ve başlangıç adipozitesiyle orantılıdır ([VA-04](07_ANALIZ/VA04-RAPOR.md)):** 186 ülkenin %86'sında dağılım genişledi; 1980'de ağır olan ülkelerde genişleme daha büyük (σ↑ %94, Δσ/Δμ 0.53) — ve **hiçbir gıda arzı kalemi dispersiyonu öngörmüyor**, yalnızca başlangıç BMI. Aday, ülkeler arası bu deseni de açıklamalıdır,
- **Sabit BMI'de sistemik inflamasyon ve ürik asit artmadı ([VA-03](07_ANALIZ/VA03-RAPOR.md)):** genişleme sırasında aynı BMI'deki kişi 1999'a göre daha düşük CRP ve TG'ye sahip; glisemi ise kötüleşti. İnflamasyon-aracılı pozitif geri besleme adayları bunu açıklamalıdır,
- Başlangıç yaşının düşmesi; çocuk ve **bebek** (<2 yaş) adipozitesinde artış,
- Laboratuvar ve evcil hayvanlarda, kontrollü diyetlerde bile paralel artış,
- Aynı kalori alımında farklı dönemlerde farklı vücut kütlesi (kohortlar arası kayma),
- Kilo kaybı sonrası agresif geri kazanım (defended level'ın yukarı kaymış olması),
- Metabolik olarak sağlıklı obezite / zayıf ama metabolik hasta fenotiplerinin varlığı.

**Skorlama:** Her aday Z1–Z7 için `+` (geçti) / `±` (kısmi) / `−` (geçemedi) / `?` (veri yok) alır. Skor tablosu `03_HIPOTEZLER/aday-mekanizma-envanteri.md` içinde tutulur ve her okuma turundan sonra güncellenir. **`?` sayısı, bir sonraki literatür turunun önceliğini belirler.**

---

## 3. KANIT SINIFLANDIRMA SİSTEMİ

GRADE klinik müdahale için tasarlanmıştır; mekanizma çalışması için uygun değildir. Bu projede iki bağımsız eksen kullanılır: **tasarım (D)** ve **maruziyet gerçekçiliği (E)**. Her veri noktası `D#/E#` çifti taşır.

### 3.1 D ekseni — tasarım ve ölçüm doğrudanlığı

| Kod | Tanım | Not |
|---|---|---|
| **D1** | İnsan, randomize kontrollü, objektif vücut kompozisyonu ölçümü (DXA, 4C, MRI) ve/veya metabolik koğuş (ward) koşulu | En yüksek |
| **D2** | İnsan, randomize ama serbest yaşam / öz-bildirim uyum | Uyum verisi aranır |
| **D3** | İnsan, prospektif kohort, **objektif maruziyet biyobelirteci** ile | Ters nedensellik kontrolü zorunlu (K7) |
| **D3z** | İnsan, gözlemsel, öz-bildirim maruziyeti (FFQ, anket) | Zayıf; tek başına mekanizma kurmaz |
| **D4** | İnsan genetiği: Mendelian randomizasyon, nadir varyant, monogenik obezite | Yön belirlemede güçlü |
| **D5** | İn vivo hayvan, fizyolojik maruziyet, uygun kontrol (termonötralite, diyet kompozisyonu eşlenmiş) | |
| **D6** | İn vivo hayvan, supra-fizyolojik doz veya kusurlu kontrol diyeti | |
| **D7** | İnsan primer hücresi / eksplant / organoid, fizyolojik ortam | |
| **D8** | İmmortalize hücre hattı (3T3-L1, HepG2 vb.) | Hipotez üretir |
| **D9** | Ekolojik / zaman serisi korelasyonu | Z1 için değerli, nedensellik için değil |
| **D0** | Derleme, görüş, editöryel | **Veri değildir.** Yalnızca kaynak madenciliği |

### 3.2 E ekseni — maruziyet gerçekçiliği

| Kod | Tanım |
|---|---|
| **E1** | Doz/konsantrasyon, insanda ölçülmüş fizyolojik aralıkta |
| **E2** | Fizyolojik aralığın ≤10 katı |
| **E3** | Fizyolojik aralığın >10 katı |
| **E4** | İnsan maruziyeti bilinmiyor / karşılaştırma yapılamadı |

**Kural:** `D8/E3` bir mekanizma kanıtı değildir — bir hipotezdir. Bu ayrım kayıtlarda asla bulanıklaştırılmaz.

### 3.3 Hayvan çalışmalarında zorunlu kontrol soruları

Bir gıda/diyet çalışması değerlendirilirken şunlar yoksa çalışma **kusurlu kontrol** olarak işaretlenir:
- Kontrol diyeti ne? (chow vs. eşleştirilmiş sentetik diyet — chow kontrollü HFD çalışmaları mikronutrient ve fitokimyasal açıdan eşleşmemiştir)
- Yağ kaynağı ve yağ asidi kompozisyonu belirtilmiş mi? ("high fat" hangi yağ?)
- Sükroz/nişasta içeriği eşlenmiş mi?
- **Termonötralite:** fareler 22°C'de kronik soğuk stresindedir; enerji harcaması ve BAT aktivitesi verileri bu koşulda insana çevrilemez.
- Işık döngüsü ve besleme zamanı belirtilmiş mi? (Fare gece yer; gündüz yapılan ölçümler faz kaymalıdır.)
- Tekli barındırma (single housing) var mı?
- Cinsiyet: her iki cinsiyet çalışılmış mı, yoksa yalnızca erkek mi?

### 3.4 Hücre çalışmalarında zorunlu kontrol soruları

- Besiyeri glukoz konsantrasyonu (DMEM high glucose = 25 mM ≈ 450 mg/dL — süprafizyolojik) ve insülin konsantrasyonu.
- Serum (FBS) partisi, konsantrasyonu; serumdaki tanımlanmamış lipidler/hormonlar.
- Oksijen gerilimi (%21 atmosferik ≠ doku %1–6).
- Yağ asidi taşıması: albümine konjuge mi, DMSO/etanol çözücü mü? Çözücü kontrolü var mı?
- Hücre hattı kimliği ve pasaj numarası; 3T3-L1 farklılaştırma kokteyli (IBMX/dex/insülin) zaten güçlü bir adipojenik uyarandır — üstüne binen etkinin yorumu buna göre yapılır.
- Ölçüm: lipid birikimi (Oil Red O) tek başına "adipogenez" değildir; belirteç gen/protein ekspresyonu ve fonksiyonel ölçüm (lipoliz, glukoz alımı, solunum) aranır.

---

## 4. MEKANİZMA HARİTASI — KATMANLAR

Her bulgu, aşağıdaki katmanlardan en az birine ve mümkünse bir *düğüme* yerleştirilir. Haritaya yerleştirilemeyen bulgu, "yerleştirilemedi" etiketiyle bekletilir — bu etiket, haritanın eksik olduğunun sinyalidir.

**L1 — Organizma düzeyi enerji akışı:** alım, emilim, harcama bileşenleri (BMR, TEF, egzersiz, NEAT), substrat oksidasyon oranı, kayıp (dışkı/idrar enerjisi).

**L2 — Merkezi regülasyon:** arkuat nükleus (POMC/AgRP), PVN, VMH, LH; beyin sapı NTS; leptin ve insülin sinyali ve direnci; melanokortin yolu (MC4R); hipotalamik gliozis ve inflamasyon; vagal afferent sinyal.

**L3 — Ödül ve davranış:** mezolimbik dopamin, opioid tonusu, endokannabinoid sistem (CB1), öğrenilmiş gıda ödülü, yeme hızı ve oral maruziyet süresi, gıda matriksi ve tokluk.

**L4 — Periferik hormonal sinyaller:** insülin, glukagon, GLP-1, GIP, PYY, ghrelin, CCK, FGF21, amilin; tiroid ekseni; kortizol/HPA; seks steroidleri; büyüme hormonu.

**L5 — Adiposit biyolojisi:** preadiposit belirlenimi ve farklılaşma (PPARγ, C/EBP ailesi), hiperplazi vs. hipertrofi, adiposit devir hızı, lipoliz/lipogenez dengesi (HSL, ATGL, ACC, FASN, DNL), lipid depolama kapasitesi ve "adipoz genişleyebilirlik" eşiği, ektopik yağ, beyaz/bej/kahverengi (UCP1, termogenez), adipokinler (leptin, adiponektin).

**L6 — Hücresel enerjetik:** mitokondriyal solunum, proton kaçağı, substrat rekabeti (Randle), redoks durumu (NAD+/NADH), ROS ve membran lipid peroksidasyonu (4-HNE), kardiyolipin ve membran yağ asidi kompozisyonu.

**L7 — Gastrointestinal ve mikrobiyota:** mide boşalma hızı, emilim kinetiği, safra asitleri (FXR/TGR5), SCFA üretimi, bariyer bütünlüğü ve endotoksemi (LPS), mikrobiyal enerji hasadı, enteroendokrin hücre yanıtı.

**L8 — Ksenobiyotik ve endokrin müdahale:** nükleer reseptör agonizmi/antagonizmi (PPARγ, RXR, ER, AR, TR, GR), obezojenler, ilaçlar (antipsikotikler, antidepresanlar, kortikosteroidler, antihistaminikler, beta blokerler, antibiyotikler), mikroplastikler.

**L9 — Gelişimsel programlama:** gamet/gebelik/erken bebeklik maruziyeti, maternal metabolik durum, doğum şekli, beslenme (formül vs anne sütü), erken antibiyotik, epigenetik kalıcılık, transgenerasyonel aktarım.

**L10 — Fiziksel/çevresel bağlam:** ortam sıcaklığı ve termonötralite, uyku süresi ve kalitesi, gece ışığı, sirkadiyen hizalanma, yeme zaman penceresi, kronik psikososyal stres, fiziksel iş yükü.

---

## 5. LİTERATÜR TARAMA PROTOKOLÜ

### 5.1 Tur yapısı
Her literatür çalışması bir **soru** ile başlar, bir **hipotez kartı güncellemesi** ile biter. Serbest okuma yapılmaz.

1. **Soru yaz** (`01_SORULAR/soru-haritasi.md` içine, tek cümle, test edilebilir form).
2. **Öngörünü yaz** (K13).
3. **Arama stratejisi kaydı:** kullanılan veritabanı, tam sorgu dizesi, tarih, filtre, dönen sonuç sayısı. Tekrarlanabilir olmayan arama geçersizdir.
4. **Tarama:** başlık/abstract elemesi → tam metin → **figür ve supplement düzeyinde okuma**.
5. **Çıkarım:** her dahil edilen çalışma için bir `calisma-kaydi` dosyası (§7.1 şablonu).
6. **Aleyhte arama (zorunlu):** hipotezi *çürütecek* terimlerle ayrı bir arama turu. Ör. `"X" AND (null OR "no effect" OR failed OR "did not")`, ve X'in bilinen ana eleştirmeninin adıyla arama.
7. **Sentez:** hipotez kartını güncelle, Z1–Z7 skorlarını revize et, yeni veri açıklarını kuyruğa ekle.

### 5.2 Kaynak öncelik sırası
1. Metabolik koğuş (ward) çalışmaları ve kontrollü besleme denemeleri — insan fizyolojisinde altın standart.
2. Büyük prospektif kohortlar **objektif biyobelirteçle**.
3. Mendelian randomizasyon ve insan genetiği.
4. Doğal deneyler ve politika değişikliği kesitleri.
5. Fizyolojik dozlu hayvan çalışmaları (§3.3 kontrolleriyle).
6. İnsan primer hücre / eksplant.
7. Hücre hattı çalışmaları.
8. Gıda arz / tüketim / reçete zaman serileri (FAO, USDA ERS, NHANES, TÜİK, ulusal sağlık kayıtları) — Z1 için.

### 5.3 Doygunluk kriteri
Bir soru şu durumda "şimdilik kapalı" sayılır: son 10 yeni kayıtta hipotez kartının Z skorları ve nedensellik etiketleri değişmiyor **ve** aleyhte arama turu yeni aleyhte veri üretmiyor. Aksi halde tur devam eder.

### 5.4 Veri açığı kaydı
Aranan ama bulunamayan veri, projenin **çıktısıdır**, eksiği değil. `02_LITERATUR/veri-aciklari.md` içinde tutulur: ne arandı, neden bulunamadı, hangi çalışma tasarımı bu açığı kapatırdı. Bu liste §8'deki deney tasarımının girdisidir.

---

## 6. KİŞİSEL GÖZLEM PROTOKOLÜ

Kişisel gözlemler projeye girer, ama **tanımlı bir rolle**.

### 6.1 Gözlemin meşru üç rolü
1. **Hipotez üretici:** Literatürde sorulmamış soruyu doğurur. En değerli rolü budur.
2. **Evrensel iddia çürütücü:** Literatürde "herkeste X olur" biçiminde bir iddia varsa, tek bir karşı gözlem bu iddianın **evrensel** formunu çürütür (genel formunu değil). Bu geçerli bir mantıksal kullanımdır.
3. **Etki büyüklüğü / zaman sabiti sezgisi:** Bir etkinin ne kadar sürede, ne büyüklükte ortaya çıktığına dair ön bilgi; deney tasarımında süre ve ölçüm sıklığı seçimini besler.

### 6.2 Gözlemin **yapamayacağı**
- Popülasyon düzeyinde etki büyüklüğü tahmini üretemez.
- Bir mekanizmayı doğrulayamaz (yalnızca aday üretir).
- Literatürdeki iyi kontrollü bir bulguyu "iptal" edemez; yalnızca heterojenite sorusu açar ("kimde, hangi koşulda farklı?").

### 6.3 Kayıt standardı
Her gözlem `04_GOZLEMLER/` altında, §7.3 şablonuyla ve şu zorunlu alanlarla kaydedilir:
- **Maruziyet:** ne, ne kadar, ne kadar süre, ne zaman başladı/bitti.
- **Sonuç:** ölçülebilir olan ne? (kütle, çevre ölçümü, açlık/tokluk skalası, uyku, ölçüm zamanı ve koşulu)
- **Eş zamanlı değişenler (confounder):** aynı dönemde değişen her şey — bu alan dürüstçe doldurulmadıkça gözlem işlenmez.
- **Geri dönüş testi (n-of-1):** maruziyet kaldırıldığında ne oldu? Tekrar uygulandığında? (**Çoklu geri dönüşlü n-of-1, tek seferlik gözlemden kategorik olarak daha güçlüdür** — mümkün olduğunda bu tasarım tercih edilir.)
- **Ne olsaydı bu gözlem yanlış çıkardı?** (falsifikasyon şartı — boş bırakılamaz)
- **Kör olmayan ölçümün etkisi:** beklenti etkisi mümkün mü, ölçüm kör edilebilir mi?

### 6.4 Yükseltme kuralı
Bir gözlem, ancak bağımsız veriyle (literatür veya tasarlanmış deney) desteklendiğinde hipotez kartında **veri** satırına yükselir. O zamana kadar **"test edilmemiş öngörü"** olarak, ama görünür biçimde, kartta durur. Silinmez.

---

## 7. ŞABLONLAR VE KAYIT DÜZENİ

Şablonlar `99_SABLONLAR/` altındadır. Kısaca:

| Şablon | Ne zaman | Dosya |
|---|---|---|
| **Çalışma kaydı** | Her dahil edilen birincil makale için | `99_SABLONLAR/calisma-kaydi.md` |
| **Hipotez kartı** | Her aday mekanizma/sürücü için, tek dosya, sürekli güncellenir | `99_SABLONLAR/hipotez-karti.md` |
| **Gözlem kaydı** | Her kişisel gözlem için | `99_SABLONLAR/gozlem-kaydi.md` |
| **İddia defteri** | Projenin tüm aktif iddialarının tek satırlık listesi + kanıt kodu | `02_LITERATUR/iddia-defteri.md` |

### Klasör düzeni
```
Obesity/
├── GUIDELINE.md                      ← bu dosya
├── 01_SORULAR/
│   └── soru-haritasi.md              ← açık sorular, öncelik sırası
├── 02_LITERATUR/
│   ├── iddia-defteri.md              ← tüm iddialar + D/E kodu + durum
│   ├── veri-aciklari.md              ← arandı, yok
│   └── kayitlar/                     ← çalışma kayıtları (bir makale = bir dosya)
├── 03_HIPOTEZLER/
│   ├── aday-mekanizma-envanteri.md   ← Z1–Z7 skor tablosu
│   └── kartlar/                      ← hipotez kartları
├── 04_GOZLEMLER/                     ← kişisel gözlem kayıtları
├── 05_DENEYLER/                      ← tasarlanan/yürütülen deneyler
└── 99_SABLONLAR/
```

### Dosya adlandırma
- Çalışma kaydı: `yil-ilkyazar-anahtarkelime.md` → `2019-hall-upf-ward.md`
- Hipotez kartı: `H##-kisa-ad.md` → `H03-linoleik-asit.md`
- Gözlem: `G##-tarih-konu.md` → `G01-2026-09-kahvalti-zamanlamasi.md`

---

## 8. DENEY TASARIMI KRİTERLERİ (hücre / n-of-1 / öneri)

Bir deney, yalnızca `veri-aciklari.md` içindeki tanımlı bir açığı kapatıyorsa tasarlanır. Tasarım dosyası şunları içermelidir:

1. **Hangi açığı kapatıyor** (veri açığı ID'si).
2. **Hipotez ve rakip hipotez** — ikisi de yazılmadan tasarım geçersizdir.
3. **Ayırt edici öngörü:** Bu deneyin hangi sonucu H1'i, hangi sonucu H0/H2'yi destekler? Her iki sonuç da hipotezle uyumluysa deney bilgi üretmiyordur — yeniden tasarla.
4. **Maruziyet gerçekçiliği:** kullanılacak doz, insan maruziyetine göre E kodu (§3.2). E3 ise gerekçe.
5. **Kontroller:** çözücü kontrolü, pozitif kontrol, negatif kontrol, zaman kontrolü.
6. **Ölçüm:** birincil sonlanım **önceden** tek olarak belirlenir. Yöntem, zamanlama, kör edilme.
7. **Örneklem/replikasyon:** biyolojik replikat (n) ile teknik replikat ayrımı açıkça belirtilir — teknik replikat n değildir.
8. **Önceden kayıt:** analiz planı veri toplanmadan yazılır ve dosyaya tarihlenir.
9. **Durdurma kuralı:** ne zaman biter; "etki çıkana kadar devam" yasaktır.

---

## 9. MÜDAHALE DEĞERLENDİRME KRİTERLERİ

Bir düğüm ancak beş kriteri birden karşılıyorsa müdahale hedefi olarak listelenir:

| Kriter | Soru |
|---|---|
| **Nedensellik** | K6'ya göre en az KATKILI, tercihen GEREKLİ/YETERLİ etiketi ve D1–D5 kanıtı var mı? |
| **Değiştirilebilirlik** | Gerçek dünyada erişilebilir bir kaldıraç var mı? (maruziyet kesme, zamanlama, bileşim, farmakolojik hedef) |
| **Geri dönüşlülük** | Düğüm değiştiğinde fenotip geri dönüyor mu, yoksa kalıcı programlama mı? (L9 ise büyük ihtimalle önleme hedefi, tedavi hedefi değil) |
| **Etki büyüklüğü ve gecikme** | Ne kadar etki, ne kadar sürede? |
| **Yan etki profili** | Düğüm başka hangi sistemleri kontrol ediyor? (pleiotropi) |

Ayrıca her müdahale önerisi için **"bu yanlışsa ne gözlerdik"** satırı zorunludur.

---

## 10. BAKIM VE ÖZ-DENETİM

- **Tur sonu denetimi:** Her literatür turunun sonunda: (a) hangi iddiam zayıfladı? (b) hangi öngörüm yanlış çıktı? (c) hangi aleyhte veriyi bulup kaydettim? Üçü de boşsa tur yetersizdir.
- **Fikir değişikliği günlüğü:** `02_LITERATUR/iddia-defteri.md` içinde durumu değişen iddialar tarihiyle işaretlenir; eski hali silinmez, üstü çizilir. Projenin öğrenme kaydı budur.
- **Terminoloji disiplini:** "insülin direnci", "inflamasyon", "metabolizma yavaşlaması", "set point", "sağlıklı beslenme" gibi ifadeler, tanımı ve **ölçüm yöntemi** belirtilmeden kullanılmaz. Her biri için `02_LITERATUR/tanimlar.md` içinde operasyonel tanım tutulur.
- **Guideline revizyonu:** Bu dosya sabit değildir. Bir kural işi engelliyor veya yetersiz kalıyorsa değiştirilir; sürüm numarası ve değişiklik gerekçesi en alta yazılır.

---

## SÜRÜM GEÇMİŞİ

| Sürüm | Tarih | Değişiklik |
|---|---|---|
| 0.1 | 2026-09-21 | İlk taslak: epistemik kurallar, zamansal filtre, D/E kanıt sistemi, katman haritası, gözlem protokolü |
