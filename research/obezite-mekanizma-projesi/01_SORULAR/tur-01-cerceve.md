# TUR 01 — ÇERÇEVE SORULARI (S00.1 / S00.2 / S00.3)

**Başlangıç:** 2026-09-21 · **Durum:** S00.1 kapandı (kısmi) · S00.2 açık kaldı · S00.3 kapandı

> **Kapsam:** Prevalans eğrisinin kırılma noktası (S00.1), artışın dağılım şekli (S00.2), ortalama kütle kayması ve büyüklük hesabının tabanı (S00.3).
> Çıktısı, sonraki tüm Z1 (zamanlama) ve Z2 (büyüklük) testlerinin referansıdır.
> **Coğrafi kapsam uyarısı:** Bu tur yalnızca **ABD** verisidir. Ülke genellemesi yapılamaz; S00.1'in diğer ülkeler için ayrı turu gerekir.

---

## 1. ÖN BİLGİ / ÖNGÖRÜ (K13) — *arama yapılmadan yazıldı*

**Tarih:** 2026-09-21
**Dürüstlük notu:** Bu saf bir öngörü değil — hafızamda bu literatüre dair ön bilgi vardı. "Doğrulanacak hafıza" olarak kaydedildi. Değeri, hangi maddelerin veriye bakınca yanlış çıktığında.

| # | Doğrulanacak hafıza | Aramadan sonra |
|---|---|---|
| Ö1 | Kırılma NHANES II (1976–80) ile NHANES III (1988–94) arasındadır; prevalans ~%15'ten ~%23'e çıkar | **DOĞRU.** 15.0 → 23.2 (20–74, yaş-std). Ama kırılmanın *tam yılı* bu veriyle belirlenemiyor (bkz. VA-01) |
| Ö2 | Artış dağılımın sağa çarpıklaşmasıdır; üst persentiller çok daha fazla kaymıştır | **KISMEN.** ABD 1960–94 verisinde doğru (Flegal & Troiano); ancak global 1985–2016 verisinde ortalama kayması baskın çıkıyor → **çelişki kaydı Ç-01** |
| Ö3 | Yetişkin ortalama kütlesi ~10 kg arttı | **DOĞRU, nicelendi.** +11.2 kg (E) / +11.0 kg (K), 1960–62 → 1999–2002 |
| Ö4 | Statik "3500 kcal" kuralı yanlış; dinamik modeller daha küçük dengesizlik gösterir | **DOĞRU.** Hall kuralı: 100 kJ/gün ≈ 1 kg nihai, yarı-ömür ~1 yıl |
| Ö5 | Boy da arttı; BMI değişiminin bir kısmı boydan gelir | **DOĞRU, nicelendi.** Kütle artışının **~%21–22'si** boy artışından |
| Ö6 | Kırılma tarihi ülkeye göre kayar | **TEST EDİLMEDİ** — bu tur ABD verisi |
| Ö7 | Prevalans plato yapmış olabilir; şiddetli obezite artmaya devam etti | **DOĞRU ve nüanslandı.** Obezite 2013–14'ten beri anlamlı değişmedi; şiddetli obezite 7.7 → 9.7 arttı. Ayrıca erkek/kadın ayrışması var |

**Hafıza denetimi sonucu:** 7 maddeden 4'ü doğru, 2'si kısmen/nüanslı, 1'i test edilmedi. Yanlış çıkan yok; ama **Ö2 ve Ö7'nin ikisi de tek başına kullanılsaydı yanıltıcı olurdu** — ikisi de koşula bağlı.

---

## 2. ARAMA KAYDI (§5.1 madde 3)

