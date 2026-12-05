# VA-17b · NİASİN FORTİFİKASYONU (H34) — ANALİZ RAPORU

**Tarih:** 2026-09-23 · **Kanıt kodu:** D3/E1 (kesitsel, ulusal temsili) — maruziyet **D3z** (24 sa geri çağırma, öz-bildirim)
**Veri:** NHANES diyet 1. gün 1999–2023 · **n=40 965** (birincil pencere 2003–2023), 20–74 yaş
**Betik:** [va17b_niasin.py](betik/va17b_niasin.py) · **Test ettiği:** [H34](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) Z1 ve Z4 · [Tur 17](../01_SORULAR/tur-17-B-vitamin-fortifikasyon-LCN2-gravitostat.md)

---

## 1. SORU

[Tur 17](../01_SORULAR/tur-17-B-vitamin-fortifikasyon-LCN2-gravitostat.md)'de H34 açıldı: niasin fortifikasyonu (ABD 1941, Çin 1994) → NNMT/SAM–NAD⁺ ekseni. Z1 ikincil kaynağa (Zhou, WJG 2010), Z4 ise dolaylı işarete dayanıyordu.

[INDEX](../INDEX.md) kural 4: *hesaplanabiliyorsa alıntılama, hesapla.* NHANES'te diyet niasin alımı 1999'dan beri var.

## 2. BİRİNCİL SONUÇ — maruziyet **azalmıyor**, ama artış da ihmal edilebilir

Enerjiye göre düzeltilmiş niasin yoğunluğu, 2003 → 2023, yaş/cinsiyet/etnik düzeltmeli, diyet ağırlıklı, PSU-kümeli SE:

| | Değer |
|---|---|
| Eğilim | **+1.57 % / 10 yıl** |
| %95 GA | **[+0.00, +3.16]** |
| p | **0.0499** |
| n | 40 965 |

> **Önceden yazılan yorum kuralına göre:** eğilim ≥ 0 ve p < 0.05 → *"Z1 modern pencerede desteklendi."* Ama dürüst okuma: **GA'nın alt sınırı tam sıfırda, p tam eşikte ve büyüklük ihmal edilebilir.**
> **Asıl bilgi değeri negatif sonucun yokluğunda:** niasin yoğunluğu **düşmedi**. Yani H34, [H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md)'ün düştüğü tuzağa (maruziyet %40 azalırken obezite artmaya devam ediyor) **düşmüyor**.

## 3. ⚠ ÖZGÜLLÜK TESTİ — ÖNGÖRÜM YANLIŞ ÇIKTI, VE BU RAPORUN EN ÖNEMLİ SONUCU

**Önceden yazdığım öngörü (K13):** *"Dördü birlikte hareket edecek, çünkü aynı una aynı anda katılıyorlar. Yani niasin özgüllüğü bulunamayacak."*

**Bulunan:**

| Besin (yoğunluk) | Seküler %/10 yıl | p | BMI katsayısı | p |
|---|---|---|---|---|
| **NİASİN** | **+1.57** | 0.0499 | **+0.123** | 0.323 |
| Tiamin (B1) | **−2.94** | <0.0001 | −0.311 | 0.009 |
| Riboflavin (B2) | **−4.71** | <0.0001 | −0.406 | 0.0004 |
| **Sentetik folik asit** | **−13.33** | <0.0001 | −0.104 | 0.062 |
| Toplam folat | −5.78 | <0.0001 | −1.036 | <0.0001 |

> ### Öngörüm çürüdü — ve çürüme biçimi bilgilendirici
> **Niasin, zenginleştirilmiş una katılan vitaminler arasında yoğunluğu ARTAN TEK BESİN.** Diğer dördü düşüyor, üstelik **sentetik folik asit %13.3/10 yıl gibi sert bir hızla**.
>
> **Sentetik folik asit neden kritik:** doğal folattan ayrı ölçülür ve neredeyse tamamen **fortifikasyon + takviye** kaynaklıdır — yani **zenginleştirilmiş tahıl tüketiminin özgül vekilidir**. Sert düşüşü, ABD'de **zenginleştirilmiş tahıl tüketiminin gerçekten azaldığını** söylüyor (düşük karbonhidrat eğilimi, ekmek/kahvaltılık tüketiminin gerilemesi).
>
> **Sonuç:** Zenginleştirilmiş tahıl alımı düşerken **niasin yoğunluğu yükseliyor.** Bu ikisi 2003–2023 penceresinde **ayrışmış**. Yani modern niasin maruziyeti **ağırlıklı olarak tahıl fortifikasyonundan gelmiyor.**

