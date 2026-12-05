# ÇALIŞMA KAYDI — S01.1 T309-K5 ADVERSARİAL KARŞI-KANIT AVI (cinsiyet-ayrışmalı plato hipotezine karşı en güçlü kanıt)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "ABD erkek-ortalaması 2005–06 kırılmasıyla plato yaparken kadın-ortalaması sürer". Bu kayıt SADECE hipotezi ÇÜRÜTEN kanıtı taşır: (a) plato-iddiasını çürüten seri — her iki cinsiyet de sürer / erkek de sürer (Fig/Tab-kanıtı); (b) ayrışmayı KOMPOZİSYONA bağlayan en güçlü kanıt — ırk/etnisite-karışımı + örneklem-tasarım değişimi, yanıt-yanlılığı, ölçüm/yaş-düzeltme artefaktı. **Lehte-bulgular bu kayda yazılmadı** (siyah-erkek plato + Meksika-kadın gecikme sayıları hedef-kayıt T309-P1'dedir, buraya destek olarak taşınmadı; alt-grup plato cümleleri yalnızca kompozisyon-kaynağı olarak alınır).
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsiz her hücre Fig-borcu işaretlendi, sayı UYDURULMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — A-kolu tam-metin/veri-tablosu düzeyindedir (Ogden-2020 PMC + Hales-db360 veri-tabloları + Fryar-NHSR122 Tablo-hücreleri + Sun-2022 Fig-değerleri L1'den devralınan); B-kolu resmî NCHS birincil-doküman düzeyindedir; abstract-düzeyinde kalan her hücre Fig-borcu işaretlidir.

---

## ARAMA KÜNYESİ (S01.1 T309-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST + web (CDC/NCHS birincil dokümanları, JAMA/PMC tam-metinleri, NCHS Data Brief veri-tabloları), 2000–2026
- **S_A0 (keşif, T309-L1'den devralınan):** `TITLE_ABS:(obesity) AND TITLE_ABS:(trend OR plateau) AND TITLE_ABS:(sex OR gender) AND TITLE_ABS:(NHANES)` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 89** (2026-11-04, `resultType=core`, `pageSize=100`; L1 V1'de aynen kayıtlı, bu turda yeniden kullanılmadı — yokluk-kanıtı değil, dilim-kısıtı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(trend%20OR%20plateau)%20AND%20TITLE_ABS:(sex%20OR%20gender)%20AND%20TITLE_ABS:(NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core`
- **S_A1 (jenerik-plato çürütücü, birincil):** `EXT_ID:32857101` → **hitCount 1** (2026-11-04, `resultType=core`); isabet: Ogden CL vd. *JAMA* 2020;324(12):1208–1210, DOI 10.1001/jama.2020.14590, PMCID PMC7455882, `inPMC=Y/inEPMC=Y`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32857101&format=json&resultType=core`
- **S_A2 (ortalama-kütle jenerik-plato çürütücü):** `EXT_ID:30707668` → **hitCount 1** (2026-11-04); isabet: Fryar CD vd. *Natl Health Stat Report* 2018;(122):1–16, PMID 30707668, `inPMC=N/inEPMC=N` (tam-metin NHSR-PDF P1'de hücre-çıkarımıyla okundu → hüküm üretir)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:30707668&format=json&resultType=core`
- **S_A3 (cinsiyet-eğim ters-yönü):** `EXT_ID:36276394` → **hitCount 1** (2026-11-04); isabet: Sun vd. *Front Public Health* 2022;10:925293, PMCID PMC9582849, `inPMC=Y/inEPMC=Y` (tam-metin XML L1 V3'te okundu → hüküm üretir)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36276394&format=json&resultType=core`
- **S_A4 (uzun-seri karşı-trend, web-birincil):** Hales CM vd. NCHS Data Brief 360 (Şubat 2020) + veri-tabloları `db360_tables-508.pdf` + NCHS Health E-Stats Aralık-2020 Tablo 1/Figür (Europe PMC-dışı; CDC birincil-tabülasyon)
- **S_B1 (yanıt-oranı):** `TITLE_ABS:("response rate") AND TITLE_ABS:(NHANES)` → **hitCount 17** (2026-11-04, `resultType=core`; bu turda yeniden çekilerek doğrulandı); isabet-çekirdek: McQuillan vd. 2021 (PMID 37201135) + NCHS nonresponse-raporları (web-birincil)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22response%20rate%22)%20AND%20TITLE_ABS:(NHANES)&format=json&pageSize=25&resultType=core`
- **S_B2 (kompozisyon/tasarım, web-birincil):** NHANES Tutorials SampleDesign + Weighting + Analytic Guidelines 2011–12/2011–16 + Analytic Note 2007–2010 + NHANES 2011–2012 Overview + NCHS Health-United-States NHANES sayfası + OverviewBrief 2021–2023 + Vital Statistics Serisi 2 No.185 (2017–18 nonresponse-soruşturması) + 2013–16 nonresponse executive-summary
- **Tam-metin erişimi:** Ogden-2020 `PMC7455882` webfetch-tam-metin okundu (Methods + Results + Table + Figure-başlığı → hüküm üretir); Sun-2022 `PMC9582849/fullTextXML` L1'de okundu (Fig 1E/1F + Fig 2A/2B → hüküm üretir); Fryar-2018 NHSR-122 PDF P1'de Tablo-1/2/5/7 hücre-çıkarımıyla okundu (→ hüküm üretir); Hales-db360 CDC-HTML + `db360_tables-508.pdf` veri-tabloları web-birincil düzeyinde okundu (Fig 1/Fig 4 + Tablo-satırları → hüküm üretir); tasarım/yanıt-oranı dokümanları web-birincil metin/tabülasyon düzeyinde okundu (→ metot-hükmü); McQuillan-2021 + atıf-kohortlar abstract-düzeyinde kaldı (**Fig-borcu**, iddia üretmez)
- **Supplement okundu mu:** hayır (Ogden eki yok; db360 ek-tablosu bu tura çekilmedi — borç; NHSR eki yok)
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** S01.1 turu T309-K5 adversarial avı: A (plato-iddiasını çürüten seriler: Ogden-2020 + Hales-db360 + Fryar-toplam-satırlar + Sun-2022) + B (ayrışmayı kompozisyona bağlayan en güçlü kanıt: ırk/etnisite-karışımı + örneklem-tasarım değişimi + yanıt-yanlılığı + ölçüm/yaş-düzeltme)
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial kayıt (birincil çalışma değil); tur S01.1, T309-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Ogden-2020 DOI 10.1001/jama.2020.14590 / PMID 32857101 / PMCID PMC7455882 · Fryar-2018 PMID 30707668 · Sun-2022 PMID 36276394 / PMCID PMC9582849 · Hales-db360 NCHS Data Brief 360, DOI yok · McQuillan-2021 PMID 37201135)
- **Tam metne erişildi mi:** kısmen (Ogden tam-metin PMC okundu + Sun tam-metin L1'de okundu + Fryar PDF P1'de okundu + db360 veri-tabloları okundu → hüküm üretir; McQuillan + yan-atıflar abstract-düzeyi → o kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T309-K5

## SINIFLANDIRMA
- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; A-kolları D9-gözetim, B-kolları D9-gözetim/metot)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim-derlemesi) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + gözetim-artefaktı/kompozisyon)
- **İlgili hipotez kartı/kartları:** S01.1 cinsiyet-trend / erkek-plato vs kadın-sürüş sorusu (T309 hedef-kayıt; falsifikatör hattı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST + CDC/NCHS birincil web-dokümanları + hakemli-tam-metin taraması; insan/hayvan/hücre yok (literatür + resmî-istatistik taraması)
- **n:** A1: NHANES 1999–2018 analitik-n 92.759 gebe-dışı ölçülmüş kişi (10 dalga) ; A2: NHANES 2017–18 n=5.120 + trend-serisi 1999–2018 (10 nokta) ; A3: NHANES 1999–2016 muayene 47.233, analitik kütle 45.047 / bel 43.169 / BKİ 44.859 ; A4: NHANES 2001–2018 n=44.184 (22.075 K + 22.109 E, 9 dalga) ; B1: NCHS yanıt-oranı serisi 1999–2023 (8+ dalga) ; B2: tasarım-kılavuzları 1999→2023 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler A: 1999→2018, B: 1960→2023
- **Maruziyet / müdahale:** iki adversarial kol (S_A0–S_A4 + S_B1–S_B2, dizeler aynen yukarıda) + hedefli web-birincil çekiş (PMC-tam-metin, CDC-PDF/HTML veri-tabloları, OverviewBrief, Tutorial-kılavuzları)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) jenerik-"erkek-plato"yu Fig/Tab-düzeyinde çürüten en az bir cinsiyet-tabakalı devam-serisi kilitle (erkek de sürer; erkek-eğim ≥ kadın-eğim); (2) ayrışmayı KOMPOZİSYONA bağlayan en güçlü resmî-metot dayanağını kilitle (ırk/etnisite-karışımı + tasarım-değişimi + yanıt-düşüşü + ölçüm/yaş-düzeltme); (3) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core` + `fullTextXML`/PMC-webfetch etiket-sıyırma; CDC-PDF/HTML veri-tablosu hücre-çıkarımı + ayna-tutarlılık; NCHS-Tutorial/OverviewBrief metin-alıntısı
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (tarama + insan gözetimi derlemesi)

Hücre çalışması ise (§3.4):
- uygulanamaz (tarama + insan gözetimi derlemesi)

_(Bu kayıt adversarial tarama-derlemesidir; yukarıdaki iki blok uygulanmaz — boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| S_A0 (keşif, L1'den) | `TITLE_ABS:(obesity) AND TITLE_ABS:(trend OR plateau) AND TITLE_ABS:(sex OR gender) AND TITLE_ABS:(NHANES)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **89** |
| S_A1 | `EXT_ID:32857101` (Ogden-2020 JAMA) | 2026-11-04 | yok | **1** (`inPMC=Y/inEPMC=Y`) |
| S_A2 | `EXT_ID:30707668` (Fryar-2018 NHSR-122) | 2026-11-04 | yok | **1** (`inPMC=N/inEPMC=N`) |
| S_A3 | `EXT_ID:36276394` (Sun-2022 Front Public Health) | 2026-11-04 | yok | **1** (`inPMC=Y/inEPMC=Y`) |
| S_A4 | web-birincil (Hales-db360 + Health E-Stats; Europe PMC-dışı) | 2026-11-04 | yok (CDC birincil) | hitCount yok (web) |
| S_B1 | `TITLE_ABS:("response rate") AND TITLE_ABS:(NHANES)` | 2026-11-04 | yok (tüm yıllar) | **17** |
| S_B2 | web-birincil (Tutorials/OverviewBrief/Analytic Guidelines/Analytic Note/Health-US/Vital-Stats-185) | 2026-11-04 | Europe PMC-dışı | hitCount yok (web) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — alt-tablolarda)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Ogden-Figure eğri-pikselleri okunmadı (metin + Figure-başlığı sayıları alındı); db360 Fig 1/Fig 3 eğri-pikselleri okunmadı (veri-tablosu yüzdeleri alındı); Sun-Fig piksel-değerleri L1'de okunmadı (metin/Tablo sayıları alındı); tasarım-doküman Fig/Tab detayları borç (V5).

### V2. A — plato-iddiasını ÇÜRÜTEN seriler (Fig/Tab-düzeyi; jenerik-"erkek-plato" reddi)

**A1. Ogden CL vd. 2020, *JAMA* 324(12):1208–1210 (PMID 32857101, PMC7455882 — tam-metin PMC okundu, bu turda webfetch ile doğrulandı):**

| Sonlanım (yetişkin, BKİ≥30 obezite / ≥40 şiddetli; ölçülmüş; yaş-düzeltmeli 2000-sayımı) | Sayı (Results + Figure-başlığı aynen) | Kaynak |
|---|---|---|
| Erkek-obezite 1999–2000 → 2017–18 | **%27.5 (%95 CI 24.3–30.8) → %43.0 (37.6–48.6)** = +15.5 puan | Results metni |
| Kadın-obezite 1999–2000 → 2017–18 | **%33.4 (29.8–37.1) → %41.9 (37.8–46.1)** = +8.5 puan | Results metni |
| Erkek-şiddetli 1999–2000 → 2017–18 | **%3.1 (1.9–4.7) → %6.9 (5.1–9.1)** = +3.8 puan | Results metni |
| Kadın-şiddetli 1999–2000 → 2017–18 | **%6.2 (5.0–7.7) → %11.5 (8.9–14.5)** = +5.3 puan | Results metni |
| Meksika-erkek bienal-değişim vs beyaz-erkek | **3.0 (%95 CI 2.4–3.6) vs 1.4 (0.9–1.9) puan/2-yıl, p<.001** (Meksika-erkek DAHA DİK) | Results metni |
| Siyah-erkek obezite segment-eğimleri (ırk-koşullu; jenerik-plato DEĞİL) | segment-1 1999–2000→2005–06 **eğim 3.4 (1.8–5.0), p<.001**; segment-2 2005–06→2017–18 **eğim 0.3 (−0.6–1.2), p=.46**; eğim-farkı **p=.007** | Figure-başlığı |
| Meksika-kadın şiddetli segment-eğimleri (ırk-koşullu) | 1999–2000→2009–10 **eğim 0.1 (−0.5–0.6), p=.81**; 2009–10→2017–18 **eğim 2.1 (1.1–3.1), p<.001**; fark **p=.004** | Figure-başlığı |
| Figure-hücre-n aralıkları (güç-notu) | beyaz-erkek 879–1395; **siyah-erkek 374–662**; Meksika-erkek 266–538; beyaz-kadın 860–1447; siyah-kadın 422–702; Meksika-kadın 237–567 | Figure-başlığı |
| Analitik-n + yanıt-oranı (Methods) | **n=92.759** gebe-dışı ölçülmüş kişi; yanıt-oranı **%76.0 (1999–2000) → %48.8 (2017–18)** | Methods |
| Ağırlıklandırma (Methods) | muayene-örneklem-ağırlıkları aşırı-örneklem + yanıtsızlık + kapsama-dışı için düzeltir; prevalanslar NCHS-sunum-standardına göre değerlendirildi; yetişkin-tahminler 2000-sayım-projeksiyonuna yaş-düzeltmeli (20–39/40–59/60+) | Methods |

**A2. Hales CM vd. NCHS Data Brief 360 + veri-tabloları (Şubat 2020; CDC-HTML + `db360_tables-508.pdf` web-birincil tablo düzeyi; bu turda search-özetiyle çapraz-tutarlı alındı):**

| Sonlanım (20+; BKİ≥30 / ≥40; ölçülmüş; yaş-düzeltmeli) | Sayı (aynen) | Kaynak |
|---|---|---|
| Obezite-trend Fig 4 (10 dalga) | **30.5 (1.5) → 30.5 (1.1) → 32.2 (1.2) → 34.3 (1.4) → 33.7 (1.1) → 35.7 (0.9) → 34.9 (1.4) → 37.7 (0.9) → 39.6 (1.6) → 42.4 (1.8)** (1999–2000 → 2017–18; anlamlı lineer-trend) | Fig 4 veri-tablosu |
| Şiddetli-trend Fig 4 (10 dalga) | **4.7 (0.6) → 5.1 (0.5) → 4.8 (0.6) → 5.9 (0.5) → 5.7 (0.4) → 6.3 (0.2) → 6.4 (0.6) → 7.7 (0.7) → 7.7 (0.6) → 9.2 (0.9)** | Fig 4 veri-tablosu |
| 2017–18 kesit Fig 1 veri-tablosu (cinsiyet) | toplam **42.4 (1.8)**; erkek **43.0 (2.7)**; kadın **41.9 (2.0)**; 20–39 toplam 40.0 (2.6) / E 40.3 (3.8) / K 39.7 (2.7); 40–59 toplam 44.8 (1.9) / E 46.4 (3.2) / K 43.3 (2.7); 60+ toplam 42.8 (2.5) / E 42.2 (3.3) / K 43.3 (3.0); kaba tahminler toplam 42.5 / E 43.0 / K 42.1 | Fig 1 veri-tablosu + NOT dipnotu |
| Health E-Stats Tablo 1 cinsiyet-serisi (1999–2000 → 2017–18) | erkek-obezite **27.5 (1.5) → 43.0 (2.7)**; kadın-obezite **33.4 (1.7) → 41.9 (2.0)**; erkek-şiddetli **3.1 (0.7) → 6.9 (1.0)**; kadın-şiddetli **6.2 (0.7) → 11.5 (1.3)**; n 4.117 → 5.120 | Tablo 1 (yaş-düzeltmeli) |
| 2015–16 → 2017–18 değişim | gözlenen değişim **anlamlı DEĞİL** (obezite + şiddetli) | Fig 4 metni |

**A3. Fryar CD vd. 2018 NHSR-122 Tablo-satırları (P1-tam-metin hücre-çıkarımından devralınan; Tablo 1/5/7 + dipnot-joinpoint p'leri):**

| Hücre (yaş-düzeltmeli) | 1999–2000 (ort ± SE) | 2015–16 (ort ± SE) | p (lineer trend) + joinpoint | Kaynak |
|---|---|---|---|---|
| Tüm-erkek kütle (kg) | 85.9 ± 0.7 | 89.8 ± 0.9 | **p<0.001 (lineer; joinpoint YOK)** | Tablo 1 |
| Tüm-kadın kütle (kg) | 74.3 ± 0.8 | 77.4 ± 0.8 | **p<0.001 (lineer; joinpoint YOK)** | Tablo 1 |
| Tüm-erkek bel (cm) | 99.1 ± 0.6 | 102.1 ± 0.8 | **p<0.001 (joinpoint YOK)** | Tablo 5 |
| Tüm-kadın bel (cm) | 92.2 ± 0.9 | 98.0 ± 0.7 | **p<0.001 (joinpoint YOK)** | Tablo 5 |
| Tüm-erkek BKİ | 27.8 ± 0.2 | 29.1 ± 0.3 | **p<0.001** | Tablo 7 |
| Tüm-kadın BKİ | 28.2 ± 0.3 | 29.6 ± 0.3 | **p<0.001** | Tablo 7 |

**A4. Sun vd. 2022, *Front Public Health* 10:925293 (PMID 36276394, PMC9582849 — tam-metin XML L1 V3'te okundu; bu kayda Fig-sayıları L1'den taşınır, yeniden-uydurma yok):**

| Sonlanım (yaş-düzeltmeli, 2001→2018, 9 dalga, n=44.184) | Sayı (L1 V3 aynen) | Kaynak |
|---|---|---|
| Genel-obezite kadın | **%33.09 → %41.36** = +8.27 puan; OR-yıl **1.006 (%95 CI 1.004–1.009), p<.001** | Fig 2A + Tablo 2 |
| Genel-obezite erkek | **%26.88 → %42.43** = +15.55 puan; OR-yıl **1.008 (1.005–1.010), p<.001** (erkek-eğim DAHA DİK; yakalama + geçiş) | Fig 2A + Tablo 2 |
| Abdominal-obezite kadın | **%57.58 → %67.33** = +9.75 puan; OR-yıl 1.008 (1.005–1.010) | Fig 2B + Tablo 2 |
| Abdominal-obezite erkek | **%39.07 → %49.73** = +10.66 puan; OR-yıl 1.005 (1.003–1.008) | Fig 2B + Tablo 2 |
| Ortalama BKİ kadın / erkek | kadın **28.06 → 29.57**; erkek **27.74 → 29.50** (β=0.10, p<.001) | Fig 1E/1F metni |
| Ortalama bel kadın / erkek | kadın **92.75 → 97.67 cm**; erkek **99.14 → 102.86 cm** (β=0.28, p<.001) | Fig 1E/1F metni |

- **Dağılım ölçüsü:** A1 % + %95 CI (ağırlıklı, yaş-düzeltmeli) + bienal-eğim CI'ları; A2 % + (SE) (veri-tablosu SE sütunu); A3 ort ± SE (Taylor-linearization); A4 ağırlıklı-ortalama ± SE + prevalans-% + OR (%95 CI)
- **Baz değer ve mutlak ölçek (K8):** bazlar yukarıda (1999–2000 / 2001–02 sütunları); erkek-artışı kadından BÜYÜKTÜR (A1 +15.5 vs +8.5 puan; A4 +15.55 vs +8.27 puan; A2 Health E-Stats aynı); toplam-obezite bazı %30.5 → %42.4 (+11.9 puan)
- **Doz–yanıt (K4):** yok (dönem trendleri; 9–10 dalga-noktası, doz yok)
- **Zaman seyri:** A1–A4 1999→2018 monoton-artış (A2'de 2015–16→2017–18 adım NS ama yön yukarı; A1'de tek istisna ırk-koşullu siyah-erkek segment-2 ns'i — V3'te kompozisyon-kolu)
- **Etki büyüklüğü (standardize):** hesaplanmadı (gözetim-ortalaması/prevalansı; mutlak puan + CI yukarıda)
- **Dropout / kayıp veri:** dalga-yanıt-oranı düşüşü + eksik-veri V3'tedir (bu kolun konusu değil; sayı-borcu yok)
- **Raporlanan ama tabloda olmayanlar:** Ogden-Figure eğri-piksel-değerleri + Table genç-kesit hücreleri (çocuk-tablosu bu kayda alınmadı — konu-dışı); db360 Fig 2/Fig 3 ırk×cinsiyet hücreleri (borç, V5); Sun Tablo 1 havuz-%leri + Fig 1C/1D yoğunluk-eğrileri (borç)

### V3. B — ayrışmayı KOMPOZİSYONA bağlayan en güçlü kanıt (resmî-metot + tasarım + yanıt; sayı-üretmez-uyarı DEĞİL, birincil-tabülasyon/alıntı)

**B1. Irk/etnisite-karışımı + örneklem-tasarım değişimi (web-birincil metin, aynen-alıntı; doğrudan-CDC çekişi + search-özeti çift-doğrulamalı):**

| Girdi | Aynen-metin / sayı | Kaynak |
|---|---|---|
| Aşırı-örneklem tarihçesi | "survey cycles prior to 2007-2008 oversampled Mexican American persons rather than all Hispanic persons. The oversample of non-Hispanic Asian persons began in the 2011-2012 survey cycle. In August 2021-August 2023, there was no oversampling by race and Hispanic origin to minimize in-person interactions during the COVID-19 pandemic." | NHANES Tutorials — Sample Design Module (web-birincil) |
| Alt-grup uyarısı | "NCHS recommends that researchers not calculate estimates for all Hispanic persons for survey periods prior to 2007 or for Hispanic subgroups other than Mexican American in any survey cycle. It is also recommended to exercise caution when presenting estimates by race and Hispanic origin for the August 2021-August 2023 cycle because no oversampling by race and Hispanic origin was conducted during that cycle." | Sample Design Module — WARNING kutusu (aynen) |
| 2007-kırılması (2005–06 kipiyle AYNI-pencere) | "The most significant change is that all Hispanic persons were targeted for oversampling, rather than just Mexican-American persons." + "researchers should not calculate estimates for non-Mexican American Hispanics or for all Hispanics for the 1999-2002 and 2003-2006 survey periods." + 2005–2008-birleştirmede ağırlık-yeniden-ölçekleme + nokta-tahmin/SE-karşılaştırma uyarısı | Analytic Note Regarding 2007–2010 Survey Design Changes (NCHS, 25 Nisan 2011; web-birincil) |
| 2011-kırılması (sabit-n trade-off) | "Asians and Mexican Americans each comprise about 13–14 percent of the unweighted examined sample" + "the total sample size in any year is fixed ... sample sizes for Hispanic persons and non-low income white and other persons were decreased in order to increase the sample sizes for Asians" + poststratifikasyon CPS→ACS değişimi ("made, in part, as a result of the addition of the Asian oversample") | NHANES 2011–2012 Overview + Analytic Guidelines 2011–12 (web-birincil) |
| Irk-koşullu seyir (kompozisyon-kanıtı, A1'den) | siyah-erkek segment-2 ns (0.3 [−0.6–1.2], p=.46) vs Meksika-erkek dik-artış (3.0 vs 1.4, p<.001) + hücre-n aralıkları (siyah-erkek 374–662; Meksika-erkek 266–538) → toplam-erkek artışı beyaz + Meksika-erkek sürükler; görünür-"erkek-plato" tek-hücreye indirgenir | Ogden-2020 Results + Figure-başlığı (Fig-düzeyi) |
| Toplam-cinsiyet reddi (iç-sorgulayıcı) | tüm-erkek p<0.001 + tüm-kadın p<0.001 (kütle/bel/BKİ üç-sonlanımda joinpoint YOK) → jenerik-plato/gecikme bu raporun KENDİ toplam-satırlarıyla REDDEDİLİR | Fryar-2018 Tablo 1/5/7 (P1 Tablo-düzeyi) |

**B2. Yanıt-yanlılığı (resmî-tabülasyon düzeyi; abstract-değil):**

| NHANES dönemi | Mülakat yanıt % | Muayene yanıt % | Tarama % | Kaynak |
|---|---|---|---|---|
| 1999–2000 | 81.9 | **76.3** | ~98–100 | Analytic Guidelines Tablo D (T305-K5 B1'den devralınan resmî-seri) |
| 2011–2012 | 72.6 | 69.5 | ~98–100 | Tablo D |
| 2013–2014 | 71.0 | 68.5 | ~98–100 | Tablo D |
| 2015–2016 | 61.3 | **58.7** | 94.3 | Tablo D + Weighting-örneği |
| 2017–2018 | 51.9 (52) | **48.8** (49) | 90.9 | Response-Rates PDF + Vital Stats 185 + Health-US |
| 2017–Mar 2020 | 51.0 | 46.9 | 88.7 | OverviewBrief 2021–2023 |
| **Ağu2021–Ağu2023** | **34.6** | **25.7** (25.6 PDF-tablo) | **65.6** | OverviewBrief + Response-Rates PDF (bu turda web-düzeyinde yeniden doğrulandı) |

| Girdi | Aynen-özet / hüküm | Kaynak |
|---|---|---|
| Birleştirme-uyarısı | "Analysts should use caution when combining August 2021-August 2023 with earlier cycles" + "estimates for age and race-Hispanic origin subgroups ... may show unexpected patterns" | OverviewBrief 2021–2023 (kurumsal-hüküm, web-birincil) |
| 2017–18 soruşturması (yanlılık KANITI, ağırlık-güvencesi değil) | "found both nonresponse bias and sampling variation (i.e., the sample of counties visited ...)" → "enhanced weighting methods were required" + sonraki-dalgalarda kullanıldı | OverviewBrief + Health-US NHANES sayfası (aynen-özet) |
| 2021–23 soruşturması (adversarial-aleyhine dürüstlük notu) | "found no evidence that the randomly sampled counties did not adequately represent ..." + "no major sources of bias were found that were not adequately addressed with weighting methods" (ağırlık-sonrası güvence; ham-karşılaştırma güvencesi DEĞİL) | OverviewBrief (aynen-özet) |
| R-göstergesi (2013–16) | "no evidence that the nonresponse bias prior to any weighting adjustment for 2013-2014 and 2015-2016 is larger than that for 2011-2012, despite declining response rates" (ağırlık-ÖNCESİ; ağırlık-sonrası bias-azaldı hükmü ayrı) | 2013–16 nonresponse executive-summary (web-birincil) |
| Ağırlık-mekaniği | muayene-ağırlıkları seçim + yanıtsızlık + kapsama-dışı için düzeltir; her-alt-örneklem kendi-ağırlığı; CPS→ACS poststratifikasyon-değişimi (Asya-eklemesi nedeni) | Tutorials-Weighting + Health-US (web-birincil) |

**B3. Ölçüm/yaş-düzeltme artefaktı (birincil-metot cümlesi; ham-farkı kirletir):**

| Girdi | Aynen-metin | Kaynak |
|---|---|---|
| Hücre-içi-yaş-kayması | "All models included interaction terms for age and survey because mean age within an age group (e.g., 20–29 years) may have varied by survey." + "Tests for trends on the total groups of adults (20–74 years of age) were done on age-adjusted values; consequently, no interaction terms were included" (toplamlar yaş-düzeltmeli, hücreler HAM-hücre) | Advance Data 347 s.2 Methods (P1-tam-metin + CDC-PDF-metin çift-doğrulamalı; T307-K5 B1'den devralınan) |
| Yaş-standardı (trend-karşılaştırma) | 20–74-trend: 20–39 %43.32 / 40–59 %40.62 / 60–74 %16.06; 20+-trend: 20–39 %39.66 / 40–59 %37.18 / 60+ %23.16 — ham-hücre ile düzeltilmiş-toplam karıştırılmamalı | Analytic Guidelines 2011–12 (web-birincil-özet) |
| Cinsiyet-eşik asimetrisi (düzey-artefaktı) | abdominal-obezite eşiği erkek ≥100 cm / kadın ≥88 cm → kadın-abdominal DÜZEYİ her-dalgada erkek-ÜSTÜDÜR (L1 Fig 2B: kadın>erkek tüm-dalgalar); eğim-karşılaştırması daha temizdir | Sun-2022 Metot §2 (L1 V3 aynen-tanım) |
| Joinpoint-kırılganlığı | kuadratik-ön-test + Joinpoint (modifiye-BIC, segment-başına ≥3 nokta) ile veriden-sonra kırılma; 9-noktalı seri + çoklu-test (alt-grup × 4-sonlanım × 2-cinsiyet) düzeltmesiz; segment-2 p'leri (.44/.948/.867/.073/.46) "eşdeğerlik" değil "reddedememe"dir | Fryar-2018 Methods + Ogden-2020 Methods (tam-metin) |

- **Dağılım ölçüsü:** B1 ağırlıksız-yanıt-% + hücre-n aralıkları + eğim-CI'ları; B2 ağırlıksız-yanıt-% (tarama-düzeltmeli); B3 WALD-F p + SE + R-eşiği (P1'de)
- **Baz değer (K8):** baz 1999–2000 muayene-%76.3 → son-dalga-%25.7 (−50.6 puan; üçte-bire çöküş); tarama %~98–100 → %65.6
- **Doz–yanıt (K4):** yok (dönem/tasarım serileri)
- **Zaman seyri:** monoton yanıt-düşüşü (en-dik basamak 2015–16 → 2017–18 → 2021–23) + tasarım-kırılmaları 2007 + 2011 + 2021–23 (2005–06-kipi tasarım-kırılmasıyla AYNI-pencerede)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yanlılık-miktarı bu kayda HESAPLANMADI — sayı-uydurma yasağı)
- **Dropout / kayıp veri:** bu kolun KONUSU kayıp-verinin kendisidir (tarama+mülakat+muayene yanıtsızlığı; db-son-dalga n=5.929 yöntem-notu hedef-kayıttadır)
- **Raporlanan ama tabloda olmayanlar:** NHANES yanıt-oranı PDF'lerinin yaş-cinsiyet satırları (toplam-satırlar alındı; alt-grup borcu); OverviewBrief-ağırlık-bölümü Fig/Tab'ı + 2017–18-bias-raporu Fig'leri (borç, V5)

### V4. KARŞILAŞTIRMA işareti (erkek-plato vs kadın-sürüş sorusu) ★

- ★ **A1 + A2 + A4 (Fig/Tab-düzeyi):** 1999→2018 genel-obezitede her iki cinsiyet YUKARI; erkek-artışı kadından BÜYÜK (Ogden +15.5 vs +8.5 puan; Sun +15.55 vs +8.27 puan; Health E-Stats aynı) → jenerik-"erkek-plato + kadın-sürüş" yönü TERSİNE döner (erkek-yakalama + geçiş; 2017–18 kesitte erkek %43.0 vs kadın %41.9, toplam %42.4).
- ★ **A3 (Fig/Tab-düzeyi):** ortalama-kütle/bel/BKİ toplam-satırlarında her iki cinsiyet p<0.001 lineer, joinpoint YOK → jenerik-plato/gecikme toplamda YOKTUR; plato/gecikme yalnızca ırk-koşullu hücrelerdedir (P1 kapsamı).
- ★ **B1 (metot-düzeyi):** ırk-koşullu hücre-platosu cinsiyet-biyolojisi DEĞİL kompozisyon/tasarım-penceresi taşır (2007-Hispanik-kırılması 2005–06-kipiyle aynı-pencerede; 2011-Asya-eklemesi sabit-n'de Hispanik/beyaz-n'yi düşürdü; 2021–23 ırk-örneklemesizliği + birleştirme-uyarısı; siyah-erkek hücre-n 374–662/dalga).
- ★ **B2 (resmî-tabülasyon):** plato/geçikme-penceresi (2005–06 → 2015–16 → 2017–18) yanıt-oranı-çöküş basamaklarıyla ÖRTÜŞÜR (muayene %76.3 → %48.8 → %25.7); 2017–18-soruşturması bias + örneklem-varyasyonu buldu → ham-hücre karşılaştırması ağırlık-öncesi KARŞILAŞTIRILAMAZ (ağırlık-sonrası NCHS-hükmü ayrı).
- ★ **B3 (metot-düzeyi):** ham-hücre-farkı hücre-içi-yaş-kaymasını İÇERİR (Adv347-itirafı) + toplamlar yaş-düzeltmeli/hücreler ham → toplam-cinsiyet ile hücre-cinsiyet karıştırılamaz; kadın-abdominal düzey-fazlalığı eşik-asimetrisidir (88 vs 100 cm), eğim-temizdir; segment-2 ns'leri eşdeğerlik-kanıtı DEĞİLDİR.

### V5. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- McQuillan-2021 (PMID 37201135): mülakat-%68→%53 / çocuk-%81→%65 / muayene|mülakat->%93 sayıları abstract-düzeyidir; yanıt-Fig/Tab'ı Stage-3'e borç.
- Hales-db360 Fig 2/Fig 3 ırk×cinsiyet hücreleri (2017–18 kesit) + Tablo-SE tam-satırları (Fig 1 ötesi) → borç (yön-hükmü Fig 1/Fig 4 veri-tablosuyla kuruldu).
- Ogden-2020 genç-tablosu (Table: 0–23-ay/2–5/6–11/12–19 ırk×cinsiyet trendleri) → konu-dışı-borç (yetişkin-sorusu değil).
- Sun-2022 Tablo 1 (havuz-ağırlıklı %) + Tablo 2-tam-satırlar + Fig 1C/1D yoğunluk-eğrileri + 2015-16→2017-18 kadın-BMI/bel fark-CI/p'si (tek-dalga plato-sinyali) → borç (L1 V3-yönüyle yetinildi).
- 2017–18-bias-raporu (Vital Stats 185 tam-PDF Fig'leri) + 2013–16-executive-summary Fig'leri + OverviewBrief-ağırlık-bölümü + Response-Rates yaş-cinsiyet satırları → borç.
- Adv-347→NHSR-122→db360 yaş-bant-harmonizasyonu (10-yıllık-hücre ↔ 20–39/40–59/60+) NHANES-mikroverisiyle hesaplanmadı — açık-veri-açığı.
- S-dizeleri-hitCount'ları literatür-büyüklüğü DEĞİLDİR (S_B1-jeton-OR + S_A0-konu-dışı-gürültü; V1-dürüstlük-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V2) Jenerik-"erkek-plato + kadın-sürüş" Fig/Tab-düzeyinde REDDEDİLİR: 1999→2018 erkek-obezite %27.5→%43.0 (+15.5) vs kadın %33.4→%41.9 (+8.5) (Ogden-Results); toplam-obezite %30.5→%42.4 + şiddetli %4.7→%9.2 (db360-Fig 4); ortalama-kütle/bel/BKİ toplam-satırlarında iki-cinsiyet p<0.001 lineer, joinpoint YOK (Fryar-Tablo 1/5/7); 2001→2018 erkek-eğim kadından DİK (Sun OR-yıl 1.008 vs 1.006; +15.55 vs +8.27 puan). 2017–18-kesitte erkek ≈ kadın (43.0 vs 41.9, toplam 42.4) — ayrışma DÜZEYDE değil, yalnızca ırk-koşullu EĞİMDEDİR.
  - (V3-B1) Görünür-ayrışma ırk/etnisite-kompozisyonu + tasarım-penceresi taşır: siyah-erkek segment-2-ns'i (0.3 [−0.6–1.2], p=.46) tek-hücreye indirgenir (n 374–662/dalga); Meksika-erkek aynı-pencerede beyaz-erkekten ANLAMLI-dik artar (3.0 vs 1.4, p<.001) → "erkek" tek-popülasyon DEĞİLDİR. 2007-Hispanik-kırılması (Meksika→tüm-Hispanik) 2005–06-kipiyle aynı-pencerededir ve NCHS 1999–2006-tüm-Hispanik tahminini YASAKLAR; 2011-Asya-eklemesi sabit-n'de Hispanik/beyaz-n'yi düşürdü (herbiri ~%13–14); 2021–23 ırk-örneklemesizliği + birleştirme-uyarısı + "unexpected patterns" dönem-karşılaştırılabilirliği KIRAR.
  - (V3-B2) Plato/gecikme-penceresi yanıt-çöküşüyle ÖRTÜŞÜR: muayene %76.3→%48.8→%25.7, tarama %~98–100→%65.6; 2017–18-soruşturması bias + örneklem-varyasyonu bulup ek-ağırlık getirdi → ağırlık-ÖNCESİ ham-hücre farkları dönemler-arası karşılaştırılamaz. 2021–23-soruşturması "giderilemeyen-major-bias-yok" hükmü ağırlık-SONRASI güvencedir, ham-trend güvencesi DEĞİL.
  - (V3-B3) Ham-hücre-farkı ölçüm/yaş-kiri İÇERİR: hücre-içi-ortalama-yaş dalgalar-arası değişir (Adv347-itirafı) ve toplamlar yaş-düzeltmeli/hücreler ham-hücredir → toplam-cinsiyet ≠ hücre-cinsiyet. Kadın-abdominal düzey-fazlalığı eşik-asimetrisidir (88 vs 100 cm). Segment-2 ns'leri (p=.44/.948/.867/.073/.46) eşdeğerlik-kanıtı DEĞİL, reddedememe-hükmüdür (SE~0.5–1.7, n~400–600/dalga plato-hücresinde güç-sınırlı).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Erkek-dik-eğim NEDENSEL cinsiyet-mekanizması DEMEK DEĞİLDİR (gözlemsel kesitsel-trend; yaş/ırk/eğitim-düzeltmeli OR, nedensellik yok).
  - "Siyah-erkek platosu KESİN-artefakttır" DEMEK DEĞİLDİR (üç-sonlanımda aynı-kırılma [P1] + 2-ek-dalgada sürme [Ogden-Figure] yön-tutarlıdır; bu kayıt falsifikasyonu TAMAMLAMAZ — güç/yanıtsızlık şüphesi düşürür).
  - Yanıt-oranı-düşüşü YANLILIK-kanıtı DEĞİLDİR (katılım-düşüşü ≠ seçilim-yanlılığı; NCHS ağırlık-sonrası major-bias-bulunamadı hükümleri B-okumasını SINIRLAR).
  - Tasarım-kırılmaları MİKTAR-kanıtı DEĞİLDİR (uyarı-cümlesi etki-büyüklüğü vermez; miktar-ayrışması NHANES-mikroverisiyle hesaplanmadı — açık).
  - hitCount'lar (89/17/1) "literatürde bu-kadar-kanıt-var" DEMEK DEĞİLDİR (çoğu konu-dışı/jeton-OR; V1-elektronik-notu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** A-kolları tekrarlı-kesitsel gözetim-trendi + B-kolları tasarım/katılım-ekolojisi; hiçbir kol maruziyet-manipülasyonu taşımaz, yalnızca jenerik-plato okumasını çürütüp ayrışmayı kompozisyona indirger
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (ortalama/prevalans-trendi + tasarım-artefaktı taraması) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** doğrudan ABD (ölçülmüş boy/kilo/bel; 20+ sivil-kurumsal-olmayan) YAKIN; nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik-trend + ağırlık-modeli-bağımlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - Ogden-2020: "Obesity and severe obesity increased among adult men and women, with no change in obesity among non-Hispanic Black men after 2005-2006 and a more rapid increase in Mexican American than in non-Hispanic White men." + "response rate 76.0%→48.8%; errors ... were minimized with weighting adjustments" (tam-metin-hüküm).
  - Hales-db360: "From 1999–2000 through 2017–2018, the prevalence of both obesity and severe obesity increased among adults." + "The observed changes between 2015–2016 and 2017–2018 were not significant (Figure 4)." (web-birincil-hüküm).
  - Fryar-2018: "Since 1999, mean weight, waist circumference, and BMI increased for all age groups, for non-Hispanic white and Mexican-American men and women, and for non-Hispanic black women. Among non-Hispanic black men, weight, waist circumference, and BMI increased until 2005-2006 and then remained level." (abstract-hüküm; P1-Tablo ile uyumlu).
  - Sun-2022: "Genel + abdominal obezite ABD erişkinlerinde ağır yük olmaya devam ediyor; 2001→2018 her iki cinsiyette artış eğrisi sürüyor." (L1-özet-hüküm).
  - NCHS-OverviewBrief/Tutorials: birleştirme-uyarısı + "unexpected patterns" + tasarım-tarihçesi + ağırlık-güvencesi (kurumsal-hüküm; web-özet).
  - McQuillan-2021: mülakat-yanıtı düştü ama akış-aşağı onam/katılım korundu (abstract-hüküm; Fig-borcu).
- **Veriyle uyumlu mu:** Ogden-tam-metin evet (Results-sayıları + Figure-eğimleri + Methods-ağırlık-notu metinle birebir); db360 evet (Fig 4-serisi + Fig 1-cinsiyet-tablosu beş-ayna-tutarlı); Fryar-toplam-satırlar evet (P1-Tablo 1/5/7 dipnotlarıyla birebir); Sun evet (L1-Fig 2A/2B sayıları iddia-yönüyle aynı-yönde); McQuillan + tasarım-detay-oranları için **uyum-hükmü VERİLEMEZ** (Fig-borcu) · **Fark nerede:** yazar-cümleleri mekanizma-iddiasına çevrilemez (gözetim raporları maruziyet-mekanizma kurmaz); NCHS'in "major-bias-yok + ağırlık-telafisi" hükümleri B-okumasını SINIRLAR (bu kayıt NCHS-hükmünü devralmaz, yalnızca raporlar); siyah-erkek segment-2-ns'i eşdeğerlik-kanıtı olarak OKUNAMAZ
- **Fark nerede:** hedef-hipotezin jenerikleştirilmiş hali ("erkekler durdu / kadınlar gecikmeli arttı") Ogden-Results + db360-Fig 4 + Fryar-toplam-satırlar + Sun-Fig 2A/2B ile UYUMSUZDUR — yazar-metinler bulguyu ırk/etnisite-koşullu verir, toplam-cinsiyete genelletmez

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - (1) Üç-kanıt-seviyesi tek-kayıtta toplandı (A-tam-metin + A-web-birincil + B-metot/resmî) — sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR.
  - (2) Tekrarlı-kesitsel tasarım (birey-takibi yok) — hücre-farkı yaş-etkisi + dönem-etkisi + kohort-etkisini karıştırır; plato-hücresi güç-sınırlı (siyah-erkek ~400–600/dalga; Meksika-erkek 266–538/dalga; Meksika-kadın 2011–12 n=237 çukuru).
  - (3) Kırılma-noktası veriden-sonra (Joinpoint-BIC, ≥3-nokta/segment) + çoklu-test düzeltmesiz (alt-grup × 4-sonlanım × 2-cinsiyet) → 0.05-eşik-avcılığı riski; duyarlılık (farklı-standart-popülasyon, ham-vs-düzeltilmiş) raporlanmadı.
  - (4) Doğrudan-CDC çekişi bazı-PDF'lerde 403 verdi → db360/search-ayna-tutarlılığına dayanır (beş-ayna birebir-tutarlı; SE-satırları borç-notuyla).
  - (5) Sun-abdominal eşik-asimetrisi (K≥88 / E≥100 cm) düzey-karşılaştırmasını kirletir (eğim-temizdir).
  - (6) Kısa-seriler (Asyalı 2011–12→, Hispanik 2007–08→, 2021–23 ırk-örneklemesiz) kırılma-gücüne girmez.
- **İstatistik sorunları:** 9–10-noktalı trend + kuadratik-ön-test + joinpoint + parçalı-2-segment → çoklu-karşılaştırma düzeltmesi YOK; segment-2 p'leri "reddedememe"dir, eşdeğerlik-sınırı tanımlanmadı; SE'ler ~0.5–1.7 (kütle) / 1–3 puan (prevalans) — plato-derinliği SE-içidir; lb↔kg yuvarlama sıralamayı değiştirmez; S-dizeleri geniş-jeton-OR gürültüsü taşır.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Ogden/Fryar/Hales-NCHS-intramural (kamu); Sun-Çin-kurum-fonu (L1-beyanı); McQuillan-NCHS-intramural; tasarım-dokümanları NCHS-kurumsal (detay-borcu)
- **Tekrarlanabilirlik (K10):** bağımsız-uzatma tutarlılığı GÜÇLÜ-TERS-YÖNDE — Ogden-2020 (2017–18'e uzatma) toplam-erkek artışını BÜYÜTÜR (%27.5→%43.0) ve siyah-erkek plato-yönünü 2-ek-dalgayla SÜRDÜRÜR (fark p=.007) → jenerik-plato ÇÜRÜR, alt-grup-plato yön-tutarlı kalır; Sun-2022 (2001→2018) erkek-dik-yönü bağımsız-NHANES-penceresinde TEKRARLAR; db360-Fig 4 10-noktalı monoton-artışı NCHS-içi TEKRARLAR; yanıt-oranı-serisi NCHS-PDF'lerinde iç-tutarlı + web-dış-tutarlı (güçlü-tekrar); ham-hücre yaş-standardize-tekrarı + bant-harmonize-tekrarı YOK (açık-veri-açığı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "ABD-erkek-ortalaması 2005–06'dan sonra plato yaptı, kadın-ortalaması gecikmeli sürdü" JENERİK hali (A1: erkek +15.5 vs kadın +8.5 puan artar + A2: %30.5→%42.4 monoton-artış + A3: iki-cinsiyet p<0.001 lineer/joinpoint-YOK + A4: erkek-eğim-daha-dik) ; "ayrışma cinsiyet-biyolojisidir" (B1: ırk-koşullu-eğim + tasarım-kırılmaları 2007/2011/2021–23 + birleştirme-uyarısı; B2: yanıt-çöküşü + 2017–18-bias-varyasyon-bulgusu; B3: hücre-içi-yaş-kayması + yaş-düzeltme-asimetrisi + eşik-asimetrisi + ns≠eşdeğerlik) ; "ağırlıklandırma tüm-dönem-karşılaştırılabilirliği garantiler" (B2: 2017–18-soruşturması bias+varyasyon buldu — garanti-değil, metot-güvencesi)
- **Bu çalışmanın zayıflatMAdığı (dürüstlük-sınırı):** "non-Hispanik-siyah-erkek kütle/bel/BKİ 2005–06-kırılmalı plato + Meksika-kökenli-kadın kütle 2009–10-kırılmalı gecikme" ALT-GRUP hali (P1-Tablo 1/5/7 + Ogden-Figure üç-sonlanım-tutarlılığı bu-üç-kolla çürütülmedi; B-güç/yanıtsızlık-şüphesi + B-tasarım-uyarısı miktar-ayrıştırması yapılmadan falsifikasyon TAMAMLANMADI — T309-falsifikatör-hattı AÇIK)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Ogden-2020 Figure-tam-eğri + Ek-ağırlık-duyarlılığı (yanıtsızlık-eki); Hales-db360 Tablo-1/3-tam-SE-satırları + Fig-2/Fig-3 ırk×cinsiyet-hücreleri; Fryar-NHSR-122 Tablo-2 (lb-çapraz) + Teknik-Not hücre-n'leri (P1'de); Sun-2022 Fig 1E/1F + Fig 2A/2B ham-değer-fark-CI/p'si (tek-dalga kadın-yavaşlama testi); Flegal-Kruszon-Moran *JAMA* 2016;315:2284–2291 (2005–2014-köprüsü); Hales *JAMA* 2018;319:1723–1725 (2007–2016-köprüsü); 2017–18-nonresponse-bias tam-raporu (Vital Stats 185 Fig'leri) + 2013–16-executive-summary Fig'leri; NHANES-mikroveri yaş-standardize-hücre-trendi (V1–V3-borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) — (V1) Tablo-1 kırılmalarının yaş-kompozisyonu + yanıtsızlık-ayrıştırması (hücre-içi-ortalama-yaş dalga-serisi + 2000-standart-dışı duyarlılık; NHANES-kamu-mikroverisiyle hesaplanabilir); (V2) alt-grup-içi dağılım (p10/p50/p95) 1999→2018 — ortalama-platonun kuyruk-payını ayırmak için; (V3) yanıt-oranı dalga-serisi + ağırlık-kalibrasyon duyarlılığı (2017–18-modu-ağırlıklarla yeniden-hesap + yanıtsızlık-BKİ-gradyanı)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(obesity)%20AND%20TITLE_ABS:(trend%20OR%20plateau)%20AND%20TITLE_ABS:(sex%20OR%20gender)%20AND%20TITLE_ABS:(NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core
# hitCount=89 (2026-11-04, T309-L1 V1) · S_A0 kesif-dilimi; konu-disi-gurultu notu L1'de

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:32857101&format=json&resultType=core
# hitCount=1 (2026-11-04) · Ogden CL vd. 2020, DOI 10.1001/jama.2020.14590, PMC7455882, inPMC=Y/inEPMC=Y
# Erkek %27.5(24.3-30.8)->%43.0(37.6-48.6) / Kadin %33.4(29.8-37.1)->%41.9(37.8-46.1)
# Siddetli E %3.1(1.9-4.7)->%6.9(5.1-9.1) / K %6.2(5.0-7.7)->%11.5(8.9-14.5)
# Meksika-E bienal 3.0(2.4-3.6) vs beyaz-E 1.4(0.9-1.9), p<.001
# Siyah-E segment 3.4(1.8-5.0)p<.001 sonra 0.3(-0.6-1.2)p=.46 fark p=.007 — tam-metin hukmu (PMC webfetch)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:30707668&format=json&resultType=core
# hitCount=1 (2026-11-04) · Fryar CD vd. 2018, PMID 30707668, inPMC=N/inEPMC=N
# Tum-E 85.9±0.7->89.8±0.9 p<.001 joinpoint-YOK / Tum-K 74.3±0.8->77.4±0.8 p<.001 joinpoint-YOK
# Bel E 99.1±0.6->102.1±0.8 / K 92.2±0.9->98.0±0.7 p<.001 — P1 Tablo-duzeyi hukmu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:36276394&format=json&resultType=core
# hitCount=1 (2026-11-04) · Sun vd. 2022, PMID 36276394, PMC9582849, inPMC=Y/inEPMC=Y
# K %33.09->%41.36 (OR-yil 1.006) / E %26.88->%42.43 (OR-yil 1.008, dik) — L1 Fig-duzeyi hukmu

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22response%20rate%22)%20AND%20TITLE_ABS:(NHANES)&format=json&pageSize=25&resultType=core
# hitCount=17 (2026-11-04) · isabet: McQuillan vd. 2021, PMID 37201135
# Mulakat %68->%53 / cocuk %81->%65 / muayene|mulakat >%93 (abstract-duzeyi, Fig-borcu)

WEB (birincil, Europe PMC-disi):
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7455882/ (Ogden-2020 tam-metin: Methods + Results + Table + Figure-basligi bu kayda alindi)
- https://www.cdc.gov/nchs/products/databriefs/db360.htm + https://www.cdc.gov/nchs/data/databriefs/db360_tables-508.pdf (db360 Fig 4: 30.5->42.4 / 4.7->9.2; Fig 1: E %43.0(2.7)/K %41.9(2.0)/toplam %42.4(1.8) — veri-tablosu duzeyi)
- https://www.cdc.gov/nchs/data/hestat/obesity-adult-17-18/overweight-obesity-adults-H.pdf (Health E-Stats Tablo 1: E %27.5(1.5)->%43.0(2.7) / K %33.4(1.7)->%41.9(2.0))
- https://wwwn.cdc.gov/nchs/nhanes/tutorials/SampleDesign.aspx (asiri-orneklem-tarihcesi + WARNING: pre-2007-tum-Hispanik-hesaplanamaz + 2021-23-irk-orneklemesizligi)
- https://wwwn.cdc.gov/nchs/nhanes/tutorials/Weighting.aspx (agirlik-mekanigi + 2015-16-ornegi %61.3/%58.7)
- https://wwwn.cdc.gov/nchs/data/nhanes/analyticguidelines/11-12-analytic-guidelines.pdf + 11-16-analytic-guidelines.pdf (Tablo D + RIDRETH3 + CPS->ACS)
- https://wwwn.cdc.gov/nchs/data/nhanes/analyticguidelines/07-10-analytic-note.pdf (2007-kirilmasi + 2005-2008-birlestirme-uyarisi)
- https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023 (mulakat %34.6/muayene %25.7/tarama %65.6; birlestirme-uyarisi + unexpected-patterns + 2017-18-bias-varyasyon + 2021-23-major-bias-yok-hukmu)
- https://www.cdc.gov/nchs/hus/sources-definitions/nhanes.htm (yanit-serisi + CPS->ACS-nedeni + 2017-18-enhanced-weighting)
- https://wwwn.cdc.gov/nchs/data/nhanes/analyticguidelines/13-16-nonresponse-executive-summary.pdf (R-gostergesi + agirlik-sonrasi-bias-azaldi)
- https://stacks.cdc.gov/view/cdc/156535/cdc_156535_DS1.pdf (Vital Stats 185: mulakat %72.6->%51.9 / muayene %69.5->%48.8 + bias-varyasyon-metodu)
```

(End of file — T309-K5, 2026-11-04)