| # | Tarih | Soru | Kaynak / sorgu | Sonuç |
|---|---|---|---|---|
| A1 | 2026-09-21 | S00.1 | `NCHS data brief obesity prevalence trends adults NHANES 1960-1962 through 2017-2018` | NCHS Health E-Stat tam seri bulundu |
| A2 | 2026-09-21 | S00.1 | cdc.gov/nchs/data/hestat/obesity-adult-17-18/obesity-adult.htm | **Tam tablo alındı** (D1 kaynak) |
| A3 | 2026-09-21 | S00.1 | cdc.gov/nchs/products/databriefs/db508.htm | Aug2021–Aug2023 cycle alındı |
| A4 | 2026-09-21 | S00.3 | `Ogden Mean body weight height BMI United States 1960-2002 Advance Data 347` | Advance Data 347 bulundu, PDF yerel olarak metne çevrildi |
| A5 | 2026-09-21 | S00.3 | NHSR 122 (1999–2016 ortalama kütle/boy/bel) | **Tam tablo alındı**, plato bulgusu çıktı |
| A6 | 2026-09-21 | S00.2 | `Flegal Troiano changes in the distribution of body mass index` | Bulundu; **tam metne erişilemedi** (paywall) — abstract düzeyi |
| A7 | 2026-09-21 | S00.2 | Penman & Johnson 2006 (PMC1636707) | Alındı — nicel persentil verisi **yayımlanmamış** olduğunu teyit ediyor |
| A8 | 2026-09-21 | S00.2 | eLife 60060 (global 1985–2016 dağılım ayrıştırması) | Alındı — **aleyhte/çelişkili sonuç** |
| A9 | 2026-09-21 | S00.3 | `Hall Quantification of the effect of energy imbalance on bodyweight Lancet 2011` | Kural alındı; **tam metne erişilemedi** (403) |

### Aleyhte arama turu (zorunlu — §5.1 madde 6)

| # | Aleyhte sorgu | Bulunan |
|---|---|---|
| B1 | `NHANES obesity trend measurement artifact bias response rate nonresponse` | **Yanıt oranı çöküşü** — muayene yanıt oranı 2017–Mar2020'de %46.9, Aug2021–Aug2023'te **%25.7**. NCHS ağırlıklandırma ile büyük bias bulmadığını bildiriyor, ama son cycle karşılaştırmaları bu nedenle zayıf |
| B2 | `US adult obesity prevalence plateau decline GLP-1 semaglutide population level` | **2021 sonrası düşüş, GLP-1 yaygınlaşmasıyla örtüşüyor.** Bu, 2021 sonrası popülasyon verisini "doğal seyir" olmaktan çıkarır |

---

## 3. BULGULAR

### 3.1 S00.1 — Kırılma noktası

**Kaynak:** NCHS Health E-Stat, NHANES ölçümlü antropometri, yaş 20–74, 2000 ABD nüfusuna yaş-standardize. **D1/E1.** Gebeler hariç.

| Anket dönemi | n | Fazla kilolu (BMI 25–29.9) | Obezite (≥30) | Şiddetli obezite (≥40) |
|---|---|---|---|---|
| 1960–62 | 6 126 | 31.5 (0.5) | **13.4 (0.5)** | 0.9 (0.1) |
| 1971–74 | 12 911 | 32.7 (0.6) | 14.5 (0.4) | 1.3 (0.2) |
| 1976–80 | 11 765 | 32.1 (0.6) | **15.0 (0.4)** | 1.4 (0.1) |
| 1988–94 | 14 319 | 32.6 (0.6) | **23.2 (0.7)** | 3.0 (0.3) |
| 1999–2000 | 3 603 | 33.6 (1.1) | 30.9 (1.6) | 5.0 (0.6) |
| 2005–06 | 3 835 | 32.2 (0.9) | 35.1 (1.5) | 6.2 (0.5) |
| 2013–14 | 4 940 | 31.9 (0.8) | 38.2 (1.0) | 8.1 (0.8) |
| 2017–18 | 4 536 | 30.3 (1.2) | **42.8 (1.9)** | 9.6 (1.0) |

*(Parantez içi = standart hata. Ara dönemler tam tabloda mevcut.)*

**Hız hesabı** (anket orta noktaları arası):

| Dönem | Obezite hızı | Şiddetli obezite hızı |
|---|---|---|
| 1961 → 1978 (17 yıl) | **0.094** puan/yıl | 0.029 puan/yıl |
| 1978 → 1991 (13 yıl) | **0.631** puan/yıl | 0.123 puan/yıl |
| 1991 → 2017.5 | 0.74 puan/yıl | 0.249 puan/yıl |

> **S00.1 CEVABI:** Kırılma **1976–80 ile 1988–94 anketleri arasındadır**. Artış hızı bu geçişte **~6.7 kat** artıyor (0.094 → 0.631 puan/yıl). Öncesindeki 17 yılda toplam artış yalnızca +1.6 puan; sonraki 13 yılda +8.2 puan.
> **Kritik sınırlama:** NHANES II (1980'de biter) ile NHANES III (1988'de başlar) arasında **8 yıllık ölçümlü ulusal veri boşluğu** var. Kırılmanın tam yılı bu veriyle belirlenemez — yalnızca **1980–1988 penceresi** verilebilir. Bu, tüm Z1 testlerinin çözünürlük sınırıdır. → **VA-01**