**Bunun H34'e etkisi — hipotez yeniden çerçeveleniyor:**

| Eski çerçeve | Verinin zorladığı yeni çerçeve |
|---|---|
| 1941 un fortifikasyonu → kronik niasin yükü | 1941 **başlangıcı** açıklar; **modern pencereyi açıklamaz** |
| Maruziyet = zenginleştirilmiş tahıl | Maruziyet **tahıldan ayrışmış**; başka kaynak(lar) büyüyor |

**Aday diğer kaynaklar (test edilmedi → VA-17d):** etten gelen niasin (kümes hayvanı, kırmızı et, balık — niasin yoğun), **niasin eklenmiş içecekler (enerji içecekleri)**, protein barı/takviyeleri. Bunların hiçbiri folik asit taşımaz — ayrışmayı açıklayabilir.

## 4. Z4 DOZ-YANIT — sinyal yok, ama test güçsüz

| Beşlik | n | niasin/1000 kcal | ağırlıklı BMI | ağırlıklı kcal |
|---|---|---|---|---|
| 1 | 8 587 | 6.54 | **29.31** | 2 312 |
| 2 | 8 469 | 9.24 | 29.18 | 2 311 |
| 3 | 8 193 | 11.26 | **28.88** | 2 250 |
| 4 | 8 026 | 13.75 | 28.97 | 2 119 |
| 5 | 7 690 | 21.05 | 29.14 | 1 899 |

Sürekli model: **+0.123 BMI birimi / ln(niasin yoğunluğu), p=0.32** — null.

> **Önceden yazılan asimetrik kural geçerli:** obez bireyler enerji alımını sistematik olarak eksik bildirir; bu, **negatif ilişkiyi beklenen artefakt yönü** yapar. Dolayısıyla null veya negatif sonuç **H34 aleyhine kanıt sayılmaz** — test tek yönlü bilgi verir.
> **Yine de dürüst özet: tekdüze pozitif gradyan YOK.** Z4 bu veriyle **desteklenmedi**.
>
> **Küçük ama dikkat çekici ayrıntı:** artefakt yönü (negatif) diğer **dört** besinin hepsinde görülüyor (−0.10 … −1.04, üçü anlamlı), **yalnızca niasinde görülmüyor** (+0.12). Eksik bildirim hepsini aynı yönde çekmeliydi. Bu, niasinde artefaktı dengeleyen **gerçek bir pozitif bileşen** ile uyumlu — ama **kanıt değil**, yalnızca tutarlılık. Kesitsel veri bunu çözemez.

## 5. TAKVİYE YÜKÜ — en çarpıcı sayı

2007+ , n=33 771:

| | Değer |
|---|---|
| Yalnız diyet | **26.14 mg/gün** |
| Diyet + takviye | **35.55 mg/gün** |
| Takviye alan oranı | **%31.0** |
| **Toplam alım > UL (35 mg/gün)** | **%34.1** |
| Diyetle > UL | %19.6 |

> **ABD yetişkin nüfusunun ağırlıklı ortalama toplam niasin alımı, tolere edilebilir üst alım sınırının (UL) tam üstünde oturuyor** ve **üçte birinden fazlası UL'yi aşıyor.**
>
> **⚠ Önemli çekince:** UL (35 mg/gün), **fortifikasyon ve takviyeden gelen sentetik nikotinik asit/nikotinamid** için tanımlıdır; gıdada doğal bulunan niasini kapsamaz. Dolayısıyla "%19.6 diyetle aşıyor" satırı **gerçek UL aşımını abartır** — doğal et kaynaklı niasin de sayıya dahildir. Takviye bileşeni ise doğrudan UL kapsamındadır ve **%31'lik takviye kullanımı ortalamayı 26 → 35.5 mg'a taşıyor.**

## 6. H34 İÇİN NET SONUÇ

| Kapı | Önce | Sonra | Gerekçe |
|---|---|---|---|
| **Z1** zamanlama | + | **+ (koşullu)** | 1941 kırılması literatürde sağlam; **ama modern pencerede maruziyet tahıl fortifikasyonundan ayrışmış** — çerçeve yeniden yazıldı |
| **Z4** doz-yanıt | ± | **? (test güçsüz)** | Tekdüze gradyan yok; ama eksik bildirim testi tek yönlü kör ediyor |
| **Z5** geri döndürme | − | **−** | Değişmedi (NAD⁺ öncülü meta-analizi ters yön) |
| **Z6** hücresel yol | ++ | **++** | Değişmedi (NNMT, Nature 2014) |

