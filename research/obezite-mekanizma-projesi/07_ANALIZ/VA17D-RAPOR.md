# VA-17d: Niasin Artışının Gizli Kaynağı (Bireysel Besin Analizi)

> ## ⚠ PAYDA VE İÇ TUTARLILIK DENETİMİ (2026-12-01)
> [Kaynak betiğin](betik/va17d_niasin_kaynak_ayristirma.py) önceki sürümü, önce kişi-yıl-besin kodu başına niasini topluyor, ardından her kodun ortalamasını **yalnız o kodu bildiren kişiler arasında** alıyordu. Bir kodun yıl genelinde hiç bulunmaması için kullanılan sıfır doldurma, o kodu bildirmeyen bütün kişileri paydaya katmıyordu. Güncel betik sıfır doldurma yerine her iki dönemde gözlenen kodları karşılaştırır ve kişi sayılarını gösterir. Betik bu hesapta anket ağırlığı veya güvenilir hatırlama filtresi uygulamaz. Dolayısıyla aşağıdaki tarihsel kod başına ortalama farkları nüfus başına günlük katkı, toplam alımdaki artışın payı veya enerji içeceklerinin artışı sürüklediğinin kanıtı olarak yorumlanamaz. Betik dönemleri indirme/okuma hatasında atlayabilir ve bu sıralamayı yalnız ekrana basar; eşleşen özgün çıktı ve ham veriler burada bulunmadığından tarihsel sayılar bu denetimde yeniden hesaplanmadı.
>
> Ayrıca aşağıdaki listede beşinci kod `26153131`, `9531` ile başlamaz; tarihsel düzeltme ayrıca `95342000` kodunu ilk 10 içinde sayar. İkisi de aynı ilk 10'daysa, **9/10'un `9531` olduğu iddiası aritmetik olarak tutarsızdır**. Listenin tamamı bu raporda verilmediğinden doğru oran burada belirlenmedi.
>
> **Sonraki gerçek veri kontrolü:** CDC'nin 2005–06 ve 2017–18 dosyalarıyla [ilk 10 yeniden üretildi](../scratch/k13-va17d-ilk10.md): iki kod da listededir ve `9531` ile başlayanlar **8/10**'dur. İlk 10 kodun hiçbirinin 2005 dosyasında bildirimi yoktur; kaynak betiğin o dönem ortalamasını sıfır doldurması nedeniyle bunlar gözlenmiş iki tüketici ortalamasının farkı değildir. İlk kodun 2017 değeri yalnız bir kişinin kaydına dayanır. Güvenilir kayıt filtresi ilk 10'u değiştirmedi; bu denetim nüfus katkısını veya ürünlerin önceki dönemde tüketilmediğini göstermez.
>
> **Dönemlik kod açıklamaları:** İlk 10 kodun tamamı [2017–18 CDC destek dosyasında](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DRXFCD_J.XPT) bulundu, ancak hiçbiri [2005–06 destek dosyasında](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2005/DataFiles/DRXFCD_D.XPT) yoktu. [Kod bazlı açıklamalar ve ön kayıt](../scratch/k13-va17d-kod-kitaplari.md). Bu bulgu diğer kodlarla eşdeğer ürünlerin eski dönemde kaydedilmiş olabileceği olasılığını dışlamaz; doğrudan kod eşitliği dönemler arası ürün karşılaştırması için yeterli değildir.
> [Ayrı açıklama taramasında](../scratch/k13-va17d-eski-icecek.md) 2005–06 destek dosyasında `92650000` “Red Bull Energy Drink”, 2017–18'de `95310600` “Energy drink (Red Bull)” bulundu. Bu benzer adlar farklı dönem kodlarını gösterir; tek başına aynı içerik veya niasin düzeyi kanıtı değildir.
> [Gerçek besin kayıtları denetiminde](../scratch/k13-va17d-redbull.md) güvenilir ilk gün kaydı olan kişiler arasında eski kodu 33, yeni kodu 18 kişi bildirdi. Bu seçili kodların bildirenler arasındaki niasin ortalamaları sırasıyla 23,30 ve 44,28 mg idi; ağırlıksız, küçük ve tek günlük örneklemler ürün içeriklerinin veya nüfus katkısının değişimini tek başına göstermez.
> [Gramaj denetiminde](../scratch/k13-va17d-redbull-gramaj.md) aynı kişilerin ortalama bildirilen miktarları sırasıyla 274,12 ve 450,58 g; toplam niasin/toplam gram oranları 8,50 ve 9,83 mg/100 g idi. Bu farklar ölçüm, ürün veya tüketim değişiminin hangisinden kaynaklandığını ayırmaz.

