# TUR 210 — Set-point kalıcılığı: geri çekilme ayırt edicisi

**Tarih:** 2026-10-11 · **Tetikleyici:** kullanıcı — *"Amacımız bilimsel literatür üstünden sentez ile çözüm bulmak"* (beş turluk araç/denetim serisinden bilime dönüş)

---

# K13 ÖN-KAYIT — arama ÖNCESİ yazıldı

> ⛔ **Bu blok hiçbir arama, hesap veya kaynak okuması yapılmadan yazıldı.** Sonradan
> değiştirilmesi yasaktır (K13). Tur sonunda hangisinin tuttuğu/çürüdüğü açıkça yazılır.

## Hedef sorusu

Bu oturumda sabit doz tirzepatid sorusundan **üç davranış sınıfı** türetildi:

| Sınıf | Davranış | Mekanistik çıkarım |
|---|---|---|
| **① Erozyona giren** | Tedavi sürerken etki azalır (taşifilaksi) | Kontrolör müdahalenin **etrafından** adapte oluyor → müdahale kontrolörün **aşağısında** |
| **② Doza bağlı, erozyona girmeyen** | Sabit dozda etki korunur, **bırakılırsa geri döner** | Müdahale bir **kontrolör girdisini** yeni düzeyde tutuyor; set-point'in kendisi **yerinde** |
| **③ Kalıcı** | Bırakıldıktan **sonra** da korunur | **Set-point'in kendisi** taşınmış |

★ Çıkarım: **erozyonsuzluk bir konum belirtecidir** (kontrolör-girdi düzeyi mi, aşağısı mı) — ama ② ile ③'ü ayırt **etmez.** ②/③ ayrımını yapan tek deney **geri çekilmedir**, tedavi süresi değil.

**Soru:** Herhangi bir müdahale sınıfı, bırakıldıktan sonra korunan kilo kaybı üretiyor mu; üretiyorsa ②'den mekanistik olarak **neyle** ayrılıyor? (Projenin hedefi: set-point'i yukarı/aşağı süren **veya koruyan** mekanizma.)

## Öngörüler