### 3.2 S00.2 — Dağılımın şekli

**Doğrudan gözlem (yukarıdaki tablodan), 1976–80 → 2017–18 kat değişimi:**

| Kategori | 1976–80 | 2017–18 | Kat |
|---|---|---|---|
| Fazla kilolu (25–29.9) | 32.1 | 30.3 | **0.94×** (değişmedi) |
| Obezite (≥30) | 15.0 | 42.8 | **2.85×** |
| Şiddetli obezite (≥40) | 1.4 | 9.6 | **6.86×** |

Eşik ne kadar yüksekse artış o kadar büyük. Fazla kilolu bandı 57 yıl boyunca %30–34 aralığında sabit.

**Literatür:**
- **Flegal & Troiano 2000** (Int J Obes; abstract düzeyi, tam metne erişilemedi): NHANES III'ü önceki ABD anketleriyle karşılaştırıyor — *"for all sex–age groups, there was increasing skewness with a greater shift in the upper part of the distribution so that, within each group, the heaviest subgroup was heavier in NHANES III than in previous surveys."* **D1/E1, ancak abstract düzeyi → kayıt taslak.**
- **eLife 2021 (60060)**, 2 896 çalışma, 187 milyon katılımcı, 1985–2016, 9 bölge: *"changes in the prevalence of underweight and total obesity are largely driven by shifts in the distribution of BMI, with smaller contributions from changes in the shape of the distribution."* Yüksek gelirli batı bölgesinde ortalama BMI artışı obezite artışının **>%75'ini** açıklıyor. Ancak şiddetli obezite için ortalamanın katkısı, toplam obeziteye katkısının yalnızca **%53–90'ı** — yani uç kuyrukta ortalama-dışı bir bileşen var.

> **S00.2 CEVABI — AÇIK KALDI.** İki kaynak farklı yönde:
> - Flegal & Troiano (ABD, 1960–94): çarpıklık artıyor, üst kuyruk orantısız kayıyor.
> - eLife (global, 1985–2016): ortalama kayması baskın, şekil değişimi ikincil.
> Fark **dönem** (1960–94 vs 1985–2016) ve **popülasyon** (ABD vs global) olabilir; ya da yöntem farkı. **Çelişki kapatılmadı → Ç-01 olarak kaydedildi.**
>
> **Dürüstlük notu:** Yukarıdaki kat-artışı tablosu çarpıklık artışına *işaret eder* ama **kanıtlamaz**. Rijit (şekli sabit) bir sağa kayma da, dağılımın sağ kuyruğu ince olduğu için, yüksek eşiklerde daha büyük kat artışı üretir. Kategorik prevalanstan dağılım şekline çıkarım yapmak geçersizdir.
> **Gereken:** yıllara göre **BMI persentil serisi** (5./25./50./75./90./95.) ve varyans/çarpıklık. Penman & Johnson 2006 bunun **yayımlanmış hâlinin mevcut olmadığını** teyit ediyor ("published data ... are limited"; kanıt grafiksel ve betimsel). → **VA-02**

### 3.3 S00.3 — Büyüklük tabanı

**Kaynak:** Ogden ve ark., Advance Data 347 (2004), Tablo 7/9/10. NHANES ölçümlü, yaş 20–74. **D1/E1.**

| | 1960–62 | 1971–74 | 1976–80 | 1988–94 | 1999–2002 |
|---|---|---|---|---|---|
| **Erkek kütle (kg)** | 75.6 (0.3) | 78.8 (0.3) | 79.0 (0.2) | 82.9 (0.4) | **86.8 (0.5)** |
| **Kadın kütle (kg)** | 63.7 (0.2) | 65.6 (0.3) | 66.1 (0.3) | 70.0 (0.4) | **74.7 (0.5)** |
| **Erkek boy (cm)** | 173.4 | 175.1 | 175.4 | 175.8 | 176.2 |
| **Kadın boy (cm)** | 160.2 | 161.6 | 161.8 | 162.3 | 162.5 |
| **Erkek BMI** | 25.1 | 25.7 | 25.6 | 26.8 | 27.9 |
| **Kadın BMI** | 24.9 | 25.1 | 25.3 | 26.6 | 28.2 |

**Boy ayrıştırması** (ΔBMI × son boy²):

