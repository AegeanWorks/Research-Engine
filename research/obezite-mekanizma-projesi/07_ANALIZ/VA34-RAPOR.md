> ## ⚠ MARUZİYET, SONLANIM VE TEKRAR ÜRETİM ŞERHİ (2026-11-30)
> Betik ilk günün besin kayıtlarında `924` ile başlayan kodları ve kayıt başına toplam şeker `<1 g` koşulunu kullanır; doğrulanmış ürün etiketi veya alışılmış tüketim sıklığını ölçmez. CDC’nin 2005–2018 için yedi besin kodu dosyasının tamamında `92410210` şekersiz karbonatlı suyu, `92410310` kolayı, `92410320` ise şekersiz/diyet kolayı tanımlar ([dönem bazlı kayıt](../scratch/k13-va34-kodlar.md)). Aralık yalnız diyet sodadan oluşmaz; kod tanımı, analiz örnekleminde bu ürünlerin kaç kişide bulunduğunu veya `<1 g` eşiğini geçtiğini göstermez. Önceki betik `DR1ISUGR.fillna(0)` ile eksik şekeri sıfır kabul ediyor ve eksik besin kaydını tüketmeme ile karıştırabiliyordu. Güncel betik yalnız güvenilir ilk gün kayıtlarında sınıflama yapar; eksik besin kodu veya aday içecekte belirsiz şeker bulunanlar, kesin pozitif kayıtları yoksa bilinmeyen olarak dışlanır. Kayıt bulunmayan kişiler negatif sayılmaz; yedi dönem dosyasından biri eksik veya okunamazsa betik eksik dönemi sessizce atlamak yerine durur. Güncel betik bu vekili `KOD924_DUSUK_SEKER` diye adlandırır; önceki “diyet soda” adı ürün kimliği kanıtı değildi. Tarihsel katsayılar yeni sınıflamayla hesaplanmadı; bu değişiklik yanlış sınıflama riskinin tümünü gidermez. Önceki modeller MEC ağırlığı kullanıyordu. Güncel betik, [CDC günlük beslenme belgesine](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DR1IFF_J.htm) göre ilk gün `WTDRD1` ağırlığını yedi iki-yıllık dönem için 7’ye bölerek kullanır; kişi içi eksik, sıfır veya tutarsız ağırlığı dışlar. Tam anket tasarımı ve yeni katsayılar veriyle ayrıca doğrulanmalıdır. [CDC değişken listesi](https://wwwn.cdc.gov/Nchs/Nhanes/search/variablelist.aspx?Component=Dietary&Cycle=2017-2018), `DR1IFDCD` ve `DR1ISUGR` alanlarını tanımlar.
>
> Betik serum ürik asidi ve log-dönüştürülmüş GGT'yi modeller; hücre içi NADH, poliol akışı, DNL ve vazopressini doğrudan ölçmez. Kesitsel ilişkiler yön veya tek bir mekanizma belirlemez; eGFR eklenmesi tüm renal ve diğer karıştırıcıları dışlamaz. eGFR'li model eksik eGFR gözlemlerini ayrıca eler. Mevcut çalışma alanında birleştirilmiş girdi ve eşleşen VA34 CSV sonucu bulunamadığından raporlanan sayılar burada yeniden doğrulanamadı; bu, analizin geçmişte çalıştırılmadığını göstermez.
>
> **Varyans sınırı:** Güncel betik ağırlıklı regresyonda tabaka ve PSU birleşimini küme kimliği olarak kullanır; ancak tabakaları anket tasarımında ayrı varyans katmanları olarak modellemez. PSU-kümeli standart hatalar tam NHANES tasarım varyansıyla eşdeğer kabul edilmemelidir. [CDC varyans kılavuzu](https://wwwn.cdc.gov/nchs/nhanes/tutorials/varianceestimation.aspx) tabaka ve PSU bilgisini kullanan tasarım-temelli yöntemleri ve alt nüfus için tasarımın korunmasını açıklar. Buradaki veya tarihsel p-değerleri bu yöntemle yeniden hesaplanmış değildir; güven aralıkları ve anlamlılık anket tasarımına uygun analizle ayrıca değerlendirilmelidir.
>
> **Biyokimya kapsamı:** Önceki betik eksik veya okunamayan BIOPRO dönemlerini sessizce atlıyor ve yinelenen kimliklerden ilkini alıyordu. Güncel betik yedi dosyanın tamamını, ürik asit ve GGT alanlarını ve eksiksiz tekil `SEQN` kimliklerini zorunlu tutar; hatalı girdide durur. Bu kontrol tarihsel sonuçların yedi dönemi gerçekten kapsadığını geriye dönük olarak doğrulamaz.
> CDC BIOPRO_D–J dosyalarıyla yapılan [ön kayıtlı şema denetiminde](../scratch/k13-va34-biopro-d-j.md) 2007–08 dosyası varsayılan UTF-8 okumasında hata verdi; betik bu özel durumda Latin-1 ile tekrar okumak üzere düzeltildi. Yedi dosyada 47.939 tekil biyokimya satırı okundu; bu sayı VA34 analiz örneklemi değildir. Dönemler arası ölçüm karşılaştırılabilirliği bu denetimle kanıtlanmaz.
>
> **Beslenme yükleyicisi denetimi:** Gerçek CDC DR1IFF_D–J dosyaları güncel yükleyiciyle birlikte okundu. Güvenilir besin satırı olan tüm yaşlardaki kişilerde dönemlik pozitif vekil sayıları §4–5 ile eşleşti; bu kişilerde belirsiz sınıf veya eksik/geçersiz ağırlık görülmedi. [Ön kayıt ve dönemlik sayımlar](../scratch/k13-va34-diyet-yukleyici.md). Bu, güvenilir kaydı olmayan kişiler veya biyokimya eşleşmesi hakkında sonuç değildir.
>
> **Kovaryat ve tasarım kimliği:** Önceki betik eksik cinsiyeti `KADIN=0` olarak kodlayabiliyor, eksik tabaka veya PSU değerlerini metne çevirerek sahte bir küme oluşturabiliyordu. Güncel analiz cinsiyet kodu 1 veya 2 olmayanları ve tabaka ya da PSU değeri eksik olanları dışlar. Gebelik durumu bilinmeyenler önceki seçimdeki gibi kalır; bu, onların gebe olmadığı anlamına gelmez. Tarihsel katsayılar bu yeni seçimle hesaplanmadı.
>
> **Birleşik tablonun dönem kapsamı:** Tablo üreticisi 2017–2018 ve 2017–Mart 2020 serilerini birlikte saklayabilir. Güncel VA34, yediye bölünen iki yıllık ağırlıklarla uyumlu 2005–2018 arasındaki yedi dönemi açıkça seçer; 2017–Mart 2020 dönemini bu analize almaz. Birleşik girdide veya nihai örneklemde bu yedi dönemden biri yoksa betik durur. Her dönemin en az bir kayda sahip olması, dönemlerin tamlığını veya temsilini tek başına kanıtlamaz.
>
> **Geçici uçtan uca kontrol:** CDC DEMO, BMX, BIOPRO ve DR1IFF dosyalarından yeniden kurulan dar tabloda güncel iki temel model 29.055 kişiyle çalıştı. Bu tablo tarihsel birleşik dosyayla aynı değildir; eGFR modeli çalıştırılmadı. [Ön kayıt, dönemlik sayılar, keşif katsayıları ve kaynak özetleri](../scratch/k13-va34-yedi-donem-uc-uca.md); tam anket tasarımı varyansı ve nedensel ürün etkisi bu denetimle doğrulanmadı.
> **Sonraki eGFR duyarlılığı:** Aynı dar yeniden kurulumda 29.054 kişilik kreatinin alt örnekleminde, ürik asit için vekil katsayısı eGFR eklenince −0,07718'den −0,08950'ye; log-GGT için −0,05538'den −0,05444'e değişti. [Ön kayıt ve sonuç](../scratch/k13-va34-egfr-yedi-donem.md). Bu aynı örneklemli keşif karşılaştırmasıdır; nedensel veya tasarım-temelli anlamlılık sonucu değildir.

> ## ⚠ AŞIRI GENELLEME — bkz. [DÜZELTME-2026-09-25 §B](DUZELTME-2026-09-25.md)
> Ham null bulgular (ürik asit/GGT düşüyor) muhtemelen gerçek, ama "iki devasa yolağı kusursuzca ayırıyor", "pre-print için devrimsel" gibi ifadeler kesitsel, tek modelli bir bulgu için aşırı kesin.
>
> **✅ eGFR KONTROLÜ TAMAMLANDI (2026-09-27).** `va34_diet_soda_reductive_stress.py`'ye eGFR eklendi (n=26.351). **Her iki bulgu da hayatta kaldı, biri beklenenin aksine güçlendi:** Ürik asit katsayısı −0.0741 (p=0.014) → **−0.0891 (p=0.003)** — öngörümün aksine (doğrudan renal atılım yolu nedeniyle küçüleceğini bekliyordum) eGFR eklenince zayıflamadı, güçlendi; eGFR'nin kendisi beklendiği gibi çok güçlü (β=−0.0210, p<0.0001) ama ~~diyet-soda ilişkisini açıklamıyor~~; bu dışlama gösterilmedi. GGT katsayısı −0.0472 (p=0.003) → −0.0460 (p=0.004) — neredeyse değişmedi. ~~**Sonuç: "diyet soda içenlerde ürik asit ve GGT daha düşük" bulgusu böbrek fonksiyonunun bir vekili değil**~~; eGFR ayarı bu dışlamayı tek başına kanıtlamaz — dil hâlâ "kusursuzca ayırıyor" gibi çürütülemez ifadelerden arındırılmalı, ~~ama sayısal bulgunun kendisi artık eGFR-kontrollü ve sağlam~~; tarihsel sayılar mevcut girdilerle ve tam anket tasarımıyla doğrulanmış değildir.

# VA-34: Diyet Soda, Redüktif Stres (Ürik Asit/GGT) ve Çifte Yolak Ayrışması

**Durum:** 🔍 Falsifikasyon ve Biyokimyasal Ayrışma (Pre-print İçin Kritik Kanıt)
**Tarih:** 2026-09-25
**İlişkili Kavramlar:** Ürik Asit, GGT, Poliol Yolağı, Vazopressin

## 1. Beklenti ve Analiz
Daha önceki analizlerde Diyet Soda (yapay tatlandırıcılar) içenlerin, BMI'larının bağımsız olarak +1.62 puan daha yüksek olduğunu bulmuştuk (VA-28). Bunun nedeninin Osmolar Gap (artan osmolalite) olduğunu kurmuştuk.
Peki bu osmotik yük, hücre içinde "Redüktif Stres" (NADH yığılması ve DNL) yapıyor mu? Bunu test etmek için NHANES'te (n=26,353) Diyet Soda tüketiminin sistemik Redüktif Stres vekilleri olan **Ürik Asit** ve **GGT** üzerindeki etkisini modelledik.

## 2. Şok Edici Sonuçlar (Falsifikasyon)
- **Ürik Asit:** ~~Diyet soda içmek ürik asidi düşürüyor~~; raporlanan modelde kodlanan tüketim ile ürik asit ters ilişkili (Beta = -0.074, p=0.014).
- **GGT:** ~~Diyet soda içmek GGT'yi düşürüyor~~; raporlanan modelde kodlanan tüketim ile log-GGT ters ilişkili (Beta = -0.047, p=0.003).

## 3. Yorum (2026-09-26'da hedge edildi)
Bu negatif sonuç, modelin önerdiği **iki ayrı yolağın ayrışmasıyla tutarlıdır** — ama aşağıdaki mekanizma anlatısının hiçbir ara adımı (poliol yolağı aktivitesi, vazopressin düzeyi, V1a reseptör aktivasyonu) bu analizde doğrudan ölçülmedi; bu bir çıkarımdır (K9), kanıtlanmış bir zincir değil.

**Yolak 1 (önerilen): Redüktif Stres Motoru (Hücre İçi - Poliol)**
Gerçek şekerler (Glukoz) ve yüksek hücre-içi tonisite (Sodyum), hücreyi Poliol yolağına (endojen früktoz üretimine) zorlayabilir. Bu yolak NADPH tüketip NADH üreterek Redüktif Stres (Ürik asit ve GGT artışı) yaratabilir ve De Novo Lipogenez'i tetikleyebilir — bu adımların hiçbiri burada doğrudan test edilmedi.

**Yolak 2 (önerilen): Vazopressin Lipoliz Kilidi (Sistemik - Beyin)**
Diyet sodalardaki yapay tatlandırıcılar metabolize edilemeyen ozmotik ajanlar olarak kanda osmotik yük yaratıyor olabilir, bu da Vazopressin salınımını ve V1a-aracılı antilipolitik etkiyi tetikleyebilir ([VA-25](VA25-RAPOR.md)'te osmolalite-BMI ilişkisi olarak eGFR-kontrollü şekilde gösterildi) — ama vazopressinin kendisi burada da ölçülmedi.

**Gözlenen ayrışma:** Diyet soda içenlerde ürik asit ve GGT (Poliol/redüktif-stres göstergeleri) **düşüyor, artmıyor** — ~~bu, "diyet soda redüktif stres yaratır" hipotezini çürütüyor.~~ Bu hipotez doğrudan ölçülmediği için tek başına çürütülmüş sayılmaz. Aynı zamanda diyet soda BMI ile bağımsız ilişkili ([VA-28](VA28-RAPOR.md)). ~~Bu iki bulgu birlikte, diyet sodanın BMI ile ilişkisinin (nedensel ise) redüktif-stres yolağı üzerinden olmadığını düşündürüyor~~; yolak aracılığı bu analizle belirlenemez — ama hangi yoldan olduğu (vazopressin dahil) bu veriyle doğrudan kanıtlanmadı, yalnızca dışlanmamış bir aday olarak kalıyor.


## 4. 2017–2018 bir günlük vekil kapsamı — 2026-12-01

[CDC DR1IFF_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DR1IFF_J.XPT) dosyasının güvenilir (`DR1DRSTZ=1`) ve en az bir besin kaydı olan **7.483** kişisi içinde, 924 kod aralığında satır başına toplam şeker ≥0 ve <1 g ölçütüne **497** kişi girdi. Bunların 121'inde `92410210` (şekersiz karbonatlı su), 207'sinde `92410320` (diyet kola), 4'ünde `92410310` (normal kola) kaydı vardı; su ve diyet kola grupları 8 kişide örtüşüyordu. Bu gruplar tüm 497 kişiyi kapsamaz ve bir kişi birden fazla grupta bulunabilir.

Bu **ağırlıksız, tüm yaşlara ait tek günlük** kapsam denetimidir; alışılmış tüketim, nüfus prevalansı veya VA34 biyokimya alt örneklemi sonucu değildir. Besin kodu açıklamaları [CDC DRXFCD_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.XPT) dosyasından alındı. İndirilen DR1IFF_J dosyasının SHA-256 özeti `dc0d7a563f393bd368e23b524fbfd6f98a960f3932bfa8931ca35e6dbb0b6d4f` idi. Sayımlar iki ayrı yöntemle eşleşti; ön kayıt [K13 kartında](../scratch/k13-va34-kayitlar-j.md).

Tekrar üretim: CDC XPT dosyasını indirip `python 07_ANALIZ/betik/va34_924j_audit.py <DR1IFF_J.XPT>` çalıştırın. Betik girdinin SHA-256 değerini ve sayımları yazar; ham dosya projeye kaydedilmedi.


## 5. Önceki dönemlerde aynı vekil — 2026-12-01

Aynı tek günlük, ağırlıksız sayım 2005–2016 dosyalarına uygulandı. “Güvenilir”, en az bir besin kaydı ve `DR1DRSTZ=1` olan kişileri; “vekil”, 924 aralığında ≥0 ve <1 g şekerli en az bir satırı belirtir. Su, diyet kola ve normal kola sayıları seçili kodlara ait tekil kişi sayılarıdır; gruplar örtüşebilir ve vekilin tamamını kapsamaz.

| Dönem | Güvenilir kişi | Vekil | Şekersiz su | Diyet/şekersiz kola | Normal kola | Su ∩ diyet kola |
|---|---:|---:|---:|---:|---:|---:|
| 2005–06 | 9.169 | 1.015 | 58 | 501 | 11 | 7 |
| 2007–08 | 9.117 | 1.027 | 52 | 529 | 4 | 2 |
| 2009–10 | 9.623 | 1.081 | 87 | 519 | 3 | 12 |
| 2011–12 | 8.389 | 777 | 80 | 380 | 3 | 10 |
| 2013–14 | 8.531 | 780 | 100 | 371 | 3 | 5 |
| 2015–16 | 8.326 | 576 | 87 | 290 | 4 | 8 |

D ve I dönemleri bağımsız ikinci sayımla da eşleşti; diğer dönemler ana betikle sayıldı. [Ön kayıt ve altı CDC kaynak dosyasının SHA-256 özetleri](../scratch/k13-va34-kayitlar-d-i.md) saklandı. Bunlar **tüm yaşların ham sayılarıdır**; ağırlıklı prevalans, zamansal eğilim veya VA34 biyokimya örneklemi olarak yorumlanamaz. Ham XPT dosyaları projede tutulmadı.


## 6. 2017–2018 yetişkin biyokimya eşleşmesi — 2026-12-01

[DR1IFF_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DR1IFF_J.XPT), [DEMO_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.XPT), [BMX_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BMX_J.XPT) ve [BIOPRO_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.XPT) tekil `SEQN` ile eşleştirildi. Yaş 20–74, `RIDEXPRG != 1`, BMI/ürik asit/GGT, güvenilir ve sınıflanabilir ilk gün besin kaydı, pozitif tutarlı `WTDRD1`, cinsiyet, tabaka ve PSU mevcut olma koşullarıyla **3.909** kişi kaldı. Bunların **340**'ı 924 ve satır başına şeker ≥0, <1 g vekiline girdi.

Vekile girenler içinde **89** kişi şekersiz karbonatlı su, **154** kişi diyet kola koduna sahipti; **7** kişi her ikisine sahipti. Normal kola kodu ile eşiğe giren kişi **0** idi. Gruplar örtüşebilir, tüm vekili kapsamaz ve bunlar ağırlıksız sayılardır.

Örneklemde `RIDEXPRG` değeri 1 veya 2 olmayan **3.075** kişi vardı; erkekleri ve alanın yayımlanmadığı yaşlardaki kadınları da içerdiğinden bu sayı gebe olmayan kadın sayısı değildir. [CDC demografi belgesi](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.htm), gebelik durumunun yalnız 20–44 yaş kadınlar için yayımlandığını belirtir. Bilinmeyen veya uygulanmayan durumları otomatik olarak gebe değil saymak gerekçelendirilemez.

İki ayrı sayım yöntemi eşleşti; girdilerin SHA-256 özetleri ve ön kayıt [K13 kartındadır](../scratch/k13-va34-j-biyokimya.md). Yeniden üretim: dört XPT dosyasını indirip `python 07_ANALIZ/betik/va34_924j_biochem.py --food DR1IFF_J.XPT --demo DEMO_J.XPT --bmx BMX_J.XPT --bio BIOPRO_J.XPT` çalıştırın. Bu tek dönemli, ağırlıksız kapsam denetimi orijinal yedi dönemli VA34 katsayılarını veya nüfus prevalansını üretmez; ham dosyalar projede tutulmadı.

## 7. Eşleşen vekil grubunun kod bileşimi — 2026-12-01

Önceki bölümdeki 340 kişi arasında, seçime giren kayıtların her kod için tekil kişi sayıları aşağıdadır. Açıklamalar [CDC DRXFCD_J](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.XPT) dosyasının uzun açıklamalarıdır. **23 kişi birden fazla farklı kodda bulunduğu için satırlar toplanamaz.**

| Kod | CDC açıklaması | Kişi |
|---|---|---:|
| 92410320 | Soft drink, cola, diet | 154 |
| 92410210 | Carbonated water, unsweetened | 89 |
| 92410350 | Soft drink, cola, decaffeinated, diet | 41 |
| 92410520 | Soft drink, fruit flavored, diet, caffeine free | 21 |
| 92410560 | Soft drink, fruit flavored, caffeine containing, diet | 18 |
| 92410370 | Soft drink, pepper type, diet | 16 |
| 92410250 | Carbonated water, sweetened, with low-calorie or no-calorie sweetener | 11 |
| 92410720 | Soft drink, root beer, diet | 7 |
| 92410620 | Soft drink, ginger ale, diet | 3 |
| 92410400 | Soft drink, pepper type, decaffeinated, diet | 2 |
| 92411610 | Soft drink, cola, fruit or vanilla flavored, diet | 2 |
| 92410420 | Soft drink, cream soda, diet | 1 |
| 92410510 | Soft drink, fruit flavored, caffeine free | 1 |

Bu sayımlar tek günlük ve ağırlıksızdır; içeceklerin içeriklerini bağımsız doğrulamaz, nüfus prevalansını veya VA34 regresyon sonuçlarını vermez. Şeker eşiği ürün etiketine eşdeğer değildir. [Ön kayıt ve kod dosyası özeti](../scratch/k13-va34-j-kod-bilesim.md); yukarıdaki dört dosyalı tekrar üretim komutu kod sayımlarını da verir.
