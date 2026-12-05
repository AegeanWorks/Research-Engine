# VA-02 · BMI DAĞILIMININ ŞEKLİ — ANALİZ RAPORU

**Tarih:** 2026-09-21 · **Analiz:** kendi hesabımız, NHANES ham verisinden
**Betikler:** [va02_bmi_dagilim.py](betik/va02_bmi_dagilim.py) · [va02b_duyarlilik.py](betik/va02b_duyarlilik.py)
**Kanıt kodu:** **D1/E1** (ulusal temsili, ölçümlü antropometri, ağırlıklı)
**Çözdüğü:** [S00.2](../01_SORULAR/soru-haritasi.md) · [Ç-01](../02_LITERATUR/iddia-defteri.md) · [VA-02](../02_LITERATUR/veri-aciklari.md)

---

## 1. YÖNTEM

| Alan | Değer |
|---|---|
| Veri | NHANES sürekli döngüler **1999-2000 … Aug2021-Aug2023** (12 döngü) |
| Dosyalar | BMX (BMI), DEMO (yaş, cinsiyet, ağırlık, tabaka, PSU) — **ham XPT**, CDC'den indirildi |
| Popülasyon | **20–74 yaş**, gebeler hariç ([Tur 01](../01_SORULAR/tur-01-cerceve.md) referansıyla aynı) |
| Analitik n | **56 859** (119 926 ham → yaş filtresi → gebe hariç → geçerli BMI+ağırlık) |
| Ağırlık | WTMEC2YR (2017-Mar2020 için WTMECPRP) |
| Tasarım | SDMVSTRA / SDMVPSU; GA'lar tabakalı bootstrap (600 tekrar) |
| Birincil sonlanım | **R = Δp95 / Δp50** — *veri işlenmeden önce belirlendi* (§8) |

**Yorum kuralı (önceden yazıldı):** R ≈ 1 → rijit kayma · R > 1 → üst kuyruk orantısız kayıyor · R < 1 → alt kısım daha çok kayıyor

## 2. BİRİNCİL SONUÇ

| Cinsiyet | Dönem | Δp5 | Δp50 | Δp95 | **R = Δp95/Δp50** | Bootstrap %95 GA | P(R>1) |
|---|---|---|---|---|---|---|---|
| Erkek | 1999-2000 → 2017-Mar2020 | +0.78 | +1.92 | +4.13 | **2.15** | **[1.40, 2.90]** | 0.997 |
| Erkek | 1999-2000 → 2021-2023 | +0.48 | +1.42 | +4.84 | **3.40** | **[2.27, 5.41]** | 1.000 |
| Kadın | 1999-2000 → 2017-Mar2020 | +0.22 | +1.60 | +3.50 | **2.18** | **[1.55, 3.50]** | 1.000 |
| Kadın | 1999-2000 → 2021-2023 | +0.32 | +1.50 | +3.62 | **2.41** | **[1.64, 4.46]** | 1.000 |

> **Rijit kayma reddedildi.** Dört kombinasyonun **hiçbirinde** güven aralığı 1'i içermiyor.

## 3. YÜZDELİK EĞİLİMİ — tekdüze gradyan

**⚠ 2026-09-23'te düzeltildi — [VA-02f](betik/va02f_mukerrer_kontrol.py). Sonuç değişmedi, sayılar değişti.**
Birleşik veri tabanı hem `2017-2018` hem `2017-Mar2020` döngüsünü taşıyordu; P_ dosyası 2017-2018 katılımcılarını zaten içerdiği için ~%8 kişi çift sayılıyordu (ayrıntı §3b). Aşağıdaki tablo **çakışmasız kanonik seriden** (11 döngü) yeniden hesaplandı.

10 yıl başına BMI artışı (ağırlıklı regresyon, kanonik seri):

