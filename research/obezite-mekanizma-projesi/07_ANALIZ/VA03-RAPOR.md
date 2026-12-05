# VA-03 · SERUM BİYOBELİRTEÇLERİ: SABİT BMI'DE SEKÜLER DEĞİŞİM — ANALİZ RAPORU

**Tarih:** 2026-09-21 · **Veri:** [Birleşik NHANES 1999–2023](veri/birlesik/) — 128 809 kişi-döngü, 56 sütun, 23 serum belirteci
**Betikler:** [birlesik_vt_kur.py](betik/birlesik_vt_kur.py) · [va03_biyobelirtec_sekuler.py](betik/va03_biyobelirtec_sekuler.py) · [va03b](betik/va03b_ozmolalite_tutarlilik.py) · [va03c](betik/va03c_1999_2016.py) · [va03d](betik/va03d_dongu_serisi.py)
**Kanıt kodu:** D1/E1 (ulusal temsili, ölçümlü, ağırlıklı, kendi hesabımız)

---

> # ✅ ÇÖZÜLDÜ — HbA1c BULGUSU İLAÇ KONTROLÜNDEN GEÇTİ (2026-09-23)
> **[VA-03e](VA03E-RAPOR.md)** bu raporun en büyük açığını kapattı: sabit BMI'deki HbA1c yükselişi **diyabet ilacı kullanımının artmasıyla açıklanmıyor**.
>
> | Grup (2001–Mar 2020) | HbA1c %/10 yıl | p |
> |---|---|---|
> | Tüm katılımcılar | +0.0590 | <0.0001 |
> | **Antidiyabetik kullanmayanlar** | **+0.0409** | **<0.0001** |
> | **İlaç yok ve tanı yok (en katı)** | **+0.0412** | **<0.0001** |
> | Yalnızca ilaç kullananlar | −0.0762 | 0.28 |
>
> Antidiyabetik kullanımı aynı dönemde **%4.8 → %9.7** (ikiye katlandı). Açlık glukozu da her tanımda yükseliyor (en katı grupta **+2.29 mg/dL/10 yıl**, p<0.0001).
>
> **Düzeltme:** ham eğilimin **~%30'u** tedavi/tanı havuzunun büyümesinden; **~%70'i** tedavisiz nüfusta gerçek kayma. Bu rapordaki HbA1c büyüklükleri **yaklaşık üçte iki** olarak okunmalıdır — yön ve anlamlılık değişmiyor.
>
> ⚠ Bu uyarı önce "bulgu geri çekilmeli" diyordu; o ara sonuç **eksik veriden** kaynaklanıyordu. Hata kaydı: [VA-03e §6](VA03E-RAPOR.md).
>
> <details><summary>Kaldırılan ön uyarının metni (kayıt için)</summary>
>
> **[VA-03e] ilk sonuçları, bu raporun ve VA-05'in en güçlü iddiasını tehdit ediyor.**
>
> Sabit BMI'de HbA1c yükselişi **yalnızca tedavi gören diyabetli alt grubundan geliyor olabilir**:
>
> | Grup | HbA1c eğilimi (%/10 yıl) | p |
> |---|---|---|
> | Tüm katılımcılar | **+0.059** | <0.0001 |
> | **Antidiyabetik kullanmayanlar** | **−0.005** | **0.59** |
> | İlaç yok **ve** tanı yok | −0.013 | 0.19 |
>
> Aynı dönemde antidiyabetik kullanım prevalansı **%4.8 → %9.7**'ye çıktı.
>
> **⚠ Ama bu da kesin değil:** tedavi görenleri dışlamak, yüksek glisemili kişileri sistematik olarak siliyor ve geriye kalan grubu zamanla **daha sağlıklıya doğru seçiyor**. Bu seçilim gerçek bir yükselişi **maskeleyebilir**. Gerçek değer muhtemelen iki tahmin **arasında**.
>
> **Ayrıca analiz henüz eksik:** 2003-2004 ve 2005-2006 döngüleri veri tabanına dahil değil (kapsam haritası yanlış negatifi — [INDEX §4.1](../INDEX.md)). Tam yerel ayna indikten sonra **yeniden çalıştırılacak**.
>
> **Bu rapordaki HbA1c ve glukoz sonuçları, VA-03e kesinleşene kadar "havuz bileşimi kontrol edilmemiş" kaydıyla okunmalıdır.** Diğer belirteçler (TG, CRP, GGT, Na, ozmolalite, ürik asit) bu uyarının kapsamı dışındadır.
>
> </details>

