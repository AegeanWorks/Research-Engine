# ÇALIŞMA KAYDI — S01.4 T314-K5 ADVERSARİAL KARŞI-KANIT AVI (yaş-standardizasyonun gradyanı SIFIRLADIĞI en güçlü kanıt + 70+-tersliği + kompozisyon-tam-açıklama)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "yaş-standardize hücre-eğimleri gradyanı KORUR (30-49 önderliği sürer)". Bu kayıt SADECE gradyanı SIFIRLAYAN/TERSİNE-ÇEVİREN kanıtı taşır: (a) standardize-sonrası gradyanın ÇÖKTÜĞÜ en güçlü Fig-düzeyli kanıt, (b) 70+-ayrışımının gradyanı TERSİNE-ÇEVİRDİĞİ kanıt, (c) kompozisyon-açıklamasıyla ham-gradyanı TAMAMEN açıklayan analiz.
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsize Fig-borcu yazıldı, sayı UYDURULMADI. **Lehte-bulgular bu kayda yazılmadı** (T307-P1'in +13.1/+14.9 kg hücre-farkları, T313'ün crude≈adjusted-düzey eşitliğinin lehte-okuması, T305'in kuyruk-artış sayıları buraya taşınmadı; aşağıdaki sayılar yalnızca K5-test sorularına — standardize-çöküş, 70+-terslik, kompozisyon payı — aittir).
> **Dürüstlük notu (av-sonucu):** Doğrudan "NHANES yaş-standardize hücre-eğimleri gradyanı SIFIRLANDI" Fig'i BULUNAMADI (S_K5-P1 başlık/özet avı hitCount=2, ikisi de konu-dışı; S_K5-Q3'te SIFIR ABD-NHANES ulusal-ayrıştırması; S_K5-T7'de ABD-erişkin şiddetli-APC YOK). En güçlü Fig-düzeyi karşı-kanıtlar VEKİL-parametrededir (İngiltere-HSE BMI-ters-U vs santral-lineer; ABD-Kore APC'de standardize-kör kohort/yaş-etkisi; Ekvador crude-vs-standardize disosiasyonu) + ABD-kompozisyon tavanı kısmi-payda kalır (%6 güncel / %40.5 tavan). Yani bu K5 saldırı-hattı doğrudan-parametrede TUTMADI — sonuç aşağıda sayıyla kayıtlıdır.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — Gray/e-DMJ/HSTAT sayıları tam-metin/web-birincil düzeyinden; kapalı/abstract adaylardan sayı UYDURULMADI (kaynağıyla işaretli, Fig-borcu).

---

