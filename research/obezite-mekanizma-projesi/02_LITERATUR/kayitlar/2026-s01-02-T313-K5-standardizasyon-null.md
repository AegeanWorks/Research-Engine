# ÇALIŞMA KAYDI — S01.2 T313-K5 ADVERSARİAL KARŞI-KANIT AVI (yaş-standardizasyon-null + SES/kompozisyon-tam-açıklama)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "yaş-standardize şiddetli-obezite trendi de yükselir (ham-trend gerçektir)". Bu kayıt SADECE standardizasyonun trendi SIFIRLADIĞI/TERSİNE-ÇEVİRDİĞİ en güçlü Fig-düzeyi kanıtı VEYA SES/kompozisyon-karışımının trendi TAMAMEN açıkladığı en güçlü analizi taşır.
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsize Fig-borcu yazıldı, sayı UYDURULMADI. **Lehte-bulgular bu kayda yazılmadı** (T305/T311'in kuyruk-artış sayıları buraya taşınmadı; aşağıdaki sayılar yalnızca K5-test sorularına — standardize-düzey farkı, age-adjusted kuyruk-trend yönü, kompozisyon payı — aittir).
> **Dürüstlük notu (av-sonucu):** Doğrudan null-sıfırlama Fig'i BULUNAMADI (P1 başlık/özet araması hitCount=2, ikisi de konu-dışı). En güçlü doğrudan head-to-head testler (Ogden Tablo 4/5, Flegal Tablo 3) crude≈adjusted verir (Δ≈0); en güçlü age-adjusted kuyruk-trendi (ISRN Fig 1) +%33.0 yükselir; en güçlü formal ayrıştırma (Kranjac 2016→2023) kompozisyon payını tavanda %40.5-kısmi (2016, morbid) ve güncel pencerede %6 (2023, şiddetli) bulur, TAM-açıklamayı REDDEDER. Yani bu K5 saldırı-hattı doğrudan testte TUTMADI — sonuç aşağıda sayıyla kayıtlıdır.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — Ogden/ISRN/Kranjac-2023 sayıları tam-metin düzeyinden; kapalı-erişim adaylardan sayı UYDURULMADI (abstract-düzeyi sayılar kaynağıyla işaretli, Fig-borcu).

---

## ARAMA KÜNYESİ (S01.2 T313-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST (`resultType=core`) + web (jamanetwork tam-metin sayfası, Chapman-digitalcommons, FTC, SpringerLink, NCHS), 2000–2026
- **S_K5-P1 (null-ifade avı):** `TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend` → **hitCount 2** (2026-11-04); isabetler: PMID 36645370 (Kore-çocuk 2007-2020, ABD-dışı) + PMID 15751521 (Jaipur-Heart-Watch-3, koroner-risk, konu-dışı). ABD-NHANES yaş-standardize-null iddiası BAŞLIK/ÖZET-düzeyinde YOK.
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%22severe%20obesity%22%20AND%20TITLE_ABS%3A%22age-adjusted%22%20AND%20TITLE_ABS%3Atrend%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=25&resultType=core`
- **S_K5-P2 (grade-3 trend):** `TITLE_ABS:"grade 3 obesity" AND TITLE_ABS:trend` → **hitCount 1**; isabet: PMID 25002986 / PMC3913362 (An-2014 ISRN, age-adjusted kuyruk-trendi — null'un KARŞITI yönde, av-sonucu olarak kayıtlı).
- **S_K5-P3 (SES-trend):** `TITLE_ABS:obesity AND TITLE_ABS:"socioeconomic status" AND TITLE_ABS:"trends" AND TITLE_ABS:NHANES` → **hitCount 9** (çoğu konu-dışı; SES-gradyan adayları Q1'den geldi).
- **S_K5-P4 (eğitim-disparite):** `TITLE_ABS:obesity AND TITLE_ABS:disparities AND TITLE_ABS:"educational attainment" AND TITLE_ABS:trend` → **hitCount 5** (ABD-NHANES şiddetli-kuyruk Fig'i YOK; SA/Kore/LA-çocuk).
- **S_K5-Q1 (SES-gradyan):** `TITLE:"Trends in the association between obesity and socioeconomic status in U.S. adults: 1971 to 2000"` → **hitCount 3**; isabet: PMID 15536226 (Zhang-2004) + PMID 17023695 (Miech-2006).
- **S_K5-Q3 (ayrıştırma):** `TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)` → **hitCount 23**; SIFIR ABD-NHANES ulusal-trend kompozisyon-ayrıştırması (tümü Gana/Bangladeş/Çin/Güney-Afrika/Etiyopya vb.); ABD ayrıştırması Europe-PMC-BAŞLIK-dışı web'den (Kranjac-2016 PMID 27597540 başlık-arayüzde ayrıca doğrulandı).
- **S_K5-T7 (APC):** `TITLE:"age-period-cohort" AND TITLE:obesity` → **hitCount 28**; ABD-erişkin şiddetli-obezite APC'si YOK (İngiltere/Kore/İsrail/Çin yalnızca).
- **S_K5-D1/D2/D4 (doğrulama):** Kranjac-2023 PMID 37251838 / PMC10213181 (hitCount=2) · Kranjac-2016 PMID 27597540 (hitCount=1) · An-2014 PMID 25002986 / PMC3913362 (hitCount=1).
- **Tam-metin erişimi:** Ogden-2014 `PMC4770258` tam-metin okundu (Tablo 4/5/6 + metot) · An-2014 `PMC3913362/fullTextXML` okundu (Fig 1/2 metni + Tablo 2/3) · Kranjac-2023 `PMC10213181/fullTextXML` okundu (cümle-düzeyi: tanım + Fig 3/7 atıflı %1.5→%9 + %6-CR + IC-baskın) · Flegal-2012 jamanetwork tam-metin-sayfası web-çekişi (Tablo 3, web-düzeyi — doğrudan-sayfa-okuma borcu) · Zhang/Miech/Wang/Flegal-2010/Hales-DB abstract/core-düzeyi (**Fig-borcu**, taslak-hüküm) · Kranjac-2016 kapalı (abstract + yayıncı-snippeti web-düzeyi, **Fig-borcu**).
- **Uyarı (dürüstlük):** `TITLE_ABS:(A) AND TITLE_ABS:(B)` Europe PMC'de jeton-OR eşleşir (T313-L1'de A4-gürültüsü emsali); bu turda tırnaklı-tam-ibare (`"severe obesity"`, `"age-adjusted"`) kullanıldı; tırnaksız geniş-dizeler (örn. 4374/31509 vuruşlu serbest-metİn AND'leri) tarama-kanıtı DEĞİLDİR, bu kayda hitCount olarak ALINMADI.
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** S01.2 turu T313-K5 adversarial avı: (a) yaş-standardizasyonun şiddetli-kuyruk trendini sıfırladığı/tersine-çevirdiği Fig-kanıtı, (b) SES/kompozisyon-karışımının trendi tamamen açıkladığı ayrıştırma-analizi
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial derleme (birincil çalışma değil); tur S01.2, T313-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Ogden-2014 PMID 24570244 / PMCID PMC4770258, DOI 10.1001/jama.2014.732 · Flegal-2012 PMID 22253363, DOI 10.1001/jama.2012.39 · An-2014 PMID 25002986 / PMCID PMC3913362, DOI 10.1155/2014/185132 · Kranjac-2023 PMID 37251838 / PMCID PMC10213181, DOI 10.1016/j.heliyon.2023.e16210 · Kranjac-2016 PMID 27597540, DOI 10.1016/j.socscimed.2016.08.026 · Zhang-2004 PMID 15536226 · Miech-2006 PMID 17023695 · Wang-2007 PMID 17510091 · Flegal-2010 PMID 20071471 · Hales-DB-2017 PMID 29155689)
- **Tam metne erişildi mi:** kısmen (Ogden + An-ISRN + Kranjac-2023 tam-metin → hüküm üretir; Flegal-2012 Tablo-3 web-çekişi + Kranjac-2016/Zhang/Miech/Wang/Flegal-2010/Hales-DB abstract/web-düzeyi → o kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır (Ogden eTable 1-3 + An Suppl-yok + Kranjac Fig 7-bar-değerleri piksel-düzeyi borcu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T313-K5

## SINIFLANDIRMA

- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; Ogden/An/Kranjac kolları D9-gözetim/ekolojik-trend)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim/ayrıştırma-derlemesi) ; insana ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + standardizasyon/kompozisyon-artefaktı)
- **İlgili hipotez kartı/kartları:** S01.2 şiddetli-obezite kuyruk-ayrışması (T313 yaş-standardize öngörüsü + kompozisyon-artefaktı sorusu); falsifikatör hattı
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM

- **Model sistemi:** Europe PMC REST + yayıncı/NCHS web-tam-metinleri; insan/hayvan/hücre yok (literatür + resmî-istatistik + ayrıştırma-derlemesi)
- **n:** Ogden-2014: 2011-12 n=9.120 (erişkin 5.181, 20+) · An-2014: 2011-12 etkin-n=5.181, 7 dalga 1999-2012 · Kranjac-2023: NHANES 1971-2020 erişkin 20+ (dalga-n'leri bu kayda çekilmedi — borç) · Zhang-2004: n=28.543 erişkin 20-60 · Miech-2006: n=30.417 çocuk 2-18 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler 1971→2023 (Ogden 2003-2012, Flegal 1999-2010, An 1999-2012, Kranjac 1971-2012/1971-2020, Zhang 1971-2000, Miech 1971-2002)
- **Maruziyet / müdahale:** yedi tekrarlanabilir dize (S_K5-P1/P2/P3/P4/Q1/Q3/T7 + D-doğrulamalar, aynen yukarıda) + hedefli tam-metin çekişi (3× fullTextXML + jamanetwork)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) crude + age-standardized eğriyi AYNI Fig/Tab'da veren kaydı çıkar, farkı kilitle; (2) age-adjusted şiddetli-trend yönünü Fig-düzeyinde kilitle (sıfır/ters mi, yukarı mı); (3) kompozisyonun trendi TAMAMEN açıkladığı ayrıştırma-payını kilitle (%100 mü, kısmi mi); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize` yukarıda; tam-metin XML etiket-sıyırma + cümle-penceresi; NCHS 2000-Census direkt-standardizasyon notasyonu (20-39/40-59/60+)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):