| | Toplam kütle artışı | Boy artışından | **BMI artışından** | Boyun payı |
|---|---|---|---|---|
| Erkek | +11.2 kg | +2.5 kg | **+8.69 kg** | %22 |
| Kadın | +11.0 kg | +2.3 kg | **+8.71 kg** | %21 |

**Enerji karşılığı** — Hall ve ark. 2011 (Lancet) kuralı: *kalıcı 100 kJ/gün alım değişimi ≈ 1 kg nihai kütle değişimi; yarısı ~1 yılda, %95'i ~3 yılda.*

| Hedef | Gereken kalıcı enerji dengesizliği |
|---|---|
| +8.7 kg (boy düzeltmeli, popülasyon ortalaması) | **≈ 870 kJ/gün ≈ 208 kcal/gün** |
| +11.1 kg (ham ortalama) | ≈ 1 110 kJ/gün ≈ 265 kcal/gün |
| +13.1 kg (20–29 yaş kadın, en uç alt grup) | ≈ 1 310 kJ/gün ≈ 313 kcal/gün |

> **S00.3 CEVABI — Z2 HEDEF SAYISI:** Bir aday sürücünün açıklaması gereken büyüklük, ABD yetişkin popülasyon ortalaması için **~200–265 kcal/gün kalıcı, sürdürülen enerji dengesizliği**dir (1960–62 → 1999–2002).
>
> **Üç uyarı, hesabı kullanırken zorunlu:**
> 1. Bu bir **sürdürme (maintenance) farkı**dır — yeni ağırlığı korumak için gereken. Geçiş dönemindeki anlık birikim dengesizliği çok daha küçüktür.
> 2. Hall kuralı "ortalama fazla kilolu yetişkin" için türetilmiştir; popülasyon ortalamasına ölçeklemek **yaklaşıktır**. Kesin hesap için dağılım bazlı simülasyon gerekir. → **VA-03**
> 3. Bu sayı alım artışı **veya** harcama azalışı ile karşılanabilir; tek başına hangisi olduğunu söylemez. (S00.4 ve S00.5'in konusu.)

### 3.4 Beklenmedik bulgu — plato ve cinsiyet ayrışması

NHSR 122 (1999–2016 ortalama kütle, yaş-standardize, D1/E1):

- **Erkek:** 1999–2000'de 85.9 kg → 2005–06'da 88.7 kg'a arttı (p<0.001), **sonra 2015–16'ya kadar düz (p = 0.44)**. Anlamlı kuadratik terim.
- **Kadın:** 1999–2010 arasında **düz** (p = 0.073), **sonra** 2015–16'ya kadar arttı (p<0.001). Anlamlı kuadratik terim.
- İki cinsiyet **zıt fazda** hareket ediyor.

Prevalans tarafında (NCHS db508): 2013–14'ten Aug2021–Aug2023'e obezitede anlamlı değişim **yok**; şiddetli obezite **7.7 → 9.7** arttı. Son cycle: obezite %40.3 (SE 1.9), şiddetli obezite %9.7 (SE 0.7).

> **Bu, mekanistik olarak Z7'ye bir gereklilik ekler:** Aday sürücü yalnızca 1980–2000 artışını değil, **2005 sonrası erkeklerde duraklamayı, kadınlarda gecikmeli devamı, ve şiddetli obezitenin ayrışıp artmaya devam etmesini** de açıklayabilmelidir. Monoton artan tek bir maruziyet bu deseni üretmez.

### 3.5 Aleyhte bulgular — yöntemsel sınırlamalar

| # | Bulgu | Etkisi |
|---|---|---|
| **B1** | NHANES muayene yanıt oranı: 2017–Mar2020 **%46.9** → Aug2021–Aug2023 **%25.7**. NCHS ağırlıklandırma uyguladığını ve büyük bias kaynağı bulmadığını bildiriyor | Son cycle'ın önceki cycle'larla karşılaştırması **zayıflar**. %42.8 → %40.3 "düşüşü" anlamlı bulunmamıştı; yanıt oranı çöküşü bu yorumu daha da temkinli kılar |
| **B2** | 2021 sonrası düşüş eğilimi, GLP-1 reseptör agonisti kullanımının hızlı yaygınlaşmasıyla zaman olarak örtüşüyor | **~2021'den sonraki ABD popülasyon obezite verisi "doğal seyir" değildir** — güçlü farmakolojik müdahale kontaminasyonu taşır. Z1 analizlerinde 2021 kesme tarihi olarak kullanılmalı. *(Not: bu bölümdeki bazı ikincil kaynaklar öz-bildirim tabanlıdır = D3z; NHANES ölçümlüdür = D1)* |

---

## 4. TUR SONU DENETİMİ (§10)

- **Hangi iddiam zayıfladı:** S00.2 hakkındaki ön kabulüm ("artış açıkça çarpıklık artışıdır"). Kategorik prevalans verisinden dağılım şekline çıkarım yapmanın geçersiz olduğunu fark ettim; eLife verisi de ters yönde. Açık bırakıldı.
- **Hangi öngörüm yanlış çıktı:** Kesin yanlış çıkan yok; Ö2 ve Ö7 koşullu hâle geldi. Ö3'te sayı hafızamdakinden yüksek çıktı (11 kg, 10 değil) ve boy ayrıştırması hafızamda hiç yoktu.
- **Hangi aleyhte veriyi buldum:** B1 (yanıt oranı çöküşü), B2 (GLP-1 kontaminasyonu), A8 (eLife, çarpıklık iddiasına karşı).
- **Açılan veri açıkları:** VA-01 (1980–88 ölçüm boşluğu), VA-02 (yayımlanmış BMI persentil serisi yok), VA-03 (popülasyon-dağılımı bazlı enerji hesabı).
- **Erişilemeyen tam metinler:** Flegal & Troiano 2000 (paywall), Hall 2011 Lancet (403). İkisi de şu an **abstract/ikincil düzeyde** kayıtlı → K12 gereği iddiaları "taslak" statüsünde.

## 5. SONRAKİ ADIM

1. **VA-02'yi kapat:** NHANES ham verisi halka açık. Persentil serisi (5./25./50./75./90./95., yıllara göre, cinsiyet-yaş katmanlı) **doğrudan hesaplanabilir**. S00.2'yi literatürden değil ham veriden cevaplamak, bu projede yapılabilecek en yüksek getirili tek iş.
2. **S00.4 ve S00.5** (alım ve harcama zaman serileri) — Z2 hedef sayısının hangi tarafa yazılacağını belirler.
3. **S00.7** (hayvan popülasyonları) — Z7'nin en ayırt edici testi.

## KAYNAKLAR

- NCHS Health E-Stat, *Prevalence of Overweight, Obesity, and Severe Obesity Among Adults Aged 20 and Over: United States, 1960–1962 Through 2017–2018* — [cdc.gov](https://www.cdc.gov/nchs/data/hestat/obesity-adult-17-18/obesity-adult.htm)
- NCHS Data Brief 508, *Obesity and Severe Obesity Prevalence in Adults: United States, August 2021–August 2023* — [cdc.gov](https://www.cdc.gov/nchs/products/databriefs/db508.htm)
- Ogden CL, Fryar CD, Carroll MD, Flegal KM. *Mean Body Weight, Height, and Body Mass Index, United States 1960–2002.* Advance Data 347 — [cdc.gov](https://www.cdc.gov/nchs/data/ad/ad347.pdf)
- Fryar CD ve ark. *Mean Body Weight, Height, Waist Circumference, and BMI Among Adults: United States, 1999–2000 Through 2015–2016.* NHSR 122 — [cdc.gov](https://www.cdc.gov/nchs/data/nhsr/nhsr122-508.pdf)
- Flegal KM, Troiano RP. *Changes in the distribution of body mass index of adults and children in the US population.* Int J Obes 2000 — [pubmed](https://pubmed.ncbi.nlm.nih.gov/10918526/) *(tam metne erişilemedi)*
- NCD-RisC. *Heterogeneous contributions of change in population distribution of body mass index to change in obesity and underweight.* eLife 2021 — [elifesciences.org](https://elifesciences.org/articles/60060)
- Penman AD, Johnson WD. *The Changing Shape of the Body Mass Index Distribution Curve in the Population.* Prev Chronic Dis 2006 — [PMC1636707](https://pmc.ncbi.nlm.nih.gov/articles/PMC1636707/)
- Hall KD ve ark. *Quantification of the effect of energy imbalance on bodyweight.* Lancet 2011;378:826–37 — [pubmed](https://pubmed.ncbi.nlm.nih.gov/21872751/) *(tam metne erişilemedi)*
- NHANES Aug 2021–Aug 2023 örneklem tasarımı ve yanıt oranı — [wwwn.cdc.gov](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023)
