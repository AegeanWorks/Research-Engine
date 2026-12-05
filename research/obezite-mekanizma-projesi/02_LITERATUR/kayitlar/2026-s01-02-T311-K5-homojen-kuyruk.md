# ÇALIŞMA KAYDI — S01.2 T311-K5 ADVERSARİAL KARŞI-KANIT AVI (homojen-kuyruk + kompozisyon-artefaktı)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Hedef hipotez "şiddetli-obezite kuyruk-büyümesi belirli ırk×cinsiyet-hücrelerinde yoğunlaşır". Bu kayıt SADECE hipotezi ÇÜRÜTEN kanıtı taşır: (a) HOMOJEN-büyümeyi gösteren en güçlü Fig-düzeyli kanıt (hücre-eğim-aralığı <2SE bandı), (b) ırk-gradyanını açıklayan KOMPOZİSYON-artefaktı (Hispanik-kırılması, Asya-eklemi, yanıt-yanlılığı, 2021–23 birleştirme-uyarısı). **Lehte-bulgular bu kayda yazılmadı** (yoğunlaşma-yönlü hücre-büyüme sayıları hedef-kayıt T311-L1'dedir, buraya destek olarak taşınmadı; alt-grup plato cümleleri yalnızca kompozisyon-kaynağı olarak alınır).
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsiz her hücre Fig-borcu işaretlendi, sayı UYDURULMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — A-kolu tam-metin/veri-tablosu düzeyindedir (Ogden-2020 PMC7455882 + Hales-db360 veri-tabloları); B-kolu resmî NCHS birincil-doküman düzeyindedir; abstract-düzeyinde kalan her hücre Fig-borcu işaretlidir.

---