---

## 1. SORU VE MANTIK

Mekanizma haritasındaki düğümlere karşılık gelen serum belirteçleri, **BMI sabit tutulduğunda** 1999–2023 arasında değişti mi?

- Belirteç adipozitenin **sonucu** ise → sabit BMI'de yıl etkisi ≈ 0
- Adipozitenin **üstünde** bir şeyi yansıtıyorsa → yıl etkisi ≠ 0 → **sürücü imzası**

**Model:** WLS · belirteç ~ yıl + BMI + yaş + cinsiyet · PSU-kümelenmiş sağlam SE · MEC/açlık ağırlığı · 20–74 yaş, gebe hariç, n=56 858
**Birincil sonlanım** (veri görülmeden): yıl katsayısı, 10 yıl başına. **Önceden yazılan sınırlama #1:** assay kayması biyolojiden ayrılamaz → doğrulama şart.

## 2. İLK SONUÇ (1999–2023) — ve neden yetmedi

| Belirteç | Yıl etkisi / 10 yıl | p | İlk okuma |
|---|---|---|---|
| Ozmolalite | **+0.98 mmol/kg** | <0.0001 | seküler kayma |
| Sodyum | **+0.37 mmol/L** | <0.0001 | seküler kayma |
| Ürik asit | −0.10 mg/dL | <0.0001 | düşüş |
| Glukoz (açlık) | +3.14 mg/dL | <0.0001 | seküler kayma |
| HbA1c | +0.077 % | <0.0001 | yükseliş |
| TG (açlık) | −14.7 % | <0.0001 | seküler düşüş |
| CRP | −8.5 % | <0.0001 | düşüş |
| GGT / ALT | −4.8 % / −8.9 % | <0.0001 | düşüş |
| İnsülin / HOMA-IR | −2.2 % / +0.6 % | 0.04 / 0.61 | düz |

Ozmolalite ve sodyum artışı ilk bakışta [Tur 10/11](../01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md)'deki hiperozmolalite–aldoz redüktaz ipiyle örtüşüyordu. **Önceden yazılan sınırlama gereği doğrulama yapıldı.**

## 3. ⚠ ARTEFAKT TESPİTİ — analizör değişimi

**VA-03b iç tutarlılık:** Ölçülen ozmolalite (+0.98) ile hesaplanan (2Na + glukoz/18 + BUN/2.8: **+1.06**) aynı; ozmolal boşluk sabit (−10.5). Bu test **geçti** — ama yetmedi, çünkü:

**Döngü serisi basamaklı:**

| | 1999–2016 | 2017–18 | Fark |
|---|---|---|---|
| Sodyum | 138.7–139.8 (düz) | **140.2** | +1.5 basamak |
| Klorür | 102.3–104.2 | **101.0** | **−3 basamak, zıt yön** |
| Bikarbonat | — | yukarı | |
| Ozmolalite | 277.0–279.3 | **280.5** | basamak |

Sodyum ↑, klorür ↓, aynı döngüde, zıt yönde — **analizör değişiminin klasik imzası**. NHANES biyokimya profilini 2017–18'de yeni cihaza taşıdı. Ozmometre de aynı laboratuvar geçişinde değişmiş görünüyor; bu yüzden iç tutarlılık testi artefaktı yakalayamadı.

**VA-03c — yalnızca 1999–2016 (tek cihaz dönemi):**

| Belirteç | Tam dönem | **1999–2016** | Oran | Karar |
|---|---|---|---|---|
| Ozmolalite | +0.98 | **−0.04** (p=0.83) | −0.05 | **ARTEFAKT** |
| Sodyum | +0.37 | **−0.03** (p=0.79) | −0.07 | **ARTEFAKT** |
| Ürik asit | −0.10 | −0.03 (p=0.22) | 0.25 | **%75 artefakt; kalan anlamsız** |
| Klorür | −0.83 | **+0.67** (p<0.0001) | işaret döndü | artefakt |
| **Glukoz (açlık)** | +3.14 | **+3.21** (p<0.0001) | **1.02** | **ROBUST** |
| **HbA1c** | +0.077 | **+0.107** (p<0.0001) | 1.38 | **ROBUST** |
| **TG (açlık)** | −14.7 % | **−17.4 %** (p<0.0001) | 1.20 | **ROBUST** |
| **CRP** | −8.5 % | **−19.0 %** (p<0.0001) | 2.38 | **ROBUST** (hs-CRP geçişi tam dönemi sulandırmış) |
| **GGT** | −4.8 % | **−9.8 %** (p<0.0001) | 2.09 | **ROBUST** |
| ALT | −8.9 % | −2.3 % (p=0.0007) | 0.25 | zayıf |
| İnsülin | −2.2 % | −2.9 % (p=0.10) | — | düz |
| HOMA-IR | +0.6 % | −0.0 % (p=1.0) | — | **düz** |