| Yüzdelik | Erkek | *(eski)* | Kadın | *(eski)* |
|---|---|---|---|---|
| p5 | **+0.21** | *+0.19* | **+0.16** | *+0.16* |
| p10 | +0.28 | *+0.30* | +0.38 | *+0.36* |
| p25 | +0.39 | *+0.42* | +0.55 | *+0.54* |
| p50 | +0.65 | *+0.71* | +0.87 | *+0.88* |
| p75 | +1.19 | *+1.27* | +1.28 | *+1.25* |
| p90 | +1.60 | *+1.66* | +1.78 | *+1.82* |
| **p95** | **+2.09** | *+2.12* | **+1.93** | *+1.92* |

> **Gradyan kusursuz tekdüze:** yüzdelik ne kadar yüksekse artış o kadar hızlı.
> **En düşük yüzdelik 22 yılda neredeyse hiç kıpırdamadı** (+0.21 ve +0.16 BMI birimi/10 yıl).
> **Düzeltmenin etkisi:** en büyük sapma 0.10 BMI/10 yıl. Tekdüzelik, yön ve büyüklük sırası **aynen korundu** — genişleme bulgusu düzeltmeden etkilenmiyor.

### 3b. ⚠ BULUNAN KUSUR: mükerrer döngü ve yeniden atanmış SEQN

CDC, 2017–Mart 2020 pandemi öncesi (`P_`) dosyaları için **SEQN'leri yeniden atamıştır**:

| Döngü | SEQN aralığı |
|---|---|
| 2017-2018 | 93 703 – 102 956 |
| 2017-Mar2020 | 109 263 – 124 822 |