**Net:** H34 ne elendi ne güçlendi — **yeniden çerçevelendi**. Kazanılan iki somut şey:
1. Maruziyet **düşmüyor** (H03 tuzağından kurtuldu) ve nüfusun **üçte biri UL'yi aşıyor** — maruziyetin varlığı artık kendi verimizle sabit.
2. Maruziyet **zenginleştirilmiş tahıldan ayrışmış** — bu, hipotezin kaynak modelini değiştiriyor ve yeni bir test açıyor (VA-17d).

## 7. SINIRLAMALAR

1. **24 saatlik geri çağırma, tek gün, öz-bildirim (D3z).** Kişi-içi değişkenlik yüksek; grup ortalamaları için kabul edilebilir, birey sıralaması için zayıf.
2. **Eksik bildirim adipoziteyle ilişkili** — Z4 testini tek yönlü kör ediyor (§4).
3. **Yöntem kırılması:** 1999–2002 AMPM öncesi metodoloji. Birincil analiz **2003–2023** ile sınırlı; 1999–2002 yalnızca betimsel seride ve **havuzlanmadan** gösterildi.
4. **DR1TNIAC önceden oluşmuş niasindir** — triptofandan dönüşen niasin eşdeğerlerini içermez. Protein alımı arttıysa gerçek niasin eşdeğeri maruziyeti burada **eksik ölçülüyor**. → ✅ **Kapatıldı: [VA17E-RAPOR](VA17E-RAPOR.md)** — triptofan eklenince eğilimin anlamlılığı kayboluyor, Z1 zayıfladı.
5. **Kesitsel** — nedensellik yok. Bu veri 1941 kırılmasını **test edemez**; yalnızca modern pencerede maruziyetin yönünü verir.
6. 2017-Mar2020 ağırlığı 3.2 yıllık; 2 yıllık tabana getirmek için /1.6 ölçeklendi (belgelenmiş karar).
7. **⚠ 1999-2000 döngüsünde geri çağırma durum değişkeni hiç yok** (2001-02: `DRDDRSTZ`, 2003+: `DR1DRSTZ`). İlk sürümde `DURUM == 1` filtresi bu döngüyü **sessizce tamamen silmişti**; düzeltildi (elenmiyor, bayraklanıyor). Birincil pencereyi etkilemiyor.

## 8. AÇILAN İŞLER