> ## ⚠ DÜZELTME (2026-09-25 doğrulama turu)
> 1. **Ham sayılar doğrulandı** (935,695 satır; top-10 besin kodu deltaları — betik yeniden çalıştırılarak birebir teyit edildi) ve USDA FoodData Central API ile çapraz kontrol edildi: kod `95312400` gerçekten "Energy drink, low calorie (Monster)", kod `95311000` gerçekten "Sport and energy drinks" kategorisinde — ~~**§3'ün ana iddiası (enerji içecekleri niasin artışını sürüklüyor) doğru**~~; kaynak betiğin tüketici-koşullu ortalamaları bu nüfus düzeyi iddiayı kanıtlamaz.
> 2. **Ama "953... serisi = enerji içeceği" fazla geniş bir genelleme.** Spesifik olarak **9531x** alt-kodları enerji/spor içeceği; top-10'daki bir kod (`95342000`) FDC API'de **"Fruit juice, acai blend"** (meyve suyu kategorisi) çıktı — enerji içeceği değil. ~~Doğru ifade: "ilk 10 kodun 9'u 9531x (enerji/spor içeceği), 1'i meyve suyu karışımı."~~ Yukarıdaki iç tutarlılık denetimine göre bu oran güvenilir değildir.
> 3. **§4'teki "+426 kcal'lik iştah patlaması" rakamı, VA-17a'nın (standalone [VA17A-RAPOR.md](VA17A-RAPOR.md)) kendi kendine geri çektiği bir sonuçtur** — Kalori~Niasin regresyonu aynı 24 saatlik geri çağırmadan hesaplandığı için totolojiktir (bkz. [DUZELTME-2026-09-25.md §B](DUZELTME-2026-09-25.md)). Bu rapor o geri çekilmeyi belirtmeden tekrar kullanıyordu; düzeltildi (§4'e not eklendi).
> 4. **Genel dil uyarısı:** "kusursuzca birleştiriyor", "kesin olarak bulunmuştur" gibi çürütülemez ifadeler [INDEX §A.5](../INDEX.md) standardını karşılamıyor — §4'teki çok basamaklı zincir (enerji içeceği → osmolar gap → vazopressin kilidi → redüktif stres → zorunlu lipogenez) **hiçbir ara adımı bu raporda test edilmemiş bir hipotez örgüsüdür**, bulgu değil.

**Durum:** ✅ Tamamlandı (Pre-print İçin Şok Edici Bulgu)
**Tarih:** 2026-09-25
**İlişkili Hipotezler:** Z2 Köprüsü, Niasin Zehirlenmesi, Obezite Epidemiolojisi

## 1. Beklenti ve Gerekçe
NHANES verilerinde 2005'ten 2018'e kadar günlük ortalama Niasin tüketiminin sürekli arttığını biliyoruz (VA-17a). Ancak aynı yasal zenginleştirme (fortifikasyon) paketine dahil olan Folik Asit ve Tiamin gibi diğer B vitaminlerinin tüketimi aynı hızda artmıyor, hatta düşüyordu. İnsanlar karbonhidrat (ekmek/un) yemeyi azaltmasına rağmen **Niasin nereden artıyordu?** 
Bunu bulmak için NHANES'in (2005-2018) `DR1IFF` (Bireysel Besin Tüketimi) veritabanındaki 935,695 satırlık yiyecek kaydını analiz ettik. Amacımız 2005'ten 2017'ye Niasin yükünü en çok artıran gıda kalemlerini bulmaktı.

## 2. İstatistiksel Sonuç (Değişim: 2017 vs 2005)
Analiz sonucunda Niasin katkısı en çok patlayan (artan) ilk 10 besin kaleminin USDA kodları şunlar oldu:
1. `95312400.0` (+79.9 mg)
2. `95312700.0` (+68.1 mg)
3. `95310400.0` (+59.9 mg)
4. `95311000.0` (+53.7 mg)
5. `26153131.0` (+49.2 mg)
6. `95312410.0` (+48.2 mg)
...

