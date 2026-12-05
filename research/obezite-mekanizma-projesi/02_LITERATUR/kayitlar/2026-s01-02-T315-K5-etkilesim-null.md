# ÇALIŞMA KAYDI — S01.2 T315-K5 ADVERSARİAL KARŞI-KANIT AVI (ırk×SES-etkileşim-null + SES-kompozisyon-tam-açıklama)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "şiddetli-obezite sürücüsü ırk×SES-etkileşiminde yoğunlaşır". Bu kayıt SADECE hipotezi SIFIRLAYAN kanıtı taşır: (a) etkileşimi SIFIRLAYAN en güçlü Fig-düzeyli kanıt (tabakalar-arası homojen-eğim, p-interaction NS), (b) SES-farkını TAMAMEN açıklayan kompozisyon-artefaktı.
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsize Fig-borcu yazıldı, sayı UYDURULMADI. **Lehte-bulgular bu kayda YAZILMADI** (etkileşim-lehine heterojenlik sayıları — örn. Cromer-2026 PLOS etkileşim-doğrulaması, 42823591 anlamlı çevre×ırk-etkileşimleri — hedef-kayıt T315-L1'indir; buraya destek olarak taşınmadı; yalnızca "lehte → yazılmadı" notu düşüldü).
> **Dürüstlük notu (av-sonucu):** Formal ırk×SES-etkileşim-null Fig'i (p-interaction NS + homojen şiddetli-eğim + hangisi-baskın testi) BULUNAMADI. En güçlü head-to-head homojenlikler ırk-boyutunda (Ogden 3-bant aralık<2SE) ve SES-boyutunda (PIR-tabakası iç-hesabı + Zhang/Miech gradyan-sönümlenmesi) kurulur; ÇARPIM-terimi hiçbir dilimde YOKTUR. Kompozisyon-tavanı morbid-kuyrukta bile %40.5-kısmi (2016, web-düzeyi) ve güncel-şiddetlide %6 (2023, tam-metin) bulunur, TAM-açıklamayı REDDEDER. Yani bu K5 saldırı-hattı doğrudan testte TUTMADI — sonuç aşağıda sayıyla kayıtlıdır.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — Ogden/db360/An sayıları tam-metin düzeyinden (bu turda künye-doğrulandı, hücre-değerleri T311-K5/T313-K5 tam-metin okumasından devir); kapalı-erişim adaylardan sayı UYDURULMADI (abstract-düzeyi sayılar kaynağıyla işaretli, Fig-borcu).

---

## ARAMA KÜNYESİ (S01.2 T315-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST (`resultType=core`) + web (jamanetwork tam-metin sayfası, Chapman-digitalcommons, FTC, CDC/NCHS birincil dokümanları), 2000–2026
- **S_K5-L1 (tohum, T315-L1'den aynen devir, bu turda yeniden doğrulandı):** `TITLE_ABS:(severe obesity) AND TITLE_ABS:(race OR ethnic OR socioeconomic) AND TITLE_ABS:(trend OR disparity)` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 78** (2026-11-04, `resultType=core`, `pageSize=100`; tırnaksız jeton-dize; ~69'u konu-dışı jeton-eşleşme)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(severe%20obesity)%20AND%20TITLE_ABS:(race%20OR%20ethnic%20OR%20socioeconomic)%20AND%20TITLE_ABS:(trend%20OR%20disparity)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core`
- **S_K5-A1 (etkileşim-ifade avı, tırnaklı):** `TITLE_ABS:"severe obesity" AND TITLE_ABS:interaction` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 169** (2026-11-04, `resultType=core`, `pageSize=5`; ilk-sıra: polifenol-RCT, TRE-metabolik-adaptasyon, pannikülektomi — tamamı konu-dışı; ırk×SES-etkileşim Fig'i YOK)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%22severe%20obesity%22%20AND%20TITLE_ABS%3Ainteraction%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core`
- **S_K5-B1 (ırk×etkileşim):** `TITLE_ABS:obesity AND TITLE_ABS:(race OR ethnic) AND TITLE_ABS:(interaction OR "effect modification")` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 892** (2026-11-04, `resultType=core`, `pageSize=5`; jeton-OR gürültülü; S01.2-relevan isabetler: Cromer-2026 PLOS heterojenlik-doğrulaması [lehte → yazılmadı] + 42823591 çevre×ırk-etkileşimi [ekolojik, şiddetli-değil → Fig-borcu])
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3Aobesity%20AND%20TITLE_ABS%3A(race%20OR%20ethnic)%20AND%20TITLE_ABS%3A(interaction%20OR%20%22effect%20modification%22)%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core`
- **S_K5-B2 (SES×etkileşim):** `TITLE_ABS:obesity AND TITLE_ABS:(socioeconomic OR income OR education) AND TITLE_ABS:interaction` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 1173** (2026-11-04, `resultType=core`, `pageSize=5`; tamamı jeton-OR gürültüsü — ilk-sıra Feel4Diabetes-Avrupa-çocuk, sistematik-derleme, kültürlerarası-görüş; ABD-şiddetli ırk×SES-etkileşim Fig'i YOK)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3Aobesity%20AND%20TITLE_ABS%3A(socioeconomic%20OR%20income%20OR%20education)%20AND%20TITLE_ABS%3Ainteraction%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core`
- **S_K5-A2 (TITLE-düzeyi etkileşim):** `TITLE:"interaction" AND TITLE:obesity` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 486** (2026-11-04; ilk-sıra: uyku-obezite, erkek-üreme-yaşlanması, fiziksel-aktivite-bağırsak-beyin — ırk×SES şiddetli-trend Fig'i YOK)
- **S_K5-A3 (heterojenlik-doğrulama, lehte-kapanış):** `TITLE:"Heterogeneous associations of socioeconomic status with metabolic disease"` → **hitCount 2** (2026-11-04; isabet: Cromer vd. 2026 PLOS ONE, PMID 42418390 / PMCID PMC13345235, DOI 10.1371/journal.pone.0351075 + medRxiv-önbaskı; ırk×SES heterojenliğini DOĞRULAR → lehte, VERİ'ye sayı alınmadı)
- **S_K5-B4 (grade-3 trend):** `TITLE_ABS:"grade 3 obesity" AND TITLE_ABS:trend` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 1** (2026-11-04; isabet: An-2014 PMID 25002986 — age-adjusted kuyruk-trendi YUKARI, null-karşıtı)
- **S_K5-Q3 (ayrıştırma, T313'ten devir):** `TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)` + filtre `2000-2026` → **hitCount 23** (T313-K5 V1'de 2026-11-04 çekildi; SIFIR ABD-NHANES ulusal-ayrıştırması; ABD-kanıtı web-gri-literatürde)
- **S_K5-P3 (SES-trend, T313 ile tutarlı):** `TITLE_ABS:obesity AND TITLE_ABS:"socioeconomic status" AND TITLE_ABS:"trends" AND TITLE_ABS:NHANES` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 9** (2026-11-04, `resultType=core`; çoğu konu-dışı)
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:24570244 (Ogden-2014) → 1 · EXT_ID:25002986 (An-2014) → 1 · EXT_ID:37251838 (Kranjac-2023) → 1 · EXT_ID:38105679 (WIC-2024) → 1 · EXT_ID:42418390 (Cromer-2026) → 1 (PMCID PMC13345235, `inPMC=Y`)
- **Tam-metin erişimi:** Cromer-2026 `PMC13345235/fullTextXML` okundu (116.671-karakter metin; etkileşim-cümleleri lehte-hüküm → VERİ'ye sayı alınmadı) · 42823591 kapalı-erişim (`inPMC=N`; abstract/core-düzeyi → **Fig-borcu**) · Ogden-2020 `PMC7455882/fullTextXML` bu turda HTTP-500 verdi (hücre-değerleri T311-K5 PMC-HTML tam-metin okumasından devir + künye T311-K5'te `EXT_ID:32857101` hitCount=1 doğruluydu) · Ogden-2014/Kranjac-2023/An-2014 hücre-değerleri T313-K5 tam-metin okumasından devir (bu turda EXT-künye yeniden doğrulandı) · Flegal-2012 Tablo-3 web-çekişi düzeyinde devir (**doğrudan-sayfa-okuma borcu**)
- **Uyarı (dürüstlük):** `TITLE_ABS:(A) AND TITLE_ABS:(B)` Europe PMC'de jeton-OR eşleşir (S_K5-B1 892 + S_K5-B2 1173 vuruşun çoğu farmakoloji/uyku/üreme-derlemesidir); tırnaklı-dizeler (S_K5-A1 169, S_K5-B4 1) duyarlı ama ırk×SES-çarpım-terimi taşımaz. Av "literatürde yok" DEĞİL "başlık/özet-uzayında formal-etkileşim-Fig'i yok" der.
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** S01.2 turu T315-K5 adversarial avı: (a) ırk×SES-etkileşimini sıfırlayan en güçlü Fig/Tab-kanıtı (tabakalar-arası homojen-eğim, p-interaction NS), (b) SES-farkını tamamen açıklayan kompozisyon-artefaktı
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial derleme (birincil çalışma değil); tur S01.2, T315-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Ogden-2020 DOI 10.1001/jama.2020.14590 / PMID 32857101 / PMCID PMC7455882 [T311-K5 devri] · Hales-db360 NCHS Data Brief 360, DOI yok [T311-K5 devri] · Ogden-2014 PMID 24570244 / PMCID PMC4770258 [T313-K5 devri] · Flegal-2012 PMID 22253363 [T313-K5 devri] · An-2014 PMID 25002986 / PMCID PMC3913362 [T313-K5 devri] · Kranjac-2023 PMID 37251838 / PMCID PMC10213181 [T313-K5 devri] · Kranjac-2016 PMID 27597540 [T313-K5 devri] · Zhang-2004 PMID 15536226 [T313-K5 devri] · Miech-2006 PMID 17023695 [T313-K5 devri] · WIC-2024 PMID 38105679 [T315-L1 devri] · Mississippi-2025 PPR1014028 [T315-L1 devri] · Cromer-2026 PMID 42418390 / PMCID PMC13345235 [lehte, sayı yok] · 42823591 J Racial Ethn Health Dispar 2026, DOI 10.1007/s40615-026-03200-x [kapalı, Fig-borcu])
- **Tam metne erişildi mi:** kısmen (Cromer-2026 tam-metin → lehte-hüküm, VERİ'ye sayı alınmadı; A/B-kolu hücre-değerleri T311-K5/T313-K5 tam-metin okumasından devir → hüküm üretir; kapalı-erişim kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T315-K5

## SINIFLANDIRMA

- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; A-kolları D9-gözetim, B-kolları D9-gözetim/ayrıştırma, iç-hesap çapası D4/E3-devri)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim/ayrıştırma-derlemesi) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + etkileşim-null/kompozisyon-artefaktı)
- **İlgili hipotez kartı/kartları:** S01.2 şiddetli-obezite kuyruk-ayrışması, ırk × SES-etkileşim-sorusu (etkileşim-terimi / tabakalı-eğim / hangisi-baskın); falsifikatör hattı
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM

- **Model sistemi:** Europe PMC REST + yayıncı/NCHS web-tam-metinleri + T311-K5/T313-K5/T315-L1 tam-metin-devirleri; insan/hayvan/hücre yok (literatür + resmî-istatistik + ayrıştırma-derlemesi)
- **n:** S_K5-L1: 78 vuruş (tek-dilim) · S_K5-A1: 169 · S_K5-B1: 892 · S_K5-B2: 1173 · S_K5-A2: 486 · S_K5-A3: 2 · S_K5-B4: 1 · S_K5-Q3: 23 (T313 devri) · S_K5-P3: 9 ; A-kolu analitik-n: Ogden-2020 NHANES 1999–2018 n=92.759 gebe-dışı ölçülmüş (T311-K5 devri) · db360 2017–18 kesit + 10-dalga trendi (T311-K5 devri) · Ogden-2014 2011–12 n=9.120 (T313-K5 devri) · An-2014 7-dalga 1999–2012, etkin-n=5.181 (T313-K5 devri) · Kranjac-2023 NHANES 1971–2020 erişkin 20+ (T313-K5 devri) · Zhang-2004 n=28.543 (T313-K5 devri) · Miech-2006 n=30.417 (T313-K5 devri) · WIC-2024 N=16.6 milyon idari-evren (T315-L1 devri) ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler 1971→2026
- **Maruziyet / müdahale:** dokuz tekrarlanabilir dize (S_K5-L1 + S_K5-A1/A2/A3/B1/B2/B4 + S_K5-Q3/P3 + S_K5-D, aynen yukarıda) + hedefli tam-metin çekişi (1× fullTextXML bu turda okundu + 4× EXT-künye-doğrulama + 1× abstract/core)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) ırk×SES-çarpım-terimli (p-interaction) şiddetli-obezite trend-Fig'ini çıkar, homojenliği kilitle; (2) tabakalı şiddetli-eğimlerin PARALEL olduğunu Fig-düzeyinde kilitle; (3) SES/kompozisyon-karışımının trendi/farkı TAMAMEN (%100) açıkladığı ayrıştırma-payını kilitle; (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core` + tam-metin XML etiket-sıyırma + cümle-penceresi; NCHS 2000-Census direkt-standardizasyon notasyonu (T313-K5 devri)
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
| S_K5-L1 (tohum, aynen) | `TITLE_ABS:(severe obesity) AND TITLE_ABS:(race OR ethnic OR socioeconomic) AND TITLE_ABS:(trend OR disparity)` | `PUB_YEAR:[2000 TO 2026]` | **78** (bu turda yeniden doğrulandı; tırnaksız) |
| S_K5-A1 | `TITLE_ABS:"severe obesity" AND TITLE_ABS:interaction` | aynı | **169** (konu-dışı ağırlıklı) |
| S_K5-B1 | `TITLE_ABS:obesity AND TITLE_ABS:(race OR ethnic) AND TITLE_ABS:(interaction OR "effect modification")` | aynı | **892** (jeton-OR gürültülü) |
| S_K5-B2 | `TITLE_ABS:obesity AND TITLE_ABS:(socioeconomic OR income OR education) AND TITLE_ABS:interaction` | aynı | **1173** (jeton-OR gürültülü) |
| S_K5-A2 | `TITLE:"interaction" AND TITLE:obesity` | aynı | **486** |
| S_K5-A3 | `TITLE:"Heterogeneous associations of socioeconomic status with metabolic disease"` | — | **2** (Cromer-2026 + önbaskı) |
| S_K5-B4 | `TITLE_ABS:"grade 3 obesity" AND TITLE_ABS:trend` | `2000-2026` | **1** (An-2014) |
| S_K5-Q3 | `TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)` | `2000-2026` | **23** (T313-K5 devri; SIFIR ABD-NHANES ulusal-ayrıştırması) |
| S_K5-P3 | `TITLE_ABS:obesity AND TITLE_ABS:"socioeconomic status" AND TITLE_ABS:"trends" AND TITLE_ABS:NHANES` | `2000-2026` | **9** (çoğu konu-dışı) |
| S_K5-D | `EXT_ID:` doğrulamalar (24570244 / 25002986 / 37251838 / 38105679 / 42418390) | — | **1 / 1 / 1 / 1 / 1** |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — alt-tablolarda)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Ogden-Figure eğri-pikselleri + erişkin-hücre-bienal-CI'ları (verilmedi) + Kranjac-Fig-3/7 pikselleri + An-Fig-1 pikselleri okunmadı (metin/Tablo sayıları alındı); 42823591 tüm Fig/Tab detayları borç.