> **Metodolojik bulgu (kendi başına değerli):** NHANES 2017 analizör değişimi, elektrolitlerde **naif iç-tutarlılık testini geçen** sahte trendler üretiyor — çünkü ozmometre de değişmiş. NHANES'te seküler biyobelirteç analizi yapan herkes için tuzak. Tek cihaz dönemi (1999–2016) ile doğrulama **zorunlu**.

## 4. DOĞRULANMIŞ BULGU — sabit BMI'de, 1999–2016

Döngü serisi ([va03d](cikti/va03d_dongu_serisi.csv)):

| Döngü | Glukoz | **HbA1c** | İnsülin (medyan) | **TG** (medyan) | CRP (medyan) | BMI |
|---|---|---|---|---|---|---|
| 1999–2000 | 99.9 | **5.39** | 9.6 | **119** | 2.10 | 28.04 |
| 2005–2006 | 102.7 | 5.43 | 8.1 | 112 | 1.80 | 28.66 |
| 2009–2010 | 103.3 | 5.61 | 10.7 | 102 | 1.60 | 28.81 |
| 2015–2016 | 109.0 | 5.65 | 9.3 | **93** | 1.80* | 29.50 |
| 2021–2023 | 108.3 | **5.69** | 9.3 | 97 | 1.73* | 29.79 |

*\*hs-CRP, farklı yöntem*

> ### Aynı BMI'deki Amerikalı, 1999 → 2016
> | Eksen | Yön | Büyüklük / 10 yıl | Güvenilirlik |
> |---|---|---|---|
> | **Glisemi** | **KÖTÜLEŞTİ** | HbA1c +0.11 %, glukoz +3.2 mg/dL | Yüksek — HbA1c NGSP-standardize, assay sorunu yok; glukoz bağımsız doğruluyor |
> | **Lipid** | **İYİLEŞTİ** | TG −17 % | Yüksek — medyan 119 → 89, düzgün seri |
> | **İnflamasyon** | **İYİLEŞTİ** | CRP −19 % | Yüksek (1999–2010 tek yöntem) |
> | **Hepatik** | iyileşti | GGT −10 % | Orta |
> | **İnsülin** | **DÜZ** | HOMA-IR 0 % | Orta — 2003–04 assay çukuru var |
> | Ozmolalite / Na / ürik asit | **DEĞİŞMEDİ** | ≈ 0 | Yüksek (artefakt ayıklandıktan sonra) |

**Glukoz ↑ + insülin düz + HOMA-IR düz:** Aynı BMI'de glukoz yükselirken insülin karşılık vermiyor. Popülasyon düzeyinde küçük bir **β-hücre dekompansasyon** imzası. Alternatif: diyabet ilacı kullanımı artışı glukozu *düşürürdü* — bulguya karşı çalışıyor, yani gerçek etki daha büyük olabilir.

**TG ve CRP düşüşü:** Bilinen seküler eğilimlerle uyumlu — trans yağ eliminasyonu (2006 etiket, 2015 yasak), statin kullanımının yaygınlaşması, sigara prevalansının düşüşü. Bu analizde **doğrulanmadı**, tutarlılık notu → VA-03e.

## 5. PROJEYE NE SÖYLÜYOR

**[VA-02](VA02-RAPOR.md)'nin heterojen genişleme imzası, sabit BMI'de artan inflamasyon veya ürik asit ile BİRLİKTE GİTMİYOR — tersi.** Üst kuyruk 8 kat hızlı kayarken, aynı BMI'deki kişi 1999'a göre **daha az** inflamatuar, **daha düşük** TG'li. Bu:

1. **İnflamasyon-aracılı pozitif geri besleme** (CRP ile ölçüldüğü kadarıyla) dispersiyon mekanizması olarak **zayıflıyor**.
2. **Ürik asit / fruktokinaz yolu** ([H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md)): sabit BMI'de ürik asit **değişmedi**. Şeker tüketiminin 1999 sonrası düşüşüyle ([H03 Z5](../03_HIPOTEZLER/kartlar/H03-fruktoz.md)) tutarlı; H03'ün 1999 sonrası sürücülüğüne **ek aleyhte** veri.
3. **Hiperozmolalite / doku sodyumu** ([Tur 10 döngü (1)](../01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md), [Tur 11 Rossitto](../01_SORULAR/tur-11-glikojen-gsd-ppp-urik-asit-osmotik.md)): serum düzeyinde popülasyon sinyali **yok**. Bu, mekanizmanın yanlış olduğunu göstermez — serum sodyumu ±2 mmol/L içinde sıkı regüle edilir, doku sodyumu serumda görünmez (Rossitto'nun tam olarak söylediği şey). Ama **serum ozmolalitesi bir Z1 biyobelirteci olamaz**.
4. **Glisemik eksen, sabit BMI'de kötüleşen tek sistem.** Bu, insülin/glukoz eksenine ([SWELL1](../01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md) hücre şişmesi sinyali, [redüktif stres](../01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md) hepatik glukoz çıkışı, [H32](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) bazal metabolizma) bakan hipotezleri **görece öne çıkarır**. Ama yön belirsiz: β-hücre kaybı mı, hepatik glukoz üretimi mi, yoksa yaş yapısı içi kayma mı — bu analiz ayıramaz.

## 6. SINIRLAMALAR

1. **Assay kayması** — ana tehdit. Elektrolitler için tespit edildi ve ayıklandı. Glukoz (2005, 2007 yöntem değişimi) ve insülin (2003–04) için **crosswalk denklemleri uygulanmadı** → VA-03d. HbA1c bu sorundan muaf ve bulguyu bağımsız doğruluyor.
2. **CRP → hs-CRP** geçişi (2015): tam dönem CRP trendi karışık; 1999–2010 tek yöntem.
3. GA'lar PSU-kümelenmiş sağlam SE, tasarım-tabanlı değil.
4. **İlaç kullanımı** kontrol edilmedi: statinler (TG/CRP ↓), antidiyabetikler (glukoz ↓), antihipertansifler. RXQ_RX dosyası mevcut → VA-03e.
5. "Sabit BMI" ≠ sabit adipozite: DXA ile tekrar (VA-02c) hâlâ açık.
6. Yalnızca ABD.

---

# VA-05 · 1988–94'E UZATMA — NHANES III LABORATUVAR (2026-09-22)

**Betik:** [va05_nhanes3_lab.py](betik/va05_nhanes3_lab.py) · **Veri:** `lab.dat` (58 MB, sabit-genişlik, 27 değişken) + NHANES III demografi/antropometri
**Doğrulama:** n=14 601 (20–74, gebe hariç). Total kolesterol **203.2** (ref 203–205), HDL **50.5** (50–51), ürik asit **5.31** (5.2–5.4), HbA1c **5.34** (5.3–5.4), sodyum 141.3, ozmolalite 279.1. **Ayrıştırma doğru.**

## 5.1 Tutarlılık testi — 1988–2016 (A) vs 1999–2016 (B), sabit BMI

**Önceden yazılan kural:** yalnızca A ve B **aynı işaretli ve ikisi de anlamlı** ise "tutarlı"; 1988–94 tek nokta olduğundan ters işaret = laboratuvar geçişi şüphesi.

| Belirteç | A: 1988–2016 | B: 1999–2016 | Karar | Not |
|---|---|---|---|---|
| **HbA1c** | **+0.085 %** (p<0.0001) | +0.107 % | ✅ **tutarlı** | Seri kusursuz monoton: 5.34 → 5.39 → … → 5.65. NGSP-standardize. **Projedeki en sağlam serum bulgusu** |
| GGT | −7.6 % | −9.8 % | ✅ tutarlı | |
| TG (açlık) | −16.4 % | −17.4 % | ⚠ model tutarlı ama **seri değil**: medyan 103 (1988–94) → **119** (1999–00) → 89. 1988→1999 **yükseliş**, sonra düşüş. Açlık tanımı veya lab farkı şüpheli | |
| CRP | −28.2 % | −19.0 % | ⚠ **NHANES III CRP alt tespit sınırı 0.3 mg/dL** — medyan 2.10 mg/L = 0.21 mg/dL, **sınırın altında** → sansürlü değer kodlaması. 1988–94 CRP kullanılamaz | |
| Glukoz (açlık) | +2.83 | +3.21 | ⚠ 1988–94 ortalaması **104.0**, 1999–00 **99.9** — düşüş sonra yükseliş. Assay/açlık tanımı şüpheli. HbA1c bunu **tek başına** taşıyor | |
| Ürik asit | −0.035 (p=0.007) | −0.026 (p=0.22) | **düz** | 5.31 → 5.30 → … → 5.39. Bayrağım fazla katıydı; bu tutarsızlık değil, sıfır |
| Sodyum | **−0.634** (p<0.0001) | −0.03 (p=0.79) | ✗ **lab geçişi** | 141.3 → 139.5: −1.8 basamak, NHANES III Hitachi 737 → sürekli Beckman |
| Ozmolalite | −0.427 | −0.04 | ✗ lab geçişi | Sodyumu izliyor |
| ALT | **+10.1 %** | −2.3 % | ✗ **işaret döndü** | 1988–94 ALT assay'i farklı |
| BUN | −0.345 | +0.03 | ✗ lab geçişi | |
| İnsülin | −3.4 % | −2.9 % | ~ düz | Aynı işaret; RIA → immünoenzimatik geçişine rağmen medyan 10.2 → 9.6 yakın |

## 5.2 Ne öğrendik

> **Uzatma, bir belirteci kesinleştirdi ve diğerlerinin sınırını çizdi.**
> **HbA1c, sabit BMI'de 1988'den 2016'ya kesintisiz yükseldi** — 28 yıl, 13 nokta, her nokta yayımlanmış referansla uyumlu, tek yöntem (NGSP). **+0.085 %/10 yıl** → toplam **+0.24 %** aynı adipozitede. Bu, glisemik kötüleşmenin 1999 sonrası bir artefakt olmadığını, kırılma sonrası ilk on yıldan itibaren sürdüğünü gösteriyor.
>
> **Ürik asit 28 yıl boyunca sabit BMI'de düz.** H03'ün ürik asit kolu için popülasyon düzeyinde hiçbir seküler sinyal yok — ne 1988–99 ne 1999–2016.
>
> **NHANES III → sürekli NHANES geçişi ikinci bir analizör basamağıdır** (sodyum −1.8, ALT işaret dönüşü, BUN). VA-03'teki 2017 basamağıyla birlikte: **NHANES elektrolit/enzim serileri üç ayrı laboratuvar dönemi içeriyor** (1988–94 · 1999–2016 · 2017+) ve döneme-özgü doğrulama olmadan hiçbiri seküler trend için kullanılamaz.

## 5.3 Açık kalan

- **VA-05b:** Açlık belirteçlerinin 1988→1999 tutarsızlığı — NHANES III açlık alt-örneklem ağırlığı (WTPFSD6) ile açlık saati tanımının sürekli NHANES'inkiyle eşleşmesi kontrol edilmeli. TG ve glukozun 1988–94 noktası bu çözülmeden kullanılmaz.
- CRP 1988–94: sansür sınırı nedeniyle **kalıcı olarak dışarıda**.

## 7. ÜRETİLEN DOSYALAR

| Dosya | İçerik |
|---|---|
| `veri/birlesik/nhanes_birlesik.parquet` / `.csv` | **Birleşik veri tabanı** — 128 809 × 56 |
| `veri/birlesik/degisken_sozlugu.csv` | Her sütun: ham ad, kaynak dosya, birim |
| `cikti/nhanes_dosya_haritasi.csv` | Döngü × kavram → gerçek dosya adı (sorgulanarak) |
| `cikti/birlesik_kapsam.csv` | Döngü × değişken: geçerli n |
| `cikti/va03_sekuler_sabit_bmi.csv` | Tam dönem birincil sonuç |
| `cikti/va03_cinsiyet.csv` | Cinsiyete göre |
| `cikti/va03b_ozmolalite_dongu.csv` | Ozmolalite/elektrolit döngü serisi |
| `cikti/va03c_1999_2016.csv` | **Doğrulanmış** (tek cihaz) sonuç |
| `cikti/va03d_dongu_serisi.csv` | Glisemik/lipid döngü serisi |