- uygulanamaz (tarama + insan-gözetimi/ayrıştırma derlemesi)

Hücre çalışması ise (§3.4):

- uygulanamaz (tarama + insan-gözetimi/ayrıştırma derlemesi)

_(Bu kayıt adversarial tarama-derlemesidir; yukarıdaki iki blok uygulanmaz — boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen; damga 2026-11-04)

| Kol | Tam sorgu | Filtre | hitCount |
|---|---|---|---|
| P1 null-ifade | `TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend` | `PUB_YEAR:[2000 TO 2026]` | **2** (ikisi de konu-dışı: 36645370 Kore-çocuk + 15751521 Jaipur-koroner) |
| P2 grade-3 | `TITLE_ABS:"grade 3 obesity" AND TITLE_ABS:trend` | aynı | **1** (25002986 An-2014) |
| P3 SES | `TITLE_ABS:obesity AND TITLE_ABS:"socioeconomic status" AND TITLE_ABS:"trends" AND TITLE_ABS:NHANES` | aynı | **9** (çoğu konu-dışı) |
| P4 eğitim | `TITLE_ABS:obesity AND TITLE_ABS:disparities AND TITLE_ABS:"educational attainment" AND TITLE_ABS:trend` | aynı | **5** (ABD-NHANES kuyruk-Fig'i YOK) |
| Q1 SES-gradyan | `TITLE:"Trends in the association between obesity and socioeconomic status in U.S. adults: 1971 to 2000"` | — | **3** (15536226 Zhang + 14723911 + 17023695 Miech) |
| Q3 ayrıştırma | `TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)` | `2000-2026` | **23** (SIFIR ABD-NHANES ulusal-ayrıştırması) |
| T7 APC | `TITLE:"age-period-cohort" AND TITLE:obesity` | `2000-2026` | **28** (ABD-erişkin şiddetli-APC YOK) |
| D1/D2/D4 | başlık-doğrulamalar (Kranjac-2023 / Kranjac-2016 / An-2014) | — | **2 / 1 / 1** |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Kranjac-2023 Fig 3 eğri-pikselleri + Fig 7 bar-yükseklikleri okunmadı (cümle-değerleri alındı); Flegal-2012 eFigure dağılım-grafikleri okunmadı; Ogden eTable 1-3 çekilmedi.

### V2. A-kolu — crude vs age-adjusted AYNI-Tablo head-to-head (tam-metin / web-tam-metin düzeyi)

**A1. Ogden-2014 (PMID 24570244, PMC4770258 tam-metin; NHANES 2011-12, n=9.120; 2000-Census direkt-standardizasyon, 20-39/40-59/60+):**

| Sonlanım (20+; %) | Crude %95 CI | Age-adjusted %95 CI | Fark (pp) | Kaynak |
|---|---|---|---|---|
| Obezite (BMI≥30) genel | 35.1 (32.3–38.1) | 34.9 (32.0–37.9) | 0.2 | Tablo 4 |
| Grade 2+3 (BMI≥35) genel | 14.5 (12.8–16.4) | 14.5 (12.8–16.4) | **0.0** | Tablo 5 |
| Grade 3 (BMI≥40) genel | 6.4 (5.2–7.7) | 6.4 (5.2–7.7) | **0.0** | Tablo 5 |
| Grade 3 erkek | 4.4 (2.7–7.0) | 4.4 (2.8–6.8) | 0.0 | Tablo 5 |
| Grade 3 kadın | 8.3 (7.0–9.8) | 8.3 (6.9–9.8) | 0.0 | Tablo 5 |
| Grade 3 siyah | 12.2 (10.4–14.2) | 12.1 (10.3–14.0) | 0.1 | Tablo 5 |
| Grade 3 beyaz | 5.7 (4.2–7.6) | 5.6 (4.1–7.5) | 0.1 | Tablo 5 |
| Grade 3 Hispanik | 5.8 (4.7–7.1) | 5.8 (4.7–7.1) | 0.0 | Tablo 5 |

- Metot aynen: "Obesity estimates for total adults aged 20 years and older were age standardized to the projected estimates of the 2000 US Census by the direct method, using the age groups 20 to 39 years, 40 to 59 years, and 60 years and older. Crude estimates … are also presented."
- Trend-ayar cümlesi (tam-metin §Sonuç, Tablo-dışı): "In sex and race/Hispanic origin adjusted analyses of trends, results were similar to those in the unadjusted analyses (eTable 3)." → cinsiyet/ırk-ayarlı trend ≈ ayarsız trend (2003-2012, genel-obezite).
- Sınır-notu (kuyruk-değil): Tablo 6 ayarsız genel-obezite trendi 2003-04→2011-12 +2.8 pp, p=.09 (NS); yetişkin 60+ +4.4 pp p=.004; bu satır BMI≥30-genelidir, BMI≥40-kuyruk DEĞİLDİR.

**A2. Flegal-2012 (PMID 22253363, JAMA; NHANES 2009-10; aynı 2000-Census standardizasyonu; web-tam-metin-çekişi — doğrudan-sayfa-okuma borcu):**

| Sonlanım (20+; %) | Crude %95 CI | Age-adjusted %95 CI | Fark (pp) | Kaynak |
|---|---|---|---|---|
| Grade 3 (BMI≥40) genel | 6.3 (5.9–6.9) | 6.3 (5.8–6.8) | **0.0** | Tablo 3 |
| Grade 3 erkek | 4.4 (3.7–5.2) | 4.4 (3.7–5.1) | 0.0 | Tablo 3 |
| Grade 3 kadın | 8.2 (7.2–9.3) | 8.1 (7.2–9.3) | 0.1 | Tablo 3 |
| Grade 3 siyah | 13.3 (11.5–15.3) | 13.1 (11.3–15.1) | 0.2 | Tablo 3 |
| Grade 3 beyaz | 5.8 (5.1–6.6) | 5.7 (5.0–6.5) | 0.1 | Tablo 3 |
| Grade 3 Hispanik | 5.0 (3.9–6.4) | 5.0 (4.0–6.2) | 0.0 | Tablo 3 |
| BMI≥35 genel | 15.5 (14.4–16.6) | 15.4 (14.3–16.5) | 0.1 | Tablo 3 |

- 2009-10 age-adjusted obezite: erkek %35.5 (31.9-39.2); kadın %35.8 (34.0-37.7).
- 12-yıllık trend (yaş+ırk-ayarlı OR/yıl): kadın AOR 1.01 (1.00-1.03) p=.07 NS; siyah-kadın p=.04; Meksikalı-kadın p=.046; erkek AOR 1.04 (1.02-1.06) p<.001 (genel-obezite trendi, kuyruk-özgü test DEĞİL — Fig-borcu).

### V3. B-kolu — age-adjusted ŞİDDETLİ-kuyruk TRENDİ (tam-metin düzeyi; null'un doğrudan testi)

**B1. An-2014 ISRN (PMID 25002986, PMC3913362 tam-metin XML; NHANES 7 dalga 1999-2012; 2000-Census direkt-standardizasyon; 2011-12 etkin-n=5.181):**

| Age-adjusted prevalans (Fig 1, 1999-2000 → 2009-10 göreli-değişim) | Sayı | Kaynak |
|---|---|---|
| BMI≥25 | **+%7.2** | Sonuç § + Fig 1 |
| BMI≥30 | **+%17.8** | Sonuç § + Fig 1 |
| BMI≥35 (grade 2+3) | **+%17.6** | Sonuç § + Fig 1 |
| BMI≥40 (grade 3) | **+%33.0** | Sonuç § + Fig 1 |

- 2011-12 age-adjusted düzey (Tablo 2): BMI≥25 erkek %71.1 (68.0-74.2) / kadın %65.5 (61.8-69.3); BMI≥30 erkek %33.3 (30.5-36.2) / kadın %35.8 (32.3-39.4); BMI≥35 erkek %11.8 (9.7-13.9) / kadın %16.7 (14.5-**8.9 [kaynak-dizgi-hatası: üst-sınır alt-sınırdan küçük yazılmış, aynen alındı]**); BMI≥40 erkek %4.3 (2.2-6.3) / kadın %8.0 (6.6-9.5).
- 2011-12 tepe-hücre: siyah-kadın BMI≥25 %81.5 / BMI≥30 %56.4 / BMI≥35 %28.7 / BMI≥40 %15.8 (beyaz-kadına göre +%29/+%73/+%92/+%122).
- Parçalı-lojistik trend (Tablo 3, yıllık OR eβ1): örn. Hispanik-kadın obezite OR 1.03 (1.01-1.04) ≈ +0.6 pp/yıl; çoğu hücre eβ1>1; 2010-sonrası kırılma eβ2'lerin hiçbiri p<.05 değil.
- 2009-10→2011-12: "çoğu ölçü hafif-azaldı ama hiçbiri p<.05 değil"; yazar-hüküm: "leveling-off kanıtı zayıf".

### V4. C-kolu — kompozisyon/SES TAM-açıklama testi (ayrıştırma + gradyan)

**C1. Kranjac-2023 (PMID 37251838, PMC10213181 tam-metin; NHANES 1971-2020, erişkin 20+; Firebaugh-lineer + Kitagawa-cebirsel ayrıştırma; şiddetli-obezite = BMI≥40 — Yöntem § aynen):**

| Ayrıştırma-sonucu (tam-metin cümle-düzeyi, Fig-atıflı) | Sayı / yön | Kaynak |
|---|---|---|
| Şiddetli-obezite düzeyi | %1.5 (1971/74) → **%9 (2017/20)**; kadın %2.5 → **%12** | Sonuç § (Fig 3 atfı) |
| Erkek 1976/80→1999/2000 artış | obezite +%83; şiddetli **+%326** | Sonuç § |
| Kadın 1976/80→1999/2000 artış | obezite +%58; şiddetli **+%161** | Sonuç § |
| Ortalama BMI 1971→2020 | 25.7 → 29.8 (**+%16**) | Sonuç § |
| IC (intra-kohort: bireyler ağırlaşıyor) | **baskın** (ortalama-BMI + obezite + şiddetli-obezite üçünde) | Özet + Sonuç § (Fig 7 atfı) |
| CR (kohort-yenileme) şiddetli-pay | **%6** (tüm kompozisyon-farkları ayarlı model, 5. bar) | Tartışma § (Fig 7 atfı) |
| Sosyodemografik-ayar etkisi | ayar-sonrası geç-kohortlar DAHA-YÜKSEK obezite (kompozisyon açıklamıyor) | Sonuç § |
| Beslenme-değişimi etkisi | **ihmal-edilebilir** (3. bar) | Sonuç § |
| Fiziksel-aktivite etkisi | şiddetli-artışın BİR-KISMINI açıklar; ortalama/obezitede değil (4. bar) | Sonuç § |

**C2. Kranjac-2016 (PMID 27597540, Soc Sci Med; NHANES 1971-2012, 20+; aynı ayrıştırma-ailesi; kapalı — abstract + yayıncı-snippeti web-düzeyi, Fig-borcu):**

| Kompozisyon/diyet/aktivite-değişimine atfedilen pay | Sayı (web-düzeyi) | Kaynak |
|---|---|---|
| Obezite-artışı payı | **%2.8** (küçük-kısım) | yayıncı-snippeti |
| Log-BMI-artışı payı | **%24.0** (ılımlı-pay) | yayıncı-snippeti |
| Morbid-obezite-artışı payı | **%40.5** (hatırı-sayılır-pay; **tavan-kompozisyon-sayısı, eşik-borcu: BMI≥35 mi ≥40 mı tam-metin-Yöntem'den çekilmedi**) | yayıncı-snippeti |
| Yön-hüküm (abstract-düzeyi) | artış ÖNCELİKLE intra-kohort (tüm yaş/kohorta yayılmış bireysel-ağırlaşma); kohort-yenileme takviye-güçlendirir | Abstract |

**C3. İşgücü-dışı web-ayrıştırmalar (çalışma-kâğıdı/web-düzeyi — Fig-borcu, yön-kanıtı):**

| Analiz | Kompozisyon-payı | Kaynak |
|---|---|---|
| FTC çalışma-kâğıdı (ABD demografik-yapı → ortalama-BMI) | demografik-kompozisyon **<%7**; etkileşim %1.5; geri-kalan grup-içi-değişim | wp318 PDF-snippeti |
| Springer-2006 (ırk/etnik + yaş-dağılımı → obezite-artışı, 25-yıl) | **~%10** | SpringerLink-snippeti (Europe-PMC başlık-araması hitCount=0 → Europe-PMC-dışı) |

**C4. SES-gradyan kolları (abstract/core-düzeyi — Fig-borcu, taslak-hüküm):**

| Aday | Sonlanım (abstract aynen) | Sayı | Kaynak |
|---|---|---|---|
| Zhang-2004 (PMID 15536226; n=28.543, 20-60 yaş, NHANES I/II/III/1999-2000; eğitim <lise/lise/üniversite) | SES-obezite-farkı 1970'lerde **%50 göreli-fark** → 1999-2000'de **%14**; OR'lar 1'e yakınsadı; çoğu alt-grupta BMI-SES katsayısı zayıfladı | fark: −36 puan göreli | Abstract |
| Miech-2006 (PMID 17023695; n=30.417, 2-18 yaş, 1971-2002; PIR-tertilleri) | düşük-SES ayarlı-OR (orta-SES ref): 0.79 / 1.08 / 1.24 / 1.04 (I/II/III/1999-2002); yüksek-SES: 0.66 / 0.60 / 0.42 / 0.99; ergen-erkek düşük/yüksek-prevalans-oranı 2.5→1.1; kız 3.1→1.6 (1988-94→1999-2002) | gradyan-sönümlenmesi | Abstract |
| Wang-2007 derleme (PMID 17510091) | erişkin obezite %13 (1960'lar) → **%32 (2004)**; yıllık-artış gruplar-arası 0.3-0.9 pp; 2015-projeksiyon %75 fazla-kilo/%41 obez | +19 puan | Abstract |
| Flegal-2010 (PMID 20071471) | 2007-08 age-adjusted: genel %33.8 (31.6-36.0); erkek %32.2 / kadın %35.5; kadın AOR 2007-08 vs 1999-2000: 1.12 (0.89-1.32) NS; erkek 1.32 (1.12-1.58) lineer | — | Abstract |
| Hales-DB-2017 (PMID 29155689) | 2003-04→2013-14 çocuk-değişim-YOK, erişkin-artış; 2015-16 kesit-raporu | yön | Abstract (NCHS-web standardizasyon-notu borcu) |

- **Dağılım ölçüsü:** A-kolu Tablo-%95-CI (yukarıda) · B-kolu Fig-göreli-% + Tablo-OR (%95 CI) · C1 tam-metin-cümle (Fig 7 bar-CI'ları çekilmedi — borç) · C2-C4 abstract/web (dağılım YOK)
- **Baz değer ve mutlak ölçek (K8):** A1: 2011-12 grade-3 %6.4 · A2: 2009-10 grade-3 %6.3 · B1: 1999-2000-bazlı göreli Fig 1 (mutlak-baz Fig-pikseli borcu; 2011-12 mutlak Tablo 2'de) · C1: şiddetli-baz %1.5 (1971/74)
- **Doz–yanıt (K4):** yok ; monotonik mi yok (trend-serileri; An-Fig-1 monoton-yükseliş 2009-10'a dek, 2011-12 NS-geri-çekilme) ; eğrinin şekli —
- **Zaman seyri:** A: tek-kesit head-to-head (2011-12 / 2009-10) · B: 1999→2012 (7 dalga) · C: 1971→2020
- **Etki büyüklüğü (standardize):** hesaplanmadı (ayrıştırma-yüzdeleri yazarın pay-metriğidir: %2.8/%24.0/%40.5/%6)
- **Dropout / kayıp veri:** kesitsel-ağırlıklı anketler; An-2014: 57 gebe + 322 ölçüm-eksik dışlandı (n=5.481→5.181); yanıtsızlık-trendi bu kaydın konusu DEĞİL (T305-B1'e ait, taşınmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** An-Fig-1/2 piksel-değerleri okunmadı (göreli-% metinden alındı) · Kranjac-Fig-3 eğri-pikselleri + Fig-7 bar-yükseklikleri okunmadı · Flegal-eFigure dağılım-grafikleri okunmadı · Ogden-eTable-1/2/3 çekilmedi.

### V5. NULL-AVI SONUCU (P1/P2/P4/T7/Q3 negatif-sonuçlar) ★

- ★ **P1 (doğrudan null-ifade avı):** `TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend` → hitCount=**2**, ikisi de konu-dışı → 2000-2026 başlık/özet-uzayında "age-adjusted şiddetli-trend SIFIRLANDI" iddiası YOK (dilim-kısıtı, yokluk-kanıtı değil; ama avın en-güçlü-doğrudan-vuruşu boş-döndü).
- ★ **P2:** tek-vuruş An-2014'tür ve age-adjusted kuyruk-trendi YUKARI verir (+%33.0) → P2 avı null DEĞİL, null-karşıtı döndü.
- ★ **Q3:** 23 ayrıştırma-vuruşunda SIFIR ABD-NHANES ulusal-ayrıştırması → "kompozisyon-tam-açıklar" iddiası Europe-PMC-başlık-uzayında YOK; ABD-kanıtı web-gri-literatürde (C2/C3).
- ★ **T7:** 28 APC-vuruşunda ABD-erişkin şiddetli-obezite APC'si YOK → yaş-etkisi-periyot-etkisinden-ayrıştırıp trendi-sıfırlayan kohort-çözümü başlık-uzayında YOK.
- ★ **Sınır-tavan notu:** kompozisyon-lehine EN-YÜKSEK sayı Kranjac-2016 morbid **%40.5**'tir (web-düzeyi, eşik-borcu) — %100-TAM-açıklamanın YARISINDAN-azı; güncel-uzatmada (2023) şiddetli-pay **%6**'ya iner.

### V6. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- Flegal-2012: Tablo 3 sayıları web-çekişi düzeyindedir (bu dosyaya aynen alındı ama **doğrudan-sayfa-okuma borcu** duruyor) + Tablo 4 grade-özgü-trend-testleri (kadın/erkek grade-3 AOR var mı — çekilmedi) + eFigure-1/6 BMI-dağılım-kaymaları + eTable → Stage-3'e borç.
- Kranjac-2016 (PMID 27597540): tam-metin Yöntem (morbid-eşik BMI≥35/≥40 + %2.8/%24.0/%40.5 Tablo-payları + Fig'ler) → kapalı-erişim borcu (kütüphane).
- Kranjac-2023: Fig 3 eğri-pikselleri + Fig 7 beş-bar-yükseklikleri + Tablo 1 yaşam-tarzı-sayıları + dalga-n'leri → borç (cümle-değerleri alındı, bar-CI yok).
- Zhang-2004: eğitim-tabakalı trend-Tablosu (OR-serisi + %50→%14 Fig'i) → borç.
- Miech-2006: PIR-tertil trend-Tablosu (OR-serileri + 2.5→1.1/3.1→1.6 oran-Fig'i) → borç.
- Wang-2007: disparite-trend Tabloları → borç (derleme, birincil-Fig taşımaz).
- Flegal-2010/Hales-DB-2017: yaş-standardizasyon-notu + Tablo-değerleri (Hales-DB NCHS-sayfası ham-vs-adjusted notu) → borç.
- FTC-wp318 + Springer-2006: tam-metin Yöntem/Tablolar (<%7 / ~%10 payları) → borç (gri-literatür).
- Ogden-eTable-3 (cinsiyet/ırk-ayarlı trend-testleri) → borç (metin-cümlesi alındı, test-Tablosu yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Doğrudan head-to-head: 2009-10'da grade-3 crude=%6.3 vs adjusted=%6.3 (Flegal-T3, web-düzeyi); 2011-12'de %6.4 vs %6.4 (Ogden-T5, tam-metin). Yaş-standardizasyonun DÜZEY-etkisi ≈0 pp'dir (tüm alt-grup Δ ≤0.2 pp). Mekanizma-tavanı: standardizasyon DÜZEYDE sıfırlayacak bir fark üretmez.
  - (V3) Doğrudan trend-testi: age-adjusted grade-3 1999-2000→2009-10 **+%33.0 göreli** (An-Fig-1, tam-metin) — null-hipotezin (sıfır/ters-trend) Fig-düzeyi REDDİDİR.
  - (V4) Ayrıştırma-tavanı: kompozisyon payı morbid-kuyrukta bile %40.5'i geçemez (2016, web-düzeyi, eşik-borcu); uzatılmış-pencerede (1971-2020) şiddetli-pay %6'ya iner ve IC baskındır (2023, tam-metin). TAM-açıklama (%100) hiçbir pencerede BULUNAMADI.
  - (V5) Null-ifade avı boş-döndü (P1=2 konu-dışı; Q3'te ABD-ayrıştırması yok; T7'de ABD-APC yok).
  - (V4-C4) SES-gradyanı sönümlenirken (%50→%14; 2.5→1.1) TÜM-SES'te artış → kompozisyon-kayması trendi TAŞIYAMAZ (abstract-düzeyi, taslak).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Crude≈adjusted DÜZEY-eşitliği, TREND-eşitliğinin kanıtı DEĞİLDİR (A-kolu tek-kesittir; B-kolu trendi ayrı-test eder — ikisi birlikte okunmalı, biri diğerinin yerine geçmez).
  - An-Fig-1'in +%33.0'ı S01.2'nin 2000→2023 kuyruk-trendi DEMEK DEĞİLDİR (pencere 1999→2009-10; BMI≥40-erişkin; T305'in 2013-23 db508-serisiyle birebir-toplanamaz).
  - Kranjac-%40.5 "kompozisyon önemsiz" DEMEK DEĞİLDİR (morbid-kuyrukta hatırı-sayılır-pay; ama TAM-değil; 2023-güncellemesiyle %6'ya iner — pencere/tanım-bağımlı).
  - P1-boşluğu "null-ifade literatürde YOKTUR" DEMEK DEĞİLDİR (duyarlılık-tavanı: tam-metinde "age-standardized" geçen ama başlık/özete yazmayan kayıtlar KAÇAR; örn. Flegal-Tablo-3 bu P1-dizesine takılmaz).
  - Kranjac-IC-baskınlığı NEDENSEL-mekanizma DEMEK DEĞİLDİR (IC "bireyler ağırlaşıyor" muhasebesidir; HANGİ maruziyetin ağırlaştırdığını söylemez).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama-derlemedir; aday üretmez. A-kolu kesitsel-gözetim karşılaştırması, B-kolu gözetim-trendi, C-kolu ekolojik/cebirsel ayrıştırmadır (maruziyet-manipülasyonu yok; ayrıştırma-payları nedensel-pay DEĞİL, muhasebe-payidir).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** A/B ABD-temsilî ÖLÇÜLMÜŞ boy-kilo (dış-geçerlik ABD-erişkin için güçlü); C-ayrıştırma ABD-ulusal (güçlü) ama kohort-muhasebesi bireysel-tahmine taşınamaz (mesafe BÜYÜK); SES-kolları abstract-düzeyi (mesafe BÜYÜK).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:**
  - Ogden-2014: "2003-04→2011-12 genç/erişkin obezitede genel-değişim-YOK; 2-5 yaş -%5.5 (p=.03), 60+-kadın +%6.6 artış; çoklu-karşılaştırma-düzeltmesiz, dikkatle yorumlayın" (tam-metin-hüküm).
  - Flegal-2012: "2009-10 obezite erkek %35.5/kadın %35.8; 2003-08'e göre değişim-YOK; 12-yıllık kadın-trend NS (p=.07), erkek-trend anlamlı (p<.001)" (abstract + web-metin-hüküm; Tablo-3 sayıları web-düzeyi).
  - An-2014: "leveling-off kanıtı zayıf (thin); 2011-12 düşüşleri NS; yakın-izlem gerekli" (tam-metin-hüküm).
  - Kranjac-2023: "IC baskın (tüm-bireyler-ağırlaşıyor); CR küçük-pozitif (şiddetlide takviye); evrensel-önleme + seçili/hedefli-önleme birleşmeli" (abstract + tam-metin-hüküm).
  - Kranjac-2016: "artış öncelikle intra-kohort (yayılmış-bireysel-ağırlaşma); kohort-yenileme takviye-güçlendirir; tüm-yaş/kohorta geniş-hedefleme" (abstract-hüküm; %paylar web-snippeti).
  - Zhang-2004: "SES-obezite-ilişkisi zayıfladı; bireysel-özellikler ana-neden-olamaz; sosyal-çevresel-faktörler + tüm-SES-hedefleme" (abstract-hüküm).
  - Miech-2006: "SES-aşırı-kilo-ilişkisi karmaşık/zamana-bağımlı; gelir-farkı-hedefli-çabalar ırk-farkını tek-başına kapatamaz" (abstract-hüküm).
  - Wang-2007: "30-yılda alarm-artış; cinsiyet/yaş/SES/etnik-ilişkiler karmaşık-dinamik; popülasyon-programları gerekli" (abstract-hüküm).
  - FTC-wp / Springer-2006: "demografik-kompozisyon <%7 / ~%10; artış grup-içi-sürüşlü" (web-snippet-hüküm; Fig-borcu).
  - Zhang/Miech/Wang/Flegal-2010/Hales yazar-detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
- **Veriyle uyumlu mu:** Ogden-Tablo-4/5 evet (crude/adjusted çiftleri metin-metotla birebir) · An-Fig-1 evet (göreli-% + Tablo-2 mutlakları aynı-yönlü) · Kranjac-2023 kısmen (cümle-değerleri Fig-atıflı ama bar-pikseli doğrulanmadı) · **Fark nerede:** Flegal-Tablo-3 + Kranjac-2016-%paylar + C3 + C4 için Fig-borcu kapatılmadan uyum-hükmü VERİLEMEZ.
- **Av-sonucu hükmü (bu kaydın sorusu):** standardizasyon-null hattı V2+V3'te, kompozisyon-tam-açıklama hattı V4'te ARANAN YÖNDE BULUNAMADI; en-güçlü-karşı-sayılar bile eşiğin altında kaldı (Δ≈0 düzey-farkı; +%33.0 age-adjusted-yükseliş; %40.5-tavan-kısmi-pay → %6-güncel-pay).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:**
  - (i) P1/P2/P3/P4 TITLE_ABS-başlık/özet-düzeyindedir; tam-metinde "age-standardized" geçen ama başlık/özete yazmayan kayıtlar KAÇAR (duyarlılık-tavanı; Flegal-Tablo-3 emsali — P1'e takılmadı, web'den yakalandı). Av "literatürde yok" DEĞİL "başlık/özet-uzayında yok" der.
  - (ii) Üç kol farklı-kanıt-seviyesindedir (A-tam-metin + B-tam-metin + C-karma-açık/kapalı/gri) — tek-kayıtta toplanması sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR.
  - (iii) A-kolu tek-kesit head-to-head'lerdir (2009-10 / 2011-12); standardizasyonun TREND-eğim farkı bu Tablolardan OKUNAMAZ (eğim-farkı için ham-vs-adjusted EĞRİ-çifti gerekir — NCHS-DB ham-serisi borcu).
  - (iv) B-kolu penceresi 1999→2009-10'dur (S01.2'nin 2000→2023 kuyruk-penceresiyle birebir DEĞİL); 2011-12 NS-geri-çekilmesi + 2021-23 GLP-1/yant-baskısı bu dosyada AÇILMADI (T305-B1/B2'ye ait).
  - (v) C-kolu kohort-ayrıştırması yaş-standardizasyon DEĞİLDİR (IC/CR-muhasebesi; standardizasyon-null sorusuna dolaylı-vekil — kategori-kayması uyarısı).
  - (vi) Flegal-Tablo-3 sayıları arama-motoru-tam-metin-çekişidir (doğrudan-sayfa-okuma + JAMA-PDF-çapraz-doğrulama borcu); An-Tablo-2 kadın-BMI≥35-CI'ı kaynak-dizgi-hatalıdır (14.5–8.9; aynen alındı, düzeltilmedi).
  - (vii) TEK tarama-günü (2026-11-04), TEK bibliyografik-veritabanı + web; tekrar-taranabilirlik için tam-sorgular V1'de aynen korundu.
- **İstatistik sorunları:** Ogden-2011/12 grade-3 alt-hücrelerinde RSE>%30 bayraklı CI'lar (Tablo-5 d/e dipnotları; örn. Asyalı-hücre n<10) → alt-grup-Δ'lar güç-sınırlı · An-2011-12 erkek-grade-3 CI geniş (2.2-6.3) · Kranjac-Fig-7 bar-CI'ları çekilmedi (CR-%6'nın belirsizliği bilinmiyor) · Ogden-Trend-testleri çoklu-karşılaştırma-düzeltmesiz (yazar-beyanlı) · C2/C3/C4'te bu dosyada test-istatistiği açılmadı (Fig-borcu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Ogden/An: NCHS-intramural + Illinois-üniversitesi (An: çıkar-yok-beyanı); Kranjac-2023: Heliyon-açık (fon-beyanı çekilmedi — borç); Kranjac-2016: Soc-Sci-Med (fon-borcu); Zhang/Miech/Wang: çıkarılmadı (Fig-borcu ile); FTC-wp gri-literatür (hakem-denetimi-borcu).
- **Tekrarlanabilirlik (K10):** A-kolu iç-tutarlı (iki bağımsız Tablo — Flegal-2009-10 + Ogden-2011-12 — aynı Δ≈0 örüntüsü; yön-tekrarı GÜÇLÜ) · B-kolu tek-kaynak (An-Fig-1; NCHS-DB-çaprazı borç) · C-kolu 2016→2023 AYNI-ekip-güncellemesi (yön-tutarlı: IC-baskın; pay-büyüklüğü pencere-bağımlı %40.5→%6) ama bağımsız-ekip-tekrarı bu dosyada YOK → bağımsız-tekrar KISMEN.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "yaş-standardizasyon şiddetli-kuyruk-trendini sıfırlar/tersine-çevirir" (V2: düzey-Δ≈0 + V3: age-adjusted +%33.0 + V5: null-ifade-boşluğu) ; "SES/kompozisyon-karışımı kuyruk-trendini TAMAMEN açıklar" (V4: tavan %40.5-kısmi → güncel %6; IC-baskın; SES-gradyanı-sönümlenirken-tüm-SES-artışı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "ham-kuyruk-trendin 1999→2023 seyri" (bu kayıt ham-trendi test etmez — T305/T311'in işi; A-kolu tek-kesit, B-kolu 2009-10'da biter) ; "2021-23 baskı/yant-artefaktı" (T305-B1/B2'ye ait, buraya taşınmadı) ; "kuyruk-mekanizması" (S01.2 mekanizma-yarısı AÇIK kalır)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Flegal-2012 JAMA-sayfası doğrudan-okuma (Tablo 3-4 + eFigure/eTable; grade-özgü-trend-AOR borcu) · Kranjac-2016 tam-metin (morbid-eşik + %pay-Tabloları; kütüphane-borcu) · Kranjac-2023 Fig-3/7 piksel-doğrulama + Tablo-1 · NCHS-DB ham-vs-adjusted şiddetli-serisi (Hales-DB-288 sayfası + E-Stat) · Ogden-eTable-3 (ayarlı-trend-testleri) · Zhang-2004/Miech-2006 trend-Tabloları · FTC-wp318 tam-metin + Springer-2006 tam-metin
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) ham-vs-age-adjusted ŞİDDETLİ-kuyruk EĞRİ-çifti (aynı-Fig'de iki-eğri; NCHS-DB/E-Stat + yazar-verisetiyle türetim) + BMI≥40-formal-kompozisyon-ayrıştırması (2000→2023 penceresi; Kranjac-metodunun S01.2-penceresine uygulanması) + SES-tabakalı şiddetli-kuyruk-trend Fig'i (70+-SES + eğitim-tabakası; T305-borcuyla birleşebilir)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend
  &filter=PUB_YEAR:[2000 TO 2026]&format=json&pageSize=25&resultType=core
# hitCount=2 (2026-11-04) · isabetler: 36645370 (Kore-cocuk, ABD-disi) + 15751521 (Jaipur-koroner, konu-disi)
# ABD-NHANES null-iddiasi BASLIK/OZET-duzeyinde YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:"grade 3 obesity" AND TITLE_ABS:trend
  &filter=PUB_YEAR:[2000 TO 2026]&format=json&pageSize=25&resultType=core
# hitCount=1 (2026-11-04) · isabet: An-2014, PMID 25002986 (age-adjusted kuyruk-trendi YUKARI)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:obesity AND TITLE_ABS:"socioeconomic status" AND TITLE_ABS:"trends" AND TITLE_ABS:NHANES
  &filter=PUB_YEAR:[2000 TO 2026]&format=json&pageSize=25&resultType=core
# hitCount=9 (2026-11-04) · cogunlugu konu-disi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)
  &filter=PUB_YEAR:[2000 TO 2026]&format=json&pageSize=25&resultType=core
# hitCount=23 (2026-11-04) · SIFIR ABD-NHANES ulusal-ayristirmasi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE:"age-period-cohort" AND TITLE:obesity
  &filter=PUB_YEAR:[2000 TO 2026]&format=json&pageSize=25&resultType=core
# hitCount=28 (2026-11-04) · ABD-eriskin siddetli-APC YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4770258/fullTextXML
# Ogden-2014 · n=9.120 · Tablo 4/5 (crude vs age-adjusted: grade-3 6.4 vs 6.4; grade2+3 14.5 vs 14.5)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3913362/fullTextXML
# An-2014 ISRN · 7 dalga 1999-2012 · Fig 1 (age-adjusted gorece: +7.2/+17.8/+17.6/+33.0) · Tablo 2/3

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10213181/fullTextXML
# Kranjac-2023 · NHANES 1971-2020 · siddetli (BMI>=40) %1.5->%9 (kadin %2.5->%12) · IC-baskin · CR %6 (Fig 7)

WEB (birincil + gri, Europe-PMC-disi):
- https://jamanetwork.com/journals/jama/fullarticle/11049393 (Flegal-2012: Tablo 3 crude/adjusted ciftleri — web-cekisi, dogrudan-sayfa borcu)
- https://digitalcommons.chapman.edu/sociology_articles/44/ (Kranjac-2016: %2.8/%24.0/%40.5 — web-duzeyi, tam-metin borcu)
- https://www.ftc.gov/sites/default/files/documents/reports/decomposing-american-obesity-epidemic/wp318.pdf (<%7 kompozisyon — web-duzeyi)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4770258/ (Ogden-2014 PMC aynasi — capraz-dogrulama)
```

(End of file — T313-K5, 2026-11-04)