| ID | İş |
|---|---|
| **VA-17d** | **Ayrışmanın kaynağı:** niasin yoğunluğu artarken folik asit düşüyorsa, artan niasin nereden geliyor? NHANES bireysel besin dosyalarında (DR1IFF) niasin kaynaklarını ayrıştır — et vs içecek vs tahıl |
| ~~VA-17e~~ | ✅ **TAMAMLANDI (2026-09-25)** → [VA17E-RAPOR](VA17E-RAPOR.md). DR1TTRP NHANES'te **yok** (kodbook doğrulandı) — protein üzerinden vekil hesap (D3/E2). Triptofan toplam NE'nin **~%35'i**; eklenince VA-17b'nin sınırda-anlamlı eğilimi (p=0.0499) **anlamlılığını kaybediyor** (p=0.11-0.20, üç duyarlılık oranında). **Z1 "+ (koşullu)"dan "± (zayıfladı)"ya indi.** |
| VA-17f | Aynı analiz **çocuk/ergenlerde** (Zhou'nun asıl iddiası çocuk obezitesi üzerine) |

## 9. ÜRETİLEN

`cikti/va17b_ozgulluk.csv` — beş besin için seküler eğilim ve BMI katsayıları

---

# VA-17a · ABD KİŞİ BAŞI BESİN ÖĞESİ ARZI 1909–2010

**Kaynak:** USDA ERS / CNPP *Nutrient Availability* arşivi (son güncelleme 2015-02-01) · **Kanıt kodu:** D9/E1 (ekolojik, arz verisi)
**Betik:** [va17a_ers_niasin.py](betik/va17a_ers_niasin.py) · **n:** 102 yıl (1909–2010)

## A.1 BİRİNCİL — Zhou'nun iddiası **doğrulandı**

Zhou SS (WJG 2010) "ABD'de kişi başı niasin tüketimi 1941 fortifikasyonundan bu yana **ikiye katlandı**" diyor. Bu iddia projede şimdiye kadar **ikincil kaynaktan** alınmıştı. Birincil seriden:

| | mg/gün |
|---|---|
| 1909–1940 ortalama | **16.81** |
| 2000–2010 ortalama | **34.73** |
| **ORAN** | **2.07×** |

> Önceden yazılan kural (≥1.8 → doğrulandı): **Zhou'nun sayısı doğru.** İkincil kaynaktan alınan bir iddia birincil seriyle doğrulandı — projede bunun tersi (çürüme) daha sık oluyordu.

## A.2 ⚠ ÖZGÜLLÜK ÇÖKTÜ — tiamin **birebir aynı oranda** arttı

| Besin | 1935–40 | 1945–50 | 1941 oranı | 2000–10 | **uzun oran** |
|---|---|---|---|---|---|
| **Niasin** | 16.0 | 20.7 | 1.29 | 34.7 | **2.17×** |
| **Tiamin** | 1.4 | 1.9 | 1.39 | 3.0 | **2.18×** |
| Riboflavin | 1.9 | 2.5 | 1.32 | 3.1 | 1.62× |
| Demir | 12.5 | 15.2 | 1.21 | 24.8 | 1.98× |
| **Gıda enerjisi** | 3 250 | 3 250 | **1.00** | 4 118 | **1.27×** |

> ### Bu, H34 için en kısıtlayıcı bulgu
> **Niasin 2.17× arttı. Tiamin 2.18× arttı. Aynı sayı.** Demir 1.98×. Yani **"niasin ikiye katlandı" doğru ama niasine ÖZGÜ DEĞİL** — 1941'de aynı una katılan paketin tamamı birlikte ikiye katlandı.
> **Sonuç:** Bu seriyle H34, *"1941 zenginleştirme paketi"* hipotezinden **ayırt edilemez**. Tiamin ve demir eşit derecede iyi adaydır. Zhou'nun niasini tek başına öne çıkarması, **bu veriyle desteklenmiyor**.
> **Öngörüm (K13) bu kez DOĞRU çıktı** — ve [VA-17b](#3--özgüllük-testi--öngörüm-yanlış-çıktı-ve-bu-raporun-en-önemli-sonucu)'de aynı öngörüyle yanılmıştım. İki dönem, iki farklı cevap (§A.4).

**Kalori kontrolü kritik:** gıda enerjisi arzı aynı dönemde yalnızca **1.27×** arttı. Yani niasin/tiamin artışı **kalori artışıyla açıklanmıyor** — besin öğesi yoğunluğu gerçekten yükselmiş. Bu, H34'ün lehine kalan tek özgül olmayan ama gerçek unsur.

## A.3 1941 SIÇRAMASI GÖRÜNÜR — ve kısmen geri dönüyor

| Yıl | Niasin | Tiamin | Riboflavin | Demir |
|---|---|---|---|---|
| 1940 | 17.0 | 1.5 | 2.0 | 12.6 |
| 1941 | 17.0 | 1.6 | 2.0 | 13.1 |
| 1942 | 18.0 | 1.8 | 2.1 | 13.9 |
| 1943 | 19.0 | 2.0 | 2.3 | 14.5 |
| **1944** | **22.0** | **2.1** | **2.6** | **15.9** |
| 1945 | 22.0 | 2.0 | 2.7 | 16.2 |
| 1948 | 20.0 | 1.8 | 2.4 | 14.6 |
| 1950 | **19.0** | **1.8** | **2.4** | 14.7 |

> Sıçrama **1942–44'te** ve dördü birden. Bu, 1942'de ordunun yalnızca zenginleştirilmiş un alması ve beyaz ekmeğin %75'inin zenginleştirilmiş hâle gelmesiyle **tam örtüşüyor** — Z1 için temiz bir zaman damgası.
> **Ama 1945 sonrası kısmen geri dönüyor** (niasin 22 → 19). Savaş dönemi zorunluluğunun gevşemesiyle uyumlu.

## A.4 OBEZİTE KIRILMASIYLA HİZALAMA — Zhou'nun gecikme iddiası tutuyor

| Dönem | Niasin | Tiamin | Demir | Gıda enerjisi |
|---|---|---|---|---|
| 1960–69 | 20.5 | 1.8 | 14.8 | 3 170 |
| **1970–78** | **26.0** (+%27) | 2.3 (+%24 ⚠ düzeltildi, önceki metinde +%28 yanlış hesaplanmıştı) | 17.2 (+%16) | 3 367 (**+%6**) |
| **1980–88** ← obezite kırılması | **31.0** | 2.7 | 21.0 | 3 622 |
| 1990–99 | 34.1 | 3.0 | 24.5 | 3 880 |
| 2000–10 | **34.7** (+%1.8) | 3.0 | 24.8 | 4 118 |

> **1970–78'de niasin %27 arttı, kalori yalnızca %6.** Obezite kırılması (1980–88) bunun hemen ardından geliyor — **Zhou'nun 10 yıllık gecikme iddiasıyla uyumlu**. Ama yine tiamin de %24 arttı (2026-09-25 doğrulamasında düzeltildi: önceki metin +%28 diyordu, ham seriden [`va17a_ers_besin_ogesi.csv`] hesaplanan doğru değer +%24.5'tir) — niasin ile aynı büyüklük mertebesinde, özgüllük iddiasını hâlâ zayıflatıyor.
>
> ### ⚠ İKİ BAĞIMSIZ KAYNAK MODERN PLATODA UYUŞUYOR
> **Arz tarafı (ERS):** niasin 1990–99 → 2000–10 **+%1.8**.
> **Bireysel alım (NHANES, VA-17b):** niasin yoğunluğu **+%1.6 / 10 yıl**.
> Tamamen farklı iki veri toplama sistemi aynı platoyu veriyor — VA-17b'nin birincil sonucu **dış doğrulama aldı**.

### ⚠ VE BİR AYRIŞMA TARİHİ ÇIKIYOR

| Dönem | Niasin vs tiamin |
|---|---|
| 1909–2010 (arz) | **Birlikte hareket ediyor** — 2.17× vs 2.18× |
| 2003–2023 (bireysel yoğunluk) | **Ayrışıyor** — niasin +1.57 %/10 yıl, tiamin **−2.94** |

> Yetmiş yıl boyunca tek bir şeymiş gibi davranan iki besin, **2000'lerden sonra ayrışıyor**. Bu, VA-17b'deki "niasin fortifikasyondan koptu" bulgusunun zaman damgasını veriyor.
> **⚠ Çekince:** iki ölçü farklı — ERS **arz (mg/gün, kayıp düzeltmesiz)**, NHANES **alım yoğunluğu (mg/1000 kcal)**. Payda farkı ayrışmanın bir kısmını üretebilir. Kesin tarihleme **VA-17d**'yi gerektirir.

## A.5 H34 İÇİN NET SONUÇ (VA-17a + VA-17b birlikte)

| | Durum |
|---|---|
| Zhou'nun nicel iddiası | ✅ **Doğru** (2.07×) |
| Zhou'nun **niasine atfı** | ❌ **Desteklenmiyor** — tiamin 2.18×, demir 1.98× ile birebir birlikte |
| Z1 zamanlaması | ✅ **Temiz** — 1942–44 sıçraması, 1970–78 ikinci artış, kırılmadan önce |
| Kaloriden bağımsızlık | ✅ Besin artışı (2.17×) kalori artışının (1.27×) çok üstünde |
| Modern maruziyet | ⚠ **Platoda** ve **fortifikasyondan kopmuş** |

> **H34 yeniden adlandırılmalı:** "niasin fortifikasyonu" değil, **"1941 zenginleştirme paketi (niasin + tiamin + demir)"**. Niasin, NNMT mekanizması (Z6 ++) nedeniyle paket içinde **en güçlü mekanistik adaydır**, ama epidemiyolojik olarak paketten ayrılamaz.
> **Demir ayrı bir aday olarak açılmalı** — 1.98× arttı ve kendi obezite/insülin direnci literatürü var. → **H35 adayı, VA-17g**.

## A.6 SINIRLAMALAR

1. **Arz verisi, alım değil.** Kayıp/israf düzeltmesi yok → düzeyler gerçek alımdan yüksek (2000–10 gıda enerjisi 4 118 kcal/gün, gerçekçi değil). **Eğilim** için kullanılabilir, **düzey** için değil.
2. Seri **2010'da bitiyor** (CNPP güncellemeyi bıraktı).
3. **Ekolojik** — birey düzeyinde çıkarım yapılamaz.
4. **Besin bileşim tabloları zaman içinde revize edildi;** eski yıllar geriye dönük yeniden hesaplanmış olabilir → yapay basamaklar mümkün. 1942–44 sıçraması dört besinde birden ve bilinen bir politika olayıyla eşzamanlı olduğu için bu açıklama **zayıf**, ama tamamen dışlanamaz.

## A.7 ÜRETİLEN

`cikti/va17a_ers_besin_ogesi.csv` — 102 yıl × 27 besin öğesi, temizlenmiş
`veri/dis/ers_*` — ERS ham tabloları (besin öğesi, tahıl, kalori)
