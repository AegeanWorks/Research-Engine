# ÇALIŞMA KAYDI — S01.2 T305 L1 TEK-DİZE TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metin düzeyinden alındı, abstract'tan taşınan her sayı kaynağıyla işaretlendi. Tam-metinsizlerden sayı UYDURULMADI; Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.2 turu T305 — TEK arama-dizesi taraması (L1): şiddetli-obezite (BMI≥40) NHANES zaman-trendi / prevalansı
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.2, T305
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (Heliyon-2023 tam-metin XML okundu; NCHS raporları + diğer adaylar abstract/core-düzeyi → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T305-L1

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama)
- **İlgili hipotez kartı/kartları:** S01.2 şiddetli-obezite kuyruk-ayrışması, T305 K13 öngörüleri (kart no bu dosyada verilmedi)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu **80** (hitCount=80, pageSize=100 → 80/80 tek dilimde çekildi) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** TEK arama-dizesi, aynen:
  - `TITLE_ABS:(severe obesity) AND TITLE_ABS:(trend OR prevalence) AND TITLE_ABS:(NHANES)` + filtre `PUB_YEAR:[2000 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'u al; (2) şiddetli-obezite (BMI≥40) zaman-trendi Fig'i taşıyanları Fig-düzeyinde öne çıkar (yön + eğim + dönem); (3) ortalama-obezite trendleriyle KARŞILAŞTIRMA yapanları ayrıca işaretle (plato-vs-kuyruk sorusu); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=100`, `format=json`; sıralama S01.2 relevans sırası (manuel rank: şiddetli-trend Fig'i > karşılaştırmalı trend > şiddetli-prevalans > çocuk-prevalans > konu-dışı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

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
| L1 tek-dize | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(severe%20obesity)%20AND%20TITLE_ABS:(trend%20OR%20prevalence)%20AND%20TITLE_ABS:(NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core` <br> Sorgu: `TITLE_ABS:(severe obesity) AND TITLE_ABS:(trend OR prevalence) AND TITLE_ABS:(NHANES)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **80** (80/80 tek dilim) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Heliyon-2023 Fig 3/7 sayıları aşağıda (V3); diğer adaylardan Fig-sayısı ALINMADI (Fig-borcu, V6).

### V2. Aday eleme (80 → S01.2-relevanlar; başlık/özet-düzeyi, relevans sırasıyla)

| # | PMID | Yıl / dergi | Tip | S01.2 hükmü (başlık/özet-düzeyi) |
|---|---|---|---|---|
| A1 ★ | 37251838 / PMC10213181 | 2023 / Heliyon 9(5):e16210 | Birincil araştırma (NHANES 1971–2020, n=76.360 erişkin 20+; tam-metin XML okundu) | Şiddetli-obezite trend Fig'i VAR (Fig 3) + ortalama-obezite KARŞILAŞTIRMASI VAR (Fig 2 + Fig 7 IC/CR) → **plato-vs-kuyruk doğrudan malzeme** |
| A2 ★ | 39808758 | 2024 / NCHS Data Brief 508 (Emmerich vd.) | NCHS teknik raporu (NHANES Ağu2021–Ağu2023 + 10-yıllık trend 2013-14→Ağu2021-23; abstract-düzeyi) | 10-yıllık pencerede obezite DEĞİŞMEDİ (ns) + şiddetli-obezite ARTTI (%7.7→%9.7) → **plato-vs-kuyruk doğrudan malzeme (Fig-borcu: trend-Fig no doğrulanmadı)** |
| A3 ★ | 41779887 | 2024 / NCHS Health E-Stat (Fryar vd., erişkin 20+) | NCHS teknik raporu (NHANES 1960-62→Ağu2021–Ağu2023; abstract-düzeyi, tam-metin ücretsiz: NBK621182) | Uzun-dönem şiddetli-vs-ortalama trend Fig'leri taşır (başlık/özetten): Ağu2021-23 obezite %40.3 (şiddetli %9.7 dahil) + aşırı kilolu %31.7 → **karşılaştırmalı Fig-borcu** |
| A4 | 41779889 | 2024 / NCHS Health E-Stat (Noiman vd., çocuk 2–19) | NCHS teknik raporu (NHANES 1971-74→Ağu2021–Ağu2023; abstract-düzeyi, NBK621187) | Çocuk şiddetli-prevalans: obezite %21.1 (şiddetli %7.0 dahil) + aşırı kilolu %15.1 → erişkin-kuyruk sorusuna dolaylı; Fig-borcu |
| A5 ★ | 17889292 | 2007 / Prev Med 45(5):348-352 (Gregg vd.) | Birincil araştırma (NHANES II, III, 1999-2004, n=37.606 erişkin 20-74; abstract-düzeyi, tam-metin kapalı) | Diabetes artışının BMI-katmanlarına DAĞILIMI (kuyruk payı): ek vakaların %81'i obez, %49'u BMI>35 → **kuyruk-orantısızlığı karşılaştırması (Fig-borcu)** |
| A6 | 29483202 / PMC6109602 | 2018 / Pediatrics 141(3):e20173459 (Skinner vd.) | Birincil araştırma (NHANES 1999-2016 çocuk 2-19; abstract-düzeyi; fullTextXML 500 → Fig-borcu) | Tüm tanımlarda pozitif lineer trend, düşüş kanıtı YOK; 2-5 yaş şiddetli-obezitede 2013-14 sonrası anlamlı artış → çocuk-kuyruk sürüyor |
| A7 | 19560993 / PMC2746875 | 2009 / Acad Pediatr 9(5):322-329 (Skelton vd.) | Birincil araştırma (NHANES II, III, 1999-2004, n=12.384 çocuk 2-19; abstract-düzeyi) | Şiddetli (≥99. persentil) NHANES II'den beri 3 KATINDAN fazla, NHANES III'ten beri %70+; 1999-2004'te %3.8; 12-19 yaşta BMI≥40 %1.3 → Fig-borcu |
| A8 | 20233157 | 2011 / Int J Pediatr Obes (Skelton vd.) | Birincil araştırma (NHANES 1976-2006 çocuk, ırk/etnik disparite; core-düzeyi) | Şiddetli-obezite dönem-trendi + disparite → Fig-borcu |
| A9 | 26785314 | 2016 / Childhood Obesity (Skinner vd.) | Birincil araştırma (NHANES 1999-2012 şiddetli-obez çocuklarda kardiyometabolik risk; core-düzeyi) | Kuyruk-içi risk profili → Fig-borcu |
| A10 | 29487163 / PMC5847086 | 2018 / Pediatrics (2-5 yaş şiddetli-obezite özellikleri; core-düzeyi) | Birincil araştırma (NHANES; core-düzeyi) | Kuyruk-alt-grup → Fig-borcu |
| A11 | 40668581 / PMC12268495 | 2025 / JAMA Netw Open (çocuklarda aşırı-şiddetli obezite + metabolik disfonksiyon; core-düzeyi) | Birincil araştırma (NHANES; core-düzeyi) | Aşırı-kuyruk prevalansı → Fig-borcu |
| A12 | 42054159 / PMC13127550 | 2026 / J Obesity (erişkin şiddetli-obezite kesitsel; core-düzeyi) | Kesitsel prevalans (trend YOK) | Şiddetli-prevalans anlık kesit → düşük öncelik, Fig-borcu |
| A13 | 41969106 / PMC13071533 | 2026 / J Clin Hypertens (hipertansiflerde santral-obezite trendi 2001-2023; core-düzeyi) | Alt-grup trendi (santral-obezite, BMI≥40 değil) | Dolaylı karşılaştırma adayı → Fig-borcu |
| A14 | 39472690 / PMC11805667 | 2025 / Int J Obes (NIH-ortak veri-setinde boylamsal ağırlık trendleri; core-düzeyi) | Boylamsal kohort (NHANES değil) | Kuyruk-soruya dolaylı → Fig-borcu |
| A15 | 40694784 | 2025 / Menopause (perimenopozal kadınlarda obezite trendi 2003-2023; core-düzeyi) | Alt-grup trendi | Dolaylı → Fig-borcu |

- **Konu-dışı gürültü (kural gereği kayıt açılmadı, sayı YOK):** 80 vuruşun çoğunluğu (`TITLE_ABS:(severe obesity)` Europe PMC'de jeton-OR eşleştiği için) şiddetli-obezite trendi taşımaz — örn. aortik kalsifikasyon (PMID 42321831, 40404691), WIQ/WI-periodontitis serisi (2009-2014 NHANES dişeti çalışmaları), uyku-apne/COPD, MAFLD/MASLD, erektil disfonksiyon, ürik-asit, K-NHANES ergen çalışması (PMID 29427699, ABD değil). Bu kayıtlar S01.2 Fig-borcu DIŞIDIR (konu-dışı eleme, Fig-borcu değil).
- **Duyarlılık tavanı:** klasik NHANES obezite-trend makaleleri (Flegal/Ogden/Hales/Stierman serisinin başlık/özetinde "severe obesity" tamlaması geçmeyenleri) bu TEK dizeye takılmaz; hitCount=80 "literatürde bu kadar var" kanıtı DEĞİLDİR.

### V3. Fig-seviyesi mini-ekstraksiyon — A1 Kranjac 2023 (PMID 37251838, PMC10213181; tam-metin XML)

- **Tanımlar (Metot §2.2, aynen):** şiddetli-obezite = BMI ≥40.0 (ikili); obezite = BMI ≥30 ve ≤39.9 (ikili); N=76.360 erişkin 20+; NHANES 1971–2020 dalga-ortası enterpolasyonu.
- **Fig 3 (şiddetli-obezite trendi, 1971–2020) — yön + eğim + dönem:**
  - Yön: YUKARI (tüm dönem monoton artış; 1970'ler-90'larda dik).
  - 1971/74 → 2017/20: şiddetli-obezite %1.5 → %9 (6 kat); kadınlarda %2.5 → %12.
  - 1970'ler–1990'lar: obezite %15 → %22 (+7 puan); şiddetli-obezite %1 → %4 (ÜÇ KAT).
  - 1976/80–1999/2000: erkeklerde obezite +%83 / şiddetli +%326; kadınlarda obezite +%58 / şiddetli +%161.
  - ~1990/2000 sonrası: obezite erkek +%14 / kadın +%20; şiddetli-obezite her iki cinsiyette ~+%34.
  - 2011/12 → 2017/20: obezite kadın +%20 / erkek +%14; şiddetli-obezite kadın +%35 / erkek +%43.
  - Tablo 1: ortalama BMI 25.7 (1971) → 30.0 (2020); obezite +20 puan, şiddetli +10 puan (1971→2020).
- **Fig 2 (obezite trendi) + Fig 7 (IC/CR ayrıştırması) — KARŞILAŞTIRMA ★:**
  - Ortalama-BMI/obezite: 1970'ler-ortası-70'ler durağan → 1980'ler-başı keskin artış → 1990'lar-sonundan itibaren YAVAŞLAYAN ama süren artış.
  - Fig 7 (varyans-ayrıştırma, düzeltilmemiş model): ortalama-BMI'da IC ≈%78 + CR ≈-%22 (ofset); obezitede IC ≈%82 + CR ≈-%18 (ofset) → GRADYANLI yükseliş. Şiddetli-obezitede IC (büyük +) + CR (küçük +) BİRBİRİNİ BÜYÜTÜYOR → DİK yükseliş.
  - Kohort-içi (Fig 6): 1950-59 kohortu 20-29 yaşta obezite %7 / şiddetli %1 → 70-79 yaşta %40 / %8.
- **Dağılım ölçüsü:** Tablo 1 ağırlıklı ortalama ± SE (NHANES örneklem ağırlıklı); Fig 1-3 cinsiyet-tabakalı eğriler.
- **Kaynak:** tam-metin XML (`PMC10213181/fullTextXML`), Sonuç §3 + Tartışma §4.

### V4. Metin-düzeyi kritik sayılar (abstract-düzeyi; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

| Aday | Sonlanım (abstract aynen) | Mutlak fark | % fark / yön | Kaynak |
|---|---|---|---|---|
| A2 Emmerich-2024 (NCHS DB-508) | Erişkin obezite Ağu2021–Ağu2023 %40.3 (yaş-düzeltmesiz); şiddetli %9.4 (yaş-düzeltmeli %9.7), her yaş grubunda kadın>erkek | 10-yıllık trend 2013-14→Ağu2021-23: obezite ANLAMLI DEĞİŞMEDİ (ns) ; şiddetli %7.7 → %9.7 (arttı) | plato-VS-kuyruk: ortalama PLATO, kuyruk ARTIŞ | Abstract (Key findings) |
| A3 Fryar-2024 (erişkin E-Stat) | Ağu2021–Ağu2023: obezite %40.3 (şiddetli %9.7 dahil) + aşırı kilolu %31.7 (yaş-düzeltmeli) | — (uzun-dönem Fig'ler 1960-62/1988→2023 metinde) | uzun-dönem karşılaştırma Fig-borcu | Abstract |
| A4 Noiman-2024 (çocuk E-Stat) | Ağu2021–Ağu2023 (2-19 yaş): obezite %21.1 (şiddetli %7.0 dahil) + aşırı kilolu %15.1 | — | erişkin-kuyruğa dolaylı | Abstract |
| A5 Gregg-2007 | Diabetes prevalansı 20-74 yaş: %5.08 (1976-80) → %8.83 (1999-2004); +3.75 vaka/100 kişinin dağılımı: normal/-%8, aşırı-kilolu %27, sınıf-I %32, sınıf-II %23, sınıf-III (BMI>40) %26 | ek vakaların %81'i obez (BMI>30), %49'u sınıf-II/III (BMI>35) | kuyruk ORANTISIZ pay | Abstract (Results) |
| A6 Skinner-2018 | 1999-2016 tüm tanımlarda pozitif lineer trend; hiçbir yaşta düşüş kanıtı YOK; 2-5 yaş şiddetli-obezitede 2013-14 sonrası anlamlı artış | yön: YUKARI | çocuk-kuyruk sürüyor | Abstract |
| A7 Skelton-2009 | 1999-2004'te ≥99. persentil %3.8 (erkek %4.6 / kız %2.9); 12-19 yaşta BMI≥40 %1.3 | NHANES II (1976)'den beri 3 KATINDAN fazla; NHANES III (1994)'ten beri %70+ | dik kuyruk eğimi | Abstract |

- **Dağılım ölçüsü:** bu tabloda Fig/Tab-dağılım YOK (abstract-düzeyi; kural gereği boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** bu dosyada açılmadı (Fig-borcu)
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** A1: 1971→2020 (Fig 3); A2: 2013-14→Ağu2021-23 (10-yıllık metin-trendi); A5: 1976-80→1999-2004; A6: 1999→2016; A7: 1976→2004
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; sayı yok)
- **Dropout / kayıp veri:** — (Fig-borcu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A2-A7'nin trend-Fig sayıları YOK (Fig-borcu, V6).

### V5. KARŞILAŞTIRMA işareti (plato-vs-kuyruk sorusu) ★

- ★ **A1 Fig 7 (Fig-düzeyi):** aynı veri-setinde ortalama-BMI/obezite GRADYANLI (IC'yi negatif CR ofsetliyor) vs şiddetli-obezite DİK (IC+CR büyütüyor) → kuyruk-ayrışmasının mekanik karşılığı bu dosyadaki EN GÜÇLÜ karşılaştırma.
- ★ **A2 10-yıllık metin-trendi (Fig-borcu):** obezite ns (plato) + şiddetli %7.7→%9.7 (artış) → T305'in "2005-06 platosuna rağmen kuyruk sürer" tanımına 2013-2023 penceresinden doğrudan uyan GÖZLEM (Fig no doğrulanmadı).
- ★ **A5 kuyruk-paylaşımı (metin-düzeyi):** diabetes artışının %49'u BMI>35 grubundan → kuyruğun yük-artışındaki orantısız payı (plato-vs-kuyruk sorusuna tarihsel malzeme).
- **A3 uzun-dönem Fig'leri (Fig-borcu):** 1960-62→2023 şiddetli-vs-ortalama eğrileri Stage-3 doğrulamaya borç.

### V6. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- A2 (PMID 39808758): NCHS DB-508 trend-Fig'i (2013-14, 2015-16, 2017-Mar2020, Ağu2021–Ağu2023 dört-döngü eğrisi; lineer/non-lineer polinom testi) — HANGİ Fig no, eğri değerleri, CI → Stage-3'e borç (bu dosyaya sayı YAZILMADI).
- A3 (PMID 41779887 / NBK621182): erişkin 1960-62→2023 trend Fig'leri (yaş-düzeltmeli overweight/obezite/şiddetli eğrileri; 20-74 ve 20+ panelleri) → borç.
- A4 (PMID 41779889 / NBK621187): çocuk 1971-74→2023 trend Fig'leri → borç.
- A5 (PMID 17889292): BMI-katmanlı diabetes-paylaşım Fig/Tab'ı (kapalı erişim) → borç.
- A6 (PMID 29483202): yaş-tabakalı obezite/şiddetli trend Fig'leri (fullTextXML 500 verdi) → borç.
- A7 (PMID 19560993): dönem-trend Fig/Tab'ı → borç.
- A8–A15: tüm Fig/Tab detayları → borç.
- Tohum-üstü not: 2005-06 plato penceresini şiddetli-obezite eğimiyle DOĞRUDAN test eden bir kayıt bu 80'lik dilimde başlık/özet-düzeyinde BULUNAMADI (dilim-kısıtı, yokluk kanıtı değil).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V1) TEK dize 80 vuruş verir; 80/80 tek dilimde çekildi (2026-11-04). Jeton-OR eşleşmesi yüzünden çoğu konu-dışıdır; S01.2-relevan çekirdek A1–A7'dir.
  - (V3) Fig-düzeyinde kanıt (A1): 1971→2020 şiddetli-obezite %1.5→%9 (kadında %2.5→%12), YUKARI ve ORTALAMA-OBEZİTEDEN DAHA DİK; Fig 7'de bu dikliğin karşılığı IC+CR büyütmesidir (ortalama seride CR ofsetler).
  - (V4) Metin-düzeyinde kanıt (A2): 2013-14→Ağu2021-23'te ortalama-obezite ns (plato) iken şiddetli %7.7→%9.7 arttı → 10-yıllık pencerede plato-vs-kuyruk ayrışması GÖZLEMLENİR (Fig-borcu şerhiyle).
  - (V4) Tarihsel kuyruk-paylaşımı (A5): 1976-80→1999-2004 diabetes artışının yarısı (≈%49) BMI>35 grubundan → kuyruk yükü orantısızdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=80 "şiddetli-trend literatürü 80 çalışmadır" DEMEK DEĞİLDİR (çoğu konu-dışı; V2 eleme tablosu).
  - A2'nin obezite-ns + şiddetli-artış gözlemi 2005-06 PLATOSUNUN testi DEĞİLDİR (pencere 2013→2023; plato-testi Fig-borcu ve ayrı-dilim işidir).
  - A1'in IC/CR ayrıştırması NEDENSEL mekanizma kanıtı DEĞİLDİR (dekompozisyon muhasebesi; yazarlar da doğrusallık için Kitagawa yedeği kullanır).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. A1–A7'nin tamamı GÖZLEMSEL prevalans/trend çalışmasıdır (müdahale yok).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** ABD temsilî örneklemde ÖLÇÜLMÜŞ boy-kilo (dış geçerlik ABD için güçlü); nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik trend verisi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - A1 (Kranjac 2023, abstract + §4): "IC mekanizması genel artışta dominanttır; şiddetli-obezitede büyük-pozitif IC + küçük-pozitif CR birbirini büyüterek DİK artış yaratır; ortalama-BMI/obezitede büyük-pozitif IC'yi küçük-negatif CR ofsetleyerek GRADYANLI artış yaratır."
  - A2 (Emmerich 2024, Key findings): "Ağu2021–Ağu2023'te erişkin obezitesi %40.3, şiddetli %9.4; 10-yıllık trendde obezite anlamlı değişmedi, şiddetli-obezite %7.7'den %9.7'ye yükseldi."
  - A5 (Gregg 2007, Conclusions): "Son dekatlardaki diabetes prevalans artışları orantısız biçimde aşırı-obez kişilerden oluşmuştur."
  - A6 (Skinner 2018, Conclusions): "Önceki stabilizasyon/azalış raporlarına rağmen hiçbir yaşta düşüş kanıtı bulunamadı; 2-5 yaş şiddetli-obezitede 2013-14 sonrası anlamlı artış."
  - A2–A7 yazar-idiaası detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
- **Veriyle uyumlu mu:** A1 için kısmen-uyumlu (Fig 3/7 sayıları iddia yönüyle aynı yönde; bağımsız doğrulama YOK) · **Fark nerede:** A2–A7 için Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; Europe PMC jeton-OR eşleşmesi 80 vuruşun çoğunu konu-dışı üretir (V2). Tam-metinde "BMI≥40 / class III" geçen ama başlık/özete "severe obesity" yazmayan kayıtlar KAÇAR (duyarlılık tavanı; örn. Ogden/Flegal klasik trend serisi bu dizeyle eksik kalır).
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04); tekrar-taranabilirlik için tam sorgu V1'de aynen korundu.
  - NCHS raporları (A2–A4) akran-değerlendirmeli makale DEĞİL, teknik raporlardır (yöntemleri SUDAAN/ağırlıklı, güçlü; ama iddia-defterine birincil-kanıt statüsünde girmez).
  - A1 ayrıştırması doğrusallık varsayar (yazarlar Kitagawa cebirsel yedeğiyle aynı bulguyu raporlar; Fig 7'nin %78/%82/%22/%18 sayıları modele-bağımlıdır).
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — A1 dışı adaylarda bu dosyada açılmadı; Fig-borcu)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A1: Chapman/La Verne kurum-içi (NSF/yazar-beyanı tam-metinde; bu dosyaya taşınmadı); A2–A4: NCHS/CDC kamu fonu; A5: CDC; A6: NIDDK R24-DK110492; A7: AHRQ-K08 + NHLBI-K23 — çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **kısmen** (NCHS E-Stat + DB-508 + Heliyon AYNI NHANES kaynağında aynı yönü verir: kuyruk YUKARI; ama 2005-06 plato-penceresi testi bu dilimde YOK) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, T305 falsifikatör hattı): A2 NCHS DB-508 trend-Fig'i (obezite-ns vs şiddetli-artışın Fig no + CI/p + polinom-testi); A3 NBK621182 erişkin 1960→2023 şiddetli-vs-ortalama eğrileri (2005-06 civarı eğim dahil); A1 Fig 3/7 ham-değerleri (şiddetli %1.5→%9 eğrisinin dönem-eğimleri).
  - Öncelik-2 (kuyruk-paylaşımı): A5 Gregg-2007 Fig/Tab (sınıf-III %26 payının CI'si; kapalı erişim — kütüphane borcu).
  - Öncelik-3 (çocuk-kuyruk arka-planı): A6 Skinner-2018 trend Fig'leri; A7 Skelton-2009 dönem Tablosu.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) 2005-06 plato penceresinde şiddetli-obezite (BMI≥40) eğiminin platoya girip girmediği bu TEK-dize dilimiyle test edilemedi — A2'nin 2013-2023 ayrışması falsifikatörün aleyhine circumstantial malzemedir, plato-penceresi Fig-borcu Stage-3'e (NCHS E-Stat eğrileri + db508 Fig) devredildi.

(End of file — T305-L1, 2026-11-04, hitCount=80)