### V2. A-kolu — ETKİLEŞİMİ sıfırlamaya en yakın Fig/Tab-kanıtları (homojen-eğim; çarpım-terimi YOK)

**A1. Ogden-2020 Table, çocuk-şiddetli bienal-eğimler — ırk-boyutu HOMOJEN (T311-K5 tam-metin okumasından devir; bu turda `fullTextXML` 500 verdi, künye T311-K5'te `EXT_ID:32857101` hitCount=1 doğruluydu):**

| Yaş bandı (şiddetli-tanım) | Tüm-çocuk bienal-değişim | Beyaz bienal-değişim | Siyah bienal-değişim | Meksika-kökenli bienal-değişim | Kaynak |
|---|---|---|---|---|---|
| Doğum–23 ay (yüksek-kilo-boy; şiddetli YOK) | 0.1 (−0.3–0.4) | 0.2 (−0.2–0.6) | −0.1 (−0.8–0.6) | −0.1 (−0.8–0.6) | Table (T311-K5 devri) |
| 2–5 yaş şiddetli | 0.0 (−0.2–0.2) | −0.1 (−0.3–0.1) | 0.0 (−0.3–0.3) | 0.1 (−0.3–0.4) | Table (T311-K5 devri) |
| 6–11 yaş şiddetli | 0.2 (0.0–0.4) | 0.1 (−0.1–0.4) | 0.2 (−0.1–0.5) | 0.2 (−0.2–0.5) | Table (T311-K5 devri) |

- Hücre-eğim-aralığı: doğum–23 ay **0.3 pp**; 2–5 şiddetli **0.2 pp**; 6–11 şiddetli **0.1 pp** → üçü de en-büyük-2SE'nin ALTINDA (0.36–0.71; T311-K5 hesabı) → **homojenlik KRİTERİ KARŞILANIR**.
- p-trendler (Table): üç bantta TÜM hücreler ns (.94–.30 aralığı; T311-K5 devri) → eğim-sıfırdan-ayırt-edilemezlik TÜM hücrelerde AYNI-yönlü (homojen-durgunluk).
- Güç-notu (Table dipnotu): 2–5 şiddetli bazı-havuzlar "n<10 şiddetli-vaka" + Meksika 2011–14/2015–18 "güvenilmez-olabilir" → homojen-null GÜÇ-sınırlıdır.

**A2. Hales-db360 + Health-E-Stats — erişkin homojen-artış-yönü (T311-K5 veri-tablosu devri):**

| Sonlanım (20+; BKİ≥40; ölçülmüş; yaş-düzeltmeli) | Sayı (aynen) | Kaynak |
|---|---|---|
| Erkek-şiddetli 1999–2000 → 2017–18 | **%3.1 (%95 CI 1.9–4.7) → %6.9 (5.1–9.1)** = +3.8 puan | Ogden-2020 Results (T311-K5 devri) |
| Kadın-şiddetli 1999–2000 → 2017–18 | **%6.2 (5.0–7.7) → %11.5 (8.9–14.5)** = +5.3 puan | Ogden-2020 Results (T311-K5 devri) |
| 2017–18 erkek-obezite ırk-karşılaştırması (Fig 2 veri-tablosu) | beyaz-erkek **%44.7 (SE 3.7)**; siyah-erkek **%41.1 (2.2)**; Hispanik-erkek **%45.7 (1.8)** → metin-hükmü aynen: "there were no significant differences among non-Hispanic white, non-Hispanic black, and Hispanic men" | db360 Fig 2 veri-tablosu + metin (T311-K5 devri) |
| Ogden-2020 Figure-başlığı lineer-trend-hükmü (aynen) | "Significant linear trends (P<.001) for all groups except for (1) obesity among non-Hispanic Black men …; (2) severe obesity among non-Hispanic Black women (P=.02); and (3) severe obesity among Mexican American women, which was level 1999-2000 to 2009-2010 (slope, 0.1; 95% CI, −0.5 to 0.6; P=.81) and increased after 2009-2010 (slope, 2.1; 95% CI, 1.1-3.1; P<.001; difference in slopes, P=.004)." | Figure-başlığı (T311-K5 devri) |

- Okuma-notu: (2) P=.02, 0.05-eşiğinde ANLAMLI-artıştır; (3) parça-2 eğimi 2.1 anlamlıdır → erişkin-şiddetli TÜM ırk×cinsiyet hücrelerinde dönem-sonu YUKARI yöndedir (homojen-artış-yönü; miktar-eşitliği DEĞİL — hücre-eğim-CI'ları verilmedi, borç).

**A3. SES-boyutu homojenlik vekilleri (bu turda Fig YOK; en yakınlar):**

| Girdi | Sayı / yön | Kaynak |
|---|---|---|
| T313 iç-hesabı PIR-tabakalı şiddetli-eğim (devir; bu turda CSV yeniden okunmadı) | PIR-düşük **+0.25** / orta **+0.29** / yüksek **+0.19** (puan/yıl; üçü de pozitif; aralık 0.10) | T313 §2 + `07_ANALIZ/betik/s01_2_standardize_trend.py` CSV'leri (iddia 1250, D4/E3) |
| WIC-2024 ırk-tabakalı şiddetli-yön (abstract-düzeyi; düşük-gelirli evren) | Şiddetli **%2.1 (2010) → %1.8 (2016) → %2.0 (2020)**; 2010–16 düşüşü AI/AN DIŞINDA tüm alt-gruplarda; 2016–20 artışı AI/AN + NH-beyaz DIŞINDA tüm alt-gruplarda | Abstract, PMID 38105679 (T315-L1 V4-B2 devri) |
| Mississippi-2025 homojen-artış iddiası (sayı YOK) | "Consistent increase in severe obesity, regardless of age, race" + SES yalnızca gelecek-çalışma cümlesi | Abstract, PPR1014028 (T315-L1 V4-B3 devri; **Fig-borcu**) |
| Zhang-2004 SES-gradyan sönümlenmesi (abstract-düzeyi; **Fig-borcu**) | SES-obezite-farkı 1970'lerde **%50 göreli-fark** → 1999–2000'de **%14**; OR'lar 1'e yakınsadı | Abstract, PMID 15536226 (T313-K5 V4-C4 devri) |
| Miech-2006 PIR-gradyan sönümlenmesi (abstract-düzeyi; **Fig-borcu**) | Ergen-erkek düşük/yüksek-prevalans-oranı **2.5→1.1**; kız **3.1→1.6** (1988–94→1999–2002) | Abstract, PMID 17023695 (T313-K5 V4-C4 devri) |

**A4. Bu turda lehte-dönen en yakın etkileşim-Fig'leri (VERİ'ye sayı ALINMADI — K5 kuralı):**

| Aday | Neden yazılmadı | Kaynak |
|---|---|---|
| Cromer-2026 PLOS (PMCID PMC13345235 tam-metin bu turda okundu) | "Heterogeneity was confirmed by race-by-socioeconomic interaction analyses" + tabakalı SES-etkisi beyaz/Asyalıda koruyucu, siyah-katılımcılarda küçük/ters → ETKİLEŞİM VAR-hükmü (hedef-hipotezle UYUMLU-yön) | Abstract + tam-metin etkileşim-cümleleri (sayı taşınmadı) |
| 42823591 çevre×ırk-etkileşimi (kapalı-erişim, abstract-düzeyi) | Hispanik/NHB/NHPI/NHW kompozisyonunda ANLAMLI cross-level etkileşimler; AIAN + Asyalı NS → ana-örüntü ETKİLEŞİM-VAR (ekolojik ilçe-düzeyi, sonlanım genel-obezite, şiddetli DEĞİL) | Abstract (PMID 42823591; **Fig-borcu**) |

- **Dağılım ölçüsü:** A1 % + %95 CI (ağırlıklı) + bienal-eğim CI'ları · A2 % + %95 CI + SE (veri-tablosu) · A3 abstract-%/OR (dağılım Fig-borcuyla) · A4 sayı YOK
- **Baz değer ve mutlak ölçek (K8):** A1 bazları yukarıda (1999–2002 havuzları + 1999–2000 dalgası) · A2 erişkin şiddetli-baz %4.7→%9.2 (db360 Fig 4, T311-K5 devri) · A3 WIC-baz %2.1 (2010); Zhang-baz 1970'ler-%50-fark
- **Doz–yanıt (K4):** yok (dönem trendleri; A3 iç-hesap 11-dalga)
- **Zaman seyri:** A1 1999→2018 çocuk-homojen-durgun · A2 1999→2018 erişkin-homojen-yukarı + son-adım ns · A3 1971→2000 gradyan-sönümlenmesi + 2010→2020 WIC-U-dönüşü
- **Etki büyüklüğü (standardize):** hesaplanmadı
- **Dropout / kayıp veri:** dalga-yanıt-oranı düşüşü + eksik-veri T305-B1/T311-K5-V3'tedir (bu kolun konusu değil)
- **Raporlanan ama tabloda olmayanlar:** Ogden-Figure eğri-pikselleri + erişkin-hücre-bienal-CI'ları + db360 ırk×cinsiyet çapraz-hücreleri + 42823591 tüm Fig/Tab + Zhang/Miech trend-Tabloları (borç, V5)

### V3. B-kolu — SES/kompozisyon TAM-açıklama testi (ayrıştırma + head-to-head; T313-K5 devri + bu-tur künye-doğrulama)

**B1. Crude vs age-adjusted AYNI-Tablo head-to-head (düzey-farkı ≈0):**

| Sonlanım (20+; %) | Crude %95 CI | Age-adjusted %95 CI | Fark (pp) | Kaynak |
|---|---|---|---|---|
| Grade 3 (BMI≥40) genel, 2011–12 | 6.4 (5.2–7.7) | 6.4 (5.2–7.7) | **0.0** | Ogden-2014 Tablo 5, tam-metin (T313-K5 devri; EXT-künye bu turda 1 doğrulandı) |
| Grade 2+3 (BMI≥35) genel, 2011–12 | 14.5 (12.8–16.4) | 14.5 (12.8–16.4) | **0.0** | Ogden-2014 Tablo 5 (T313-K5 devri) |
| Grade 3 genel, 2009–10 | 6.3 (5.9–6.9) | 6.3 (5.8–6.8) | **0.0** | Flegal-2012 Tablo 3, web-çekişi (T313-K5 devri; **doğrudan-sayfa borcu**) |
| Grade 3 siyah/beyaz/Hispanik, 2011–12 | 12.2/5.7/5.8 | 12.1/5.6/5.8 | 0.1/0.1/0.0 | Ogden-2014 Tablo 5 (T313-K5 devri) |

**B2. Age-adjusted şiddetli-kuyruk TRENDİ (null'un doğrudan testi):**

| Age-adjusted prevalans (Fig 1, 1999–2000 → 2009–10 göreli-değişim) | Sayı | Kaynak |
|---|---|---|
| BMI≥25 | **+%7.2** | An-2014 Sonuç § + Fig 1, tam-metin (T313-K5 devri; EXT-künye bu turda 1 doğrulandı) |
| BMI≥30 | **+%17.8** | aynı |
| BMI≥35 | **+%17.6** | aynı |
| BMI≥40 (grade 3) | **+%33.0** | aynı |

**B3. Kompozisyon-payları (muhasebe; nedensel-pay DEĞİL):**

| Analiz | Kompozisyon-payı | Kaynak |
|---|---|---|
| Kranjac-2023 şiddetli (BMI≥40) kohort-yenileme-pay (CR) | **%6** (tüm kompozisyon-farkları ayarlı model; IC baskın) | Tam-metin Sonuç/Tartışma §, Fig 7 atfı (T313-K5 devri; EXT-künye bu turda 1 doğrulandı) |
| Kranjac-2023 şiddetli-düzey | %1.5 (1971/74) → **%9** (2017/20); kadın %2.5 → **%12** | aynı (T313-K5 devri) |
| Kranjac-2016 morbid-artışa atfedilen pay (tavan-kompozisyon-sayısı) | **%40.5** (web-düzeyi, eşik-borcu: BMI≥35 mi ≥40 mı tam-metin-Yöntem'den çekilmedi) | Yayıncı-snippeti (T313-K5 devri) |
| FTC çalışma-kâğıdı demografik-kompozisyon → ortalama-BMI | **<%7** (web-düzeyi) | wp318 PDF-snippeti (T313-K5 devri) |
| Springer-2006 ırk/etnik + yaş-dağılımı → obezite-artışı | **~%10** (web-düzeyi) | SpringerLink-snippeti (T313-K5 devri) |
| WIC-2024 ayarlı-persistens (kompozisyon-dışı) | Ayarlı-prevalans-farkları cinsiyet/yaş/ırk KONTROLÜNDE trendi korur (2010–16 düşüş + 2016–20 artış) | Abstract (T315-L1 V5 devri; kompozisyon-hipotezine KARŞI-yönlü) |

- **Dağılım ölçüsü:** B1 Tablo-%95-CI · B2 Fig-göreli-% + Tablo-OR CI'ları · B3 tam-metin-cümle (Fig-7 bar-CI borcu) + web-snippet (dağılım YOK)
- **Baz değer (K8):** B1 2011–12 grade-3 %6.4 · B2 1999–2000-bazlı göreli (mutlak-baz Fig-pikseli borç) · B3 şiddetli-baz %1.5 (1971/74)
- **Doz–yanıt (K4):** yok
- **Zaman seyri:** B1 tek-kesit · B2 1999→2012 (7 dalga) · B3 1971→2020
- **Etki büyüklüğü (standardize):** hesaplanmadı (ayrıştırma-yüzdeleri yazarın pay-metriğidir)
- **Dropout / kayıp veri:** kesitsel-ağırlıklı anketler (An-2014: 57 gebe + 322 ölçüm-eksik dışlandı; T313-K5 devri)
- **Raporlanan ama tabloda olmayanlar:** An-Fig-1/2 pikselleri + Kranjac-Fig-3/7 pikselleri + Flegal-eFigure + Ogden-eTable-3 (borç, V5)

### V4. KARŞILAŞTIRMA işareti (ırk×SES-etkileşim-sorusu) ★◆

- ★ **A1 (Fig/Tab-düzeyi):** 2–5 + 6–11 + doğum–23-ay bantlarında ırk-hücre-bienal-eğim-aralığı 0.1–0.3 pp < en-büyük-2SE (0.36–0.71) → bu üç-bantta hücre-farkı YOK-hükmü kurulur; ırk-boyutu yoğunlaşma-formu BU bantlarda REDDEDİLİR (güç-sınırlı; SES-boyutu DEĞİL — ırk×SES-çarpımı hâlâ açık).
- ★ **A2 (veri-tablosu + Figure-düzeyi):** erişkin-şiddetli TÜM ırk×cinsiyet hücrelerinde lineer-artış anlamlıdır (P<.001; P=.02 dahil anlamlı; Meksika-kadın parça-2 P<.001) + 2017–18 erkek-obezitede ırk-farkı ns → "yalnızca-bazı-hücreler-sürükler" formu erişkinde TUTMAZ (miktar-homojenliği SE-borcuyla açık; SES-kırılımı YOK).
- ★ **A3 (yön-düzeyi + iç-hesap çapası):** PIR-düşük/orta/yüksek üçü de POZİTİF (+0.25/+0.29/+0.19; T313 iç-hesabı) + WIC 2010–16 düşüşü / 2016–20 artışı ırk-bloklarında PARALEL-yönlü + Mississippi "regardless of age, race" (sayı-sız) → SES-boyutunda homojen-artış-yönü kurulur (miktar-CI'sız; formal p-interaction YOK).
- ◆ **B1+B2 (tam-metin düzeyi):** düzey-Δ≈0 (crude≈adjusted) + age-adjusted grade-3 **+%33.0** → standardizasyon/yaş-kompozisyonu kuyruk-trendini SIFIRLAMAZ (etkileşim-sorusuna dolaylı-vekil: yaş-kompozisyonu S01.2'de T313'te elendi; ırk×SES-kompozisyonu bu tablolarda TEST EDİLMEDİ).
- ◆ **B3 (tam-metin + web-düzeyi):** kompozisyon-tavanı **%40.5-kısmi → güncel %6** + IC-baskın + SES-gradyanı-sönümlenirken-tüm-SES-artışı + WIC-ayarlı-persistens → SES/kompozisyon-karışımının TAM-açıklaması (%100) hiçbir pencerede BULUNAMADI (K5-b hattı ARANAN YÖNDE BULUNAMADI).
- ★ **Dürüstlük-sınırı (adversarial-aleyhine):** 12–19 yaş şiddetli-bienal-aralık 0.5 pp > 2SE≈0.46 (T311-K5 devri) → ergen-bandında homojenlik KURULAMADI; bu bant yoğunlaşma-hipoteziyle UYUMLU-yöndedir ve bu kayıtla çürütülemez. Cromer-2026 + 42823591 etkileşim-bulguları hedef-hipotezle UYUMLU-yöndedir ve K5 kuralı gereği VERİ'ye alınmadı.

### V5. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- 42823591 (J Racial Ethn Health Dispar 2026, kapalı): ilçe-düzeyi cross-level etkileşim Fig/Tab'ı (fast-food×Hispanik, market/süpermarket×NHB, süpermerkez×NHPI eğim-CI'ları + p-interaction Tablosu) → şiddetli-birey-etkileşimine taşınamaz (ekolojik + genel-obezite-sonlanımı); borç.
- Cromer-2026 PLOS tam-metin Tab/Fig'leri (ırk×SES-tabakalı OR'lar + p-interaction Tablosu + Fig eğrileri): LEHTE-hattadır, T315-L1'indir; bu kayda sayı taşınmadı (kural).
- Ogden-2020 erişkin-hücre-bienal-eğim-CI'ları (Figure-başlığında verilmeyenler) → miktar-homojenliği borç (bu turda `fullTextXML` 500 verdi).
- Hales-db360 Fig 2/Fig 3 ırk×cinsiyet çapraz-hücre-SE'leri (şiddetli-erkek×ırk + şiddetli-kadın×ırk) → şiddetli-hücre-homojenlik-tablosu borç.
- Skinner-supplement Tablo 5–9 (dalga-CI/SE'leri) → çocuk-cinsiyet-homojenliği borç (T311-K5 devri).
- Wang-2011 tam-metin Fig/Tab'ı (üç-dönem ırk × cinsiyet × yaş eğrileri; kapalı) → kütüphane borcu (T311-K5 devri).
- Flegal-2012 Tablo-3/4 + eFigure/eTable (doğrudan-sayfa-okuma + grade-özgü-trend-AOR) → borç (T313-K5 devri).
- Kranjac-2016 tam-metin (morbid-eşik + %pay-Tabloları) → kapalı-erişim borcu (T313-K5 devri).
- Kranjac-2023 Fig-3/7 piksel-doğrulama + Tablo-1 + dalga-n'leri → borç (T313-K5 devri).
- Zhang-2004 / Miech-2006 eğitim/PIR-tabakalı trend-Tabloları → borç (abstract-düzeyi).
- WIC-2024 tam-metin Tab/Fig (ırk × gelir-tabakalı şiddetli-prevalans + joinpoint-CI + 56-ajans Tablosu; `fullTextXML` T315-L1'de 500 verdi) → tabakalı-eğim borcu.
- Mississippi-2025 preprint-PDF (ırk-tabakalı APC + %95-CI/p) → homojen-artış-iddiasının SAYI-borcu.
- FTC-wp318 + Springer-2006 tam-metin Yöntem/Tablolar → borç (gri-literatür).
- S-dizeleri-hitCount'ları literatür-büyüklüğü DEĞİLDİR (S_K5-B1/B2 jeton-OR + S_K5-A1 konu-dışı-gürültü; V1-dürüstlük-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V1) Dokuz dize 2026-11-04'te çekildi/künye-doğrulandı: L1-tohum **78** (yeniden-doğrulandı); etkileşim-dizeleri **169 / 892 / 1173 / 486** (gürültü-ağırlıklı); heterojenlik-başlığı **2**; grade-3-trend **1**; ayrıştırma **23** (T313 devri); SES-trend **9**. Formal ırk×SES-çarpım-terimli şiddetli-obezite trend-Fig'i BAŞLIK/ÖZET-uzayında YOKTUR.
  - (V2-A1/A2) Irk-boyutu homojenlik Fig/Tab-düzeyinde kurulur: üç çocuk-bandında aralık<2SE + tüm-hücre-ns + erişkin-şiddetli tüm-hücre-anlamlı-artış + erkek-obezite-ırk-ns (güç-sınırlı; SES-kırılımı YOK).
  - (V2-A3) SES-boyutu homojenlik yön-düzeyinde kurulur: PIR-üçlüsü paralel-pozitif + WIC-blok-paralelliği + gradyan-sönümlenmesi (formal p-interaction YOK — ölçüt-karşılanmadı).
  - (V3) Kompozisyon-TAM-iddiası YOKTUR: düzey-Δ≈0 + age-adjusted **+%33.0** + CR-**%6** (tavan **%40.5-kısmi**) + gradyan-sönümlenirken-tüm-SES-artışı + WIC-ayarlı-persistens → K5-b hattı doğrudan testte TUTMADI.
  - (V2-A4) Bu turun en yakın etkileşim-Fig'leri (Cromer-2026 tam-metin + 42823591 abstract) ETKİLEŞİM-VAR yönündedir → K5 kuralı gereği VERİ-dışı bırakıldı (hedef-hipotezi zayıflatMAZ, güçlendirir-görünür).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Irk-homojenliği (A1/A2) ırk×SES-ETKİLEŞİM-null'u DEMEK DEĞİLDİR (çarpım-terimi test edilmedi; SES-kırılımı yok; ergen-bandı homojenlik-dışı).
  - SES-paralelliği (A3) EĞİM-eşitliği DEMEK DEĞİLDİR (T313 iç-hesap-CI'ları + WIC-tabakalı-CI'lar bu dosyada YOK; miktar-homojenliği borç).
  - Crude≈adjusted DÜZEY-eşitliği TREND-eşitliği DEMEK DEĞİLDİR (B1 tek-kesit; B2 ayrı-test — ikisi birlikte okunmalı).
  - Kranjac-CR-%6 "kompozisyon önemsiz" DEMEK DEĞİLDİR (morbid-tavan %40.5 hatırı-sayılır-pay; ama TAM-değil).
  - hitCount'lar (78/169/892/1173/486) "literatürde bu-kadar-kanıt-var" DEMEK DEĞİLDİR (çoğu konu-dışı/jeton-OR).
  - PLOS/42823591 dışarıda-bırakılması "etkileşim yoktur" DEMEK DEĞİLDİR (tam-tersi: en-yakın-formal-testler etkileşimi DOĞRULAR yöndedir).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama-derlemedir; A-kolları tekrarlı-kesitsel gözetim-trendi + B-kolları tasarım/katılım-ekolojisi + C-ayrıştırma cebirsel-muhasebedir; hiçbir kol maruziyet-manipülasyonu taşımaz, yalnızca yoğunlaşma-okumasını çürütüp ayrışmayı kompozisyona indirgemeyi dener
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (ortalama/prevalans-trendi + tasarım-artefaktı taraması) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** doğrudan ABD (ölçülmüş boy/kilo; 20+ sivil-kurumsal-olmayan + çocuk 2–19) YAKIN; WIC-idari-evren düşük-gelirli-genelleme-kısıtlı; 42823591 ekolojik-ilçe (bireysel-tahmine taşınamaz); nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik-trend + ağırlık-modeli-bağımlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:**
  - Ogden-2020: "Obesity and severe obesity increased among adult men and women, with no change in obesity among non-Hispanic Black men after 2005-2006 and a more rapid increase in Mexican American than in non-Hispanic White men." + "response rate 76.0%→48.8%; errors … were minimized with weighting adjustments" (T311-K5 devri; tam-metin-hüküm).
  - Hales-db360: "From 1999–2000 through 2017–2018, the prevalence of both obesity and severe obesity increased among adults." + "The observed changes between 2015–2016 and 2017–2018 were not significant (Figure 4)." + "there were no significant differences among non-Hispanic white, non-Hispanic black, and Hispanic men" (T311-K5 devri; web-birincil-hüküm).
  - An-2014: "leveling-off kanıtı zayıf (thin); 2011-12 düşüşleri NS; yakın-izlem gerekli" (T313-K5 devri; tam-metin-hüküm).
  - Kranjac-2023: "IC baskın (tüm-bireyler-ağırlaşıyor); CR küçük-pozitif (şiddetlide takviye); evrensel-önleme + seçili/hedefli-önleme birleşmeli" (T313-K5 devri).
  - Kranjac-2016: "artış öncelikle intra-kohort; kohort-yenileme takviye-güçlendirir" (T313-K5 devri; abstract-hüküm).
  - Zhang-2004: "SES-obezite-ilişkisi zayıfladı; sosyal-çevresel-faktörler + tüm-SES-hedefleme" (T313-K5 devri).
  - WIC-2024 Conclusions: 2010–16 düşüşüne rağmen son-trend yukarıdadır; risk-altı erken-tanı + aile programı (T315-L1 devri).
  - Mississippi-2025 Abstract: şiddetli-obezite yaş/ırk ayrımı gözetmeksizin tutarlı artar; SES-sürücüler gelecek-araştırmaya (T315-L1 devri).
  - Wang-2011 Conclusions: ABD-gençliğinde şiddetli-obezite artıyor, özellikle Hispanik-erkek + NH-siyah-kızda (T315-L1 devri).
  - Cromer-2026 / 42823591 yazar-hükümleri (heterojenlik-doğrulama / çevre×ırk-değişkenliği): LEHTE-hattadır, bu dosyada iddia-cümlesi ÇIKARILMADI (sayı taşınmadı).
- **Veriyle uyumlu mu:** Ogden-Tablo-sayıları evet (T311-K5 tam-metin-birebir) · db360 Fig-veri-tabloları evet (beş-ayna-tutarlı, T311-K5 devri) · Ogden-2014-Tablo-4/5 evet (crude/adjusted çiftleri metotla birebir, T313-K5 devri) · An-Fig-1 evet (göreli-% + Tablo-2 aynı-yönlü, T313-K5 devri) · Kranjac-2023 kısmen (cümle-değerleri Fig-atıflı ama bar-pikseli doğrulanmadı) · **Fark nerede:** Flegal-Tablo-3 + Kranjac-2016-%paylar + Zhang/Miech + WIC-tabakalı-CI'lar + Mississippi-APC için Fig-borcu kapatılmadan uyum-hükmü VERİLEMEZ.
- **Av-sonucu hükmü (bu kaydın sorusu):** etkileşim-sıfırlama hattı V2+V4'te ARANAN ÖLÇÜTTE (p-interaction NS + tabakalı şiddetli-eğim-paralelliği + hangisi-baskın) BULUNAMADI (en-yakınlar: ırk-homojenliği + SES-paralelliği, çarpım-terimsiz); kompozisyon-tam-açıklama hattı V3+V4'te ARANAN YÖNDE (%100-pay) BULUNAMADI (en-güçlü-karşı-sayılar eşik-altı: düzey-Δ≈0, +%33.0-yükseliş, %40.5-tavan → %6-güncel).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:**
  - (1) Üç-kanıt-seviyesi tek-kayıtta toplandı (A-tam-metin-devir + A-abstract/iç-hesap + B-karma-açık/kapalı/gri) — sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR.
  - (2) Bu turda `PMC7455882/fullTextXML` HTTP-500 verdi (epmc_q6); Ogden-2020 hücre-değerleri T311-K5 PMC-HTML okumasından DEVRALINDI (bu turda EXT-künye T311-K5'te doğruluydu; bu turda yeniden-çekilmedi — devir-şerhi).
  - (3) Tekrarlı-kesitsel tasarım (birey-takibi yok) — hücre-farkı yaş-etkisi + dönem-etkisi + kohort-etkisini karıştırır; şiddetli-hücre güç-sınırlı (Meksika-erkek 266–538/dalga; çocuk-şiddetli n<10-hücreler).
  - (4) Kırılma-noktası veriden-sonra (Joinpoint-BIC) + çoklu-test düzeltmesiz (alt-grup × sonlanım × cinsiyet) → 0.05-eşik-avcılığı riski.
  - (5) Kısa-seriler (Asyalı 2011–12→, Hispanik 2007–08→, 2021–23 ırk-örneklemesiz) kırılma-gücüne girmez; çocuk 4-yıllık-havuz vs erişkin 2-yıllık-dalga birebir-karşılaştırılamaz (Ogden-Methods-itirafı, T311-K5 devri).
  - (6) TEK tarama-günü (2026-11-04), TEK bibliyografik-veritabanı + web; websearch-aracı bu turda `Missing key` hatası verdi (iki derin-arama denemesi başarısız) → web-kanıtı Europe-PMC-dışı birincil-dokümanlarla sınırlı kaldı; tekrar-taranabilirlik için tam-sorgular V1'de aynen korundu.
- **İstatistik sorunları:** A1-ns'leri "eşdeğerlik" değil "reddedememe"dir (SE~0.13–0.36, n-sınırlı); erişkin-hücre-eğim-CI'ları + db360-çapraz-SE'ler + T313-PIR-CI'ları + WIC-tabakalı-CI'ları bu dosyada YOK → miktar-homojenliği borç; S-dizeleri geniş-jeton-OR gürültüsü taşır; ayrıştırma-payları nedensel-pay DEĞİL muhasebe-payidir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Ogden/Hales-NCHS-intramural (kamu); An: NCHS-intramural + Illinois-üniversitesi; Kranjac-2023: Heliyon-açık (fon-beyanı borç); Kranjac-2016: Soc-Sci-Med (fon-borcu); Zhang/Miech/Wang: çıkarılmadı (Fig-borcu ile); Cromer-2026: Harvard/MGH + All-of-Us (bu kayda taşınmadı); 42823591: hakemli-dergi kapalı (fon-borcu).
- **Tekrarlanabilirlik (K10):** L1-tohum 78 bu turda yeniden-doğrulandı (T315-L1 ile AYNI) · A1-bant-homojenliği T311-K5-içi tutarlı + db360-Fig-4 10-noktalı monoton-artışı NCHS-içi TEKRARLAR (yön-tekrarı GÜÇLÜ) · B1-düzey-Δ≈0 iki-bağımsız-Tablo (Flegal-2009-10 + Ogden-2011-12) AYNI-örüntü (GÜÇLÜ-tekrar) · C-2016→2023 AYNI-ekip-güncellemesi (yön-tutarlı: IC-baskın; pay %40.5→%6 pencere-bağımlı) ama bağımsız-ekip-tekrarı YOK → KISMEN.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "şiddetli-obezite sürücüsü ırk×SES-etkileşiminde yoğunlaşır" JENERİK hali (A1: üç-bant aralık<2SE + tüm-hücre-ns + A2: erişkin-şiddetli tüm-hücre-anlamlı-artış + erkek-düzey-ns + A3: PIR-üçlüsü-paralel-pozitif + WIC-blok-paralelliği + gradyan-sönümlenmesi) ; "yaş/SES/kompozisyon-karışımı kuyruk-trendini TAMAMEN açıklar" (B1: düzey-Δ≈0 + B2: age-adjusted +%33.0 + B3: tavan %40.5-kısmi → güncel %6 + IC-baskın + ayarlı-persistens) ; "ağırlıklandırma tüm-dönem-karşılaştırılabilirliği garantiler" (T311-K5 devri: 2017–18-soruşturması bias+varyasyon buldu — garanti-değil, metot-güvencesi)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "ergen-bandında (12–19 şiddetli) tabakalı-eğim-farkı" (aralık 0.5 pp > 2SE≈0.46; T311-K5 devri) + "erişkin-hücre-eğimleri MİKTARCA-eşittir" (eğim-CI'ları + çapraz-SE'ler borç) + "formal ırk×SES-çarpım-terimi NS'tir" (hiçbir dilimde test BULUNAMADI — falsifikatör-hattı AÇIK) + "kuyruk-mekanizması" (S01.2 mekanizma-yarısı AÇIK kalır) + "Cromer-2026/42823591-etkileşimleri" (LEHTE-yön; bu kayıt o hattı çürütmez)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** 42823591 tam-metin (cross-level p-interaction Tablosu + eğim-CI'ları; kütüphane-borcu) · Cromer-2026 PLOS Tab/Fig (ırk×SES-tabakalı OR + p-interaction; T315-L1-lehte-hattı) · Ogden-2020 erişkin-hücre-bienal-eğim-CI'ları (miktar-homojenliğine şart) · Hales-db360 ırk×cinsiyet çapraz-hücre-SE'leri · Skinner-supplement Tablo 5–9 · WIC-2024 tam-metin Tab/Fig (ırk × gelir-tabakalı joinpoint-CI) · Mississippi-2025 preprint-PDF (ırk-tabakalı APC-CI) · Kranjac-2016 tam-metin (morbid-eşik + %pay-Tabloları) · Flegal-2012 JAMA-sayfası doğrudan-okuma (grade-özgü-trend-AOR) · NHANES-mikroveri ırk×PIR-hücre-trendi + harmonize-yaş-bant-trendi (V1–V5-borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) — (V1) formal ırk×SES-çarpım-terimli (p-interaction + tabakalı-eğim + baskınlık-karşılaştırmalı) şiddetli-obezite trend-Fig'i (NHANES-mikroverisiyle türetim; 2000→2023 penceresi) · (V2) erişkin ırk×cinsiyet şiddetli-bienal-eğim-CI'ları + aralık<2SE miktar-testi · (V3) SES-tabakalı şiddetli-kuyruk-trend Fig'i (PIR-CI'lı; T313-borcuyla birleşebilir) · (V4) BMI≥40-formal-kompozisyon-ayrıştırması (Kranjac-metodunun S01.2-penceresi + ırk×SES-kırılımı)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(severe%20obesity)%20AND%20TITLE_ABS:(race%20OR%20ethnic%20OR%20socioeconomic)%20AND%20TITLE_ABS:(trend%20OR%20disparity)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core
# hitCount=78 (2026-11-04, bu turda yeniden dogrulandi) · S_K5-L1 tohumu; ~69 konu-disi jeton-eslesme

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS%3A%22severe%20obesity%22%20AND%20TITLE_ABS%3Ainteraction%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core
# hitCount=169 (2026-11-04) · konu-disi agirlikli (polifenol-RCT / TRE / pannikulektomi); irk×SES-etkilesim Fig'i YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS%3Aobesity%20AND%20TITLE_ABS%3A(race%20OR%20ethnic)%20AND%20TITLE_ABS%3A(interaction%20OR%20%22effect%20modification%22)%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core
# hitCount=892 (2026-11-04) · jeton-OR gurultulu; S01.2-relevan: 42418390 (heterojenlik-DOGRULAMA, lehte) + 42823591 (cevre×irk, ekolojik)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS%3Aobesity%20AND%20TITLE_ABS%3A(socioeconomic%20OR%20income%20OR%20education)%20AND%20TITLE_ABS%3Ainteraction%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core
# hitCount=1173 (2026-11-04) · tamami jeton-OR gurultusu; ABD-siddetli irk×SES-etkilesim Fig'i YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE%3A%22interaction%22%20AND%20TITLE%3Aobesity%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core
# hitCount=486 (2026-11-04) · uyku/ureme/bagirsak-beyin agirlikli; irk×SES-siddetli Fig'i YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE%3A%22Heterogeneous%20associations%20of%20socioeconomic%20status%20with%20metabolic%20disease%22&format=json&resultType=core
# hitCount=2 (2026-11-04) · Cromer-2026, PMID 42418390 / PMC13345235 (lehte; VERI'ye sayi alinmadi)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS%3A%22grade%203%20obesity%22%20AND%20TITLE_ABS%3Atrend%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=5&resultType=core
# hitCount=1 (2026-11-04) · An-2014, PMID 25002986 (age-adjusted kuyruk YUKARI +%33.0)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE%3Aobesity%20AND%20(TITLE%3Adecomposition%20OR%20TITLE%3Adecompose)%20AND%20PUB_YEAR%3A%5B2000%20TO%202026%5D&format=json&pageSize=25&resultType=core
# hitCount=23 (T313-K5 devri) · SIFIR ABD-NHANES ulusal-ayristirmasi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A24570244&format=json&resultType=core
# hitCount=1 (2026-11-04) · Ogden-2014, DOI 10.1001/jama.2014.732, inPMC=Y (Tablo 4/5 degerleri T313-K5 devri)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A25002986&format=json&resultType=core
# hitCount=1 (2026-11-04) · An-2014, DOI 10.1155/2014/185132, inPMC=Y (Fig 1 +%7.2/+%17.8/+%17.6/+%33.0, T313-K5 devri)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A37251838&format=json&resultType=core
# hitCount=1 (2026-11-04) · Kranjac-2023, DOI 10.1016/j.heliyon.2023.e16210, inPMC=Y (CR %6 + IC-baskin, T313-K5 devri)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A38105679&format=json&resultType=core
# hitCount=1 (2026-11-04) · WIC-2024, DOI 10.1542/peds.2023-062461, inPMC=Y (kapali; %2.1->%1.8->%2.0, T315-L1 devri)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13345235/fullTextXML
# Cromer-2026 tam-metin (116.671-karakter metin, bu turda okundu)
# "Heterogeneity was confirmed by race-by-socioeconomic interaction analyses" (lehte-hukum; sayi tasinmadi)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7455882/fullTextXML
# Ogden-2020 · bu turda HTTP-500 (epmc_q6); degerler T311-K5 PMC-HTML okumasindan devir
# Cocuk-siddetli bienal: 2-5y 0.0(-0.2-0.2)/-0.1(-0.3-0.1)/0.0(-0.3-0.3)/0.1(-0.3-0.4) aralik 0.2 <2SE~0.36 HOMOJEN
# 6-11y 0.2(0.0-0.4)/0.1(-0.1-0.4)/0.2(-0.1-0.5)/0.2(-0.2-0.5) aralik 0.1 <2SE~0.36 HOMOJEN
# Eriskin-siddetli E %3.1(1.9-4.7)->%6.9(5.1-9.1) / K %6.2(5.0-7.7)->%11.5(8.9-14.5)

WEB (birincil + gri, Europe-PMC-disi; T311-K5/T313-K5 devri):
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4770258/ (Ogden-2014 aynasi — Tablo 4/5 crude≈adjusted: grade-3 6.4 vs 6.4)
- https://jamanetwork.com/journals/jama/fullarticle/11049393 (Flegal-2012 Tablo 3: grade-3 6.3 vs 6.3 — web-cekisi, dogrudan-sayfa borcu)
- https://digitalcommons.chapman.edu/sociology_articles/44/ (Kranjac-2016: %2.8/%24.0/%40.5 — web-duzeyi, tam-metin borcu)
- https://www.cdc.gov/nchs/products/databriefs/db360.htm + https://www.cdc.gov/nchs/data/databriefs/db360_tables-508.pdf (db360 Fig 2/3/4 veri-tablolari)
- https://wwwn.cdc.gov/nchs/nhanes/tutorials/SampleDesign.aspx (asiri-orneklem-tarihcesi + WARNING)
```

(End of file — T315-K5, 2026-11-04)