### Ö1 — Farmakolojik inkretin müdahaleleri **sınıf ②**'dir
Sabit dozda erozyon yok ama geri çekilmede belirgin geri alım olur.
· **güven: yüksek**
· **doğrulama ölçütü:** randomize geri çekilme kolu olan bir RCT'de, bırakma kolunun kaybedilen kilonun **>%50**'sini ~1 yıl içinde geri alması. (Aday deney: SURMOUNT-4, PMID 38078870 — T208'de kimliği doğrulandı; sayısal sonuç **ezberden yazılmayacak**, kaynaktan okunacak.)

### Ö2 — Hiçbir farmakolojik müdahale popülasyon düzeyinde **sınıf ③** göstermeyecek
· **güven: yüksek**
· **doğrulama ölçütü:** ≥6 ay ilaçsız izlemde, kaybın korunduğu (ilaç koluyla farksız) tek bir RCT bile bulunamaması.

### Ö3 — ★ Bariatrik cerrahi **③ gibi görünecek ama mekanizması ② ile karışacak**
Cerrahi, girdiyi **üreten anatomiyi** kalıcı olarak değiştirir (barsak hormon salgısı, besin algılama). Yani "kalıcı olarak kurulmuş bir ② müdahalesi" olabilir — set-point'in taşınabildiğinin kanıtı **değil**.
· **güven: orta-yüksek**
· **doğrulama ölçütü:** cerrahi sonrası geri alımın, ameliyat öncesi barsak hormon profilinin **geri dönüşüyle** birlikte gitmesi. Birlikte gidiyorsa ②; set-point taşınmışsa geri alım hormon profilinden **bağımsız** olmalı.
· ⛔ Bu öngörü turun **en kırılgan** olanı (aşağıya bakınız).

### Ö4 — Asimetri: set-point **yukarı** kalıcı taşınabilir, **aşağı** taşınamaz
Gerçek ③ kanıtı erişkin müdahalelerinde değil, **gelişimsel/kritik pencere** maruziyetlerinde (perinatal programlama) bulunacak.
· **güven: orta**
· **doğrulama ölçütü:** perinatal maruziyetin erişkin savunulan ağırlığını kalıcı yükselttiğini gösteren deneysel kanıt varken, erişkinde kalıcı **düşürme** gösteren eşdeğer kanıtın olmaması.
· Bağlantı: projenin **Katman-3 asimetrisi** bulgusu.

### Ö5 — "Koruma" kanıtı "düşürme" kanıtından **güçlü** olacak
Set-point'in yükselmesini **önleme** (hiç yükselmemesi) literatürü, yükselmişi düşürme literatüründen mekanistik olarak daha sağlam olacak.
· **güven: orta**
· **doğrulama ölçütü:** önleme tarafında müdahale-öncesi/sonrası savunulan ağırlık ölçümü içeren deneysel tasarımların, düşürme tarafındakilerden daha sık olması.

## ★ En çok yanlış çıkmasını beklediğim: **Ö3**

İki yönden yanlış olabilir: **(a)** cerrahi sonrası set-point değişimi beklediğimden daha iyi desteklenmiş olabilir; **(b)** cerrahi dışında, çok uzun süreli bir müdahalenin yeni bir savunulan ağırlık kurduğu ayrı bir sınıf bulunabilir. İkisi de Ö3'ü **ve** Ö2'yi birlikte çürütür.

## ⛔ Üç-sınıf çerçevesini çürütecek bulgular (şimdiden yazıldı)

| Bulgu | Neyi çürütür |
|---|---|
| Erozyona giren bir etkinin doz artışıyla geri gelip **yeniden erozyona girmemesi** | ① ile ② arasındaki sınırı bulanıklaştırır |
| Geri çekilmede **başlangıcı aşan** geri alım (overshoot) | ★★★ Tedavi **sırasında** set-point'in **yukarı** kaydığını ima eder — en ilginç ve en rahatsız edici olasılık |
| Sabit dozda erozyon **ve** geri çekilmede korunma (ikisi birlikte) | Üç sınıfın tamamını geçersiz kılar |

## §A.4 sınırı — bu turda geçerli

Bu tur **mekanizma üretir ve müdahale sınıflarını kanıt kalitesine göre değerlendirir**.
⛔ **Ajan seçmez, doz önermez, protokol kurmaz.** Sınıf ②/③ ayrımı bir **mekanizma iddiası**dır, tedavi önerisi değildir.

---

# ARAMA VE BULGULAR

**Kanonik kayıt:** iddia **809-813** · ön-kayıt commit'i **`43f59c3`** (aramadan önce atıldı)

## K13 PUANLAMASI — hangisi tuttu

| Ö | Öngörü | Sonuç | Not |
|---|---|---|---|
| **Ö1** | İnkretinler sınıf ② | ✅ **TUTTU** | Ölçüt *">%50 geri alım, ~1 yıl"* → ölçülen **%53** (52 hafta). Devam kolu **daha da kaybetti** (−%5,5) → taşifilaksi yok |
| **Ö2** | Hiçbir farmakolojik müdahale sınıf ③ göstermeyecek | ◐ **İNSANDA TUTTU, RODENTTE ÇÜRÜDÜ** | ⚠ Ölçütü *"RCT/popülasyon"* diye yazmıştım; bu beni aşırı iddiadan korudu **ama asıl sinyali neredeyse kaçırttı** |
| **Ö3** | Bariatrik cerrahi ③ gibi görünüp ② ile karışacak | ◐ **SINANAMADI** | Ön-kayıtlı ölçütüm (geri alım ↔ barsak hormon profilinin geri dönüşü) **mevcut veriyle cevaplanamıyor**. Tek yakın bulgu kesitsel: kiloyu koruyanlarda GLP-1 yanıtı **daha güçlü** — tahmin ettiğim yöne uyuyor ama nedensellik kurmuyor |
| **Ö4** | Set-point yukarı kalıcı taşınır, aşağı taşınmaz | ⛔ **ÇÜRÜDÜ** (yarısı) | Yukarı taşınma desteklendi (perinatal modeller), ama **erişkin aşağı taşınmanın da bir adayı var** (812) → asimetri iddiası düştü |
| **Ö5** | "Koruma" kanıtı "düşürme"den güçlü | ◐ **KISMEN** | Güçlü değil ama **farklı bir büyüklük** ölçüyor: kontrolör **kazancı** (813) |

★ **En çok yanlış çıkmasını beklediğim Ö3'tü.** Çürümedi — **sınanamadı.** Bu ayrı bir sonuçtur ve ön-kayıt olmasa "destekleniyor" diye okunabilirdi.

⛔ **Çerçeveyi çürütecek diye yazdığım üç bulgudan biri sınandı:** *overshoot* (başlangıcı aşan geri alım) **gözlenmedi** — plasebo kolları başlangıcın **altında** bitti. En rahatsız edici olasılık gerçekleşmedi. Ama **ön-kayıtta olmayan dördüncü bir davranış** çıktı: **kısmî kalıcılık** (810).

---

## §1 — Ö1: tirzepatid sınıf ② (iddia 809)

SURMOUNT-4 · Aronne LJ, *JAMA* 2024 · **PMID 38078870** · NCT04660643 — birincil özetten, ezberden değil:

| | |
|---|---|
| Tasarım | 36 hafta açık etiketli alım → **n=670** 1:1 randomize, 52 hafta çift kör |
| Alım dönemi kaybı | **%20,9** (başlangıç 107,3 kg) |
| Hafta 36→88 | tirzepatid **−%5,5** vs plasebo **+%14,0** (fark **−%19,4**, %95 GA −21,2/−17,7, **P<0,001**) |
| Kaybın ≥%80'ini koruyan | **%89,5** vs **%16,6** |
| Hafta 0→88 toplam | **%25,3** vs **%9,9** |

**İki yönlü okuma:** devam kolu 88 haftada **daha da kaybetti** → **erozyon yok**, sınıf ① değil. Bırakma kolu kaybının **%53'ünü** geri aldı (107,3 → 84,9 → 96,8 kg) → ön-kayıtlı ölçüt tuttu.

Semaglutid aynı yönde: STEP 4 · Rubino D, *JAMA* 2021 · **PMID 33755728** — hafta 20→68 devam **−%7,9** vs plasebo **+%6,9**.

★ **Birincil doğrulama yine kazandırdı:** ikincil kaynaklardan biri devam kolunu *"%6,7"* diyordu; birincil özet **%5,5**.

## §2 — Ön-kayıtta olmayan dördüncü davranış (iddia 810)

Plasebo kolu bir yıl ilaçsız izlemden sonra başlangıcın **%9,9 altında** kaldı: kaybın **%53'ü geri alındı, %47'si durdu.** STEP 4 yorumu da *"alım öncesi başlangıca dönmedi"* diyor.

⛔ **Ama iki okumayı ayırt edemiyoruz:**
**(a)** yavaş kinetik — geri alım 52. haftada henüz bitmemiştir · **(b)** kısmen taşınmış set-point.

Eksik olan iki şey: **tedavisiz kontrol kolu yok** (STEP 4 için açıkça: *"absence of an untreated control group"*) ve **plato ile yavaşlama ayırt edilemez** — denemenin bittiği yerde görülen plato, platonun kanıtı değildir.

→ **VERİ AÇIĞI (VA-91):** ilaç bırakıldıktan sonra **≥3 yıl**, tedavisiz kontrol kollu, tercihen savunulan-ağırlık provokasyonu içeren izlem. **Bu açık kapanmadan ne "ilaçlar set-point'i kısmen düşürüyor" ne de tersi denebilir.**

## §3 — ★★★ Turun asıl bulgusu: ayırt edici yanlış eksendeydi (iddia 811)

Üç sınıfı ②/③ için **geri çekilmeye** bağlamıştım. Nicel karşı örnek: rapamisin tek doz, yarı ömür **~30 saat**, etki **74 gün** → **~60 yarı ömür**. İlaç yokken etki duruyorsa geri çekilme bir sınıf belirteci olamaz.

**Doğru eksen — müdahale neyi değiştirir:**

| Sınıf | Değişen | Örnek |
|---|---|---|
| ① | kontrolörün **aşağısı** (kontrolör etrafından adapte olur) | erozyona giren müdahaleler |
| ② | kontrolörün **girdisi**, yalnız ilaç varken | tirzepatid, semaglutid (**D2/E1**) |
| ③ | girdiyi **üreten sistem** | bariatrik cerrahi (anatomik) · rapamisin tek doz? (**D6/E3**) |

★★★ **Hedefin yeniden ifadesi: set-point'i aşağıda tutan bir molekül değil, girdi üreticisini yeniden kuran bir perturbasyon aranıyor.** Cerrahi bunu anatomik olarak yapıyor; bulduğum tek **farmakolojik ve geçici dozlu** aday rapamisin.

★ Ayakta kalan kısım: **erozyonsuzluk hâlâ bir konum belirteci** (kontrolör-girdi düzeyinde veya üstünde). Çüren yalnız geri çekilmenin ②/③'ü ayırdığı varsayımı.

## §4 — Aday sınıf ③ ve neden henüz iddia değil (iddia 812)

Hebert M ve ark., *PLoS One* 2014;9(5):e93691 · **PMID 24787262** · `pmid.ps1` ile doğrulandı, geri çekilmemiş. Erkek Sprague Dawley, n=10/grup, tek i.p. doz.

**★★★ En güçlü tek kanıt — eş-besleme (yoke) ayrışması:** YOKE sıçanları 5 gün RAP'ın alımına eşlendi; serbest beslemeye dönünce **daha çok yiyip kilo aldılar. RAP sıçanları bu geri tepmeyi yapmadı.** Aynı kalorik yörünge, **farklı savunma davranışı** → etki yalnız alım baskısı değil.

**Açlık provokasyonu:** geç provokasyonda iki grup **aynı hızda** toparlandı; alım vücut ağırlığına normalize edilince fark yok (**0,100 vs 0,098**) → kontrolör sağlam, **daha alçak bir düzey etrafında** çalışıyor.

Yazarların ifadesi: *"RAP does not simply inhibit FI and FE, but rather lowers the defended level of body weight."*

Malaise **CTA ile sınandı** (LiCl pozitif kontrollü) → yok. Glukoz toleransı 2. haftada normal.

### ⛔ Neden D6/E3 ve neden hâlâ "ön-bulgu"

| Açık | Neden önemli |
|---|---|
| ⛔⛆ **Yağsız kütle ölçülmedi** | Yalnız yağ yastıkları, o da yalnız iki-doz kohortunda. mTOR inhibisyonu protein sentezini bozar → **kas kaybı** savunulan ağırlığı set-point değişmeden düşürür. **Bu alternatif açık duruyor** — benim en güçlü itirazım |
| ⛔ **Enerji harcaması hiç ölçülmedi** | Savunulan-düzey iddiası yalnız alım + ağırlık üzerine kurulu |
| ⛔ **Beyin aracılığı çelişkili** | Hebert'in i.c.v. kolu yalnız **~15 gün** etki verdi, 74 günü **yeniden üretmedi.** Toklu HZ ve ark., *Clin Exp Pharmacol Physiol* 2016;43:802-807, **PMID 27232670**: yaşlı F344xBN'de **4 haftalık santral infüzyon alımı ve ağırlığı değiştirmedi**, S6-P karaciğer/hipotalamus/arka beyinde azalmadı |
| ⚠ Doz | 10 mg/kg vs kronik çalışmaların 0,2-5 mg/kg/gün'ü; insan klinik sirolimus ~0,03 mg/kg → **~50 kat** → E3 |
| ⚠ Diğer | Tek cinsiyet (erkek), tek laboratuvar, resmî kısıtlılık bölümü yok, ilk ölçüm 24. saatte (erken hiperfaji kaçırılmış olabilir) |

★ Tür/yaş/uygulama farkı → Toklu **temiz bir replikasyon başarısızlığı değil**; ama santral mekanizma **kanıtlanmamış** sayılır. Scarpace/Toklu'nun *periferik mTOR → hipotalamusa "aşırı besin" sinyali* önerisi 811'in **girdi tarafı** okumasıyla çelişmiyor, onu yeniden konumlandırıyor.

## §5 — Ö5: üçüncü eksen, kontrolör kazancı (iddia 813)

DIO/DR sıçanları: normal yeme geçişinde **DR alımını ~%60, obez DIO yalnız ~%20** azaltır → koruyucu fenotipin imzası **yüksek düzeltici kazanç**, alçak set-point değil. DIO'da melanokortin duyarlılığı **yalnız PVN'de** kaybolur ve yeniden beslemeyle **geri döner** → yükselmiş set-point **aktif olarak savunuluyor**, pasif bir kayma değil.

★★ **Üç ayrı eksen:** ① set-point **düzeyi** · ② müdahalenin **konumu** (811) · ③ kontrolörün **düzeltici kazancı** (bu bölüm). Projenin *"veya koruyan"* hedefi **③**'e bakıyor ve bu eksen defterde daha önce ayrı adlandırılmamıştı.

⛔ **813 bir derece taşımıyor:** üç bulgunun üçü de ikincil özetten okundu, `pmid.ps1` koşulmadı → **VA-90**'da birincil doğrulama yapılacak. K12 gereği iddia olarak kullanılamaz.

## §6 — §A.4 sınırı

Bu tur **mekanizma üretti ve müdahale sınıflarını kanıt kalitesine göre değerlendirdi.**

⛔ **Hiçbir ajan seçilmedi, doz önerilmedi, protokol kurulmadı.** Özellikle: **rapamisin bir müdahale önerisi DEĞİLDİR** — D6/E3 bir rodent ön-bulgusudur, dışlanmamış ciddi bir karıştırıcı taşır (yağsız kütle) ve insan sirolimus maruziyetinin ~50 katı dozda elde edilmiştir. Burada değerlendirilen şey **mekanizma sınıfıdır**, molekül değil.

## §7 — Açılan borçlar

| Kod | İçerik |
|---|---|
| **VA-90** | 813'ün üç kaynağının birincil kimlik doğrulaması (DIO/DR %60 vs %20 · PVN melanokortin · leptin-düşürme) |
| **VA-91** | İlaç bırakma sonrası ≥3 yıl, tedavisiz kontrol kollu izlem var mı? (810'un ayırt edilemezliği) |
| **VA-92** | "Girdi üreticisi" nasıl **ölçülür**? 811 operasyonel bir büyüklük tanımlamıyor |
| **VA-93** | Hebert 2014 replike edildi mi? Yağsız kütle + enerji harcaması ölçen takip çalışması var mı? |

## §8 — Bütünlük

811 iddia (max 813) · ön-kayıt `43f59c3`'te **aramadan önce** damgalı · 4 PMID `pmid.ps1` ile doğrulandı, 0 geri çekilmiş · K5 aleyhte geçişi yapıldı ve **çatışma buldu** (Toklu 2016).
