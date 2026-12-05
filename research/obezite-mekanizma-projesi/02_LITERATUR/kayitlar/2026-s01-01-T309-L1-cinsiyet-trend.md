# ÇALIŞMA KAYDI — S01.1 T309 L1 TEK-DİZE TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metin düzeyinden alındı, abstract'tan taşınan her sayı kaynağıyla işaretlendi. Tam-metinsizlerden sayı UYDURULMADI; Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.1 turu T309 — TEK arama-dizesi taraması (L1): cinsiyet-ayrışmalı obezite trendi / plato (NHANES)
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.1, T309
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (Sun vd. 2022 Front Public Health PMC9582849 tam-metin XML okundu; diğer adaylar abstract/core-düzeyi → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T309-L1

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama)
- **İlgili hipotez kartı/kartları:** S01.1 cinsiyet-trendi, T309 öngörüleri (erkek-plato vs kadın-sürüş falsifikatör hattı; kart no bu dosyada verilmedi)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu **89** (hitCount=89, pageSize=100 → 89/89 tek dilimde çekildi) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** TEK arama-dizesi, aynen:
  - `TITLE_ABS:(obesity) AND TITLE_ABS:(trend OR plateau) AND TITLE_ABS:(sex OR gender) AND TITLE_ABS:(NHANES)` + filtre `PUB_YEAR:[2000 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'u al; (2) cinsiyet-ayrışmalı (erkek/kadın ayrı eğri) obezite zaman-trend Fig'i taşıyanları Fig-düzeyinde öne çıkar (yön + eğim + dönem; erkek-plato vs kadın-sürüş testi); (3) ortalama-trend içinde cinsiyet-etkileşimi verenleri ayrıca işaretle; (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=100`, `format=json`; sıralama S01.1 relevans sırası (manuel rank: cinsiyet-ayrışmalı erişkin trend Fig'i > cinsiyet-etkileşimli alt-grup trendi > çocuk-cinsiyet trendi > konu-dışı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz (bu taramanın sorusu cinsiyet-ayrışmasıdır; aday-Fig'lerde aranır)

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
| L1 tek-dize | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(trend%20OR%20plateau)%20AND%20TITLE_ABS:(sex%20OR%20gender)%20AND%20TITLE_ABS:(NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core` <br> Sorgu: `TITLE_ABS:(obesity) AND TITLE_ABS:(trend OR plateau) AND TITLE_ABS:(sex OR gender) AND TITLE_ABS:(NHANES)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **89** (89/89 tek dilim) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Sun-2022 Fig 1E/1F + Fig 2A/2B sayıları aşağıda (V3); diğer adaylardan Fig-sayısı ALINMADI (Fig-borcu, V6).

### V2. Aday eleme (89 → S01.1-relevanlar; başlık/özet-düzeyi, relevans sırasıyla)

| # | PMID / PMCID | Yıl / dergi | Tip | S01.1 hükmü (başlık/özet-düzeyi) |
|---|---|---|---|---|
| A1 ★ | 36276394 / PMC9582849 | 2022 / Front Public Health 10:925293 (Sun vd.) | Birincil araştırma (sürekli NHANES 2001–2018, 9 dalga, n=44.184 erişkin; 22.075 K + 22.109 E; tam-metin XML okundu) | Cinsiyet-ayrışmalı genel + abdominal obezite trend Fig'i VAR (Fig 1E/1F + Fig 2A/2B) → **erkek-plato vs kadın-sürüş testine doğrudan malzeme** |
| A2 ★ | 16595758 | 2006 / JAMA 295(13):1549 (Ogden vd.) | Birincil araştırma (NHANES 1999-2000, 2001-02, 2003-04; 3.958 çocuk + 4.431 erişkin; abstract-düzeyi, kapalı erişim) | Cinsiyet-ayrışmalı plato sinyali VAR (metin-düzeyi): erkek obezite 27.5→31.1 anlamlı ARTIŞ; kadın 33.4→33.2 ns (plato) → **ters-yön plato (kadın-plato) malzemesi; Fig-borcu** |
| A3 ★ | 39995246 / PMC12086551 | 2025 / Diabetes Metab J (MUO trendi 1999–2018, n=17.230 erişkin) | Birincil araştırma (NHANES 1999–2018 MUO; abstract-düzeyi) | Yaş/cinsiyet/ırk/gelir-tabakalı MUO trendi; tüm alt-gruplarda SÜREKLİ lineer artış (P<0.05) → **plato YOK sinyali; cinsiyet Fig-borcu** |
| A4 ★ | 36450425 / PMC9716838 | 2022 / BMJ Open (MHO/MUO 1999–2014, n=16.459 erişkin 20+) | Birincil araştırma (8 NHANES dalgası; abstract-düzeyi) | Santral-obezite 45.2→56.7 (p=0.003); MHO 11.0→15.7 ns; kadınlarda MHO 7.1→13.7 anlamlı (p=0.04) → **kadın-içi MHO sürüşü; Fig-borcu** |
| A5 | 29569117 / PMC6151160 | 2019 / Aging Clin Exp Res (20-yıllık KV-risk, 40+ yaş, NHANES) | Birincil araştırma (NHANES KV-risk dekompozisyonu; abstract-düzeyi) | Erkek düzenli KV-risk düşüşü; kadın 1990→2000 ARTIŞ sonra 2000→2010 düşüş; obezite/HbA1c özet-ölçüye TERS yönde arttı → **cinsiyet-ayrışmalı risk Fig'i, obezite-trend değil; Fig-borcu** |
| A6 | 29077244 / PMC5836923 | 2018 / Diabetes Obes Metab (T2D + abdominal-obezite 1999–2014) | Birincil araştırma (NHANES ≥20 yaş; abstract-düzeyi) | Abdominal-obezite 47.4→57.2; T2D 8.8→11.7 artış yalnızca abdominal-obez + ≥45 yaşta → **cinsiyet-standardize ama cinsiyet-ayrışmalı eğri YOK; Fig-borcu** |
| A7 | 29483202 / PMC6109602 | 2018 / Pediatrics 141(3) (Skinner vd., çocuk 2–19, 1999–2016) | Birincil araştırma (NHANES çocuk; abstract-düzeyi) | Tüm tanımlarda pozitif lineer trend, düşüş kanıtı YOK → çocuk-cinsiyet Fig-borcu |
| A8 | 20233157 | 2011 / Int J Pediatr Obes (Skelton vd., çocuk şiddetli-obezite 1976–2006) | Birincil araştırma (NHANES II/III/1999-2006, n=7.201+10.600+15.980; abstract-düzeyi) | Şiddetli-obezite erkek %1.1→%2.9→%5.1 / kız %1.3→%3.1→%4.7 (p<0.001); en yüksek Hispanik erkek 6–11 (%9.0) + siyah kız 12–19 (%12.6) → **cinsiyet × ırk Fig-borcu** |
| A9 | 40540246 / PMC12430930 | 2025 / Int J Surg (obezlerde böbrek-taşı 2007–2020) | Alt-grup trendi (obez-koşullu taş-prevalansı; abstract-düzeyi) | Obezde taş 11.0→12.5 (p=0.035); obez-kadın 8.8→11.5 (p=0.042), obez-erkek 13.4→14.0 → koşullu trend, obezite-trend değil; Fig-borcu |
| A10 | 27143033 / PMC? | 2016 / Int J Obes (çocuk HCP-bildirimi 1999–2014, n=25.570) | Bildirim-trendi (abstract-düzeyi) | Kızlarda bildirim OR=1.22 vs erkek → cinsiyet-etkileşimli yan-sonlanım; Fig-borcu |

- **Konu-dışı gürültü (kural gereği kayıt açılmadı, sayı YOK):** 89 vuruşun çoğunluğu (`TITLE_ABS:(obesity)` + `TITLE_ABS:(trend OR plateau)` + `TITLE_ABS:(sex OR gender)` Europe PMC'de jeton-OR eşleştiği için) cinsiyet-ayrışmalı obezite-trendi taşımaz — örn. safra-taşı/konisite-indeksi/Cu-Zn/bakır Miyop/astım-bronkşit/PFAS/selenyum/uyku/sodyum-derlemeleri, periodontit/ürik-asit/kardiyometabolik-indeks kesitleri, pre-print/medRxiv kopyaları (PMID'siz 4 kayıt). Bu kayıtlar S01.1 Fig-borcu DIŞIDIR (konu-dışı eleme, Fig-borcu değil).
- **Duyarlılık tavanı:** klasik NHANES cinsiyet-trend makaleleri (Flegal/Ogden/Hales/Stierman serisinin başlık/özetinde "sex/gender" tamlaması geçmeyenleri) bu TEK dizeye takılmaz; hitCount=89 "literatürde bu kadar var" kanıtı DEĞİLDİR.

### V3. Fig-seviyesi mini-ekstraksiyon — A1 Sun vd. 2022 (PMID 36276394, PMC9582849; tam-metin XML)

- **Tanımlar (Metot §2, aynen):** genel-obezite = BMI ≥30; abdominal-obezite = bel-çevresi erkek ≥100 cm / kadın ≥88 cm; sürekli NHANES 9 dalga (2001-02 … 2017-18); dışlama: eksik boy/kilo/bel, yaş ≥80, gebe; analiz ağırlıklı (WTMEC18YR = 1/9 × WTMEC2YR), yaş-düzeltmeli prevalans + cinsiyet-özgü lojistik regresyon (yaş/ırk/eğitim düzeltmeli).
- **n:** 44.184 (22.075 kadın + 22.109 erkek).
- **Fig 1E/1F (yaş-düzeltmeli ortalama, 2001→2018) — yön + eğim + dönem:**
  - Ortalama BMI: kadın 28.06 → 29.57 kg/m²; erkek 27.74 → 29.50 kg/m² (β=0.10, P<0.001).
  - Ortalama bel-çevresi: kadın 92.75 → 97.67 cm; erkek 99.14 → 102.86 cm (β=0.28, P<0.001).
  - 2001–2006 / 2007–2012 / 2013–2018 yoğunluk eğrileri (Fig 1C/1D) SAĞA kayar.
  - Geç-dönem nüans (metin, Fig 1E/1F): 2015-16 → 2017-18 kadın BMI artışı YAVAŞLADI (29.51 → 29.57); kadın bel-çevresi AZALDI (97.94 → 97.67 cm).
- **Fig 2A (genel-obezite prevalansı, yaş-düzeltmeli, cinsiyet-ayrışmalı):**
  - Kadın %33.09 (2001-02) → %41.36 (2017-18) = +8.27 puan.
  - Erkek %26.88 → %42.43 = +15.55 puan (erkek yakalama + geçiş: başlangıçta kadın>erkek, sonda erkek>kadın).
  - Sınıf-dağılımı: kadında sınıf-II %8.83→%11.80 + sınıf-III %6.15→%10.25 (~1.5 kat); erkekte sınıf-I %18.43→%25.25 + sınıf-II %5.23→%10.79 + sınıf-III %3.22→%6.39; erkekte fazla-kilolu payı AZALIRKEN obez-sınıflar artar.
  - Tablo 2 (cinsiyet-özgü yıl-OR): kadın genel-obezite OR-yıl 1.006 (%95 CI 1.004–1.009, P<0.001); erkek 1.008 (1.005–1.010, P<0.001).
- **Fig 2B (abdominal-obezite prevalansı, yaş-düzeltmeli):**
  - Kadın %57.58 → %67.33 = +9.75 puan; erkek %39.07 → %49.73 = +10.66 puan.
  - Kadın-erkek farkı tüm dalgalarda kadın>erkek sürer.
  - Tablo 2: kadın abdominal OR-yıl 1.008 (1.005–1.010); erkek 1.005 (1.003–1.008); hepsi P<0.001.
  - Metin nüansı: 2015 sonrası kadında abdominal-obezitede TERS-YÖN (reversed trend) gözlendi (Fig 2B).
- **Fig 2C (kombine BMI × bel):** BMI<30 + abdominal-yok AZALIR; BMI≥30 + abdominal VAR sürekli ARTAR; BMI≥30 + abdominal-YOK düşük kalır.
- **Tablo 1 (havuz-dönem, ağırlıklı):** genel-obezite %35.48; abdominal %53.13; kadın-abdominal %62.92 vs erkek %43.15 (P<0.001); BMI<30 + abdominal: kadın %26.19 vs erkek %11.71.
- **Dağılım ölçüsü:** ağırlıklı ortalama ± SE; prevalanslar yaş-düzeltmeli %; OR (%95 CI).
- **Kaynak:** tam-metin XML (`PMC9582849/fullTextXML`), Sonuç §3 + Tablo 1/2 + Fig 1/2 başlık/metni.

### V4. Metin-düzeyi kritik sayılar (abstract-düzeyi; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

| Aday | Sonlanım (abstract aynen) | Mutlak fark | % fark / yön | Kaynak |
|---|---|---|---|---|
| A2 Ogden-2006 (JAMA) | Erişkin obezite 2003-04: %32.2; çocuk fazla-kilolu %17.1; erkek-obezite 1999-2000 %27.5 → 2003-04 %31.1 (anlamlı ARTIŞ); kadın-obezite %33.4 → %33.2 (anlamlı DEĞİŞİM YOK); çocuk-kız %13.8→%16.0, çocuk-erkek %14.0→%18.2 (trend anlamlı) | erkek +3.6 puan; kadın -0.2 puan (ns) | kadın-PLATO vs erkek-ARTIŞ (ters-yön plato) | Abstract (Results) |
| A3 MUO-2025 (DMJ) | MUO 1999-2000 %34.25 (45-64 yaş) → 2017-18 %42.03; yüksek-gelir %22.63→%32.36; tüm alt-gruplarda SÜREKLİ lineer artış (P<0.05) | — | plato YOK | Abstract |
| A4 MHO-2022 (BMJ Open) | Santral-obezite %45.2→%56.7 (p=0.003); obez-içi MHO %11.0→%15.7 (p=0.38 ns); kadın-MHO %7.1→%13.7 (p=0.04) | — | kadın-içi MHO sürüşü | Abstract |
| A5 KV-risk-2019 | Erkek KV-risk düzenli düşüş; kadın 1990→2000 ARTIŞ + 2000→2010 düşüş; obezite/HbA1c özet-ölçüye ters arttı | — | cinsiyet-ayrışmalı risk, obezite-trend değil | Abstract |
| A6 T2D-abdominal-2018 | Abdominal-obezite %47.4→%57.2; T2D %8.8→%11.7 artış yalnızca abdominal-obez + ≥45 yaşta | — | koşullu artış | Abstract |
| A8 Skelton-2011 (çocuk şiddetli) | Şiddetli-obezite erkek %1.1→%2.9→%5.1 / kız %1.3→%3.1→%4.7 (p<0.001) | — | her iki cinsiyette YUKARI | Abstract |

- **Dağılım ölçüsü:** bu tabloda Fig/Tab-dağılım YOK (abstract-düzeyi; kural gereği boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** bu dosyada açılmadı (Fig-borcu)
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** A1: 2001→2018 (Fig); A2: 1999-2000→2003-04; A3: 1999→2018; A4: 1999→2014; A5: 1990→2010; A6: 1999→2014; A8: 1976→2006
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; sayı yok)
- **Dropout / kayıp veri:** — (Fig-borcu; kesitsel anket ağırlıklı, attrisyon bu dosyada açılmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A2–A10'un trend-Fig sayıları YOK (Fig-borcu, V6).

### V5. KARŞILAŞTIRMA işareti (erkek-plato vs kadın-sürüş sorusu) ★

- ★ **A1 Fig 2A/Tablo 2 (Fig-düzeyi):** 2001→2018 genel-obezitede her iki cinsiyet YUKARI; erkek eğimi DAHA DİK (+15.55 puan, OR-yıl 1.008) vs kadın (+8.27 puan, OR-yıl 1.006) → erkek-plato DEĞİL erkek-yakalama/geçiş; kadın-sürüş DEĞİL kadın-yavaşlama. Geç-dönem (2015-16→2017-18) kadın BMI yavaşlaması + kadın bel-çevresi düşüşü + Fig 2B'de 2015-sonrası kadın-abdominal ters-yön → **kadın-içi plato-sinyali (zayıf, 1-dalga; falsifikatör lehine değil aleyhine dikkat notu)**.
- ★ **A2 metin-düzeyi (Fig-borcu):** 1999-2000→2003-04 penceresinde kadın %33.4→%33.2 ns (PLATO) vs erkek %27.5→%31.1 ARTIŞ → T309'in "erkek-plato vs kadın-sürüş" yönünün TERSİ bir ayrışma (kadın-plato). Yön-testi için Stage-3 Fig-doğrulama şart (kapalı erişim borcu).
- ★ **A3 metin-düzeyi (Fig-borcu):** 1999→2018 MUO tüm alt-gruplarda SÜREKLİ artış (P<0.05) → plato-hipotezine AYKIRI malzeme (cinsiyet-Fig borcu).
- ★ **A4 metin-düzeyi (Fig-borcu):** kadın-MHO %7.1→%13.7 anlamlı artış vs genel-MHO ns → kadın-içi metabolik-sağlıklı kuyruk sürüşü (Fig-borcu).
- **A5–A9:** erkek-plato vs kadın-sürüş testine doğrudan malzeme DEĞİL (koşullu/yan-sonlanım veya çocuk).

### V6. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- A2 (PMID 16595758): JAMA cinsiyet-tabakalı obezite trend-Fig'i (1999-2000/2001-02/2003-04 üç-dalga eğrisi; erkek-artış vs kadın-plato CI/p'si) — HANGİ Fig no, eğri değerleri, CI → Stage-3'e borç (bu dosyaya sayı YAZILMADI; kapalı erişim).
- A3 (PMID 39995246 / PMC12086551): MUO cinsiyet-tabakalı trend Fig'leri (1999→2018 yaş-düzeltmeli % eğrileri + lineer-trend p'leri) → borç.
- A4 (PMID 36450425 / PMC9716838): MHO/MUO cinsiyet-tabakalı trend Fig'leri (1999→2014 santral-obez + kadın-MHO eğrileri) → borç.
- A5 (PMID 29569117): 20-yıllık KV-risk cinsiyet-ayrışmalı Fig'leri (obezite/HbA1c ters-katkı eğrileri) → borç.
- A6 (PMID 29077244): abdominal-obezite × T2D tabakalı trend Fig/Tab'ı → borç.
- A7 (PMID 29483202): çocuk obezite/şiddetli-obezite cinsiyet-tabakalı trend Fig'leri (fullTextXML 500 verdi) → borç.
- A8 (PMID 20233157): çocuk şiddetli-obezite cinsiyet × ırk trend Fig/Tab'ı → borç.
- A9–A10 + 79 konu-dışı/koşullu: tüm Fig/Tab detayları → borç.
- Tohum-üstü not: "erkek-plato + kadın-sürüş" yönünü AYNI veri-setinde AYNI pencerede test eden bir kayıt bu 89'luk dilimde başlık/özet-düzeyinde BULUNAMADI (dilim-kısıtı, yokluk kanıtı değil); en yakın test A1 (2001–2018, ters-yön: erkek-dik + kadın-geç-yavaşlama) + A2 (1999–2004, ters-yön: kadın-plato).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V1) TEK dize 89 vuruş verir; 89/89 tek dilimde çekildi (2026-11-04). Jeton-OR eşleşmesi yüzünden çoğu konu-dışıdır; S01.1-relevan çekirdek A1–A4'tür.
  - (V3) Fig-düzeyinde kanıt (A1): 2001→2018 genel-obezite kadın %33.09→%41.36 / erkek %26.88→%42.43 YUKARI; erkek eğimi daha dik (yakalama + geçiş). Abdominal kadın %57.58→%67.33 / erkek %39.07→%49.73 YUKARI. 2015-16→2017-18 kadın BMI yavaşlaması (29.51→29.57) + kadın bel düşüşü (97.94→97.67) + 2015-sonrası kadın-abdominal ters-yön tek-dalgalık plato-sinyalidir (Fig 1E/1F + Fig 2B metni).
  - (V4) Metin-düzeyinde kanıt (A2): 1999→2004 penceresinde kadın-plato (%33.4→%33.2 ns) vs erkek-artış (%27.5→%31.1) → yön T309 falsifikatör yönünün tersidir.
  - (V4) Metin-düzeyinde kanıt (A3): 1999→2018 MUO tüm alt-gruplarda sürekli artış → plato YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=89 "cinsiyet-trend literatürü 89 çalışmadır" DEMEK DEĞİLDİR (çoğu konu-dışı; V2 eleme tablosu).
  - A1'in erkek-dik eğimi NEDENSEL cinsiyet-mekanizması DEMEK DEĞİLDİR (gözlemsel kesitsel trend; yaş/ırk/eğitim düzeltmeli OR, nedensellik yok).
  - A1'deki 2015-sonrası kadın-yavaşlama "kadın-platosu kanıtlandı" DEMEK DEĞİLDİR (tek-dalga, 2-yıllık dalgalanma olabilir; bağımsız tekrar YOK).
  - A2'nin kadın-ns bulgusu 2001-sonrası plato-testinin kanıtı DEĞİLDİR (pencere 1999→2004; Fig-borcu ve kapalı erişim).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. A1–A8'in tamamı GÖZLEMSEL prevalans/trend çalışmasıdır (müdahale yok).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** ABD temsilî örneklemde ÖLÇÜLMÜŞ boy/kilo/bel (dış geçerlik ABD için güçlü); nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik trend verisi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - A1 (Sun 2022, abstract + Sonuç): "Genel + abdominal obezite ABD erişkinlerinde ağır yük olmaya devam ediyor; 2001→2018 her iki cinsiyette artış eğrisi sürüyor."
  - A2 (Ogden 2006, abstract): "1999→2004 erkek-obezite arttı, kadın-obezite anlamlı değişmedi; çocuk-fazla-kilolu her iki cinsiyette arttı."
  - A3 (MUO 2025, abstract): "1999→2018 MUO tüm alt-gruplarda sürekli lineer artış; yaş/ırk/gelir dispariteleri sürüyor."
  - A4 (MHO 2022, abstract): "Santral-obezite arttı; obez-içi MHO stabil kaldı."
  - A2–A10 yazar-iddiaası detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
- **Veriyle uyumlu mu:** A1 için uyumlu (Fig 1E/1F + Fig 2A/2B sayıları iddia yönüyle aynı yönde; bağımsız doğrulama YOK) · **Fark nerede:** A2–A10 için Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; Europe PMC jeton-OR eşleşmesi 89 vuruşun çoğunu konu-dışı üretir. Tam-metinde "sex/gender" geçen ama başlık/özete yazmayan klasik cinsiyet-trend kayıtları KAÇAR (duyarlılık tavanı).
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04); tekrar-taranabilirlik için tam sorgu V1'de aynen korundu.
  - A1 kesitsel-trend tasarımında nedensellik YOK; abdominal eşik kadın/erkekte farklı (88 vs 100 cm) → cinsiyetler-arası düzey-karşılaştırması eşik-artefaktı taşır; eğim-karşılaştırması daha temizdir.
  - A1'de 2015-sonrası kadın-yavaşlama tek-dalga gözleme dayanır; dalgalanma vs plato ayrımı için 2019-sonrası dalga gerekir (COVID-öncesi son dalga 2017-18).
  - NCHS raporları bu dilime girmedi (başlık/özet "sex/gender" içermedikleri için); S01.2'deki NCHS E-Stat eğrileriyle çapraz-doğrulama yapılmadı.
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — A1 dışı adaylarda bu dosyada açılmadı; Fig-borcu)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A1: Çin-kurum fonu (tam-metin beyanı bu dosyaya taşınmadı); A2–A10: çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **kısmen** (A1 2001→2018 + A2 1999→2004 + A3 1999→2018 AYNI NHANES kaynağında cinsiyet-ayrışmalı artış yönünde hemfikir; ama plato-yönü PENCEREYE bağlı: 1999→2004 kadın-plato vs 2001→2018 erkek-dik) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, T309 falsifikatör hattı): A2 JAMA cinsiyet-tabakalı 1999→2004 eğrileri (kadın-plato CI/p + erkek-artış CI/p; kapalı erişim — kütüphane borcu); A3 MUO cinsiyet-eğrileri (PMC12086551 Fig'leri; erkek-plato var mı); A4 MHO kadın-eğrileri (PMC9716838).
  - Öncelik-2 (geç-plato testi): A1 Fig 1E/1F + Fig 2B ham-değerleri (2015-16 vs 2017-18 kadın BMI/bel farkının CI/p'si; tek-dalga plato mu dalgalanma mı).
  - Öncelik-3 (çocuk-cinsiyet arka-planı): A7 Skinner-2018 + A8 Skelton-2011 cinsiyet × ırk eğrileri.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) "erkek-plato + kadın-sürüş" yönünü aynı-pencerede test eden Fig bu TEK-dize dilimiyle bulunamadı — mevcut Fig-düzeyi malzeme ters-yön ayrışma veriyor (A1 erkek-dik + kadın-geç-yavaşlama; A2 kadın-plato). Yön-hükmü Stage-3'e (A2 Fig + A3/A4 cinsiyet-Fig'leri + NCHS E-Stat çapraz-dogrulama) devredildi.

(End of file — T309-L1, 2026-11-04, hitCount=89)
