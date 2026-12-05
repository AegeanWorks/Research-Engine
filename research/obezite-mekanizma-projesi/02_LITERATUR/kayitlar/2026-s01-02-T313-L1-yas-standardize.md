# ÇALIŞMA KAYDI — S01.2 T313 L1 TEK-DİZE TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metin düzeyinden alındı, abstract'tan taşınan her sayı kaynağıyla işaretlendi. Tam-metinsizlerden sayı UYDURULMADI; Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.2 turu T313 — TEK arama-dizesi taraması (L1): yaş-standardize şiddetli-obezite NHANES zaman-trendi
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.2, T313
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (Lin-2026 PMC13071533 tam-metin XML okundu; diğer 3 aday abstract/core-düzeyi → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır (Lin-2026 Fig S1/S3 supplementine bakılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T313-L1

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama)
- **İlgili hipotez kartı/kartları:** S01.2 şiddetli-obezite kuyruk-ayrışması, T313 yaş-standardize öngörüleri + kompozisyon-artefaktı sorusu (ham-trend vs yaş-standardize karşılaştırması; kart no bu dosyada verilmedi)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu **4** (hitCount=4, pageSize=100 → 4/4 tek dilimde çekildi) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** TEK arama-dizesi, aynen:
  - `TITLE_ABS:(severe obesity) AND TITLE_ABS:(age-standardized OR age-adjusted) AND TITLE_ABS:(trend NHANES)` + filtre `PUB_YEAR:[2000 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'u al; (2) yaş-standardize şiddetli-obezite zaman-trend Fig'i taşıyanları Fig-düzeyinde öne çıkar (yön + eğim + dönem); (3) ham-trendle KARŞILAŞTIRANLARI özellikle işaretle (kompozisyon-artefaktı sorusuna doğrudan yanıt); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=100`, `format=json`; sıralama S01.2 relevans sırası (manuel rank: yaş-standardize şiddetli-trend Fig'i > ham-vs-standardize karşılaştırmalı trend > yaş-standardize şiddetli-prevalans > konu-dışı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz (bu taramanın sorusu yaş-standardizasyondur; aday-Fig'lerde aranır)

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrı (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| L1 tek-dize | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(severe%20obesity)%20AND%20TITLE_ABS:(age-standardized%20OR%20age-adjusted)%20AND%20TITLE_ABS:(trend%20NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core` <br> Sorgu: `TITLE_ABS:(severe obesity) AND TITLE_ABS:(age-standardized OR age-adjusted) AND TITLE_ABS:(trend NHANES)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **4** (4/4 tek dilim) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Lin-2026 Fig-seviyesi sayılar aşağıda (V3); diğer adaylardan Fig-sayısı ALINMADI (Fig-borcu, V6).

### V2. Aday eleme (4 → S01.2-relevanlar; başlık/özet-düzeyi, relevans sırasıyla)

| # | PMID / PMCID | Yıl / dergi | Tip | S01.2 hükmü (başlık/özet-düzeyi) |
|---|---|---|---|---|
| A1 ★ | 41969106 / PMC13071533 | 2026 / J Clin Hypertens 28(4):e70252 (Lin vd.) | Birincil araştırma (NHANES 2001–2023, n=28.666 hipertansif erişkin 20+; tam-metin XML okundu) | Yaş-standardize şiddetli (Grade-III santral-obezite) trend Fig'i VAR (Fig 1/2/4 + Tablo 2/3) → **yaş-standardize kuyruk-trendine doğrudan malzeme; ham-vs-standardize KARŞILAŞTIRMASI YOK** |
| A2 ★ | 20233157 | 2011 / Int J Pediatr Obes 6(1):12-20 (Wang vd.) | Birincil araştırma (NHANES II 1976-80 n=7.201 + NHANES III 1988-94 n=10.600 + NHANES 1999-2006 n=15.980, çocuk 2–19; abstract-düzeyi, tam-metin kapalı) | Yaş-standardize şiddetli-obezite trendi VAR (metin-düzeyi: %1.1/%1.3 → %2.9/%3.1 → %5.1/%4.7) → **çocuk-kuyruk yaş-standardize malzemesi (Fig-borcu)** |
| A3 | 29483202 / PMC6109602 | 2018 / Pediatrics 141(3):e20173459 (Skinner vd.) | Birincil araştırma (NHANES 1999–2016 çocuk 2–19; abstract/core-düzeyi; fullTextXML 500 verdi) | Şiddetli-obezite pozitif lineer trend (metin-düzeyi) ama yaş-standardize ibaresi abstract'ta YOK → **yaş-standardize belirsiz; Fig-borcu** |
| A4 | 26663021 / PMC4805455 | 2016 / Hepatology 63(4):1170-1183 (Unalp-Arida vd.) | Birincil araştırma (NHANES 1988-94 n=14.527 + 23-yıllık mortalite takibi; abstract/core-düzeyi) | Şiddetli = şiddetli hepatik steatoz (USG), şiddetli-obezite DEĞİL; age-adjusted HR mortalite-sonlanımlı → **konu-dışı (jeton-OR gürültüsü); S01.2 Fig-borcu DIŞI** |

- **Konu-dışı gürültü (kural gereği kayıt açılmadı, sayı YOK):** A4 bu TEK-dizede `TITLE_ABS:(severe obesity)` + `TITLE_ABS:(age-standardized OR age-adjusted)` + `TITLE_ABS:(trend NHANES)` jeton-OR eşleşmesiyle yakalanmıştır (severe=steatoz, age-adjusted=mortalite-HR, trend=mortalite-trend); şiddetli-obezite prevalans-trendi taşımaz. Bu kayıt S01.2 Fig-borcu DIŞIDIR.
- **Duyarlılık tavanı:** klasik NHANES şiddetli-obezite trend makaleleri (başlık/özette "age-standardized/age-adjusted" tamlaması geçmeyenler, örn. Ogden/Flegal/Hales/Stierman serisi + Kranjac-2023 IC/CR ayrıştırması) bu TEK dizeye takılmaz; hitCount=4 "literatürde bu kadar var" kanıtı DEĞİLDİR.

### V3. Fig-seviyesi mini-ekstraksiyon — A1 Lin 2026 (PMID 41969106, PMC13071533; tam-metin XML)

- **Tanımlar (Metot §2.3, aynen):** santral-obezite = bel-çevresi erkek ≥102 cm / kadın ≥88 cm; Grade I (erkek 102–110 / kadın 88–95), Grade II (erkek 110–120 / kadın 95–105), Grade III (erkek ≥120 / kadın ≥105 cm). Not: BMI-şiddetli-obezite (BMI≥40) DEĞİL; bel-çevresi şiddet-kademesi.
- **Tasarım (Metot §2.5, aynen):** NHANES 2001–2023, 6 dönem (2001-04, 2005-08, 2009-12, 2013-16, 2017-20, 2021-23 birleştirilmiş); n=28.666 hipertansif erişkin 20+; tüm prevalanslar yaş-standardize (20–44 %27.9 / 45–64 %43.4 / 65–74 %16.8 / 75+ %12.0 ağırlığı); Joinpoint + yıllık yüzde değişim (APC); Tablo 2 yaş-düzeltilmiş OR (2001-04 referans).
- **n:** 28.666 (erkek %52.17 / kadın %47.83; ortalama yaş 54.3).
- **Genel santral-obezite trendi (yaş-standardize, §3.2/§4 + abstract, Fig 1):**
  - 59.2% (2001-04) → 69.7% (2021-23), p<0.001, APC=3.64.
  - Kadın 72.2% → 80.5%; erkek 49.2% → 61.3% (her iki cinsiyette artış anlamlı).
- **Şiddetli (Grade III) trendi (yaş-standardize, abstract + §3.3 + Tablo 2):**
  - Genel: 20.1% (2001-04) → 30.9% (2021-23), p<0.001.
  - Tablo 2 yaş-düzeltilmiş OR (genel Grade III, 2001-04 ref): 2005-08 1.28 (1.11-1.48) / 2009-12 1.36 (1.18-1.58) / 2013-16 1.59 (1.37-1.84) / 2017-20 1.78 (1.52-2.09) / 2021-23 1.73 (1.48-2.01), p<0.001, APC=9.55.
  - Erkek Grade III: 10.3% (2001-04) → 22.6% (2017-20) → 21.3% (2021-23), p=0.022.
  - Kadın Grade III: 33.0% (2001-04) → 43.7% (2021-23), p<0.001.
  - Grade I genel p=0.076 (ns), Grade II genel p=0.497 (ns) → artış Grade III'e özgü (yazarın §4 "Grade I/II stabil, Grade III sürüklüyor" gözlemi; Tablo 2 OR'ları Grade I/II ~1.0 bandında).
- **Yaş-katkı ayrıştırması (§3.4 + Tablo 3, Fig 3):**
  - 20–44: 50.5% → 66.1% (+15.6 puan), toplam artışa katkı %46.5.
  - 45–64: 65.8% → 74.0% (+8.2 puan), katkı %38.0.
  - 65–74: 73.1% → 74.5% (+1.4 puan), katkı %2.5.
  - 75+: 64.4% → 74.6% (+10.2 puan), katkı %13.0.
- **Ham-vs-yaş-standardize karşılaştırması:** YOK. Metot "tüm prevalanslar standardize edildi" der; ham (crude) eğri Fig/Tab'da VERİLMEDİ; kompozisyon-artefaktı (yaş-kompozisyonu değişiminin eğriye payı) bu dosyada TEST EDİLEMEDİ.
- **Dağılım ölçüsü:** ağırlıklı % ± SE (Tablo 1 sürekli değişkenler); Tablo 2 OR (%95 CI); Fig 1-4 SE barlı (Fig başlıklarında "SE, standard error").
- **Kaynak:** tam-metin XML (`PMC13071533/fullTextXML`), Sonuç §3 + Tablo 2/3 + Tartışma §4.

### V4. Metin-düzeyi kritik sayılar (abstract-düzeyi; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

| Aday | Sonlanım (abstract aynen) | Mutlak fark | % fark / yön | Kaynak |
|---|---|---|---|---|
| A2 Wang-2011 (çocuk) | Yaş-standardize şiddetli-obezite prevalansı: erkek %1.1 (NHANES II) → %2.9 (NHANES III) → %5.1 (NHANES 1999-2006); kız %1.3 → %3.1 → %4.7 (p-trend<0.001); tanım BMI>35 veya yaş-cinsiyet 95. persentilin %120'si | erkek +4.0 puan; kız +3.4 puan | YUKARI (3 kattan fazla) | Abstract (Results) |
| A2 alt-grup | En yüksek şiddetli-prevalans (güncel dilim): Hispanik erkek 6–11 yaş %9.0 (%95 CI 6.4-11.5); siyah kız 12–19 yaş %12.6 (%95 CI 10.6-14.6) | — | disparite sinyali | Abstract |
| A2 şiddet-mesafesi | Obez gençler obezite-standardının +9.7 kg (%95 CI 9.2-10.2) üstünde; şiddetli-obez gençler +21.3 kg (%95 CI 20.5-22.3) üstünde | — | kuyruk-derinliği | Abstract |
| A3 Skinner-2018 (çocuk) | 1999–2016 tüm overweight/obezite tanımlarında pozitif lineer trend (en belirgin adolesan); hiçbir yaşta düşüş kanıtı YOK; 2–5 yaş şiddetli-obezitede 2013-14 sonrası anlamlı artış | yön: YUKARI | çocuk-kuyruk sürüyor | Abstract |
| A4 Unalp-2016 (konu-dışı) | Şiddetli HS: yaş-düzeltilmiş karaciğer-mortalite HR 3.92 (%95 CI 1.49-10.27), p-trend 0.011; çok-değişkenli HR 2.68 (%95 CI 1.02-7.03), p-trend 0.072; n=14.527; kümülatif mortalite %36.2 (KV %16.3 / kanser %10.8 / diyabet %5.4 / karaciğer %1.1) | — | mortalite-sonlanımlı, prevalans-trend DEĞİL | Abstract |

- **Dağılım ölçüsü:** bu tabloda Fig/Tab-dağılım YOK (abstract-düzeyi; kural gereği boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** bu dosyada açılmadı (Fig-borcu; A2'nin baz %1.1/%1.3 V4'te verildi, tam Tablo borcu duruyor)
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** A1: 2001→2023 (6 dönem, Fig 1-4); A2: 1976-80→1988-94→1999-2006 (3 dönem); A3: 1999→2016 (2-yıllık döngüler); A4: 1988-94 baz + 23-yıllık takip (trend = mortalite-trend)
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; A1 APC/OR'ları V3'te verildi, bu tabloya taşınmadı)
- **Dropout / kayıp veri:** — (Fig-borcu; kesitsel anket ağırlıklı, attrisyon bu dosyada açılmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A2-A3'ün yaş-standardize trend-Fig sayıları YOK (Fig-borcu, V6).

### V5. KARŞILAŞTIRMA işareti (yaş-standardize vs ham-trend sorusu) ★

- ★ **A1 (Fig-düzeyi, NEGATİF bulgu):** TÜM prevalanslar yaş-standardize verildi; ham (crude) eğri Fig/Tab'da YOK → kompozisyon-artefaktı (yaşlanan örneklemin şişirdiği ham-trend payı) bu kayıtla TEST EDİLEMEZ. Artefakt sorusuna doğrudan yanıt VERMEZ; ama standardize-eğrinin DIK yükselişi (genel +10.5 puan, Grade III +10.8 puan, Grade III APC 9.55 vs genel APC 3.64) standardize-dünyada kuyruk-sürüşünün ALT SINIRIDIR (ham-eğri bilinmeden artefakt yönü hükme bağlanamaz).
- ★ **A1 iç-karşılaştırma (Fig-düzeyi, dolaylı):** aynı standardize-iskelette Grade I/II ns (p=0.076 / p=0.497) vs Grade III p<0.001 → kuyruk-ayrışması standardizasyon-İÇİNDE görülür; ham-vs-standardize karşılaştırması DEĞİL, şiddet-kademesi karşılaştırmasıdır.
- ★ **A1 yaş-katkı ayrıştırması (Fig-düzeyi, dolaylı):** 20–44 yaş +%15.6 puan artışla toplam artışın %46.5'ini verir (Tablo 3) → genç-katkı standardize-eğrinin SÜRÜKLEYİCİSİDİR; ama bu dekompozisyon yaş-kompozisyon sabitlemesi DEĞİL, yaş-tabakalı artış-paylaşımıdır (ham-vs-standardize testi yerine geçmez).
- **A2 (metin-düzeyi, Fig-borcu):** yalnızca yaş-standardize eğri verildi; ham-eğri YOK → artefakt testi YOK.
- **A3 (metin-düzeyi, Fig-borcu):** yaş-standardize ibaresi abstract'ta YOK (2-yıllık döngü Wald + OLS lineer-trend; yaş-tabakalı mı standardize mi belirsiz) → artefakt testi YOK.
- **A4:** mortalite-HR'da yaş-düzeltilmiş (3.92) vs çok-değişkenli (2.68) iki HR verir ama sonlanım karaciğer-mortalitesidir, obezite-prevalans trendi DEĞİLDİR → artefakt sorusuna malzeme DEĞİL.
- **Tohum-üstü not:** ham-trendle KARŞILAŞTIRAN (aynı Fig'de crude + age-standardized eğri) bir kayıt bu 4'lük dilimde başlık/özet-düzeyinde BULUNAMADI (dilim-kısıtı, yokluk kanıtı değil).

### V6. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- A2 (PMID 20233157): dönem-trend Fig/Tab'ı (yaş-standardize %1.1/%1.3→%5.1/%4.7 eğrileri + cinsiyet × yaş × ırk panelleri; Hispanik-erkek %9.0 / siyah-kız %12.6 CI'ları; +9.7 kg / +21.3 kg şiddet-mesafesi Tablosu) — HANGİ Fig no, eğri değerleri, SE → Stage-3'e borç (bu dosyaya sayı YAZILMADI; kapalı erişim).
- A3 (PMID 29483202): yaş-tabakalı obezite/şiddetli-obezite trend Fig'leri + 2–5 yaş 2013-14 sonrası artış eğrisi + lineer-trend p'leri (fullTextXML 500 verdi; Fig no doğrulanmadı) → borç.
- A1 ek-borç: Fig S1 (katılımcı-akış) + Fig S3 (ırk × Grade-III eğrileri: Meksikalı-Amerikalı %18.7→%32.6 / siyah %25.9→%34.9 / beyaz %20.1→%33.3 / diğer %12.0→%20.4 metin-düzeyi, Fig no borcu) + Fig 1/2 ham-değer SE barları → Stage-3'e borç (supplement okunmadı).
- A4: S01.2 Fig-borcu DIŞI (konu-dışı; Fig-borcu açılmadı).
- Tohum-üstü not: BMI≥40 şiddetli-obezitenin yaş-standardize NHANES trendini ham-trendle aynı Fig'de veren bir kayıt bu TEK-dize diliminde BULUNAMADI — A1 bel-çevresi Grade-III ile en yakın vekildir (BMI-kuyruk değil, hipertansif-alt-grup, santral-obezite).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V1) TEK dize 4 vuruş verir; 4/4 tek dilimde çekildi (2026-11-04). S01.2-relevan çekirdek A1–A3'tür; A4 jeton-OR gürültüsüdür.
  - (V3) Fig-düzeyinde kanıt (A1, hipertansif erişkin, yaş-standardize): 2001-04→2021-23 genel santral-obezite %59.2→%69.7 YUKARI; şiddetli (Grade III) %20.1→%30.9 YUKARI ve DAHA DİK (Grade III APC 9.55 vs genel APC 3.64; Grade III OR 1.73 [1.48-2.01] vs Grade I/II ~1.0 ns). Kadında Grade III %33.0→%43.7, erkekte %10.3→%21.3 (geç-dönem hafif geri-çekilme %22.6→%21.3 ile).
  - (V3) Yaş-katkı (A1 Tablo 3): 20–44 yaş +%15.6 puanla toplam artışın %46.5'ini sürükler (2001'de 45–64 düzeyi %65.8'e 2023'te genç-düzey %66.1 yetişir).
  - (V4) Metin-düzeyinde kanıt (A2, çocuk, yaş-standardize): erkek %1.1→%5.1 / kız %1.3→%4.7 YUKARI (3 kattan fazla, p-trend<0.001).
  - (V5) Ham-vs-standardize KARŞILAŞTIRMASI bu dilimde YOK (A1 dahil tüm eğriler standardize-iskelette; A1'de ham-eğri verilmedi) → kompozisyon-artefaktı sorusu bu TEK-dizeyle YANITLANAMADI.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=4 "yaş-standardize şiddetli-trend literatürü 4 çalışmadır" DEMEK DEĞİLDİR (duyarlılık tavanı; V2).
  - A1'in Grade-III dikliği BMI≥40 şiddetli-obezite DEMEK DEĞİLDİR (bel-çevresi Grade-III: erkek ≥120 / kadın ≥105 cm; hipertansif-alt-grup; genel-popülasyon BMI-kuyruğuna genellenemez).
  - A1'in 20–44 katkısı (%46.5) NEDENSEL genç-mekanizma DEMEK DEĞİLDİR (katkı-dekompozisyon muhasebesi; ağırlıklı prevalans × popülasyon-paylaşımı).
  - A4'ün yaş-düzeltilmiş HR'ı (3.92) obezite-trend kanıtı DEMEK DEĞİLDİR (sonlanım karaciğer-mortalitesi, maruziyet steatoz).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. A1–A3'ün tamamı GÖZLEMSEL prevalans-trend çalışmasıdır (müdahale yok).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** A1 ABD hipertansif-temsilî örneklemde ÖLÇÜLMÜŞ bel-çevresi (dış geçerlik hipertansif-alt-grup için güçlü, genel-popülasyon için DOLAYLI); A2-A3 çocuk-kuyruk erişkin-soruya DOLAYLI; nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik trend verisi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - A1 (Lin 2026, abstract + §4/§5): "2001→2023 hipertansif erişkinlerde santral-obezite, özellikle şiddetli (Grade III) form, steadily arttı; genç erişkinler en çok katkıyı verdi (20–44 %46.5); hedefli müdahale gerekli."
  - A2 (Wang 2011, Conclusions): "ABD gençlerinde şiddetli-obezite prevalansı artıyor, özellikle Hispanik erkekler ve siyah kızlarda; erişkin morbid-obezite ve morbiditeler üzerinde derin etki beklenir."
  - A3 (Skinner 2018, Conclusions): "Önceki stabilizasyon/azalış raporlarına rağmen hiçbir yaşta düşüş kanıtı yok; 2–5 yaş şiddetli-obezitede 2013-14 sonrası anlamlı artış."
  - A4 (Unalp 2016, Conclusions): "Şiddetli HS ve enzim-yükselmesi karaciğer-mortalitesini öngörür; diğer neden-mortalitelerle bağımsız ilişki yok (GGT hariç)."
  - A2–A4 yazar-iddiaası detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
- **Veriyle uyumlu mu:** A1 için kısmen-uyumlu (Fig/Tablo sayıları iddia yönüyle aynı yönde; bağımsız doğrulama YOK; BMI-kuyruk genellemesi iddia-dışı) · **Fark nerede:** A2–A4 için Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; Europe PMC jeton-OR eşleşmesi A4 gibi şiddetli-obezite taşımayanı da vurur (V2). Tam-metinde "age-standardized" geçen ama başlık/özete yazmayan klasik BMI≥40 trend kayıtları KAÇAR (duyarlılık tavanı; örn. T305 dilimindeki Kranjac-2023 bu dizeyle yakalanmadı).
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04); tekrar-taranabilirlik için tam sorgu V1'de aynen korundu.
  - A1 hipertansif-alt-grup + santral-obezite tanımıdır (BMI≥40 değil); S01.2'nin BMI-kuyruk sorusuna VEKİL malzemedir, birincil-kanıt statüsünde girmez. Hipertansiyon eşiği SBP≥130/DBP≥80 (ACC/AHA) + öz-bildirim + ilaç; eşik-seçimi prevalans-paydasını şişirir.
  - A1'de ham-eğri YOK → yaş-kompozisyon değişiminin eğriye payı bilinmiyor; standardize-diklik ham-dünyada daha dik veya daha yatık olabilir (yön bilinmiyor).
  - A2'nin veri-penceresi 1976→2006'dır (yayın 2011 filtre-içi, veri-penceresi filtre-dışı dönemleri içerir); bugünkü kuyruk-eğimine doğrudan genellenemez. A3'te yaş-standardizasyon belirsizdir (yöntem-Fig borcu).
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — A1 dışı adaylarda bu dosyada açılmadı; Fig-borcu; A1'de Joinpoint APC'leri model-bağımlıdır, Tablo 2 OR'ları yaş-düzeltilmelidir, ham-OR ile karıştırılmamalı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A1: Çin NSFC 82370351/82170355 (çıkar-yok beyanı); A2–A4: çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **kısmen** (A1 hipertansif-erişkin Grade-III YUKARI + A2 çocuk-kuyruk YUKARI aynı yönü verir; ama TANIMLAR FARKLI: bel-çevresi Grade-III vs BMI>35/%120-persentil vs tanımsız-şiddetli → etki-büyüklüğü tekrarı YOK) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, T313 artefakt hattı): A1 Fig 1/2 ham-değer SE barları + Tablo 2 yaş-düzeltilmiş OR'ların ham-karşılıkları (yazar-verisetiyle hesaplanacak; bu dosyada YOK) + Fig S3 ırk × Grade-III eğrileri (Meksikalı-Amerikalı %18.7→%32.6 / siyah %25.9→%34.9 / beyaz %20.1→%33.3 metin-düzeyi, Fig no borcu).
  - Öncelik-2 (BMI-kuyruk köprüsü): A2 kapalı-erisim Fig/Tab (yaş-standardize %1.1/%1.3→%5.1/%4.7 eğrileri; +9.7 kg / +21.3 kg Tablosu); A3 trend Fig'leri (yaş-standardize mi değil mi yöntem-doğrulamasıyla).
  - Öncelik-3 (duyarlılık-tavanı): T305-A1 (Kranjac-2023 IC/CR) + NCHS E-Stat/DB-508 eğrilerinin bu dizeye takılmayan yaş-düzeltilmiş şiddetli-serileriyle çapraz-doğrulama.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) BMI≥40 şiddetli-obezitenin AYNI Fig'de ham + yaş-standardize eğriyle verildiği bir kayıt bu TEK-dize dilimiyle bulunamadı — kompozisyon-artefaktı testi Stage-3'e (A1 ham-eğri türetimi + NCHS E-Stat çapraz-doğrulama + T305-Kranjac köprüsü) devredildi.

(End of file — T313-L1, 2026-11-04, hitCount=4)
