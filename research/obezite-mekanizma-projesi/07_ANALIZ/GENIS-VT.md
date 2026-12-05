# GENİŞLETİLMİŞ VERİ TABANI — KAPSAM VE KULLANIM

> ## ✅ v2 — RESMÎ KATALOĞA GÖRE YENİDEN KURULDU (2026-09-23)
> İlk sürüm **ad tahminine dayalı bir kapsam haritasından** kurulmuştu ve o harita **yanlış negatif üretiyordu** (sınanan 16 dosyanın 13'ü aslında vardı — CDC eşzamanlılık kısıtlaması, [INDEX §4.1](../INDEX.md)). `ilac` ve `anket` tabloları 2003–2006 döngülerini hiç içermiyordu ve [VA-03e](VA03E-RAPOR.md) bu yüzden **iki kez yanlış sonuç** verdi.
>
> **v2 ([genis_vt_kur2.py](betik/genis_vt_kur2.py))**: CDC'nin **resmî kataloğu** (1 598 dosya) + **tam yerel ayna**. Ağa hiç çıkmaz.
>
> | Alan | v1 | **v2** | Döngü |
> |---|---|---|---|
> | cevresel | 89 638 × 441 | **104 791 × 722** | 10 → **12** |
> | endokrin | 89 266 × 130 | **114 930 × 154** | 10 → **12** |
> | vucut | 86 153 × 131 | **116 223 × 135** | 9 → **12** |
> | anket | 120 691 × 1 239 | **128 809 × 1 425** | 10 → **12** |
> | diyet | 123 614 × 418 | **125 053 × 423** | 12 |
> | ilac | 182 922 × 29 | **`ilac_kalem` 223 038** | 9 → **11** |
>
> **Değişken sayısı 2 368 → 2 840.** Tüm kişi düzeyi tablolarda **SEQN artık tekil**.

**Tarih:** 2026-09-23 · **Kurucu:** [genis_vt_kur.py](betik/genis_vt_kur.py) · **Keşif:** [kesif_genis.py](betik/kesif_genis.py)
**Katalog:** `cikti/genis_degisken_katalogu.csv` — **2 368 değişken**, her biri alan/kaynak/döngü/geçerli n ile

---

## 0. NE DEĞİŞTİ

| | Önce | Sonra |
|---|---|---|
| NHANES kavramı | 11 | **60** |
| Değişken | 57 | **57 + 2 368** |
| Maruziyet katmanı (L1) | **yok** | ftalat, BPA, PFAS, ağır metal, pestisit, VOC, PCB, alev geciktirici |
| Endokrin eksen | yok | **tiroid, seks hormonları, D vitamini, ferritin** |
| İlaç | yok | **reçeteli ilaç, kişi başı 1.86 kayıt** |
| Dış kaynak | WHO, FAO, World Bank | **+ USDA ERS (1909+), NCD-RisC 2026, BRFSS, OWID** |

> **Çekirdek tablo değişmedi.** `nhanes_birlesik.parquet` (128 809 × 57) olduğu gibi duruyor. Yeni alanlar **SEQN ile anahtarlanmış ayrı tablolar**; analiz gerekeni birleştirir. Gerekçe: 60 kavramı tek tabloya koymak binlerce sütun üretir ve çoğu hücre boş olur (her modül farklı alt örneklemde ölçülmüş).

---

## 1. ALAN TABLOLARI

| Tablo | Satır | Sütun | SEQN |
|---|---|---|---|
| `veri/genis/cevresel.parquet` | 89 638 | 441 | ✓ tekil |
| `veri/genis/endokrin.parquet` | 89 266 | 130 | ✓ tekil |
| `veri/genis/vucut.parquet` | 86 153 | 131 | ✓ tekil |
| `veri/genis/anket.parquet` | 120 691 | 1 239 | ✓ tekil |
| `veri/genis/diyet.parquet` | 123 614 | 418 | ✓ tekil |
| `veri/genis/ilac.parquet` | 11 933 | 6 | ✓ tekil (yalnızca 2021-2023 tarama soruları) |

### ⚠ KALEM DÜZEYİ TABLOLAR — ayrı tutulur

Bazı NHANES dosyaları **kişi başına çok satır** taşır. Kişi düzeyi tabloya `outer merge` ile girerlerse **satırları çoğaltırlar** ve o tabloyu kullanan **her ağırlıklı tahmini bozarlar**. v2 bunları otomatik ayırır:

| Tablo | Satır | Benzersiz SEQN | Kaynak |
|---|---|---|---|
| **`ilac_kalem.parquet`** | **223 038** | 116 876 | `RXQ_RX` — **reçete başına 1 satır** |
| `anket_kalem.parquet` | 49 784 | 18 772 | `PAQIAF` — aktivite başına 1 satır |
| `diyet_kalem.parquet` | 25 458 | 12 832 | `DSQ1`/`DSQ2` — takviye başına 1 satır |

> **Kullanım kuralı:** kalem tabloları BMI'a birleştirmeden önce **SEQN düzeyinde özetlenmelidir** (ör. "metformin kullanıyor mu", "kaç ilaç"). Doğrudan `merge` edilirse çok kayıtlı kişiler örneklemde çoğalır.
> **Bu tuzak gerçekten yaşandı:** v1'de PAQIAF, `anket` tablosunda 1999–2006 döngülerinde **12 146 kişiyi ikilemişti**.

---

## 2. ÇEVRESEL MARUZİYET — projenin en büyük boşluğu doldu

Projenin [katman haritasında](../GUIDELINE.md) **L1 (maruziyet)** katmanı boştu. VA-04 gıda arzı kalemlerini test etmiş ve **hepsi null** çıkmıştı; başka hiçbir maruziyet sınıfı denenmemişti.

| Sınıf | Anahtar değişken | Geçerli n | Kapsam |
|---|---|---|---|
| **Ftalatlar** | `URXMHP`, `URXMZP`, `URXMEP` | 21 353 | **1999-2000 → 2017-2018** |
| Ftalat (yeni nesil) | `URXMHBP` | 5 737 | 2015-2016 → 2017-2018 |
| **BPA, triklosan** | `URXBPH`, `URXTRS` | 18 485 | 2005-2006 → 2017-2018 |
| **PFAS** | `LBXPFOA`, `LBXPFOS` | 8 357 | 2005-2006 → 2011-2012 |
| **Ağır metal (kan)** | `LBXBPB` (Pb), `LBXBCD` (Cd), `LBXTHG` (Hg) | **69–71 bin** | 2005-2006 → **2021-2023** |
| Kotinin | `LBXCOT` | 49 043 | 2005-2006 → 2021-2023 |
| **Tiroid bloke ediciler** | `URXNO3` (nitrat), `URXSCN` (tiyosiyanat), perklorat | 33 542 | 2005-2006 → 2017-Mar2020 |
| İyot (idrar) | `URXUIO` | 21 177 | 2005-2006 → 2017-Mar2020 |
| Selenyum, çinko | `LBXBSE`, `LBXSZN` | 45 323 / 7 284 | 2011-2012 → 2021-2023 |

> **Neden önemli:** ftalat serisi **1999'da başlıyor** — yani VA-02'nin kapsadığı tüm dönem. Obezojen hipotezleri bu projede hiç test edilmedi ve artık **kendi verimizle** test edilebilir.
> **⚠ Zorunlu düzeltme:** idrar biyobelirteçleri **idrar kreatininine (`URXUCR`) göre düzeltilmelidir**, yoksa seyreltme farkı sahte ilişki üretir. Ayrıca çoğu analit için **alt örneklem ağırlığı** ayrıdır (MEC ağırlığı değil) — dosya dokümantasyonundan alınmalı.

---

## 3. ENDOKRİN — H32 ve H35'in ihtiyacı

| Eksen | Değişken | n | Kapsam |
|---|---|---|---|
| **⚠ TİROİD** | `LBXTSH1`, `LBXT4F`, `LBXT3F`, `LBXTT4`, `LBXTT3`, `LBXTGN` | **10 600** | **2007-2008 → 2011-2012** |
| Seks hormonları | `LBXTST`, `LBXEST`, `LBXSHBG` | 28–31 bin | 2011-2012 → 2021-2023 |
| D vitamini | `LBXVIDMS` | 54 585 | 2007-2008 → 2021-2023 |
| **Ferritin** | `LBXFER` | **27 527** | 2005-2006 → 2021-2023 |
| Tam kan sayımı | `LBXWBCSI`, `LBXHGB`, `LBXPLTSI` | 77 355 | 2005-2006 → 2021-2023 |
| İdrar albumin/kreatinin | `URXUMA`, `URXUCR` | 76 382 | 2005-2006 → 2021-2023 |

> ### Tiroid neden kritik
> **[H32](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) (bazal metabolik hızın düşmesi)** projenin kör noktasıydı: Nature Metabolism 2023 (DLW, n=4 799) TEE'nin düştüğünü ama **aktivitenin arttığını** gösterdi — düşüş **bazalden**. H32'nin alt adayları (termonötralite, proton kaçağı, **tiroid ekseni**, sempatik ton) **hiçbiri aranmadı** (VA-20).
> Artık **sabit BMI'de TSH/sT4/sT3'ün 2007→2012 arasında kaydığı** test edilebilir. Pencere dar (4 döngü) ama [VA-03](VA03-RAPOR.md) metodolojisi doğrudan uygulanabilir.
> **Ferritin**, VA-17a'nın açtığı **[H35](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) (demir yükü)** adayının Z4 testini mümkün kılıyor.

---

## 4. VÜCUT — beklenmedik kazanç: **visseral / subkutan ayrımı**

| Ölçüm | Değişken | n | Kapsam |
|---|---|---|---|
| **Visseral yağ** | `DXXVFATM` (kütle), `DXXVFATV` (hacim), `DXXVFATA` (alan) | — | android bölge DXA |
| **Subkutan yağ** | `DXXSATM`, `DXXSATV`, `DXXSATA` | — | android bölge DXA |
| Android / gynoid | `DXXANFM`, `DXXGYFM`, **`DXXAGRAT`** (oran), `DXXAPFAT`, `DXXGPFAT` | — | 2011-2012 → 2017-2018 |
| **Femur/boyun KMY** | `DXXOFBMD`, `DXXNKBMD` | **22 438** | 2007-2008 → 2017-Mar2020 |
| Omurga KMY | `DXXOSBMD`, `DXXL1–L4BMD` | 17 002 | 2007-2008 → 2017-Mar2020 |
| **Trabeküler kemik skoru** | `DXXTBSM`, `DXXL1–L4TBS` | — | kemik **kalitesi** |
| **Karaciğer elastografi** | `LUXSMED` (sertlik), **`LUXCAPM` (CAP = steatoz)** | **22 345** | **2017-2018 → 2021-2023** |
| Kan basıncı | `BPXSY1`, `BPXDI1` | 48 508 | 1999-2000 → 2017-2018 |

> ### Üç yeni kapı
> 1. **Visseral vs subkutan ayrımı.** Proje şimdiye kadar BMI ve toplam DXA yağ yüzdesi kullandı. [VA-02](VA02-RAPOR.md)'nin "genişleme" bulgusu **hangi depoda** gerçekleşiyor? Ve öznenin [G09](../04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md) gözlemi (**"cilt altı, yüz, eller, ayaklar şiş"**) subkutan bir süreç tarif ediyor — artık ayrı ölçülebilir.
> 2. **KMY + trabeküler kemik skoru → [H33](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) gravitostat.** Yük taşıyan kemik, gravitostatın sensör organı. Yük ile KMY ilişkisi ve bunun BMI'dan bağımsızlığı test edilebilir.
> 3. **`LUXCAPM` doğrudan hepatik steatoz ölçümü.** Proje karaciğer yağını şimdiye kadar **ALT/GGT vekilleriyle** izledi ([VA-03](VA03-RAPOR.md)'te GGT −%10/10 yıl bulunmuştu). Artık gerçek ölçüm var — ama yalnızca 2017+ olduğu için **seküler karşılaştırma yapılamaz**, kesitsel ilişkiler için kullanılır.

---

## 5. İLAÇ — [VA-03](VA03-RAPOR.md)'ün en büyük açığı kapanabilir

`RXDDRUG` ilaç adını metin olarak taşıyor (geçerli 152 571). En sık: LISINOPRIL 3 789 · **METFORMIN 3 538** · ATORVASTATIN 3 193 · **LEVOTHYROXINE 2 964** · METOPROLOL 2 890 · SIMVASTATIN 2 864.

> **Neden kritik:** Projenin **en sağlam seküler bulgusu**, sabit BMI'de HbA1c'nin 1988→2016 arasında **+0.085 %/10 yıl** yükselmesi ([VA-05](VA03-RAPOR.md)). Bunun en bariz rakip açıklaması **diyabet ilacı kullanımının artması ve tanı eşiğinin düşmesi** — tedavi edilen kişiler havuzda kalırsa ortalama HbA1c değişir. Bu kontrol hiç yapılamamıştı (VA-03e).
> **Artık yapılabilir:** metformin/insülin/sülfonilüre kullananlar dışlanarak veya kovaryat olarak modele girilerek.
> **Bonus:** `LEVOTHYROXINE` ile tiroid analizinde tedavi edilenler ayıklanabilir.

---

## 6. ANKET — 1 239 değişken

| Konu | Değişken | n | Kapsam | Not |
|---|---|---|---|---|
| Aktivite | `PAQ605`, `PAD680` (oturma süresi) | 51–59 bin | 2007-2008 → 2021-2023 | |
| **Uyku** | `SLD010H` → **`SLD012`** | 26 055 / 24 787 | 2007-2014 / **2015-2023** | **⚠ ad değişti** |
| Sigara | `SMQ020` | 58 908 | 2001-2002 → 2021-2023 | |
| Alkol | `ALQ130` | 33 706 | 2001-2002 → 2021-2023 | |
| Diyabet | `DIQ010` | 94 573 | 2001-2002 → 2021-2023 | |
| Doktor "kilolu" dedi mi | `MCQ080` | 53 472 | 2001-2002 → 2017-Mar2020 | |
| **Osteoporoz/kırık** | `OSQ060` | 29 432 | 2001-2002 → 2017-Mar2020 | H33 |
| Kilo öyküsü | `WHD140` (en yüksek kilo) | 68 730 | 1999-2000 → 2017-Mar2020 | |
| **Kilo döngüsü** | `WHQ225` | **22 683** | 2015-2016 → 2017-Mar2020 | VA-06 daha azını kullanmıştı |
| Depresyon | `DPQ020` (PHQ-9) | 45 453 | 2007-2008 → 2021-2023 | |
| Gıda güvencesizliği | `FSDAD` | 83 688 | 2007-2008 → 2021-2023 | |

---

## 7. DIŞ KAYNAKLAR (`veri/dis/`)

| Dosya | İçerik |
|---|---|
| **`ers_besin_ogesi__Totals.csv`** | **USDA ERS kişi başı besin öğesi arzı 1909–2010, 27 besin (niasin dahil)** → [VA-17a](VA17-RAPOR.md) |
| `ers_besin_ogesi__Foodgroups.csv` | Besin öğelerinin gıda grubuna göre dağılımı |
| `ers_tahil__*.csv` (14 sayfa) | Tahıl arzı: buğday unu, durum, çavdar, pirinç, mısır, yulaf, arpa + toplam |
| `ers_kalori__*.csv` (10 sayfa) | Kayıp düzeltmeli kalori arzı, gıda grubuna göre |
| `ncdrisc_ulke.parquet` | **NCD-RisC Nature 2026** yaşa standardize ülke × yıl × cinsiyet BMI + prevalans |
| `ncdrisc_yas_kadin/erkek.parquet` | **135 000 satır** — yaşa ÖZGÜ ülke serileri → VA-02d (yaş standardizasyonu) |
| `ncdrisc_bolge.parquet` | Bölge toplamları |
| `brfss_obezite.parquet` | 110 880 × 33 — eyalet düzeyi obezite/aktivite/beslenme, 2011+ |
| `brfss_prev.parquet` | 500 000 × 27 — BRFSS prevalans |
| `owid_obezite.parquet`, `owid_kalori.parquet` | Ülke × yıl |
| `who_bmi30_ham.parquet`, `who_bmi_ort_ham.parquet` | WHO GHO ham kayıtları (28 350 / 115 404) |

> **⚠ BRFSS ham yıllık dosyaları (1984+) HTTP 403 veriyor.** [VA-01](../02_LITERATUR/veri-aciklari.md)'in 1980–88 boşluğu bu yolla **kapanmadı**. Socrata üzerinden gelen seri **2011'de başlıyor**.

## 7b. İKİNCİ TUR DIŞ KAYNAKLAR (`veri/dis2/`, `veri/nhis/`)

| Dosya | İçerik | Ne işe yarar |
|---|---|---|
| **`fdc_sr_legacy__food_nutrient.parquet`** | **644 125 × 11** — 7 793 gıda × besin öğesi | **VA-17d:** hangi gıdalar niasin taşıyor? Artan niasinin kaynağı |
| `fdc_foundation__food_nutrient.parquet` | 149 615 × 11, 68 875 gıda | Güncel bileşim |
| `fdc_*__nutrient.parquet` | 474 besin öğesi tanımı | Niasin nutrient_id eşlemesi |
| **`gtex_ifade.parquet`** | **1 080 satır** — 20 mekanizma geni × 54 doku, medyan TPM | **[VA-25](VA25-RAPOR.md):** adaylar insanda iddia edilen dokuda ifade ediliyor mu? |
| **`off_katki_ulke.parquet`** + `off_katki_oran.parquet` | **20 katkı maddesi × 6 ülke** ürün sayısı ve 1000 ürün başına oran | Katkı maddesi maruziyetinde ülke gradyanı (Z3) |
| `who_gosterge_listesi.parquet` | **3 099 WHO göstergesi**, 67'si obezite/BMI/diyabet | Hangi ekolojik testler mümkün |
| `oecd_vucut_agirligi.parquet` | 6 970 × 13 | OECD ülke karşılaştırması |
| `eurostat_bmi.json` | EHIS BMI dağılımı | Avrupa |
| **`veri/nhis/<yıl>/*.DAT`** | **NHIS 1976–2018 seçilmiş dosyalar** | **VA-01 köprüsü (öz-bildirim)** |

### ⚠ Open Food Facts'in ne olduğu ve ne OLMADIĞI

`off_katki_oran.parquet`, ülkedeki **1 000 ürün başına** o katkıyı içeren ürün sayısını verir:

| Katkı | ABD | Fransa | Almanya | İspanya | Türkiye |
|---|---|---|---|---|---|
| **Polisorbat 80** | **5.8** | 0.1 | 0.1 | 0.1 | 0.2 |
| **Tartrazin** | **24.5** | 1.0 | 0.4 | 0.8 | 0.4 |
| **Titanyum dioksit** | **9.4** | 1.1 | 0.6 | 0.7 | 1.0 |
| **CMC** | **13.5** | 2.0 | 1.8 | 2.0 | 3.1 |
| Sodyum benzoat | 17.4 | 2.0 | 2.5 | 2.0 | 8.7 |
| Sukraloz | 12.6 | 3.9 | — | 5.2 | 1.5 |

> **⚠⚠ Bu bir TÜKETİM ölçüsü DEĞİLDİR.** Ürün **çeşitliliği** ölçüsüdür ve üç ciddi yanlılık taşır:
> 1. **OFF gönüllü katkıyla dolar** — ülkeler arası kapsam ve etiket tamlığı farklı (Fransa 1.27 M ürün, Türkiye 11 bin).
> 2. **Raf payı ≠ tüketim payı.** Bir katkıyı içeren ürün sayısı, o katkının ne kadar yendiğini söylemez.
> 3. **Düzenleme farkları** kısmen zaten biliniyor (TiO₂ AB'de 2022'de yasaklandı) — yani gradyanın bir kısmı tautolojik.
>
> **Kullanılabilir tek şey:** kaba bir **sıralama** sinyali ve hipotez üretimi. Z3 (coğrafi gradyan) testi için **yeterli kanıt değildir**; yalnızca hangi katkının peşine düşüleceğini seçmeye yarar.
> **Yine de dikkat çekici:** [Tur 13](../01_SORULAR/tur-13-pfk-hipotalamus-mmp-interstisyel.md)'ün emülgatör ipi (**CMC**, Chassaing RCT) ve **polisorbat 80** ABD'de sırasıyla ~7× ve ~58× daha yaygın görünüyor.

---

## 8. BU VERİNİN AÇTIĞI ANALİZLER (hiçbiri yapılmadı)

| ID | Analiz | Neden şimdi mümkün |
|---|---|---|
| **VA-03e** | **HbA1c seküler bulgusunun ilaç kontrolü** | `ilac` tablosu — projenin en sağlam bulgusunun en büyük açığı |
| **VA-20a** | **Sabit BMI'de tiroid ekseni kaydı mı (2007–2012)** | `LBXTSH1`, `LBXT4F` — H32 hiç test edilmedi |
| **VA-17g** | **Ferritin × BMI doz-yanıt** | `LBXFER` — H35 (demir) |
| **VA-21** | **Obezojen taraması:** ftalat/BPA/PFAS/metal × BMI, kreatinin düzeltmeli | `cevresel` — L1 katmanı ilk kez |
| **VA-22** | **Visseral vs subkutan:** genişleme hangi depoda? | `DXXVFATM` / `DXXSATM` |
| **VA-23** | **KMY × vücut yükü** — gravitostat sensör katmanı | `DXXNKBMD`, `DXXTBSM` — H33 |
| **VA-24** | **CAP (steatoz) × BMI × diyet** kesitsel | `LUXCAPM` |
| **VA-02d** | **Yaşa özgü küresel genişleme** | `ncdrisc_yas_*` — 135 000 satır |
| **VA-17d** | Niasin kaynağı ayrıştırması | `DR1IFF` **henüz çekilmedi** (döngü başına çok büyük) |

---

## 9. BİLİNEN SINIRLAMALAR

1. **Alt örneklem ağırlıkları eklenmedi.** Çevresel analitlerin çoğu 1/3 alt örneklemde ölçülür ve **kendi ağırlığını** taşır (`WTSA2YR` vb.). MEC ağırlığı kullanmak **yanlış varyans ve yanlı tahmin** verir. Her analiz kendi ağırlığını dosya dokümantasyonundan almalıdır.
2. **İdrar biyobelirteçleri kreatinine göre düzeltilmelidir** (`URXUCR`).
3. **Değişken adları döngüler arası kayıyor** (uyku `SLD010H`→`SLD012` doğrulandı). Katalogdaki `ilk_dongu`/`son_dongu` sütunları bunu yakalamak için var — bir değişken beklenenden erken bitiyorsa **yeni adı aranmalıdır**.
4. **`ilac` tablosu SEQN'de tekil değil** (§1).
5. **`KANONIK_SERI` bayrağı alan tablolarında YOK** — çekirdek tablodan taşınmalı ([VA-02f](VA02-RAPOR.md)).
6. `DR1IFF` (bireysel besin) ve `DSQIDS` (tek tek takviyeler) **çekilmedi**.