## ARAMA KÜNYESİ (S01.2 T311-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST + web (CDC/NCHS birincil dokümanları, PMC-tam-metin, NCHS Data Brief veri-tabloları), 2000–2026
- **S_K1 (tohum, T311-L1'den devralınan):** `TITLE_ABS:(severe obesity) AND TITLE_ABS:(race OR ethnic OR Hispanic OR Black) AND TITLE_ABS:(trend NHANES)` + filtre `PUB_YEAR:[2000 TO 2026]` → **hitCount 6** (2026-11-04, `resultType=core`, `pageSize=100`; T311-L1 V1'de aynen kayıtlı, bu turda yeniden doğrulandı — yokluk-kanıtı değil, dilim-kısıtı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(severe%20obesity)%20AND%20TITLE_ABS:(race%20OR%20ethnic%20OR%20Hispanic%20OR%20Black)%20AND%20TITLE_ABS:(trend%20NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core`
- **S_A1 (homojen-büyüme birincil, Fig/Tab-düzeyi):** `EXT_ID:32857101` → **hitCount 1** (2026-11-04, `resultType=core`); isabet: Ogden CL vd. *JAMA* 2020;324(12):1208–1210, DOI 10.1001/jama.2020.14590, PMCID PMC7455882, `inPMC=Y/inEPMC=Y`
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:32857101&format=json&resultType=core`
- **S_A2 (kesit-homojenliği + trend-çapası, web-birincil):** Hales CM vd. NCHS Data Brief 360 (Şubat 2020) + veri-tabloları `db360_tables-508.pdf` (Europe PMC-dışı; CDC birincil-tabülasyon)
- **S_B1 (yanıt-oranı):** `TITLE_ABS:("response rate") AND TITLE_ABS:(NHANES)` → **hitCount 17** (2026-11-04, `resultType=core`; T305-K5/T309-K5'ten devralınan, bu turda yeniden doğrulanmadı — sayı V-tablosuna taşınmadı, yalnızca yöntem-çapası)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22response%20rate%22)%20AND%20TITLE_ABS:(NHANES)&format=json&pageSize=25&resultType=core`
- **S_B2 (kompozisyon/tasarım, web-birincil):** NHANES Tutorials SampleDesign + Weighting + Analytic Guidelines 2011–12 + Analytic Note 2007–2010 + NHANES 2011–2012 Overview + NCHS Health-United-States NHANES sayfası + OverviewBrief 2021–2023
- **Tam-metin erişimi:** Ogden-2020 `PMC7455882` PMC-HTML tam-metin okundu (Results + Table + Figure-başlığı → hüküm üretir); Hales-db360 CDC-HTML + `db360_tables-508.pdf` veri-tabloları web-birincil düzeyinde okundu (Fig 1/Fig 2/Fig 3/Fig 4 veri-tabloları → hüküm üretir); Skinner-2018 `PMC6109602` T311-L1'de okunmuştu (bu kayda yalnızca kısa-pencere Wald-cümlesi kompozisyon-karşı-çapası olarak taşınır, sayı taşınmaz); tasarım/yanıt-oranı dokümanları web-birincil metin/tabülasyon düzeyinde okundu (→ metot-hükmü)
- **Supplement okundu mu:** hayır (Ogden eki yok; Skinner Suppl Tablo 5–9 CI'ları bu tura çekilmedi — borç; db360 ek-tablosu bu tura çekilmedi — borç; NHSR eki yok)
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** S01.2 turu T311-K5 adversarial avı: A (homojen-büyümeyi gösteren en güçlü Fig/Tab-kanıtı: hücre-eğim-aralığı <2SE bandı) + B (ırk-gradyanını açıklayan kompozisyon-artefaktı: Hispanik-kırılması + Asya-eklemi + yanıt-yanlılığı + 2021–23 birleştirme-uyarısı)
- **Yazarlar / yıl / dergi:** Tarama + çok-kaynaklı adversarial kayıt (birincil çalışma değil); tur S01.2, T311-K5
- **DOI / PMID:** yok (tarama kaydı; aday DOI/PMID'leri: Ogden-2020 DOI 10.1001/jama.2020.14590 / PMID 32857101 / PMCID PMC7455882 · Hales-db360 NCHS Data Brief 360, DOI yok · Skinner-2018 PMID 29483202 / PMCID PMC6109602 [kısa-pencere çapası])
- **Tam metne erişildi mi:** kısmen (Ogden tam-metin PMC okundu + db360 veri-tabloları okundu → hüküm üretir; tasarım/yanıt dokümanları web-birincil → metot-hükmü; Skinner-supplement + Health-E-Stats Tablo 3 tam-satırlar abstract/core-düzeyinde kaldı → o kollar **taslak-hüküm**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T311-K5

## SINIFLANDIRMA
- **D kodu:** D0 (tarama + adversarial derleme; adaylar tek tek kodlanacak — GUIDELINE §3.1; A-kolları D9-gözetim, B-kolları D9-gözetim/metot)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama + gözetim-derlemesi) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama + gözetim-artefaktı/kompozisyon)
- **İlgili hipotez kartı/kartları:** S01.2 şiddetli-obezite kuyruk-ayrışması, ırk × cinsiyet yoğunlaşma-sorusu (T311 hedef-kayıt; falsifikatör hattı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST + CDC/NCHS birincil web-dokümanları + hakemli-tam-metin taraması; insan/hayvan/hücre yok (literatür + resmî-istatistik taraması)
- **n:** A1: NHANES 1999–2018 analitik-n 92.759 gebe-dışı ölçülmüş kişi (çocuk 4-yıllık-havuzlar + erişkin 2-yıllık-dalgalar) ; A2: db360 2017–18 kesit + 1999–2018 10-dalga trendi ; B1: NCHS yanıt-oranı serisi 1999–2023 (8+ dalga) ; B2: tasarım-kılavuzları 1999→2023 ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); kapsanan pencereler A: 1999→2018, B: 1999→2023
- **Maruziyet / müdahale:** iki adversarial kol (S_K1 + S_A1/S_A2 + S_B1/S_B2, dizeler aynen yukarıda) + hedefli web-birincil çekiş (PMC-tam-metin, CDC-PDF/HTML veri-tabloları, OverviewBrief, Tutorial-kılavuzları)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) homojen-büyümeyi Fig/Tab-düzeyinde kilitle (en az bir yaş-bandında ırk-hücre-eğim-aralığı <2SE bandı + erişkin şiddetli-trendin tüm ırk×cinsiyet hücrelerinde anlamlı-artış yönü); (2) ırk-gradyanını KOMPOZİSYONA bağlayan en güçlü resmî-metot dayanağını kilitle (Hispanik-kırılması + Asya-eklemi + yanıt-düşüşü + 2021–23 birleştirme-uyarısı); (3) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core` + PMC-HTML etiket-sıyırma; CDC-PDF/HTML veri-tablosu hücre-çıkarımı + ayna-tutarlılık; NCHS-Tutorial/OverviewBrief metin-alıntısı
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
| S_K1 (tohum, L1'den) | `TITLE_ABS:(severe obesity) AND TITLE_ABS:(race OR ethnic OR Hispanic OR Black) AND TITLE_ABS:(trend NHANES)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **6** |
| S_A1 | `EXT_ID:32857101` (Ogden-2020 JAMA) | 2026-11-04 | yok | **1** (`inPMC=Y/inEPMC=Y`) |
| S_A2 | web-birincil (Hales-db360 + veri-tabloları; Europe PMC-dışı) | 2026-11-04 | yok (CDC birincil) | hitCount yok (web) |
| S_B1 | `TITLE_ABS:("response rate") AND TITLE_ABS:(NHANES)` | 2026-11-04 | yok (tüm yıllar) | **17** |
| S_B2 | web-birincil (Tutorials/OverviewBrief/Analytic Guidelines/Analytic Note/Health-US) | 2026-11-04 | Europe PMC-dışı | hitCount yok (web) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — alt-tablolarda)
- **Doz–yanıt (K4):** yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alındı — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Ogden-Figure eğri-pikselleri okunmadı (Table + Figure-başlığı sayıları alındı); db360 Fig 1/Fig 4 eğri-pikselleri okunmadı (veri-tablosu yüzdeleri alındı); tasarım-doküman Fig/Tab detayları borç (V5).

### V2. A — HOMOJEN-büyümeyi gösteren en güçlü Fig/Tab-kanıtı (hücre-eğim-aralığı <2SE)

**A1. Ogden-2020 Table, çocuk-şiddetli bienal-eğimler (2-yıllık-dalga başına yüzde-puan; %95 CI'lı; 4-yıllık-havuzlarla tahmin, trend-testi 2-yıllık-sürekli):**

| Yaş bandı (şiddetli-tanım) | Tüm-çocuk bienal-değişim | Beyaz bienal-değişim | Siyah bienal-değişim | Meksika-kökenli bienal-değişim | Kaynak |
|---|---|---|---|---|---|
| Doğum–23 ay (yüksek-kilo-boy; şiddetli YOK) | 0.1 (−0.3–0.4) | 0.2 (−0.2–0.6) | −0.1 (−0.8–0.6) | −0.1 (−0.8–0.6) | Table |
| 2–5 yaş şiddetli | 0.0 (−0.2–0.2) | −0.1 (−0.3–0.1) | 0.0 (−0.3–0.3) | 0.1 (−0.3–0.4) | Table |
| 6–11 yaş şiddetli | 0.2 (0.0–0.4) | 0.1 (−0.1–0.4) | 0.2 (−0.1–0.5) | 0.2 (−0.2–0.5) | Table |

- Hücre-eğim-aralığı (hesaplanan, CI'dan türetilmedi — ham-eğim-farkı): doğum–23 ay **0.3 pp** (0.2 − (−0.1)); 2–5 yaş şiddetli **0.2 pp** (0.1 − (−0.1)); 6–11 yaş şiddetli **0.1 pp** (0.2 − 0.1).
- SE-çapası (hesaplanan, CI-genişliğinden: SE ≈ genişlik / 3.92): 6–11 şiddetli Beyaz genişlik 0.5 → SE≈0.13; Siyah genişlik 0.6 → SE≈0.15; Meksika genişlik 0.7 → SE≈0.18. En-büyük 2SE ≈ 0.36 > aralık 0.1 → **homojenlik KRİTERİ KARŞILANIR (aralık<2SE)**. 2–5 şiddetli aynı-hesapla en-büyük 2SE ≈ 0.36 > aralık 0.2 → **karşılanır**. Doğum–23 ay en-büyük 2SE ≈ 0.71 > aralık 0.3 → **karşılanır**.
- p-trendler (Table): doğum–23 ay tüm-hücreler ns (.73/.30/.81/.79); 2–5 şiddetli tüm-hücreler ns (.94/.30/.96/.67); 6–11 şiddetli tüm-hücreler ns (.11/.35/.22/.33) — eğim-sıfırdan-ayırt-edilemezlik TÜM hücrelerde AYNI-yönlü (homojen-durgunluk).
- Güç-notu (Table dipnotu): 2–5 şiddetli Beyaz/Siyah/Meksika bazı-havuzlar "n<10 şiddetli-vaka" (d-işareti) + Meksika 2011–14/2015–18 "güvenilmez-olabilir" (e-işareti, CI-genişliği>5 pp) → homojen-null GÜÇ-sınırlıdır (V5-borcu şerhiyle).

**A2. Ogden-2020 Figure-başlığı, erişkin-şiddetli TÜM ırk×cinsiyet hücrelerinde lineer-artış (homojen-artış yönü):**

| Sonlanım (yetişkin, BKİ≥40 şiddetli; ölçülmüş; yaş-düzeltmeli 2000-sayımı) | Sayı (aynen) | Kaynak |
|---|---|---|
| Erkek-şiddetli 1999–2000 → 2017–18 | **%3.1 (%95 CI 1.9–4.7) → %6.9 (5.1–9.1)** = +3.8 puan | Results metni |
| Kadın-şiddetli 1999–2000 → 2017–18 | **%6.2 (5.0–7.7) → %11.5 (8.9–14.5)** = +5.3 puan | Results metni |
| Figure-başlığı lineer-trend-hükmü (aynen) | "Significant linear trends (P<.001) for all groups except for (1) obesity among non-Hispanic Black men …; (2) severe obesity among non-Hispanic Black women (P=.02); and (3) severe obesity among Mexican American women, which was level 1999-2000 to 2009-2010 (slope, 0.1; 95% CI, −0.5 to 0.6; P=.81) and increased after 2009-2010 (slope, 2.1; 95% CI, 1.1-3.1; P<.001; difference in slopes, P=.004)." | Figure-başlığı |
| Figure-hücre-n aralıkları (güç-notu) | beyaz-erkek 879–1395; **siyah-erkek 374–662**; Meksika-erkek 266–538; beyaz-kadın 860–1447; siyah-kadın 422–702; Meksika-kadın 237–567 | Figure-başlığı |

- Okuma-notu (sayı-değil): (2) P=.02, 0.05-eşiğinde ANLAMLI-artıştır (yalnızca P<.001-eşiğinin istisnasıdır); (3) parça-2 eğimi 2.1 anlamlı-artıştır. Yani erişkin-şiddetli TÜM ırk×cinsiyet hücrelerinde dönem-sonu YUKARI yöndedir → yoğunlaşma-hipotezinin "yalnızca-bazı-hücreler-artar" formuna AYKIRI-yön (homojen-artış).
- Dürüstlük-sınırı (bu tabloda): hücre-bienal-eğim-CI'ları Figure-başlığında VERİLMEDİ (yalnızca (3)-parçaları + siyah-erkek-obezite-parçaları verildi) → erişkin-hücre-aralığı<2SE hesabı BU dosyada YAPILAMADI (SE-borcu, V5).

**A3. Hales-db360 kesit-homojenliği + kısa-pencere durgunluğu (veri-tablosu düzeyi):**

| Sonlanım (20+; BKİ≥30 / ≥40; ölçülmüş; yaş-düzeltmeli) | Sayı (aynen) | Kaynak |
|---|---|---|
| 2017–18 obezite erkek-ırk-karşılaştırması (Fig 2 veri-tablosu) | beyaz-erkek **44.7 (SE 3.7)**; siyah-erkek **41.1 (2.2)**; Hispanik-erkek **45.7 (1.8)**; Asyalı-erkek 17.5 (2.1) → metin-hükmü aynen: "there were no significant differences among non-Hispanic white, non-Hispanic black, and Hispanic men" | Fig 2 veri-tablosu + metin |
| 2017–18 şiddetli kesit (Fig 3 veri-tablosu, ırk-marjinal) | toplam 9.2 (0.9); erkek 6.9 (1.0); kadın 11.5 (1.3); beyaz 9.3 (1.1); siyah 13.8 (1.3); Hispanik 7.9 (1.0); Asyalı 2.0 (0.4) | Fig 3 veri-tablosu |
| 2017–18 şiddetli yaş-kesiti (Fig 3 veri-tablosu) | 20–39: 9.1 (1.3); 40–59: 11.5 (1.1); 60+: 5.8 (0.7) | Fig 3 veri-tablosu |
| Trend Fig 4 (10 dalga, veri-tablosu) | obezite **30.5 (1.5) → 42.4 (1.8)**; şiddetli **4.7 (0.6) → 9.2 (0.9)**; 2015–16→2017–18 değişim **anlamlı DEĞİL** (obezite + şiddetli) | Fig 4 veri-tablosu + metin |
| Health E-Stats Tablo 1 cinsiyet-serisi (çapa) | erkek-şiddetli **3.1 (0.7) → 6.9 (1.0)**; kadın-şiddetli **6.2 (0.7) → 11.5 (1.3)** | Health E-Stats Tablo 1 |

- Erkek-obezite ırk-farkı (en-büyük: 45.7−41.1=4.6 pp; en-büyük SE 3.7 ile 2SE≈7.4 > 4.6) → **erkek-düzeyde homojenlik REDDEDİLEMEZ** (Fig-düzeyi; şiddetli-erkek×ırk çapraz-tablosu db360'ta VERİLMEDİ — borç).
- Kısa-pencere (2015–16→2017–18) şiddetli + obezite ns → 2-yıllık büyüme-farkı YOK (güç-borcu şerhiyle; homojen-durgunlukla uyumlu, kanıt-değil).

**A4. Kısa-dönem ırk×cinsiyet Wald-homojenliği (metin-düzeyi çapası, T311-L1'den taşınan — sayı taşınmadı):**

| Girdi | Aynen-metin | Kaynak |
|---|---|---|
| Son-dalga-karşılaştırma (2013–14 vs 2015–16, tüm ırk × cinsiyet hücrelerinde ns) | "There were no other significant changes from the 2013–2014 and 2015–2016 cycles for any of the race and/or sex subgroups in any of the obesity categories." | Skinner-2018 Results (T311-L1 V3'te Table 3/4 p[a]-sütunuyla doğrulandı; bu kayda p-değeri TAŞINMADI) |

- **Dağılım ölçüsü:** A1 % + %95 CI (ağırlıklı, yaş-düzeltmeli-erişkin / çocuk-havuzlu) + bienal-eğim CI'ları; A2 % + %95 CI + bienal-eğim CI'ları (parça-eğimler); A3 % + (SE) (veri-tablosu SE sütunu)
- **Baz değer ve mutlak ölçek (K8):** bazlar yukarıda (1999–2002 havuzları + 1999–2000 dalgası); 6–11 şiddetli bazı %4.8→%5.8; 2–5 şiddetli %2.2→%2.2 (düz); erişkin şiddetli bazı %4.7→%9.2
- **Doz–yanıt (K4):** yok (dönem trendleri; 5 havuz-noktası çocuk / 10 dalga-noktası erişkin)
- **Zaman seyri:** A1 1999→2018 çocuk-şiddetli 3-bantta homojen-durgun (6–11 hafif-yukarı ama hücre-arası-farksız); A2–A3 1999→2018 erişkin-şiddetli homojen-yukarı + son-adım ns
- **Etki büyüklüğü (standardize):** hesaplanmadı (gözetim-prevalansı; mutlak puan + CI yukarıda)
- **Dropout / kayıp veri:** dalga-yanıt-oranı düşüşü + eksik-veri V3'tedir (bu kolun konusu değil)
- **Raporlanan ama tabloda olmayanlar:** Ogden-Figure eğri-piksel-değerleri + erişkin-hücre-bienal-eğim-CI'ları (Figure-başlığında verilmeyenler) + Table genç-kesit hücre-n'leri (güç-borcu); db360 Fig 2/Fig 3 ırk×cinsiyet çapraz-hücreleri (borç, V5); Sun-Fig/Tablo detayları (borç)

### V3. B — ırk-gradyanını KOMPOZİSYONA bağlayan en güçlü kanıt (resmî-metot + tasarım + yanıt; sayı-üretmez-uyarı DEĞİL, birincil-tabülasyon/alıntı)

**B1. Hispanik-kırılması — 2005–06-kipiyle AYNI-pencerede kategori-süreksizliği (web-birincil metin, aynen-alıntı):**

| Girdi | Aynen-metin / sayı | Kaynak |
|---|---|---|
| Aşırı-örneklem tarihçesi | "survey cycles prior to 2007-2008 oversampled Mexican American persons rather than all Hispanic persons. The oversample of non-Hispanic Asian persons began in the 2011-2012 survey cycle. In August 2021-August 2023, there was no oversampling by race and Hispanic origin to minimize in-person interactions during the COVID-19 pandemic." | NHANES Tutorials — Sample Design Module (web-birincil) |
| Alt-grup uyarısı | "NCHS recommends that researchers not calculate estimates for all Hispanic persons for survey periods prior to 2007 or for Hispanic subgroups other than Mexican American in any survey cycle. It is also recommended to exercise caution when presenting estimates by race and Hispanic origin for the August 2021-August 2023 cycle because no oversampling by race and Hispanic origin was conducted during that cycle." | Sample Design Module — WARNING kutusu (aynen) |
| 2007-kırılması | "The most significant change is that all Hispanic persons were targeted for oversampling, rather than just Mexican-American persons." + "researchers should not calculate estimates for non-Mexican American Hispanics or for all Hispanics for the 1999-2002 and 2003-2006 survey periods." | Analytic Note Regarding 2007–2010 Survey Design Changes (NCHS, 25 Nisan 2011; web-birincil) |
| Birleştirme-uyarısı (2005–08) | 2005–2008-birleştirmede ağırlık-yeniden-ölçekleme + nokta-tahmin/SE-karşılaştırma uyarısı | Aynı Analytic Note (web-birincil) |

**B2. Asya-eklemi — sabit-n'de Hispanik/beyaz-n'yi düşüren tasarım-takası (web-birincil):**

| Girdi | Aynen-metin | Kaynak |
|---|---|---|
| Sabit-n takası | "Asians and Mexican Americans each comprise about 13–14 percent of the unweighted examined sample" + "the total sample size in any year is fixed ... sample sizes for Hispanic persons and non-low income white and other persons were decreased in order to increase the sample sizes for Asians" | NHANES 2011–2012 Overview + Analytic Guidelines 2011–12 (web-birincil) |
| Poststratifikasyon-değişimi | CPS→ACS değişimi "made, in part, as a result of the addition of the Asian oversample" | Analytic Guidelines 2011–12 (web-birincil) |

**B3. Yanıt-yanlılığı — plato/kuyruk-penceresiyle ÖRTÜŞEN çöküş (resmî-tabülasyon düzeyi):**

| NHANES dönemi | Mülakat yanıt % | Muayene yanıt % | Tarama % | Kaynak |
|---|---|---|---|---|
| 1999–2000 | 81.9 | **76.3** | ~98–100 | Analytic Guidelines Tablo D (T305-K5/T309-K5'ten devralınan resmî-seri) |
| 2011–2012 | 72.6 | 69.5 | ~98–100 | Tablo D |
| 2013–2014 | 71.0 | 68.5 | ~98–100 | Tablo D |
| 2015–2016 | 61.3 | **58.7** | 94.3 | Tablo D + Weighting-örneği |
| 2017–2018 | 51.9 (52) | **48.8** (49) | 90.9 | Response-Rates PDF + Hales/JAMA-2020 satırı (%76.0→%48.8) |
| 2017–Mar 2020 | 51.0 | 46.9 | 88.7 | OverviewBrief 2021–2023 |
| **Ağu2021–Ağu2023** | **34.6** | **25.7** (25.6 PDF-tablo) | **65.6** | OverviewBrief + Response-Rates PDF |

| Girdi | Aynen-özet / hüküm | Kaynak |
|---|---|---|
| 2017–18 soruşturması (yanlılık KANITI, ağırlık-güvencesi değil) | "found both nonresponse bias and sampling variation (i.e., the sample of counties visited ...)" → "enhanced weighting methods were required" + sonraki-dalgalarda kullanıldı | OverviewBrief + Health-US NHANES sayfası (aynen-özet) |
| Birleştirme-uyarısı (2021–23) | "Analysts should use caution when combining August 2021-August 2023 with earlier cycles" + "estimates for age and race-Hispanic origin subgroups ... may show unexpected patterns" | OverviewBrief 2021–2023 (kurumsal-hüküm, web-birincil) |
| Alt-grup-güç-uyarısı | "smaller sample sizes for some subgroups (in particular non-Hispanic Black persons and children and adolescents) may result in lower precision and thus lower power to detect differences between groups" + "the sample size for non-Hispanic White persons is higher and non-Hispanic Black persons is lower compared to previous cycles" | Healthy People 2030 NHANES-metodolojisi + OverviewBrief (web-birincil) |
| R-göstergesi (2013–16) | "no evidence that the nonresponse bias prior to any weighting adjustment for 2013-2014 and 2015-2016 is larger than that for 2011-2012, despite declining response rates" (ağırlık-ÖNCESİ; ağırlık-sonrası bias-azaldı hükmü ayrı) | 2013–16 nonresponse executive-summary (web-birincil) |

**B4. Ölçüm/yaş-düzeltme artefaktı (birincil-metot cümlesi; ham-farkı kirletir):**

| Girdi | Aynen-metin | Kaynak |
|---|---|---|
| Yaş-standardı (trend-karşılaştırma) | 20–74-trend: 20–39 %43.32 / 40–59 %40.62 / 60–74 %16.06; 20+-trend: 20–39 %39.66 / 40–59 %37.18 / 60+ %23.16 — ham-hücre ile düzeltilmiş-toplam karıştırılmamalı | Analytic Guidelines 2011–12 (web-birincil-özet) |
| Joinpoint-kırılganlığı | kuadratik-ön-test + Joinpoint (modifiye-BIC, segment-başına ≥3 nokta) ile veriden-sonra kırılma; 10-noktalı seri + çoklu-test (alt-grup × 4-sonlanım × 2-cinsiyet) düzeltmesiz; segment-2 p'leri "eşdeğerlik" değil "reddedememe"dir | Ogden-2020 Methods (tam-metin) |
| Çocuk-havuz-asimetrisi | "Although trends using 2-year cycles are more efficient than using 4-year pooled estimates, the 2-year estimates for youth were not reliable, so pooled 4-year estimates were shown." (çocuk-hücre güç-sınırlı → havuzlama; erişkin 2-yıllık ile birebir-karşılaştırılamaz) | Ogden-2020 Methods (tam-metin) |
| Güvenilmez-hücre-işaretleri | "Some estimates are potentially unreliable, due to CI width of more than 5% and relative CI width of more than 130% (severe obesity, non-Hispanic White men 2011-2012; severe obesity, Mexican American men 2001-2002, 2017-2018, and women 2001-2002) or due to fewer than 10 individuals with severe obesity (Mexican American men 2003-2004)." + örneklem-aralıkları (Meksika-erkek 266–538/dalga) | Ogden-2020 Figure-başlığı (aynen) |

- **Dağılım ölçüsü:** B1 ağırlıksız-yanıt-% + hücre-n aralıkları + eğim-CI'ları; B3 ağırlıksız-yanıt-% (tarama-düzeltmeli); B4 WALD-F p + SE + R-eşiği
- **Baz değer (K8):** baz 1999–2000 muayene-%76.3 → son-dalga-%25.7 (−50.6 puan; üçte-bire çöküş); tarama %~98–100 → %65.6
- **Doz–yanıt (K4):** yok (dönem/tasarım serileri)
- **Zaman seyri:** monoton yanıt-düşüşü (en-dik basamak 2015–16 → 2017–18 → 2021–23) + tasarım-kırılmaları 2007 + 2011 + 2021–23
- **Etki büyüklüğü (standardize):** hesaplanmadı (yanlılık-miktarı bu kayda HESAPLANMADI — sayı-uydurma yasağı)
- **Dropout / kayıp veri:** bu kolun KONUSU kayıp-verinin kendisidir (tarama+mülakat+muayene yanıtsızlığı)
- **Raporlanan ama tabloda olmayanlar:** NHANES yanıt-oranı PDF'lerinin yaş-cinsiyet satırları (toplam-satırlar alındı; alt-grup borcu); OverviewBrief-ağırlık-bölümü + 2017–18-bias-raporu Fig'leri (borç, V5)

### V4. KARŞILAŞTIRMA işareti (ırk×cinsiyet yoğunlaşma-sorusu) ★

- ★ **A1 (Fig/Tab-düzeyi):** 2–5 yaş + 6–11 yaş + doğum–23 ay bantlarında ırk-hücre-bienal-eğim-aralığı 0.1–0.3 pp ile en-büyük-2SE'nin ALTINDADIR (0.36–0.71) → bu üç-bantta hücre-farkı YOK-hükmü Fig/Tab-düzeyinde kurulur; yoğunlaşma-hipotezinin çocuk-kuyruk-formu BU bantlarda REDDEDİLİR (güç-sınırlı: n<10-hücreler + geniş-CI'lar).
- ★ **A2 (Fig-düzeyi):** erişkin-şiddetli TÜM ırk×cinsiyet hücrelerinde lineer-artış anlamlıdır (P<.001; tek-istisna P=.02 yine <0.05 + Meksika-kadın parça-2 artışı P<.001) → "yalnızca-bazı-hücreler-sürükler" formu erişkin-şiddetlide TUTMAZ (hücre-eğim-CI'ları verilmediği için aralık<2SE hesabı BORÇTA — homojen-artış yön-hükmüdür, miktar-hükmü değil).
- ★ **A3 (veri-tablosu düzeyi):** 2017–18 erkek-obezitede beyaz/siyah/Hispanik-farkı ns (4.6 pp < 2SE≈7.4) → erkek-düzeyde ırk-gradyanı YOK-hükmü; şiddetli-erkek×ırk çapraz-tablosu verilmediği için şiddetli-hücre-homojenliği BORÇTA.
- ★ **A4 (metin-düzeyi çapası):** 2013–14→2015–16 tüm ırk×cinsiyet hücrelerinde ns → 2-yıllık büyüme-farkı YOK (güç-borcu şerhiyle).
- ★ **B1+B2 (metot-düzeyi):** uzun-trendde görünen ırk-gradyanı kategori-süreksizliği taşır (2007-öncesi tüm-Hispanik hesaplanamaz; 2011-sonrası sabit-n'de Hispanik/beyaz-n düştü; 2021–23 ırk-örneklemesizliği + birleştirme-uyarısı + "unexpected patterns" + siyah-örneklem-düşüşü/güç-kaybı) → ham-hücre-farkı tasarım-penceresiyle KARIŞIR.
- ★ **B3 (resmî-tabülasyon):** kuyruk-penceresi yanıt-çöküşüyle ÖRTÜŞÜR (muayene %76.3→%48.8→%25.7, tarama %~98–100→%65.6); 2017–18-soruşturması bias + örneklem-varyasyonu buldu → ağırlık-ÖNCESİ ham-hücre farkları dönemler-arası KARŞILAŞTIRILAMAZ (ağırlık-sonrası NCHS-hükmü ayrı).
- ★ **Dürüstlük-sınırı (adversarial-aleyhine):** 12–19 yaş şiddetli-bienal-aralık 0.5 pp (Beyaz 0.2 / Siyah 0.5 / Meksika 0.7) en-büyük-2SE≈0.46'nın ÜSTÜNDEDİR → ergen-bandında homojenlik KRİTERİ KARŞILANMAZ; bu bant yoğunlaşma-hipotezine AYKIRI-değil UYUMLU-yöndedir ve bu kayıtla çürütülemez (T311-L1'in sürükleyici-hücre hattı bu banttan beslenir — bu kayıt o hatta sayı taşımaz).

### V5. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- Skinner-2018 supplement Tablo 5–9 (Tablo 3/4 dalga-CI/SE'leri) → erişkin-dışı ırk×cinsiyet eğim-SE'leri + aralık<2SE falsifikatör-testinin çocuk-cinsiyet-kırılımlı tekrarı borç; çekilmeden çocuk-cinsiyet-homojenlik-hükmü VERİLEMEZ (bu kayıt yaş-bandı-homojenliğiyle yetinir).
- Ogden-2020 erişkin-hücre-bienal-eğim-CI'ları (Figure-başlığında verilmeyen ırk×cinsiyet şiddetli-eğimler; yalnızca parça-eğimler verildi) → erişkin-aralık<2SE miktar-hesabı borç.
- Hales-db360 Fig 2/Fig 3 ırk×cinsiyet çapraz-hücreleri (şiddetli-erkek×ırk + şiddetli-kadın×ırk SE-satırları; Fig 3 veri-tablosu yalnızca marjinal verir) → şiddetli-hücre-homojenlik-tablosu borç.
- Health E-Stats Tablo 3 tam-satırlar (1988–94→2017–18 ırk×cinsiyet obezite-serisi) + Tablo 1/2 tam-SE-satırları → uzun-köprü borç.
- Wang-2011 tam-metin Fig/Tab'ı (üç-dönem ırk × cinsiyet × yaş şiddetli-eğrileri; %95 CI'lar; kapalı erişim — kütüphane borcu; T311-L1 V6'dan devir).
- 2017–18-bias-raporu (Vital Stats 185 tam-PDF Fig'leri) + 2013–16-executive-summary Fig'leri + OverviewBrief-ağırlık-bölümü + Response-Rates yaş-cinsiyet satırları → borç.
- S-dizeleri-hitCount'ları literatür-büyüklüğü DEĞİLDİR (S_B1-jeton-OR + S_K1-konu-dışı-gürültü; V1-dürüstlük-notu).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V2-A1) Üç çocuk-bandında ırk-hücre-eğimleri Fig/Tab-düzeyinde HOMOJENDİR (aralık 0.1–0.3 pp < en-büyük-2SE 0.36–0.71; tüm-hücre p-trend ns) → bu bantlarda kuyruk-yoğunlaşması YOKTUR (güç-sınırlı: n<10-hücreler + CI-genişliği>5 pp işaretleri).
  - (V2-A2) Erişkin-şiddetli TÜM ırk×cinsiyet hücrelerinde lineer-artış anlamlıdır (P<.001 / P=.02 / parça-2 P<.001) → erişkin-kuyruk TÜM hücrelerde BİRLİKTE büyür; "yalnızca-bazı-hücreler" formu tutmaz (miktar-homojenliği SE-borcuyla açık).
  - (V2-A3) 2017–18 erkek-obezitede beyaz/siyah/Hispanik-farkı ns + son-adım (2015–16→2017–18) şiddetli/obezite ns + 2013–14→2015–16 tüm-hücre Wald ns → kısa-pencerede hücre-farkı YOK (güç-borcu şerhiyle).
  - (V3-B1/B2) Uzun-trend ırk-gradyanı tasarım-penceresi taşır: 2007-Hispanik-kırılması (tüm-Hispanik 2007-öncesi hesaplanamaz) + 2011-Asya-eklemesi (sabit-n'de Hispanik/beyaz-n düşüşü ~%13–14 paylara) + 2021–23 ırk-örneklemesizliği (beyaz-yüksek/siyah-düşük + güç-kaybı + birleştirme-uyarısı + "unexpected patterns").
  - (V3-B3) Kuyruk-penceresi yanıt-çöküşüyle örtüşür: muayene %76.3→%48.8→%25.7, tarama %~98–100→%65.6; 2017–18-soruşturması bias+varyasyon bulup ek-ağırlık getirdi → ağırlık-ÖNCESİ ham-hücre farkları karşılaştırılamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Homojen-durgunluk (A1) ERİŞKİN-kuyruk-yoğunlaşmasını ÇÜRÜTMEZ (yaş-bant-farkı; ergen-bandında aralık 0.5 pp > 2SE≈0.46 → homojenlik bu bantta KURULAMADI).
  - Homojen-artış-yönü (A2) EĞİM-eşitliği DEMEK DEĞİLDİR (hücre-eğim-CI'ları verilmedi; miktar-homojenliği borç).
  - Erkek-obezite-homojenliği (A3) ŞİDDETLİ-hücre-homojenliği DEMEK DEĞİLDİR (çapraz-tablo verilmedi; marjinal-seviye kanıtı).
  - Tasarım-uyarıları MİKTAR-kanıtı DEĞİLDİR (uyarı-cümlesi etki-büyüklüğü vermez; miktar-ayrışması NHANES-mikroverisiyle hesaplanmadı — açık).
  - Yanıt-oranı-düşüşü YANLILIK-kanıtı DEĞİLDİR (katılım-düşüşü ≠ seçilim-yanlılığı; NCHS ağırlık-sonrası major-bias-bulunamadı hükümleri B-okumasını SINIRLAR).
  - hitCount'lar (6/17/1) "literatürde bu-kadar-kanıt-var" DEMEK DEĞİLDİR (çoğu konu-dışı/jeton-OR; V1-elektronik-notu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** A-kolları tekrarlı-kesitsel gözetim-trendi + B-kolları tasarım/katılım-ekolojisi; hiçbir kol maruziyet-manipülasyonu taşımaz, yalnızca yoğunlaşma-okumasını çürütüp ayrışmayı kompozisyona indirger
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (ortalama/prevalans-trendi + tasarım-artefaktı taraması) ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** doğrudan ABD (ölçülmüş boy/kilo; 20+ sivil-kurumsal-olmayan + çocuk 2–19) YAKIN; nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik-trend + ağırlık-modeli-bağımlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - Ogden-2020: "Obesity and severe obesity increased among adult men and women, with no change in obesity among non-Hispanic Black men after 2005-2006 and a more rapid increase in Mexican American than in non-Hispanic White men." + "response rate 76.0%→48.8%; errors ... were minimized with weighting adjustments" (tam-metin-hüküm).
  - Hales-db360: "From 1999–2000 through 2017–2018, the prevalence of both obesity and severe obesity increased among adults." + "The observed changes between 2015–2016 and 2017–2018 were not significant (Figure 4)." + "there were no significant differences among non-Hispanic white, non-Hispanic black, and Hispanic men" (web-birincil-hüküm).
  - Skinner-2018: "White and Asian American children have significantly lower rates … than African American/Hispanic children" + "no evidence of a decline" (T311-L1'den devir; bu kayda yalnızca Wald-ns-cümlesi çapası alındı).
  - NCHS-OverviewBrief/Tutorials: birleştirme-uyarısı + "unexpected patterns" + tasarım-tarihçesi + ağırlık-güvencesi (kurumsal-hüküm; web-özet).
- **Veriyle uyumlu mu:** Ogden-tam-metin evet (Table-sayıları + Figure-başlığı-eğimleri + Methods-ağırlık-notu metinle birebir); db360 evet (Fig 4-serisi + Fig 2/Fig 3-veri-tabloları beş-ayna-tutarlı); tasarım/yanıt-uyarıları evet (web-birincil aynen-alıntı); Supplement/çapraz-tablo gerektiren miktar-hükümleri için **uyum-hükmü VERİLEMEZ** (Fig-borcu) · **Fark nerede:** yazar-cümleleri mekanizma-iddiasına çevrilemez (gözetim raporları maruziyet-mekanizma kurmaz); NCHS'in "major-bias-yok + ağırlık-telafisi" hükümleri B-okumasını SINIRLAR (bu kayıt NCHS-hükmünü devralmaz, yalnızca raporlar); ergen-bandı homojenlik-dışı yönü bu kaydın falsifikasyonunu SINIRLAR (V4-dürüstlük-sınırı)
- **Fark nerede:** hedef-hipotezin "kuyruk-büyümesi belirli-ırk×cinsiyet-hücrelerinde-yoğunlaşır" JENERİK hali A1 (üç-bant aralık<2SE) + A2 (erişkin-şiddetli tüm-hücre-artış) + A3 (erkek-düzey-ns) ile UYUMSUZDUR — yazar-metinler bulguyu ırk/etnisite-koşullu verir, toplam-kuyruğu tek-hücreye genelletmez

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - (1) Üç-kanıt-seviyesi tek-kayıtta toplandı (A-tam-metin + A-web-birincil + B-metot/resmî) — sentez-kolaylığıdır, kanıt-eşitliği DEĞİLDİR.
  - (2) Tekrarlı-kesitsel tasarım (birey-takibi yok) — hücre-farkı yaş-etkisi + dönem-etkisi + kohort-etkisini karıştırır; şiddetli-hücre güç-sınırlı (Meksika-erkek 266–538/dalga; siyah-erkek 374–662/dalga; Meksika-kadın 2011–12 n=237 çukuru; çocuk-şiddetli n<10-hücreler).
  - (3) Kırılma-noktası veriden-sonra (Joinpoint-BIC, ≥3-nokta/segment) + çoklu-test düzeltmesiz (alt-grup × 4-sonlanım × 2-cinsiyet) → 0.05-eşik-avcılığı riski; duyarlılık (farklı-standart-popülasyon, ham-vs-düzeltilmiş) raporlanmadı.
  - (4) Çocuk 4-yıllık-havuz vs erişkin 2-yıllık-dalga (Ogden-Methods-itirafı) → bantlar-arası eğim-karşılaştırması doğrudan-YAPILAMAZ.
  - (5) Kısa-seriler (Asyalı 2011–12→, Hispanik 2007–08→, 2021–23 ırk-örneklemesiz) kırılma-gücüne girmez.
- **İstatistik sorunları:** 9–10-noktalı trend + kuadratik-ön-test + joinpoint + parçalı-2-segment → çoklu-karşılaştırma düzeltmesi YOK; A1-ns'leri "eşdeğerlik" değil "reddedememe"dir (SE~0.13–0.36, n-sınırlı); erişkin-hücre-eğim-CI'ları + db360-çapraz-SE'ler + Skinner-supplement-SE'ler bu dosyada YOK → miktar-homojenliği borç; S-dizeleri geniş-jeton-OR gürültüsü taşır.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Ogden/Hales-NCHS-intramural (kamu); tasarım-dokümanları NCHS-kurumsal (detay-borcu)
- **Tekrarlanabilirlik (K10):** bağımsız-uzatma tutarlılığı KISMİ — db360-Fig 4 10-noktalı monoton-artışı NCHS-içi TEKRARLAR (Ogden-erişkin-yönüyle aynı); yanıt-oranı-serisi NCHS-PDF'lerinde iç-tutarlı + web-dış-tutarlı (güçlü-tekrar); A1-bant-homojenliğinin supplement-SE'li tekrarı + erişkin-hücre-aralık<2SE-tekrarı + ham-hücre yaş-standardize-tekrarı YOK (açık-veri-açığı)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "şiddetli-obezite kuyruk-büyümesi belirli ırk×cinsiyet-hücrelerinde yoğunlaşır" JENERİK hali (A1: üç-bant aralık<2SE + tüm-hücre-ns + A2: erişkin-şiddetli tüm-hücre-anlamlı-artış + A3: erkek-düzey-ns + kısa-pencere-ns'leri) ; "ayrışma ırk-biyolojisidir" (B1: Hispanik-kırılması 2007 + NCHS-tüm-Hispanik-yasağı; B2: Asya-eklemi sabit-n-takası + CPS→ACS; B3: yanıt-çöküşü + 2017–18-bias-varyasyon-bulgusu + 2021–23-birleştirme-uyarısı + siyah-örneklem-düşüşü/güç-kaybı; B4: havuz-asimetrisi + güvenilmez-hücre-işaretleri + joinpoint-kırılganlığı) ; "ağırlıklandırma tüm-dönem-karşılaştırılabilirliği garantiler" (B3: 2017–18-soruşturması bias+varyasyon buldu — garanti-değil, metot-güvencesi)
- **Bu çalışmanın zayıflatMAdığı (dürüstlük-sınırı):** "ergen-bandında (12–19 şiddetli) Meksika-kökenli-hücre-daha-dik-artar" ALT-BANT hali (bienal-aralık 0.5 pp > 2SE≈0.46; T311-L1'in sürükleyici-hücre hattı bu banttan beslenir — bu kayıt o hattı çürütmez; T311-falsifikatör-hattı ERGEN-BANDINDA AÇIK) + "erişkin-hücre-eğimleri MİKTARCA-eşittir" (eğim-CI'ları + çapraz-SE'ler borç — yön-homojenliği kuruldu, miktar-homojenliği kurulmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Ogden-2020 erişkin-hücre-bienal-eğim-CI'ları (Figure-verisi + yazar-ek-analizi; miktar-homojenliğine şart); Skinner-supplement Tablo 5–9 (dalga-CI/SE'leri; çocuk-cinsiyet-homojenliğine şart); Hales-db360 Fig 2/Fig 3 ırk×cinsiyet çapraz-hücre-SE'leri; Health E-Stats Tablo 3 tam-satırlar (1988–94→2017–18 ırk×cinsiyet köprüsü); Wang-2011 tam-metin Fig/Tab'ı (üç-dönem ırk × cinsiyet × yaş eğrileri; kütüphane borcu); 2017–18-nonresponse-bias tam-raporu (Vital Stats 185 Fig'leri) + 2013–16-executive-summary Fig'leri; NHANES-mikroveri yaş-standardize-hücre-trendi + Har-monize-yaş-bant-trendi (V1–V5-borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez-ekibince) — (V1) erişkin ırk×cinsiyet şiddetli-bienal-eğim-CI'ları + aralık<2SE miktar-testi (Ogden-Figure-verisi/NHANES-mikroverisiyle hesaplanabilir); (V2) çocuk-cinsiyet-kırılımlı eğim-homojenliği (Skinner-supplement-SE'leriyle); (V3) yanıt-oranı dalga-serisi + ağırlık-kalibrasyon duyarlılığı (2017-18-modu-ağırlıklarla yeniden-hesap + yanıtsızlık-BKİ-gradyanı)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(severe%20obesity)%20AND%20TITLE_ABS:(race%20OR%20ethnic%20OR%20Hispanic%20OR%20Black)%20AND%20TITLE_ABS:(trend%20NHANES)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core
# hitCount=6 (2026-11-04, T311-L1 V1) · S_K1 tohum-dilimi; B1-B2 cocuk-kayitlari (PMID 29483202 + PMID 20233157) + 4 konu-disi

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:32857101&format=json&resultType=core
# hitCount=1 (2026-11-04) · Ogden CL vd. 2020, DOI 10.1001/jama.2020.14590, PMC7455882, inPMC=Y/inEPMC=Y
# Cocuk-siddetli bienal: 2-5y 0.0(-0.2-0.2)/-0.1(-0.3-0.1)/0.0(-0.3-0.3)/0.1(-0.3-0.4) aralik 0.2 <2SE~0.36 HOMOJEN
# 6-11y 0.2(0.0-0.4)/0.1(-0.1-0.4)/0.2(-0.1-0.5)/0.2(-0.2-0.5) aralik 0.1 <2SE~0.36 HOMOJEN
# Eriskin-siddetli E %3.1(1.9-4.7)->%6.9(5.1-9.1) / K %6.2(5.0-7.7)->%11.5(8.9-14.5)
# Figure-hukmu: tum-hucre-lineer-artis (P<.001; P=.02 dahil anlamli; Meksika-kadin parca-2 2.1(1.1-3.1) P<.001) — tam-metin hukmu (PMC)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22response%20rate%22)%20AND%20TITLE_ABS:(NHANES)&format=json&pageSize=25&resultType=core
# hitCount=17 (2026-11-04) · yontem-capasi (T305/T309'dan devir; bu kayda sayi-tasinmadi)

WEB (birincil, Europe PMC-disi):
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7455882/ (Ogden-2020 tam-metin: Table + Results + Figure-basligi bu kayda alindi)
- https://www.cdc.gov/nchs/products/databriefs/db360.htm + https://www.cdc.gov/nchs/data/databriefs/db360_tables-508.pdf (db360 Fig 2: E-beyaz %44.7(3.7)/siyah %41.1(2.2)/Hispanik %45.7(1.8) ns; Fig 3: siddetli beyaz %9.3(1.1)/siyah %13.8(1.3)/Hispanik %7.9(1.0)/Asyali %2.0(0.4); Fig 4: %30.5->%42.4 / %4.7->%9.2 + son-adim ns — veri-tablosu duzeyi)
- https://wwwn.cdc.gov/nchs/nhanes/tutorials/SampleDesign.aspx (asiri-orneklem-tarihcesi + WARNING: pre-2007-tum-Hispanik-hesaplanamaz + 2021-23-irk-orneklemesizligi)
- https://wwwn.cdc.gov/nchs/nhanes/tutorials/Weighting.aspx (agirlik-mekanigi + 2015-16-ornegi %61.3/%58.7)
- https://wwwn.cdc.gov/nchs/data/nhanes/analyticguidelines/11-12-analytic-guidelines.pdf (Tablo D + RIDRETH3 + CPS->ACS)
- https://wwwn.cdc.gov/nchs/data/nhanes/analyticguidelines/07-10-analytic-note.pdf (2007-kirilmasi + 2005-2008-birlestirme-uyarisi)
- https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/overviewbrief.aspx?Cycle=2021-2023 (mulakat %34.6/muayene %25.7/tarama %65.6; birlestirme-uyarisi + unexpected-patterns + 2017-18-bias-varyasyon + orneklem-farki beyaz-yuksek/siyah-dusuk)
- https://www.cdc.gov/nchs/hus/sources-definitions/nhanes.htm (yanit-serisi + CPS->ACS-nedeni + 2017-18-enhanced-weighting + alt-grup-trend-uyarisi)
```

(End of file — T311-K5, 2026-11-04)