## ARAMA KÜNYESİ (S01.4 T314-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST (`resultType=core`) + web (HSE/HSTAT/NCHS birincil sayfaları, e-DMJ açık-erişim tam-metin, NCHS Data Brief aynaları), 2000–2026
- **S_K5-P1 (null-ifade avı):** `TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend` → **hitCount 2** (2026-11-04); isabetler: PMID 36645370 (Kore-çocuk 2007-2020, ABD-dışı) + PMID 15751521 (Jaipur-Heart-Watch-3, koroner-risk, konu-dışı). ABD-NHANES yaş-standardize-null iddiası BAŞLIK/ÖZET-düzeyinde YOK.
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%22severe%20obesity%22%20AND%20TITLE_ABS%3A%22age-adjusted%22%20AND%20TITLE_ABS%3Atrend&format=json&pageSize=5&resultType=core`
- **S_K5-T7 (APC):** `TITLE:"age-period-cohort" AND TITLE:obesity` → **hitCount 28** (2026-11-04); ABD-erişkin şiddetli-obezite APC'si YOK (İngiltere/Kore/İsrail/Çin + menarş-kohortu yalnızca).
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22age-period-cohort%22%20AND%20TITLE:obesity&format=json&pageSize=3&resultType=core`
- **S_K5-Q3 (ayrıştırma):** `TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)` → **hitCount 23** (2026-11-04); SIFIR ABD-NHANES ulusal-trend kompozisyon-ayrıştırması (tümü Gana/Bangladeş/Çin/Güney-Afrika/Etiyopya vb.; örn. PMID 41540131 Gana-kadın, PMID 40804753 Bangladeş-çocuk, PMID 40437430 Gana-erkek 20-49).
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:obesity%20AND%20(TITLE:decomposition%20OR%20TITLE:decompose)&format=json&pageSize=3&resultType=core`
- **S_K5-G1 (geniş-tarama tavanı):** `TITLE_ABS:"age-adjusted" AND TITLE_ABS:obesity AND TITLE_ABS:trend` → **hitCount 197** (2026-11-04, ilk-5 çekildi; örn. PMID 42857981 genç-kardiyak-mortalite, PMID 42971872 Ekvador-yükü, PMID 42487907 gelir-kuantil, PMID 41546045 Tay-asker, PMID 42422662 obezite+hipertansiyon-mortalite — hiçbiri S01.4 hücre-eğim Fig'i DEĞİL; gürültü-tavanı, tarama-kanıtı DEĞİL).
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:%22age-adjusted%22%20AND%20TITLE_ABS:obesity%20AND%20TITLE_ABS:trend&format=json&pageSize=5&resultType=core`
- **S_K5-G2 (yaşlı-kilo tavanı):** `TITLE_ABS:"weight change" AND TITLE_ABS:"older adults"` → **hitCount 226** (2026-11-04, ilk-5 çekildi; örn. PMID 42209728 Kore-75+ VIM-mortalite n=616.696, PMID 42880590 tirzepatid-yaşlı, PMID 42626197 huzurevi-düşme-protokolü — doğrudan gradyan-tersleme Fig'i YOK; tavan-notu).
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:%22weight%20change%22%20AND%20TITLE_ABS:%22older%20adults%22&format=json&pageSize=5&resultType=core`
- **S_K5-D-Gray (doğrulama):** `EXT_ID:41249846` → **hitCount 1** (2026-11-04); isabet: Gray LA, Opazo Breton M. *Int J Obes* 2026;50:519-526, DOI 10.1038/s41366-025-01949-5, PMCID PMC12965872.
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41249846&format=json&resultType=core`
- **S_K5-WEB (birincil-web):** HSTAT111 (`cdc.gov/nchs/data/hestat/hestat111.htm`, doğrudan-çekiş 403 → websearch-özet düzeyi) + db508 Fig4/Tablo4 (T307'den devralma, çapraz-tutarlı) + Jo-2026 e-DMJ 3088 açık-erişim tam-metin (`https://www.e-dmj.org/journal/view.php?number=3088`, DOI 10.4093/dmj.2025.0918, bu turda METİN-düzeyinde okundu) + Adv-347 Methods + NCHS OverviewBrief 2021-23 (T307'den devralma)
- **Tam-metin erişimi:** Gray-2026 `PMC12965872/fullTextXML` OKUNDU (Fig 1/2/3 metin + Tablo 1 + §Sonuçlar/Tartışma → hüküm üretir); Jo-2026 e-DMJ tam-metin WEB-düzeyinde okundu (Fig 1/2/3 başlık + metin-sayıları → hüküm üretir, Europe-PMC-dışı); HSTAT111/db508 web-birincil-özet düzeyi (doğrudan-cdc 403 notuyla, yön-hükmü); Ekvador/Gana-ayrıştırma/Cook-menarş/Seo-VIM abstract-düzeyi (**Fig-borcu**, taslak-hüküm); Kranjac/FTC/Springer T313'ten devralma (tam-metin/Web-düzeyi, aşağıda aynen).
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** S01.4 turu T314-K5 adversarial avı: (a) standardizasyon-sonrası çöküş (Gray-ters-U + Jo-APC-körlük + Ekvador-disosiasyon + HSTAT-crude/adjusted-çifti), (b) 70+-tersliği (BMI düşer / santral yükselir), (c) kompozisyon-tam-açıklama tavanı (Gana-vekil + ABD-kısmi)
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial derleme (birincil çalışma değil); tur S01.4, T314-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Gray-2026 PMID 41249846 / PMCID PMC12965872, DOI 10.1038/s41366-025-01949-5 · Jo-2026 DOI 10.4093/dmj.2025.0918 (e-DMJ 3088, PMID bu kayda çekilmedi — borç) · Lopez-Gavilanez-2026 PMID 42971872 · Mensah-2026 PMID 41540131 / PMC12917117 · Tsekpetse-2025 PMID 40437430 / PMC12117721 · Cook-2026 PMID 42130465 / PMC13423270 · Seo-2026 PMID 42209728 / PMC13447940 · HSTAT111 NCHS-HSTAT (DOI yok) · Emmerich-db508 DOI 10.15620/cdc/159281 · Kranjac-2023 PMID 37251838 / PMC10213181 · Kranjac-2016 PMID 27597540)
- **Tam metne erişildi mi:** kısmen (Gray + Jo-web tam-metin → hüküm üretir; HSTAT/db508 web-birincil-özet → yön-hükmü; geri-kalan abstract/web → o kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır (Gray Suppl Fig S1/Tablo S1-S8 + Jo Suppl Fig 1-5 çekilmedi — borç)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T314-K5

## SINIFLANDIRMA

- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; Gray/Jo kolları D9-gözetim/APC-ekolojisi, HSTAT/db508 D9-gözetim)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim/APC/ayrıştırma-derlemesi) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + standardizasyon/kompozisyon-artefaktı/ölçü-karşılaştırması)
- **İlgili hipotez kartı/kartları:** S01.4 yaş-standardize hücre-gradyanı sorusu (30-49 önderliğinin standardize-sonrası sürüp-sürmediği; T314-L1 hedef-kayıt + T307-P1 ham-gradyan karşılığı; falsifikatör hattı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM

- **Model sistemi:** Europe PMC REST + açık-erişim yayıncı/NCHS web-birincil dokümanları + hakemli-özet taraması; insan/hayvan/hücre yok (literatür + resmî-istatistik + APC/ayrıştırma-derlemesi)
- **n:** Gray: HSE 2005-2021 n=120.024 (11-89 yaş, 1919-2008 doğumlu; WHtR-geçerli 84.033 / WHR 88.331 / WC 88.575 / BMI 104.548) · Jo: NHANES 2003-2016 n=28.387 (20-79, ort-yaş 45.87±12.48) + KNHANES 2007-2023 n=94.318 (ort-yaş 46.33±15.06) · HSTAT: NHANES 1960→2021-23 ulusal-seri (dalga-n'leri bu kayda çekilmedi — borç) · Ekvador: GBD-2021 Ekvador-erişkin (n bu kayda çekilmedi — borç) · Gana-ayrıştırma: Mensah-kadın (2003/08/14/22 DHS) + Tsekpetse-erkek-20-49 n=4.797 (2022 DHS) · **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler Gray 2005→2021, Jo 2003→2023, HSTAT 1960→2023, Ekvador 2010→2023, Gana 2003→2022
- **Maruziyet / müdahale:** altı tekrarlanabilir dize (S_K5-P1/T7/Q3/G1/G2/D-Gray, aynen yukarıda) + hedefli tam-metin çekişi (1× fullTextXML + 1× e-DMJ-web + HSTAT/db508-aynaları)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) standardize-sonrası gradyan-çöküşünü AYNI-Fig'de veren kaydı çıkar, farkı kilitle; (2) 70+-ayrışımının gradyanı tersine-çevirdiği Fig-düzeyi karşı-seriyi çıkar; (3) kompozisyonun ham-gradyanı TAMAMEN açıkladığı ayrıştırma-payını kilitle (%100 mü, kısmi mi); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`; Gray fullTextXML etiket-sıyırma + cümle-penceresi; e-DMJ web-metin-çıkarımı + Fig-başlığı; HSTAT/db508 websearch-metin-çıkarımı + ayna-tutarlılık; NCHS 2000-Census direkt-standardizasyon notasyonu (20-39/40-59/60+)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):

- uygulanamaz (tarama + insan gözetimi/APC derlemesi)

Hücre çalışması ise (§3.4):

- uygulanamaz (tarama + insan gözetimi/APC derlemesi)

_(Bu kayıt adversarial tarama-derlemesidir; yukarıdaki iki blok uygulanmaz — boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen; damga 2026-11-04)

| Kol | Tam sorgu | Filtre | hitCount |
|---|---|---|---|
| P1 null-ifade | `TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend` | `PUB_YEAR:[2000 TO 2026]` | **2** (ikisi de konu-dışı: 36645370 Kore-çocuk + 15751521 Jaipur-koroner) |
| T7 APC | `TITLE:"age-period-cohort" AND TITLE:obesity` | `2000-2026` | **28** (ABD-erişkin şiddetli-APC YOK) |
| Q3 ayrıştırma | `TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)` | `2000-2026` | **23** (SIFIR ABD-NHANES ulusal-ayrıştırması) |
| G1 geniş-tavan | `TITLE_ABS:"age-adjusted" AND TITLE_ABS:obesity AND TITLE_ABS:trend` | — | **197** (ilk-5 çekildi; S01.4 hücre-eğim Fig'i YOK) |
| G2 yaşlı-tavan | `TITLE_ABS:"weight change" AND TITLE_ABS:"older adults"` | — | **226** (ilk-5 çekildi; gradyan-tersleme Fig'i YOK) |
| D-Gray | `EXT_ID:41249846` | — | **1** (Gray-2026) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Gray-Fig 1 eğri-pikselleri + Fig 2 kohort-çizgi-pikselleri + Fig 3 log-ölçek-bar-CI'ları okunmadı (metin/abstract-değerleri alındı); Jo-Fig 1/2/3 eğri-pikselleri okunmadı (metin-yüzdeleri alındı); HSTAT-yaş-kırılımlı Fig 3 eğri-pikselleri bu kayda çekilmedi — borç.

### V2. A-kolu — standardize-sonrası ÇÖKÜŞ hattı (Fig/tam-metin düzeyi: Gray + Jo; web-birincil: HSTAT + Ekvador-vekil)

**A1. Gray LA, Opazo Breton M. 2026 (PMID 41249846, PMC12965872 tam-metin XML okundu — bu turun A-kolu çekirdeği):**

| Sonlanım (HSE 2005→2021, high-risk prevalans, Fig 1) | 2005 %95 CI | 2021 %95 CI | Kaynak |
|---|---|---|---|
| BMI ≥30 | **23.22** (22.21-24.23) | **27.34** (25.00-29.69) | Fig 1-metin (§Sonuçlar Par20) |
| WHtR >0.6 | **23.52** (22.37-24.68) | **33.38** (30.97-35.79) | Fig 1-metin |
| WC (>102 E / >88 K cm) | **38.45** (37.17-39.73) | **49.22** (46.66-51.77) | Fig 1-metin |
| WHR (≥0.9 E / ≥0.85 K) | **46.29** (45.23-47.86) | **61.04** (58.54-63.53) | Fig 1-metin |

| Yaş-efekti (Fig 2-trajektori + Fig 3-APC, 18-19 ref; metin aynen) | Sayı / aynen-metin | Kaynak |
|---|---|---|
| Merkezi-ölçüler | "consistent linear increase with age until around 70 years of age" | Abstract + §Sonuçlar Par21 |
| BMI | "BMI exhibited an inverted U-shaped age trend" | Abstract (aynen) |
| BMI-trajektori | "increase slowed during middle age and plateaus at around the age of 50 years and even decreased in older adults over 65 years" (Fig 2d) | Par21 (aynen) |
| WC/WHR-trajektori | "level off at around 65-70 years" (Fig 2b-c) | Par21 (aynen) |
| WHtR-trajektori | "clear linear increase from ages 11 to 85 and became more volatile at older ages ... likely due to lower sample sizes" (Fig 2a) | Par21 (aynen) |
| 80+-düşüş | "After the age of 80, all measures declined steeply, possibly due to low numbers at older ages and survivor bias" | Tartışma Par27 (aynen) |
| BMI-özet | "BMI increased until around the age of 50 years, levelled off from 60 to 65 years, and then decreased afterwards" | Tartışma Par27 (aynen) |
| Tanı-uyarısı | "BMI has been shown to underdiagnose obesity in older adults" | Abstract-Background (aynen) |

| APC-yaş OR'ları (Fig 3, 18-19 ref; metin aynen) | Kadın OR %95 CI | Erkek OR %95 CI | Kaynak |
|---|---|---|---|
| WHtR 85-89 | **4.91** (1.95-12.39) | **6.15** (2.24-16.89) [abstract; tam-metin Par23 erkek-CI'sı "1.95-12.39" dizgi-tekrarlı — abstract-değeri esas alındı, fark not edildi] | Abstract + Par23 |
| WHR 85-89 (E-tepe 80-84) | **7.12** (3.19-16.18) | 80-84: **6.24** (2.45-15.92) → 85-89: **5.33** (1.93-14.70) [erkekte düşüş] | Par23 |
| WC tepe | 80-84: **7.48** (3.65-15.31) sonra düşüş | 55-59: **3.19** (1.80-5.67) sonra düşüş | Par23 |
| BMI dip-tepe | 13-15 dip **0.67** (0.50-0.89) → 65-69 tepe **4.00** (0.25-7.12) sonra düşüş | 11-12 dip **0.55** (0.38-0.79) → 50-54 tepe **[kaynak-dizgi-hatası: OR 0.17 (%95 CI 0.32-3.56) aynen alındı, düzeltilmedi]** sonra düşüş | Par23 |
| Periyot WHtR 2019-21 vs 2005-06 | **1.41** (1.16-1.72) | **1.24** (1.01-1.55) [abstract; Par24 M-değeri aynen] | Abstract + Par24 |
| Periyot BMI 2019-21 vs 2005-06 | **1.19** (1.00-1.42) [en-küçük-artış] | **1.39** (1.14-**0.69 [kaynak-dizgi-hatası: üst-sınır alt-sınırdan küçük yazılmış, aynen alındı]**) | Par24 |
| Kohort BMI | "No significant differences ... across any cohorts" | aynı | Par25 |

- Dürüstlük notu: Gray-İngiltere-HSE'dir (ABD-NHANES DEĞİL; %90-beyaz örneklem, yazar-itirafı Par32) → S01.4'e birebir-falsifikasyon DEĞİL, ölçü-tersliği mekanik-kanıtıdır. Erkek-BMI-tepe ve erkek-periyot-CI satırlarındaki dizgi-hataları KAYNAKTAKİ-GİBİ alındı (düzeltilmedi, yukarıda köşeli-parantezle işaretli).

**A2. Jo vd. 2026 e-DMJ 3088 (DOI 10.4093/dmj.2025.0918 — web tam-metin okundu, Europe-PMC-dışı; NHANES 2003-2016 n=28.387 + KNHANES 2007-2023 n=94.318):**

| Age-standardized trend (Fig 1, NHANES; 2020-US-Census ref) | Sayı (aynen) | Kaynak |
|---|---|---|
| BMI-obezite | **%32.5** (E %30.9 / K %34.0) → **%41.2** (E %39.1 / K %43.3) | Sonuçlar § (Fig 1-atıflı) |
| Excess-adiposity (Lancet) | **%55.6** (E %46.7 / K %63.9) → **>%75** (E %64.3 / K %78.9) | Sonuçlar § |
| Klinik-obezite | **%29.2** (E %26.8 / K %31.5) → **%44.5** (E %41.4 / K %47.5) | Sonuçlar § |
| APC-BMI (Fig 2A, yaş+kohort-kontrollü) | **%36.9** (2003-04) → **%47.0** (2015-16); tepe-yaş **51**; kohort nispeten-düz | Sonuçlar § (Fig 2A-atıflı) |
| APC-excess (Fig 2B) | yaş-efekti ~55-tepe (erkekte **%75.3**); periyot monoton-yükseliş >%70 | Sonuçlar § |
| APC-preklinik (Fig 3A) | yaş-efekti "steep increase ... followed by a continuous decline into older ages"; periyot 2003-10 düşüş → yükselme-stabilizasyon; kohort U-şekilli, 1975-sonrası-kadın-rebound | Sonuçlar § |
| APC-klinik (Fig 3B) | yaş-efekti "increased progressively ... followed by a gradual decline in older groups"; periyot **%27.3→%51.8** (2003→2016); kohort 1924-64 düşüş → 1970-sonrası stabilizasyon | Sonuçlar § |
| Standardizasyon-körlüğü (metot-çıkarım) | "Age-standardized prevalence estimates are widely used ... However, they are insufficient to capture the life-course dynamics" + "[kohort-trendler] could not be detected using age-standardized prevalence rates alone [10]" | Giriş § (aynen) |
| Hastalık-kilo-kaybı duyarlılığı | kronik-hastalıklı-dışlama "did not alter the overall APC trends, though the age effect for clinical obesity was slightly reduced in older adults" | Sonuçlar-duyarlılık § (aynen) |

**A3. HSTAT111 crude-vs-adjusted head-to-head (NCHS-HSTAT 1960→2021-23; web-birincil-özet düzeyi — doğrudan-`cdc.gov` çekişi 403, çok-kaynaklı-search-özetiyle çapraz-tutarlı, bu turda yeniden doğrulandı):**

| Sonlanım (20+; 2021-23) | Age-adjusted | Crude | Fark (pp) | Kaynak |
|---|---|---|---|---|
| Obezite (BKİ≥30) | **%40.3** | **%40.3** | **0.0** | HSTAT111-metin + dipnot (2000-Census 20-39/40-59/60+) |
| Şiddetli-obezite | **%9.7** | **%9.4** | 0.3 | HSTAT111-metin |
| Fazla-kilo (BKİ 25-29.9) | **%31.7** | **%32.1** | 0.4 | HSTAT111-metin |

- Hüküm-değeri: DÜZEY-farkı ≈0'dır (standardizasyon DÜZEYİ çökertmez) → bu satır (a)-lehine DEĞİL, (a)-aleyhine tavandır; av-sonucu §V5'te adversarial-başarısızlık olarak kayıtlıdır (T313-A-koluyla yön-tutarlı). EĞİM-farkı (ham-vs-adjusted hücre-eğim-çifti) HSTAT-Fig'inde VERİLMEDİ — borç.
- Metot aynen (HSTAT-dipnotu): "Age adjusted by the direct method to the U.S. Census 2000 estimates using the age groups 20-39, 40-59, and 60 and older."

**A4. Ekvador-vekil disosiasyonu (PMID 42971872 — abstract-düzeyi, Fig-borcu; sonlanım BKİ-yükü DEĞİL, mekanik-vekil):**

| Girdi | Aynen-özet | Kaynak |
|---|---|---|
| Kapsam | GBD-2021 Ekvador-erişkin, 2010→2023, ölüm + DALY, crude + age-standardised | Abstract (Methods) |
| Disosiasyon | "increase occurred despite an initial improvement in age-standardised rates, indicating a dissociation between the evolution of adjusted risk and the absolute burden" | Abstract (Results, aynen) |
| Net-hüküm | "burden ... increased in absolute terms, while standardised rates showed overall declines" + "recent ... stabilisation or a rebound ..., particularly in men" | Abstract (Conclusions, aynen) |

- Dürüstlük notu: sonlanım T2DM-yüküdür (yüksek-BKİ'ye-atfedilen), S01.4 kilo-eğimi DEĞİLDİR → standardizasyonun ham-yönü TERSİNE-çevirebildiğinin VEKİL-gösterimidir, birebir-kanıt DEĞİL.

- **Dağılım ölçüsü:** A1 Fig-%95-CI (yukarıda) + Fig-3-APC-OR (%95 CI) · A2 Fig-yüzdeleri (CI'lar bu kayda çekilmedi — borç) · A3 % (SE'ler bu kayda çekilmedi — borç) · A4 yok (abstract).
- **Baz değer (K8):** A1 2005-bazları (23.22/23.52/38.45/46.29) · A2 2003-04-bazları (32.5/55.6/29.2; APC-baz %36.9/%27.3) · A3 1960-seri-bazı (bu kayda çekilmedi — borç) · A4 2010-bazı (borç).
- **Doz–yanıt (K4):** yok (trend/APC-serileri).
- **Zaman seyri:** A1 2005→2021 (16-yıl, 2020-yok) · A2 2003→2023 (NHANES-2016'da biter) · A3 1960→2023 · A4 2010→2023.
- **Etki büyüklüğü (standardize):** hesaplanmadı (ayrıştırma-yüzdeleri yazarın pay-metriğidir).
- **Dropout / kayıp veri:** HSE-2021 hemşire-ziyareti-düşüşü + öz-bildirim-BKİ (2021) + yaş-imputasyonu (2015-sonrası) yazar-itiraflı (Par32, borç-detayı); NHANES-ağırlıklı-kayıp bu dosyada AÇILMADI.
- **Yalnızca figürden okunabilenler:** Gray-Fig 1/2/3 piksel-değerleri + Jo-Fig 1/2/3 piksel-değerleri okunmadı (metin-yüzdeleri alındı); HSTAT-yaş-kırılımlı-Fig eğri-pikselleri borç.

### V3. B-kolu — 70+-ayrışımının gradyanı TERSİNE-ÇEVİRMESİ (Fig-düzeyi: Gray + Jo-duyarlılık; yön-desteği: db508-60+-tepe-dışılığı T307'den devralma)

**B1. Gray-ters-U (tam-metin hükmü — bu kolun çekirdeği):**

| Terslik-mekanizması | Sayı / aynen-metin | Kaynak |
|---|---|---|
| BMI 50-tepe → 60-65-plato → 65+-düşüş | "plateaus at around the age of 50 years and even decreased in older adults over 65 years" (Fig 2d) | Par21 |
| Santral-lineer 70'e-kadar | "consistent linear increase with age until around 70" + "WHtR clear linear increase from ages 11 to 85" | Abstract + Par21 |
| 80+-çöküş (tüm-ölçüler) | "After the age of 80, all measures declined steeply, possibly due to low numbers at older ages and survivor bias" | Par27 |
| BMI-tanı-körü | "BMI has been shown to underdiagnose obesity in older adults" | Abstract |
| Kas-yağ-karışması | "BMI cannot distinguish between muscle mass and fat mass ... highlighted for ... older aged groups" | Par05 (aynen-özet) |
| Tek-nokta-BKİ-uyarısı | "measuring BMI at a single point in time, rather than ... patient history of BMI over their life course, could be inappropriate ... particularly in older adults" | Par05 (aynen) |

**B2. Jo-duyarlılık + yaş-tepeleri (web tam-metin hükmü):**

| Terslik-göstergesi | Sayı / aynen-metin | Kaynak |
|---|---|---|
| BMI-tepe 51 → düşüş | "peak age-specific prevalence at 51 years" (NHANES Fig 2A) ; KNHANES "clear peak at age 52 years and then decreased with age" | Sonuçlar § |
| Preklinik yaş-efekti | "steep increase from early adulthood, followed by a continuous decline into older ages" (Fig 3A) | Sonuçlar § |
| Klinik yaş-efekti | "increased progressively with age, followed by a gradual decline in older groups" (Fig 3B) | Sonuçlar § |
| Hastalık-kaybı-paylaşımı | kronik-dışlamada "age effect for clinical obesity was slightly reduced in older adults" (= yaşlı-düşüşün BİR-KISMI hastalık-kilo-kaybıdır) | Duyarlılık § |

**B3. db508-60+-konumu (T307-C1'den devralma — bu kayda sayı TAŞINMADI, yön-hükmüyle yetinildi; tekrar-üretim T307-§TEKRAR-ÜRETİM'dedir):**

| Yön (aynen-devralma) | Kaynak |
|---|---|
| Obezite-tepesi 40-59'dadır; 60+ tepe DEĞİLDİR (iki-cinsiyette) | T307-V4-C1 (Fig 1 + Tablo 1) |
| Şiddetlide 60+ AÇIK-ARA-en-düşüktür; erkek-tepe 40-59, kadın-tepe 20-39+40-59 | T307-V4-C1 (Fig 3 + Tablo 3) |
| Yaş-bant-uyarısı: db508 20-39/40-59/60+ bantları Adv-347 10-yıllık-hücreleriyle BİREBİR-değil → aynı-parametre falsifikasyonu DEĞİL, yön-kanıtıdır | T307-V4-C1 dürüstlük-notu |

- **Dağılım ölçüsü:** B1 Fig-3-OR (%95 CI) · B2 Fig-metin (CI-borcu) · B3 Tablo-SE (T307'de borç).
- **Baz değer (K8):** B1 18-19-ref OR=1 · B2 NHANES-2003-04-bazı (§V2-A2) · B3 2021-23-kesit (T307'de).
- **Doz–yanıt (K4):** yok.
- **Zaman seyri:** B1 2005→2021 · B2 2003→2023 · B3 2021-23-kesit (prevalans-tepesi ≠ boyuna-kazanç-hızı; sağkalım + kohort + ilaç-baskısı karışır — yorum-bölümünde ayrıldı).
- **Etki büyüklüğü (standardize):** hesaplanmadı.
- **Dropout / kayıp veri:** HSE-yaşlı-küçük-n + sağkalım-yanlılığı (yazar-itiraflı) · db508-son-dalga yanıt-oranı T305-K5'tedir (taşınmadı).
- **Yalnızca figürden okunabilenler:** Gray-Fig 2 65+/80+-eğim-pikselleri + Jo-Fig 3 yaş-eğim-pikselleri borç.

### V4. C-kolu — kompozisyonun ham-gradyanı TAMAMEN açıklaması testi (ayrıştırma + tasarım; ABD-güncel kısmi, ABD-dışı-vekil tavan)

**C1. ABD-güncel tavan (T313-V4-C1/C3'ten devralma — bu kayda sayı TAŞINMADI, pay-hükmüyle yetinildi; tam-sayılar T313'tedir):**

| Analiz | Kompozisyon-payı (devralma) | Kaynak |
|---|---|---|
| Kranjac-2023 şiddetli (BMI≥40, 1971→2020) | CR **%6** (IC-baskın) | T313-V4-C1 (tam-metin) |
| Kranjac-2016 tavan (morbid, web-düzeyi, eşik-borcu) | obezite **%2.8** / log-BMI **%24.0** / morbid **%40.5** (tavan-kompozisyon-sayısı) | T313-V4-C2 |
| FTC-çalışma-kâğıdı (demografik-yapı → ortalama-BMI) | **<%7** (etkileşim %1.5) | T313-V4-C3 |
| Springer-2006 (ırk/etnik + yaş-dağılımı → obezite-artışı) | **~%10** | T313-V4-C3 |

**C2. Gana-vekil tavan (abstract-düzeyi, Fig-borcu — ABD DEĞİL, parametre-farklı; tavan-gösterim):**

| Analiz | Kompozisyon-payı (abstract aynen) | Kaynak |
|---|---|---|
| Mensah-2026 kadın (2003→2022, %43'e-yükseliş) | "22.5% of the increase in prevalence was due to changes in population characteristics, such as marital and educational status" | Abstract (Results, aynen) |
| Tsekpetse-2025 erkek-20-49 kent-kır farkı (kent %27.48 vs kır %12.03) | "Differences in sociodemographic characteristics explained 87% of the observed urban-rural disparities, with differences in wealth index explaining over half (77%)" | Abstract (Results, aynen) |
| Tsekpetse-yaş-gradyanı (kent-erkek, 20-24 ref) | 30-34 AOR **2.56** (1.37-4.79) / 35-39 **2.86** (1.54-5.30) / 40-44 **2.80** (1.56-5.03) / 45-49 **4.47** (2.20-9.07) | Abstract (Results) |

- Dürüstlük notu: C2 kesit-fark ayrıştırmasıdır (kent-kır / dönem-karakteristik), S01.4 ham-hücre-ZAMAN-gradyanı DEĞİLDİR; %87 ABD'ye taşınamaz (ölçü-dışı tavan).

**C3. Hücre-içi-yaş + tasarım-kiri (T307-V3-B1/B2'den devralma — metot-uyarısı, sayı-üretmez):**

| Uyarı (aynen-devralma) | Kaynak |
|---|---|
| "mean age within an age group (e.g., 20–29 years) may have varied by survey" + toplamlar yaş-düzeltilmiş / hücreler HAM | Adv-347 s.2 Methods (T307-V3-B1) |
| 2021-23 hane-seçimi (0-19/60+-tam, 20-59-kısıt) + "unexpected patterns" + birleştirme-uyarısı + yaş-standardı (20-39 %43.32 / 40-59 %40.62 / 60-74 %16.06) | OverviewBrief + Tutorials + Analytic-Guidelines (T307-V3-B2) |

- Hüküm-değeri: ham-hücre-farkı bu kaymaları İÇERİR (miktar-ayrışmadı; NHANES-mikroveri borcu T307'dedir).

- **Dağılım ölçüsü:** C1 Fig-7-bar-CI (T313'te borç) · C2 abstract-AOR (%95 CI) · C3 WALD-F + SE (T307-P1'de).
- **Baz değer (K8):** C1 şiddetli-baz %1.5 (1971/74, T313'te) · C2 Gana-bazları (bu kayda alınmadı — borç) · C3 NHES-I-bazı (T307-P1'de).
- **Doz–yanıt (K4):** yok.
- **Zaman seyri:** C1 1971→2020 · C2 2003→2022 · C3 1960→2023.
- **Etki büyüklüğü (standardize):** hesaplanmadı (ayrıştırma-payları yazar metriğidir).
- **Dropout / kayıp veri:** C-konusunun kendisi kayıp-veri/tasarım-kaymasıdır (ham-hücre-n'leri T307-P1'de).
- **Yalnızca figürden okunabilenler:** Kranjac-Fig 7 bar-pikselleri + Gana-ayrıştırma Fig/Tab'ları borç (V6).

### V5. NULL-AVI SONUCU (P1/Q3/T7/G1/G2 negatif-sonuçlar) ★

- ★ **P1 (doğrudan null-ifade avı):** `TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend` → hitCount=**2**, ikisi de konu-dışı → 2000-2026 başlık/özet-uzayında "age-adjusted şiddetli-trend SIFIRLANDI" iddiası YOK (dilim-kısıtı, yokluk kanıtı değil; ama avın en-güçlü-doğrudan-vuruşu boş-döndü).
- ★ **Q3:** 23 ayrıştırma-vuruşunda SIFIR ABD-NHANES ulusal-ayrıştırması → "kompozisyon-tam-açıklar" iddiası Europe-PMC-başlık-uzayında YOK; ABD-kanıtı gri-literatürde (C1) ve tavan-kısmi (%6-güncel).
- ★ **T7:** 28 APC-vuruşunda ABD-erişkin şiddetli-obezite APC'si YOK → yaş-etkisini periyottan-ayrıştırıp trendi-sıfırlayan kohort-çözümü başlık-uzayında YOK; en-yakın ABD-APC (Jo) standardize-körlüğü GÖSTERİR (kohort U-rebound + 51-tepe), trendi SIFIRLAMAZ.
- ★ **HSTAT-head-to-head tavanı:** 2021-23 obezite crude-vs-adjusted Δ=**0.0 pp**, şiddetli Δ=0.3 pp → standardizasyon DÜZEYDE sıfırlayacak fark ÜRETMEZ (A3, adversarial-aleyhine dürüstlük).
- ★ **Sınır-tavan notu:** kompozisyon-lehine EN-YÜKSEK ABD-dışı sayı Tsekpetse **%87**'dir (kent-kır kesit-farkı, zaman-gradyanı DEĞİL — kategori-kayması); ABD-zaman-tavanı Kranjac-2016 morbid **%40.5** (web-düzeyi, eşik-borcu) → %100-TAM-açıklamanın YARISINDAN-azı; güncel-uzatmada (2023) şiddetli-pay **%6**'ya iner.
- ★ **G1/G2-tavan notu:** 197 + 226 vuruş S01.4 hücre-eğim Fig'i VERMEZ (mortalite/yük/VIM/protokol-gürültüsü); "literatürde bu kadar var" kanıtı DEĞİLDİR.

### V6. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- Lopez-Gavilanez-2026 (PMID 42971872): GBD-Ekvador crude-vs-standardize eğri-çifti Fig/Tab'ı + APC/dekompozisyon-Tablosu → preprint-hakem-sürüm + Fig-no borcu (abstract-aşıldı-hüküm-verilmedi).
- Mensah-2026 (PMID 41540131): %22.5-pay Fig/Tab'ı + servet/eğitim-katsayı Tablosu → borç.
- Tsekpetse-2025 (PMID 40437430): %87/%77-pay Fig/Tab'ı + 20-49-yaş-AOR Tablosu → borç (ABD-dışı-vekil).
- Cook-2026 (PMID 42130465): menarş-BMI yaş/kohort-tabakalı Fig/Tab'ı (genç + son-kohort-büyük-etki) → borç.
- Seo-2026 (PMID 42209728): 75+ VIM-quartil + kilo-yönü Fig/Tab'ı (HR 1.62 [1.60-1.64] abstract-düzeyi) → borç.
- Gray-2026: Fig 1/2/3 piksel-doğrulama + Suppl Tablo S1-S8 (tam-APC-regresyon) + 2021-hemşire-kaybı + yaş-imputasyon-notu → borç (cümle-değerleri alındı, bar-CI/piksel yok).
- Jo-2026: Fig 1/2/3 piksel-doğrulama + Suppl Fig 1-5 + Tablo 1-tam + PMID-kaydırması (Europe-PMC-indeksi borcu) → borç.
- HSTAT111: yaş-kırılımlı-Fig 3 eğri-pikselleri + SE-satırları + 1960-seri-Tablosu → borç (yüzde-noktaları search-özetinden alındı, doğrudan-çekiş 403 notuyla).
- Kranjac-2016: tam-metin Yöntem (morbid-eşik + %pay-Tabloları) → kapalı-erişim borcu (T313'ten devralma).
- Adv-347→HSTAT yaş-bant-harmonizasyonu (10-yıllık-hücre ↔ 20-39/40-59/60+) NHANES-mikroverisiyle hesaplanmadı — açık-veri-açığı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (A) Standardizasyon gradyanı KÖRLEŞTİRİR (çöküş-mekaniği): Gray'de AYNI-popülasyonda BMI-ters-U (50-tepe → 60-65-plato → 65+-düşüş; Fig 2d) santral-lineer-yükselişle (70'e-kadar; WHtR 11→85 lineer, OR 4.91/6.15) ÇELİŞİR → BMI-hücre-sıralaması ("kim-en-dik") ölçü-seçimine-bağımlıdır; yaş-standardizasyon bu ölçü-körlüğünü DÜZELTMEZ (oranları 2000-Census'a sabitler, kas-yağ-karışmasını ayırmaz). Jo'da AYNI-NHANES'te age-standardize-yükseliş (%32.5→%41.2) APC'de yaş-tepesi-51 + preklinik-U-rebound (1975-sonrası-kadın) + klinik-%27.3→%51.8-periyot-yükselişini GİZLER ("insufficient to capture life-course dynamics" + "could not be detected using age-standardized prevalence rates alone") → ham-vs-standardize EĞRİ-çifti standardize-lehine DEĞİL, standardize-körlüğü-lehine ayrışır. Ekvador-vekilinde crude-yükseliş + standardize-düşüş DİSOSİYEDİR (mekanik-mümkünlük kanıtı).
  - (B) 70+-tersliği gradyanı BOZAR: 65+-BMI-düşüşü + 80+-tüm-ölçü-çöküşü (sağkalım + küçük-n) + hastalık-kilo-kaybı-paylaşımı (Jo-duyarlılık: yaşlı-etki hafif-azalır) → 60-74-ham-tepesi 60+-agregatta SİLİNİR (db508-60+-tepe-dışılığı yön-tutarlı). "30-49-önderliği" bu-terslikle KORUNUR-GİBİ-görünür ama NEDENİ biyolojik-duyarlılık DEĞİL, yaşlı-BMI-artefaktı + sağkalım-seçilimidir → ham-gradyanın mekanik-okuması zayıflar.
  - (C) Kompozisyon TAM-açıklayamaz (ABD): güncel-şiddetli-pay %6 (IC-baskın), tavan-morbid-pay %40.5 (eşik-borçlu) → %100'e ULAŞILAMAZ; <%7/~%10-gri-paylar yön-tutarlı. Gana-vekil-%87 (kent-kır) ZAMAN-gradyanı değildir → ABD-ham-hücre-gradyanına taşınamaz. Hücre-içi-yaş-kayması + 2021-23-tasarım-kırılması ham-farkı KİRLETİR (miktar-ayrışmadı) → "belirli-hücre-duyarlı" okumaya artefakt-şüphesi düşer, TAM-açıklama hükmü VERİLEMEZ.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Gray-İngiltere (%90-beyaz, HSE) ABD-NHANES-falsifikasyonu DEĞİLDİR (ölçü-tersliği mekanik-kanıtıdır; evren-farklı).
  - Jo-APC-prevalans-tepesi (%75.3-erkek-excess, %51-klinik) S01.4 kilo-KG-eğimi DEMEK DEĞİLDİR (prevalans ≠ kg-kazanç-hızı; 2020-Census-standardı Adv-347 2000-Census-standardıyla birebir DEĞİL).
  - Ekvador-disosiasyonu S01.4-yükü DEMEK DEĞİLDİR (T2DM-yükü-vekil; kilo-eğimiyle toplanamaz).
  - Gana-%87 ABD-kompozisyonu DEMEK DEĞİLDİR (kesit-fark ≠ zaman-trendi; ülke/parametre-farklı).
  - HSTAT-Δ≈0 TREND-eşitliği DEMEK DEĞİLDİR (tek-kesit DÜZEY-çifti; eğim-çifti borcu).
  - db508-kesit-tepesi boyuna-kazanç-hızı DEĞİLDİR (prevalans ≠ insidans).
  - S-dizeleri-hitCount'ları literatür-büyüklüğü DEĞİLDİR (G1/G2 gürültü-tavanı).
- **Nedensellik etiketi (K6):** KORELE (A: APC/gözetim-ekolojisi; B: yaş-ekolojisi + sağkalım-seçilimi; C: ekolojik/cebirsel ayrıştırma) · **Gerekçe:** üç-kolda da maruziyet-manipülasyonu yok; hiçbiri standardize-hücre-trendini nedensel-ayrıştırmaz, yalnızca "standardize-gradyan-doğal-seyirdir" okumasına artefakt/ölçü-şüphesi düşürür
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (trend/dağılım/APC-artefaktı taraması) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** A1-İngiltere (ORTA-UZAK, %90-beyaz-HSE) · A2-ABD-NHANES (YAKIN, ama 2003-16-penceresi + 2020-Census-standardı) · A3-doğrudan-ABD (YAKIN, bant-farklı) · A4-Ekvador (UZAK, yük-vekil) · C2-Gana (UZAK, kesit-vekil) · C1-ABD-ulusal (YAKIN, kohort-muhasebesi bireysel-tahmine taşınamaz).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:**
  - Gray-2026: "Central obesity measures, particularly WHtR, could provide a more consistent reflection of age-related increases in obesity risk" + "Age plays a significant role ... aging population could leading to further increases" (tam-metin-hüküm; dizgi-hatalı-CI'lar aynen).
  - Jo-2026: "newly defined obesity phenotypes provided added value beyond traditional BMI-based definitions" + "Korea ... generational rise ..., U.S. ... advanced phase ... stratification may be needed" + "life-course, cohort-informed approaches" (web-tam-metin-hüküm).
  - Lopez-2026: "burden ... increased in absolute terms, while standardised rates showed overall declines" + "persistent population impact" (abstract-hüküm; Fig-borcu).
  - Mensah-2026: "Socio-demographic changes ... drive the rising ... prevalence" (abstract-hüküm; Fig-borcu).
  - Tsekpetse-2025: "urban-rural disparities ... largely driven by differences in wealth index" (abstract-hüküm; Fig-borcu).
  - Cook-2026 / Seo-2026 yazar-detayları: bu dosyada ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
  - NCHS-HSTAT: "age-adjusted ... / crude ..." düzey-çifti (kurumsal-hüküm; SE-satırları-borç).
- **Veriyle uyumlu mu:** Gray-Fig 1/2/3-metin evet (yüzdeler + OR-yönleri metinle birebir; iki dizgi-hatalı-CI aynen işaretlendi) · Jo-Fig 1/2/3-metin evet (yüzdeler + APC-yönleri metinle birebir) · HSTAT-yüzdeleri kısmen (çok-ayna search-tutarlılığı; SE-satır-borcu) · **Fark nerede:** Ekvador/Gana/Cook/Seo + Gray-Suppl + Jo-Suppl + HSTAT-SE için Fig-borcu kapatılmadan uyum-hükmü VERİLEMEZ.
- **Av-sonucu hükmü (bu kaydın sorusu):** standardizasyon-çöküş hattı VEKİL-parametrede GÜÇLÜ (BMI-ters-U vs santral-lineer; APC-körlük; crude-vs-standardize-disosiasyon), doğrudan-parametrede (NHANES yaş-standardize hücre-eğim-çifti) BULUNAMADI; 70+-terslik Fig-düzeyinde GÜÇLÜ (65+/80+-düşüş + sağkalım/hastalık-paylaşımı); kompozisyon-tam-açıklama ABD'de BULUNAMADI (tavan %40.5-kısmi → %6-güncel).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** (i) Üç-kol farklı-kanıt-seviyesindedir (A-tam + B-tam + C-karma-açık/kapalı/gri) — tek-kayıtta toplanması sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR. (ii) A1-İngiltere + A4-Ekvador + C2-Gana ABD-S01.4'e birebir TAŞINAMAZ (evren/sonlanım/parametre-farklı; vekil-mekanik). (iii) A3-tek-kesit DÜZEY-çiftidir (eğim-çifti DEĞİL); standardizasyonun TREND-eğim farkı bu-Tablodan OKUNAMAZ (NCHS-DB ham-vs-adjusted EĞRİ-çifti borcu). (iv) B-kolu kesit-trajektori + APC-yaş-efekti KARIŞIMIDIR (prevalans-tepesi kazanç-hızı-değil; sağkalım + kohort + ilaç-baskısı karışır). (v) C-kolu kohort-ayrıştırması yaş-standardizasyon DEĞİLDİR (IC/CR-muhasebesi; standardize-null sorusuna dolaylı-vekil — kategori-kayması uyarısı). (vi) Gray'de iki dizgi-hatalı-CI (erkek-BMI-tepe + erkek-periyot-BMI) + erkek-WHtR-CI metin/abstract-tutarsızlığı DÜZELTİLMEDİ (aynen-bırakıldı). (vii) TEK tarama-günü (2026-11-04), TEK bibliyografik-veritabanı + web; tekrar-taranabilirlik için tam-sorgular V1'de aynen korundu.
- **İstatistik sorunları:** Gray-85-89/80-84-hücreleri geniş-CI'lı (örn. WHtR-E 1.95-12.39; WHR-K 3.19-16.18) + 80+-küçük-n-oynaklığı (yazar-itiraflı) + çoklu-hücre-düzeltmesiz APC-OR'ları; Jo-Fig-CI'ları bu-kayda-alınmadı (anlamlılık-hükmü yazar-Wald-χ²'sine-emanet); HSTAT-SE'leri alınmadı (CDC-t-testine-emanet); C2-abstract-AOR'ları model-detay-borçlu; P1-boşluğu duyarlılık-tavanlı (tam-metinde "age-standardized" geçen ama başlık/özete yazmayan kayıtlar KAÇAR).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Gray: NIHR-intramural (fon-beyanlı) · Jo: NRF-Kore (RS-2024-00355637, beyanlı) · Lopez/Mensah/Tsekpetse/Cook/Seo: çıkarılmadı (Fig-borcu ile) · HSTAT/db508: NCHS-intramural.
- **Tekrarlanabilirlik (K10):** A1-metni XML-düzeyinde-iç-tutarlı + T313-Ters-U-hattıyla-dış-tutarlı (yön-güçlü) · A2-web-tam-metin-iç-tutarlı (yön-güçlü, PMID-borçlu) · A3-search-özet-tutarlı (yön-güçlü, SE-borçlu) · B1↔B2-yön-tutarlı (yaşlı-düşüş) ama bağımsız-ABD-tekrarı YOK · C1 2016→2023 AYNI-ekip-güncellemesi (yön-tutarlı: IC-baskın; pay pencere-bağımlı %40.5→%6) ama bağımsız-ekip-tekrarı YOK → bağımsız-tekrar KISMEN.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "yaş-standardize hücre-eğimleri ham-gradyanı aynen korur (ölçüden-bağımsız biyoloji)" (A: BMI-ters-U vs santral-lineer + APC-körlük + disosiasyon-mümkünlüğü) ; "60-74-ham-tepesi doğal-seyir-hızıdır" (B: 65+/80+-BMI-düşüşü + sağkalım/hastalık-paylaşımı + 60+-agregat-silme) ; "ham-hücre-sıralaması kompozisyondan-bağımsızdır" (C: hücre-içi-yaş/tasarım-kiri + kohort/SES-payları; TAM-değil ama şaibe) ; "ağırlıklandırma tüm-dönem-karşılaştırılabilirliği garantiler" (C3: 2021-23-kırılma + birleştirme-uyarısı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "ABD-ham-hücre-farkı Tablo-7'deki-sıralamadadır" (T307-P1-Fig/Tab-hükmü bu-üç-kolla çürütülmedi; A-vekil + B-parametre-farkı + C-miktarsız-uyarı nedeniyle falsifikasyon TAMAMLANMADI — T314-falsifikatör-hattı AÇIK) ; "NHANES-yaş-standardize hücre-eğimi" (doğrudan-eğim-çifti bu-dilimde YOK; Harmonize-mikroveri borcu duruyor)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Gray-Suppl S1-S8 (tam-APC-regresyon + 2021-kayıp-notu) · Jo-Suppl Fig 1-5 + PMID-kaydırması (NHANES-2003-16 ham-vs-adjusted hücre-eğim-çifti türetimi) · HSTAT-yaş-kırılımlı Fig 3 + SE-satırları (ham-vs-adjusted EĞRİ-çifti) · Lopez-tam-metin (crude-vs-standardize Fig'i; vekil-mekanik) · Mensah/Tsekpetse-tam-metin (ayrıştırma-Yöntem; ABD-köprüsü için) · Cook-2026 tam-metin (genç/son-kohort-büyük-etki Fig'i) · NCHS-2017-18-nonresponse-bias-raporu + 2013-16-executive-summary-Fig'leri · NHANES-mikroveri yaş-standardize-hücre-trendi (T307-V1-borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) ham-vs-age-standardized HÜCRE-EĞİM-çifti (aynı-Fig'de iki-eğri; Adv-347 10-yıllık-hücre ↔ HSTAT 20-39/40-59/60+ köprüsü; NHANES-kamu-mikroverisi + 2000-Census-ağırlıklarıyla hesaplanabilir) ; BMI-vs-santral 70+-ayrışmasının ABD-NHANES karşılığı (HSE-ters-U'nun NHANES-tekrarı; WHtR/WC-köprüsü) ; BMI≥30-hücre-formal-kompozisyon-ayrıştırması (S01.4-penceresi; Kranjac-metodunun hücre-eğimlerine uygulanması)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:"severe obesity" AND TITLE_ABS:"age-adjusted" AND TITLE_ABS:trend
  &format=json&pageSize=5&resultType=core
# hitCount=2 (2026-11-04) · isabetler: 36645370 (Kore-cocuk, ABD-disi) + 15751521 (Jaipur-koroner, konu-disi)
# ABD-NHANES null-iddiasi BASLIK/OZET-duzeyinde YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE:"age-period-cohort" AND TITLE:obesity
  &format=json&pageSize=3&resultType=core
# hitCount=28 (2026-11-04) · ABD-eriskin siddetli-APC YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE:obesity AND (TITLE:decomposition OR TITLE:decompose)
  &format=json&pageSize=3&resultType=core
# hitCount=23 (2026-11-04) · SIFIR ABD-NHANES ulusal-ayristirmasi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:"age-adjusted" AND TITLE_ABS:obesity AND TITLE_ABS:trend
  &format=json&pageSize=5&resultType=core
# hitCount=197 (2026-11-04) · ilk-5 cekildi; S01.4 hucre-egim Fig'i YOK (gürültü-tavanı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:"weight change" AND TITLE_ABS:"older adults"
  &format=json&pageSize=5&resultType=core
# hitCount=226 (2026-11-04) · ilk-5 cekildi; gradyan-tersleme Fig'i YOK (tavan-notu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:41249846&format=json&resultType=core
# hitCount=1 (2026-11-04) · Gray LA, Opazo Breton M. 2026, DOI 10.1038/s41366-025-01949-5, PMC12965872
# Fig 1 (%23.22->%27.34 BMI; %23.52->%33.38 WHtR) + Fig 2 (BMI-ters-U vs santral-lineer-70) + Fig 3 (WHtR-OR 4.91/6.15) — tam-metin hükmü

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12965872/fullTextXML
# Gray tam-metin (bu turda okundu): Fig 1/2/3 + Tablo 1 + Par20/21/23/24/27 + dizgi-hatalari aynen
# Fig-pikselleri okunmadi; 80+-kucuk-n + 2021-oz-bildirim + yas-imputasyonu notu dusuldu

WEB (birincil + açik-erisim, Europe-PMC-disi):
- https://www.e-dmj.org/journal/view.php?number=3088 (Jo-2026, DOI 10.4093/dmj.2025.0918; NHANES n=28.387 + KNHANES n=94.318; Fig 1 %32.5->%41.2 / %55.6->%75+ / %29.2->%44.5; Fig 2A %36.9->%47.0 tepe-51; Fig 3A-U-rebound-1975; Fig 3B %27.3->%51.8; "insufficient ... alone [10]" — web-tam-metin duzeyi)
- https://cdc.gov/nchs/data/hestat/hestat111.htm (HSTAT111: adjusted %40.3/%9.7 vs crude %40.3/%9.4; 2000-Census 20-39/40-59/60+ — dogrudan-ce Kis 403, search-ozeti duzeyi; SE-satirlari borc)
- https://cdc.gov/nchs/products/databriefs/db508.htm + https://cdc.gov/nchs/data/databriefs/db508.pdf (db508 Fig 4/Tablo 4: 37.7->40.3 NS / 7.7->9.7; Fig 1/Tablo 1 40-59-tepesi — T307'den devralma, bu turda yeniden-dogrulandi)
- https://www.cdc.gov/nchs/data/ad/ad347.pdf (Methods: "mean age within an age group ... may have varied by survey" + adjusted-toplam vs ham-hucre — T307-P1 + PDF-metin cift-dogrulamali devralma)
- https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023 + Tutorials/SampleDesign + Analytic-Guidelines (tasarim-kirilmasi + "unexpected patterns" — T307-V3-B2 devralma)
```

(End of file — T314-K5, 2026-11-04)