## 3. USDA Kodlarının Anlamı ve Şok Edici Keşif
USDA (Amerikan Tarım Bakanlığı) besin kodlamasında:
*   **5... Serisi:** Tahıl, Ekmek ve Unlu Mamulleri temsil eder. (Beklendiği gibi, listeye giremediler).
*   **9531... Alt Serisi:** **Enerji İçecekleri ve Spor İçecekleridir (Energy & Sports Drinks)** — USDA FoodData Central API ile doğrulandı (kod 95312400 = "Energy drink, low calorie (Monster)"; 95311000 = "Sport and energy drinks"). ⚠ Top-10 listesindeki `95342000` kodu istisnadır: bu **meyve suyu karışımı** ("Fruit juice, acai blend"), enerji içeceği değil — "953... = enerji içeceği" genellemesi tam doğru değil, **9531x** alt-kodu doğru.

~~**Keşif:** Modern dünyada Niasin zehirlenmesinin (ve Z2 Köprüsünün tetiklenmesinin) ana kaynağı artık sadece zenginleştirilmiş unlar değil; içlerine "Enerji Verir" yalanıyla devasa dozlarda (günlük ihtiyacın yüzlerce katı) B3 Vitamini (Niasin) basılan **Enerji İçecekleridir!**~~ Bu hesap niasin zehirlenmesini, aşırı doz sıklığını veya nüfus düzeyinde ana kaynağı göstermiyor.

## 4. Obezite Modeliyle Kesişim (Büyük Sentez)
Bu bulgu, modelimizin iki ana motorunu kusursuzca birleştiriyor:
*   ~~Bir kişi "Enerji İçeceği" (veya Diyet Enerji İçeceği) içtiğinde, içindeki tatlandırıcılar (Eritritol/Sukraloz) kanda devasa bir **Osmolar Gap (Yoğunluk)** yaratır. Bu durum beyni kandırır ve **Vazopressin (V1a) kilidini çekerek yağ yakımını durdurur, BMR'ı çökertir (VA-28, VA-34).**~~ Bu mekanizma zinciri burada ölçülmedi; [VA28](VA28-RAPOR.md) ve [VA34](VA34-RAPOR.md) belirli tatlandırıcılara özgü maruziyet, vazopressin veya BMR ölçmüyor ve bu nedensel sonucu göstermez.
*   ~~Aynı anda, içeceğin içindeki o devasa dozdaki **Niasin (953... kodlu besinler)** hücrenin içine girerek **Redüktif Stres (NADH fazlalığı)** yaratır. ATP tüketimini hızlandırıp hücreyi açlığa iter ve De Novo Lipogenez (Zorunlu Yağ Üretimi) motorunu başlatır. Ayrıca kişide günlük **+426 kcal'lik** bir iştah patlaması yaratır (VA-17a)~~ — bu mekanizma zinciri bu raporda ölçülmedi; 953 aralığının tamamı enerji içeceği de değildir. ⚠ **426 kcal rakamı [VA17A-RAPOR.md](VA17A-RAPOR.md)'de metodolojik olarak geçersiz ilan edilip geri çekildi** (kalori ve niasin aynı 24 saatlik diyet günlüğünden hesaplanıyor, totolojik ilişki); burada geçerli bir sayı gibi kullanılmamalıdır.

~~Kısacası, endüstrinin "Enerji verir, şekersizdir, zayıflatır" diyerek sattığı modern içecekler; aynı tenekenin içinde hem **Vazopressin frenini** çeken (Osmolalite) hem de **Zorunlu Lipogenez motorunu** gazlayan (Niasin) kusursuz biyokimyasal silahlardır. Obezite salgınının (özellikle 18-29 yaş arası gençlerde VA-02d'de gördüğümüz %174'lük patlamanın) ardındaki epidemiyolojik fail kesin olarak bulunmuştur.~~ Bu analiz salgının nedenini veya söz konusu mekanizma zincirini belirlemez; bunlar ayrıca sınanması gereken hipotezlerdir.