Kesişim = **0**. Bu yüzden "benzersiz SEQN" kontrolü **sessizce geçiyordu** ve aynı kişiler iki farklı ID ile veri tabanında iki kez bulunuyordu (analitik örneklemin **%8'i**).

**Neden birincil sonlanım etkilenmedi:** R = Δp95/Δp50 **ilk (1999-2000) ve son (2021-2023) döngü** arasında hesaplanır; ikisi de temiz. **R değerleri değişmedi.**

**Düzeltme:** `birlesik_vt_kur.py` artık `KANONIK_SERI` bayrağı üretiyor (2017-2018 → `False`). Satırlar **silinmedi**, çünkü `P_DXX` dosyası CDC'de **yok** (404) ve 2017-2018 DXA verisi yalnızca `DXX_J`'de bulunuyor. Havuzlanmış/eğilim analizleri `vt[vt.KANONIK_SERI]` ile filtrelemek **zorundadır**.

**Diğer analizler denetlendi — hiçbiri etkilenmemiş** (2026-09-23; tekrar denetlenmesine gerek yok):

| Analiz | Kullandığı pencere | Durum |
|---|---|---|
| [VA-03](VA03-RAPOR.md) | 1999–2016 | ✅ her iki 2017 döngüsü de dışarıda |
| [VA-05](VA03-RAPOR.md) | `ORTA_NOKTA <= 2016` | ✅ dışarıda |
| [VA-06](VA06-RAPOR.md) | 2015-2016 + 2017-2018 (P_ yok) | ✅ çakışma oluşmuyor |
| [VA-07](VA07-RAPOR.md) | 2007–2016 | ✅ dışarıda |
| [VA-04](VA04-RAPOR.md) | WHO/FAO küresel panel | ✅ NHANES kullanmıyor |
| **VA-02 §3** | 12 döngü | ⚠ **etkilendi — yukarıda düzeltildi** |

## 4. DUYARLILIK — dört testin dördü de aynı yöne

| Test | Soru | Sonuç |
|---|---|---|
| **D1** | R bitiş döngüsüne duyarlı mı? | Dört farklı bitiş döngüsünde **R = 1.64 – 3.40**. Hepsinde >1.6. 2021-2023'ün düşük yanıt oranı ([Tur 01 B1](../01_SORULAR/tur-01-cerceve.md)) sonucu değiştirmiyor |
| **D2** | GA 1'i içeriyor mu? | **Hayır** — en dar GA alt sınırı 1.40 |
| **D3** | Sadece ölçek mi büyüyor? | **Hayır.** Varyasyon katsayısı **arttı**: erkek 0.201→0.223 (+0.0097/10yıl, p=0.0008), kadın 0.251→0.273 (+0.0114/10yıl, p=0.0002). **Göreli dağılım genişledi** |
| **D4** | Çarpımsal model kurtarır mı? | **Hayır.** Log ölçeğinde Δln yüzdelikler arası eşit değil: p95/p5 oranı **2.76** (erkek), **7.27** (kadın) |

> Hem **toplamsal** hem **çarpımsal** rijit kayma modeli reddedildi.

## 5. ⚠ ÖNEMLİ NÜANS — "çarpıklık artışı" DEĞİL

Standartlaştırılmış çarpıklık **anlamlı değişmedi**: erkek −0.24/10yıl (p=0.27), kadın +0.04/10yıl (p=0.30).

Ama SD belirgin arttı: erkek 5.57→6.56 (+0.45/10yıl, p<0.0001, r²=0.83), kadın 7.12→8.23 (+0.59/10yıl, p<0.0001, r²=0.87).

> **Doğru tanım:** Dağılım **çarpıklaşmıyor**, **geriliyor (dilating)** — ve orantısaldan **fazla** geriliyor.
> Standartlaştırılmış çarpıklık ölçek-değişmezdir (SD^1.5 ile normalize); dağılım orantılı genişlerse sabit kalır. Burada olan bu: **mutlak dağılım büyüyor, şekil oranı korunuyor, ama genişleme alt uçta değil üst uçta.**
>
> Bu, [Ç-01](../02_LITERATUR/iddia-defteri.md)'de tanımladığım iki seçeneğin (rijit kayma / çarpıklık artışı) **hiçbiri değil** — üçüncü bir desen. Çelişkiyi kurarken bu olasılığı yazmamıştım.

## 6. Ç-01'İN ÇÖZÜMÜ — ve eLife ile uzlaşma

| Taraf | İddia | Bu analizle |
|---|---|---|
| **Flegal & Troiano 2000** (ABD 1960–94) | Üst kısım orantısız kayıyor | **Yön doğrulandı** (1999–2023 ABD'de) |
| **eLife/NCD-RisC 2021** (global 1985–2016) | Prevalans değişimi büyük ölçüde **ortalama kaymasıyla** açıklanıyor | **Çelişmiyor — farklı soru** |

> **Uzlaşma:** eLife *"prevalans değişiminin ne kadarı ortalama kaymasına atfedilebilir?"* sorusunu soruyor. Prevalans bir **eşik ölçüsüdür** ve ortalamaya çok duyarlıdır — dağılım genişlerken bile prevalans değişiminin çoğu ortalama kaymasına atfedilebilir. Ben *"dağılımın şekli değişti mi?"* sorusunu sordum. **İkisi aynı anda doğru olabilir ve öyle görünüyor.**
> Ç-01 bir çelişki değil, **soru farkıydı**. Kapatıldı.

## 7. MEKANİSTİK ÇIKARIM — bu analizin asıl değeri

> **Popülasyonun zayıf ucu 22 yılda neredeyse hiç değişmedi.**
> 5. yüzdelik: erkekte 20.32 → 20.80, kadında 19.38 → 19.70 BMI.

Eğer evrensel bir maruziyet herkese aynı biçimde etki etseydi (ör. "herkes günde 200 kcal fazla alıyor"), **zayıf uç da yukarı kaymalıydı.** Kaymadı.

**Bu, aday havuzunu daraltıyor.** Gözlenen dağılım imzası şunlarla uyumlu:

| Uyumlu aday sınıfı | Neden |
|---|---|
| **Heterojen duyarlılık** — maruziyet ortak, yanıt bireysel | Aynı maruziyet, farklı büyüklükte yanıt |
| **Alt popülasyona özgü maruziyet** | Zayıf uç maruz kalmıyor |
| **Pozitif geri besleme** — adipozite arttıkça mekanizma güçleniyor | Yüksek yüzdelikler daha hızlı kayar |

**Uyumsuz:** "Herkesi eşit etkileyen tek tip çevresel kayma" sınıfı — gıda arzındaki genel değişiklikler bu imzayı tek başına üretmez.

> **Not — [Tur 10](../01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md) ile kesişim:** SWELL1 bulgusu tam olarak bir **pozitif geri besleme** yapısıydı (hipertrofi → SWELL1 ↑ → insülin sinyali ↑ → daha fazla depolama → hipertrofi). Bu, gözlenen dağılım imzasıyla **yapısal olarak uyumlu** bir mekanizma sınıfı. Bağlantı **hipotezdir**, gösterilmiş değildir.

---

# VA-02b · KIRILMA DÖNEMİNE GERİ GENİŞLETME (2026-09-21, aynı gün)

**Betikler:** [va02c_nhanes3_genisletme.py](betik/va02c_nhanes3_genisletme.py) · [va02d_kirilma.py](betik/va02d_kirilma.py)
**Ek veri:** NHANES III (1988–94; sabit-genişlik `adult.dat` + `exam.dat`, n=14 452 analitik) · NHANES II (1976–80; tape 5301, n=11 876 analitik)
**Ayrıştırma doğrulaması:** NHANES II obezite prevalansı **%14.5**, NHANES III **%22.6** (ham ağırlıklı) — Tur 01'in yaş-standardize referansı %15.0 / %23.2 ile uyumlu. NHANES II cinsiyet sütunu 55 (etiketli 255 yanlış; boy/kilo ile doğrulandı).

## B.1 KIRILMA PENCERESİNİN KENDİSİ — 1976-80 → 1988-94

Tur 01'de obezite artış hızının **6.7 kat hızlandığı** aralık. Flegal & Troiano 2000'in doğrudan tekrarı.

| | Δp5 | Δp50 | Δp95 | **R** | bootstrap %95 GA | P(R>1) | CV |
|---|---|---|---|---|---|---|---|
| Erkek | +0.54 | +0.82 | +2.54 | **3.11** | **[2.26, 4.22]** | 1.000 | 0.156 → 0.183 |
| Kadın | +0.22 | +1.14 | +2.74 | **2.41** | **[1.65, 3.02]** | 1.000 | 0.223 → 0.241 |

Tüm yüzdelikler (erkek): p5 +0.54 · p10 +0.53 · p25 +0.80 · p50 +0.82 · p75 +1.33 · p90 +1.97 · p95 +2.54 — **tekdüze gradyan**.

> **Kırılma rijit bir kayma DEĞİLDİ.** Ölçülebilen ilk aralıktan itibaren dağılım kaymadı, **gerildi**. Flegal & Troiano'nun yönü kendi hesabımızla doğrulandı.

## B.2 47 YILLIK TAM ZİNCİR — 1976-80 → 2021-23

| Aralık | Erkek R | Kadın R |
|---|---|---|
| 1976-80 → 1988-94 (**kırılma**) | **3.11** | **2.41** |
| 1988-94 → 1999-00 | 2.52 [1.30, 3.86] | 1.54 [0.99, 2.28] |
| 1999-00 → 2021-23 | 3.40 [2.27, 5.41] | 2.41 [1.64, 4.46] |
| **1976-80 → 2021-23 (tam)** | **3.06** | **2.04** |

| 47 yılda | Erkek | Kadın |
|---|---|---|
| **p5** (en zayıf %5) | 19.76 → 20.80 · **+1.04 BMI** (~3 kg) | 18.58 → 19.70 · **+1.12 BMI** (~3 kg) |
| p50 | 25.08 → 28.30 · +3.22 | 23.86 → 28.40 · +4.54 |
| **p95** (en ağır %5) | 32.66 → 42.50 · **+9.84 BMI** (~30 kg) | 36.16 → 45.44 · **+9.28 BMI** (~24 kg) |

> ### Projenin en önemli nicel bulgusu
> **Amerikan yetişkinlerinin en zayıf %5'i 47 yılda ~3 kg aldı. En ağır %5'i ~24–30 kg aldı.**
> R oranı her aralıkta, her cinsiyette **2–3.4 bandında** — kırılmadan bugüne **sabit**. Bu, iki ayrı mekanizma dönemi değil, **baştan beri aynı biçimde çalışan tek bir süreç** ima ediyor: maruziyet değişti, ama yanıt **hiçbir zaman** homojen olmadı.

Faz-ayrımlı 14 noktalı eğilim (1988–2023): erkek p5 **+0.20**/10yıl, p50 +0.87, p95 **+2.31** (r²=0.97); kadın p5 +0.27, p50 +1.13, p95 +2.13.

## B.3 NE DEĞİŞTİ

1. **[GUIDELINE Z7](../GUIDELINE.md)'ye yeni zorunlu işaret eklendi:** aday sürücü, "zayıf uç sabitken üst uç 2–3 kat hızlı" imzasını açıklamalıdır.
2. **Evrensel-homojen maruziyet sınıfı** (herkesi aynı miktarda etkileyen gıda arzı değişiklikleri, tek başına) **elenmiştir** — en azından tek başına sürücü olarak. Böyle bir maruziyetin heterojen yanıt üretmesi için ya duyarlılık dağılımı ya da pozitif geri besleme gerekir; o zaman **açıklayıcı olan maruziyet değil, o mekanizmadır**.
3. Ç-01 tam kapandı; VA-02b kapandı.

## B.3b ⚠ KRİTİK KONTROL — imza epidemiye mi özgü? (VA-02e, aynı gün)

**Betik:** [va02e_tam_zincir.py](betik/va02e_tam_zincir.py) · **Ek veri:** NHANES I (1971–74; tape 4111, n=13 111; doğrulama: erkek 78.5 kg vs ref 78.8, obezite %14.3 vs ref %14.5)

**Soru (veri görülmeden yazıldı):** R > 1, BMI dağılımlarının *genel* bir özelliği olabilir mi — yani epidemi olmasa da üst kuyruk hep daha çok mu oynar? Test: kırılma **öncesi** aralık (1971–74 → 1976–80; prevalans %14.3 → %14.5, düz). Δp50 ≈ 0 iken R tanımsız olduğundan, önceden belirlenen ölçü **Δ(p95 − p5)** aralık değişimi.

| Aralık | | Δp5 [%95 GA] | Δp95 [%95 GA] | **Δ(p95−p5)** [%95 GA] |
|---|---|---|---|---|
| **Kırılma öncesi** 1971-74 → 1976-80 | Erkek | +0.22 [−0.05, +0.45] | +0.12 [−0.40, +0.65] | **−0.09 [−0.69, +0.51]** |
| | Kadın | +0.07 [−0.10, +0.22] | +0.58 [−0.01, +1.12] | **+0.50 [−0.08, +1.05]** |
| **Kırılma** 1976-80 → 1988-94 | Erkek | +0.56 [+0.33, +0.74] | +2.52 [+1.88, +3.23] | **+1.96 [+1.29, +2.73]** |
| | Kadın | +0.27 [+0.14, +0.42] | +2.72 [+1.92, +3.40] | **+2.45 [+1.63, +3.14]** |

> **Kırılma öncesinde dağılım durağandı.** Erkeklerde hiçbir yüzdelik anlamlı hareket etmedi; aralık daralmış bile (nokta tahmini). Kadınlarda p95 sınırda (+0.58, GA sıfıra değiyor), aralık değişimi anlamsız.
> **Sonra, tek bir aralıkta, aralık ~2 BMI birimi açıldı** ve o günden beri açılmaya devam ediyor.
>
> **Sonuç:** Genişleme imzası BMI dağılımlarının doğal davranışı **değil**. Epidemiyle **birlikte başladı** ve epideminin **ilk ölçülebilir aralığından itibaren** onun biçimiydi. İddia 15 **güçlendi**.

**52 yıllık tam aralık (1971-74 → 2021-23):**

| | Erkek | Kadın |
|---|---|---|
| **p5** | 19.54 → 20.80 · **+1.26** | 18.49 → 19.70 · **+1.21** |
| **p95** | 32.57 → 42.50 · **+9.93** | 35.57 → 45.44 · **+9.87** |
| Oran Δp95/Δp5 | **7.9×** | **8.2×** |

**Yöntem notu — 2 yıllık aralıklar gürültülü:** Ardışık 2 yıllık NHANES döngüleri arasında R, −1.7 ile +2.5 arasında dalgalanıyor. Bu beklenen bir şey: 2 yıllık değişim örnekleme hatasından küçük. **Tek döngü çiftlerinden R okunmamalı**; 14–15 noktalı eğilim regresyonu (p95 r²=0.97) doğru araç. Uzun aralıklar (≥8 yıl) tutarlı: 3.11 · 2.52 · 3.40 (erkek).

**Doğrulama zinciri:** Dört farklı arşiv formatı (NHANES I tape, NHANES II tape, NHANES III sabit-genişlik, sürekli XPT) ayrıştırıldı; ham ağırlıklı obezite prevalansı **%14.3 / %14.5 / %22.6 / %30.4**, Tur 01'in yaş-standardize referansı **%14.5 / %15.0 / %23.2 / %30.9** — hepsi ≤0.6 puan içinde.

## B.4 EK SINIRLAMALAR

- NHANES II'de **gebelik dışlanamadı** (dosyada değişken yok). 20–44 yaş kadınların ~%3–4'ü; kadın üst kuyruğunu hafif şişirir. Erkek sonucu bundan etkilenmez ve **erkekte R en yüksek** (3.11).
- NHANES III faz-düzeyi tahminler 6-yıllık ağırlıkla → yaklaşık.
- NHANES I (1971–74) ve NHES I (1960–62) **henüz eklenmedi** → kırılma öncesi tabanı uzatır (VA-02e).

---

## 8. SINIRLAMALAR — dürüst liste

1. ~~**Kırılma dönemini kapsamıyor.**~~ **B bölümünde kapatıldı.** Kırılma öncesi taban için NHANES I ve NHES I hâlâ eklenebilir (VA-02e).
2. **GA'lar yaklaşık.** Tabakalı bootstrap, Taylor linearizasyonunun tam karşılığı değil; genelde hafif dar. Nokta tahminleri kesin. Yayına gidecek sonuç R `survey` paketiyle doğrulanmalı.
3. **BMI ≠ adipozite.** Yağ/yağsız ayrımı yok. Dağılım genişlemesinin bir bölümü kas kütlesi dağılımından gelebilir — düşük olasılık ama test edilmedi (DXA alt örneklemi mevcut → VA-02c).
4. **2021-2023 yanıt oranı %25.7.** D1 bu döngü olmadan da sonucun durduğunu gösteriyor.
5. **Yaş yapısı** döngüler arasında değişti; 20–74 filtresi kabaca kontrol ediyor ama yaşa göre standardizasyon yapılmadı → VA-02d.

## 9. ÜRETİLEN DOSYALAR

| Dosya | İçerik |
|---|---|
| `cikti/va02_dongu_ozeti.csv` | Döngü × cinsiyet: 7 yüzdelik + ortalama, SD, çarpıklık, basıklık |
| `cikti/va02_birincil_sonlanim.csv` | R ve bileşenleri |
| `cikti/va02_zaman_egilimi.csv` | Tüm ölçülerin OLS eğilimi |
| `cikti/va02b_D1…D4_*.csv` | Dört duyarlılık testi |
| `cikti/indirme-kaydi.csv` | Her indirme: URL, tarih, bayt, SHA256 (§5.1 tekrarlanabilirlik) |
