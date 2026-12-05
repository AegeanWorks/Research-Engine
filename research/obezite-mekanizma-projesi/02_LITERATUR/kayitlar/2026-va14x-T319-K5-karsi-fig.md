# ÇALIŞMA KAYDI — VA-154 backfill T319-K5 ADVERSARİAL KARŞI-KANIT AVI (VA-144/145/146'yı çürütmeye yönelik en güçlü tek Fig-kanıtı)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (K5):** Bu kayıt SADECE üç VA'yı ÇÜRÜTMEYE çalışan kanıtı taşır: VA-144 (arkuat AgRP PNN × lokal RA doğrudan ölçümü), VA-145 (in-vivo ARSB-etkinliği), VA-146 (STRA6-blokaj → tanycytic insülin transsitozu/BOS kinetiği). Hedef: VA-144/145/146'dan HERHANGİ birinin kapanmasını gerektirecek EN GÜÇLÜ tek Fig-düzeyli kanıt. Her şeyle hemfikir dönen av yeniden-brifinglenir — bu kayıt hemfikir değildir: IV-sistemik ARSB'nin santral etkisizliğini Fig-düzeyinde kilitler.
> **Kural:** figürler + tablolar kanıttır; abstract okuması hüküm değildir. Tam-metinsiz her hücre Fig-borcu işaretlendi, sayı UYDURULMADI.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz — V2 kolu tam-metin XML düzeyindedir (PMC4754322 fullTextXML okundu → hüküm üretir); tam-metinsiz av kolları Fig-borcu işaretlidir.
> **Lehte-bulgular bu kayda YAZILMADI** (VA dayanaklarının sayıları hedef-kayıtlardadır: VA-144 P1 `2026-va144-T319-P1-arkuat-pnn.md`, VA-146 P3 `2026-va146-T319-P3-stra6-blokaj.md`, T318 envanteri `2026-va154-T318-L1-envanter.md`; buraya destek-sayısı taşınmadı).

---

## ARAMA KÜNYESİ (VA-154 T319-K5, 2026-11-04)

- **Kapsam:** Europe PMC REST + web (PMC tam-metin XML), 2000–2026
- **S_VA144 (üçlü-kısıtlı, doğrudan-test avı):** `TITLE_ABS:(retinoic) AND TITLE_ABS:(arcuate OR AgRP OR hypothalamus) AND TITLE_ABS:(PNN OR perineuronal OR aggrecan)` → **hitCount 0** (2026-11-04, `resultType=core`; arkuat AgRP PNN × RA doğrudan ölçüm başlık-düzeyinde YOK)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(retinoic)%20AND%20TITLE_ABS:(arcuate%20OR%20AgRP%20OR%20hypothalamus)%20AND%20TITLE_ABS:(PNN%20OR%20perineuronal%20OR%20aggrecan)&format=json&pageSize=1&resultType=core`
- **S_VA144-geniş (duyarlılık):** `"retinoic acid" AND arcuate AND AgRP` → **hitCount 175** (2026-11-04, `resultType=core`; başlık-kısıtsız, çoğu konu-dışı/gürültü — yokluk-kanıtı değil, dilim-kısıtı)
- **S_VA145 (hedefli):** `TITLE_ABS:(ARSB OR arylsulfatase) AND TITLE_ABS:(hypothalamus OR arcuate OR intranasal)` → **hitCount 4** (2026-11-04, `resultType=core`); 4 isabetin tamamı konu-dışıdır: kokain/metamfetamin striatum-lateral-hipotalamus glikomik (PMID 38880242) + 3× metaserebral/metachromatik-lökodistrofi (ARSA, ARSB değil; PMID 26401154, 19380076, 10593679) → doğrudan hipotalamik/intranazal ARSB başlık-düzeyinde YOK
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(ARSB%20OR%20arylsulfatase)%20AND%20TITLE_ABS:(hypothalamus%20OR%20arcuate%20OR%20intranasal)&format=json&pageSize=10&resultType=core`
- **S_VA145-geniş (duyarlılık):** `ARSB AND hypothalamus AND insulin` → **hitCount 27** (2026-11-04, `resultType=core`; başlık-kısıtsız gürültü içerir)
- **S_VA146 (hedefli):** `TITLE_ABS:(STRA6) AND TITLE_ABS:(tanycyte OR transcytosis OR insulin OR blockade)` → **hitCount 26** (2026-11-04, `resultType=core`); ilk-30 taramasında tanycytic-transsitoz-hızı + BOS-insülin-kinetiği + STRA6-blokaj üçlüsünü birlikte ölçen isabet YOK (adaylar: adiposit-STB, gestasyonel-diyabet, RBP-kas/pankreas eksenleri — VA-146'nın üçlü-kombinasyonu başlık-düzeyinde YOK)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(STRA6)%20AND%20TITLE_ABS:(tanycyte%20OR%20transcytosis%20OR%20insulin%20OR%20blockade)&format=json&pageSize=30&resultType=core`
- **S_VA146-dar (üçlü-birliktelik):** `STRA6 AND tanycyte AND insulin AND transcytosis` → **hitCount 1** (2026-11-04, `resultType=core`; başlık/künye bu kayda taşınmadı — lehte-borç, sayı YOK)
- **S_K5-EXT (birincil-kilit):** `EXT_ID:26450354` → **hitCount 1** (2026-11-04, `resultType=core`); isabet: Evers vd. 2016 *J Inherit Metab Dis*, DOI 10.1007/s10545-015-9895-8, PMCID PMC4754322, `inPMC=Y/inEPMC=Y/hasPDF=Y` (tam-metin XML bu turda okundu → hüküm üretir)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26450354&format=json&resultType=core`
- **S_K5-EXT-destek (kontrol):** `EXT_ID:22289849` → **hitCount 1** (Auclair 2012, intratekal rhASB; `inPMC=N` — tam-metinsiz, Fig-borcu); `EXT_ID:36117162` → **hitCount 1** (MPS-BBB derlemesi, `inPMC=Y` — D0, veri DEĞİL, yalnızca bariyer-gerekçesi); `EXT_ID:24421389` → **hitCount 1** (adiposit-STB downregülasyonu, `inPMC=Y` — VA-146 ikinci-adayı, tanycyte ölçümü YOK → bu turda VERİ-sayısı yazılmadı, gelecek-kayıt borcu); `EXT_ID:41035698` → **hitCount 1** (Stra6-KO bazal-kardiyak-normal, `inPMC=Y` — ana-tablo eko-sayıları supplementte → Fig-borcu)
- **Tam-metin erişimi:** Evers-2016 `PMC4754322/fullTextXML` bu turda indirildi ve okundu (Results + Fig 1a/1b/1c/1d + Fig 2 + Tab 1/Tab 2 + Methods-ERT-dozu → hüküm üretir)
- **Supplement okundu mu:** hayır (ESM1 DOCX çekilmedi — borç; ana-metin Fig/Tab'ları hüküm için yeterlidir)
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** VA-154 backfill T319-K5 adversarial avı: insan ARSB-null kohortunda santral etkisizlik — IV galsulfase BBB'yi aşamazken kognisyon stabil + beyaz-madde lezyonları geriler (Evers vd. 2016)
- **Yazarlar / yıl / dergi:** Evers C, Brands MMM, van der Meulen BF, Hollak CEM, Wijburg FA, van Zwieten MCB, et al. / 2016 / *Journal of Inherited Metabolic Disease* (Hollanda MPS VI kohortu, Erasmus MC)
- **DOI / PMID:** DOI 10.1007/s10545-015-9895-8 / PMID 26450354 / PMCID PMC4754322
- **Tam metne erişildi mi:** evet (PMC4754322 fullTextXML: Results + Fig 1a–d + Fig 2 + Tab 1/Tab 2 + Methods okundu → hüküm üretir)
- **Supplement okundu mu:** hayır (ESM1 borcu)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T319-K5

## SINIFLANDIRMA
- **D kodu:** D3 (insan, prospektif kohort, objektif maruziyet biyobelirteci: üriner GAG + ARSB genotipi + standart IQ testleri + beyin MRI) — ters-nedensellik kontrolü K7'de
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = 1 mg/kg/hafta IV rekombinant insan ARSB (galsulfase, ruhsatlı doz, Methods) ; insanda ölçülen aralık = sistemik ERT aralığı (ruhsatlı) ; oran = sistemik-E1, **santral-maruziyet ~sıfır** (ilaç BBB'yi aşamaz — makalenin kendi gerekçesi + Auclair-intratekal-gerekliliği) ; bu E1-sistemik/E0-santral ayrışması VA-145-IV kolunun etkisizlik-kanıtıdır
- **İlgili katman(lar):** L1/L2 (hipotalamik arkuat, AgRP-PNN, ARSB-C4S ekseni — VA-144/145 zemini) + L9 (sentez-hükmü: VA-145-IV-kapanışı)
- **İlgili hipotez kartı/kartları:** VA-144 (arkuat-PNN doğrudan ölçüm açığı — bu kayıt KAPATMAZ) · **VA-145 (in-vivo ARSB — IV-sistemik kolu KAPATIR, intranazal/intratekal/tanycytic kolu AÇIK bırakır)** · VA-146 (STRA6-blokaj — bu kayıt KAPATMAZ)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** insan; MPS VI (Maroteaux-Lamy, ARSB-eksikliği) Hollandalı çocuk kohortu; 4 Hollanda + 4 Türk + 1 Fas + 1 Pakistan + 1 Gine kökenli; 7 hastada akraba-ebeveynliği
- **n:** toplam 11 hasta (2–20 yaş test-aralığı) ; 42 zeka testi ; kardeş-kontrol 7 sağlıklı kardeş (test) + 2 hastada yalnızca sorgu ; grup başına yok (tek-kol prospektif) ; **biyolojik replikat** 11 / teknik replikat yok
- **Süre:** ERT altında prospektif izlem 0–4.8 yıl (1 hasta yalnızca baseline — hasta 11; diğerleri ≥2 yıl/≥3 değerlendirme)
- **Maruziyet / müdahale:** 1 mg/kg/hafta IV galsulfase (Naglazyme®) — santral-maruziyet BBB nedeniyle ~sıfır (çalışmanın kendi öncülü)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo YOK; iç-kontroller: (a) 7 sağlıklı kardeş IQ'su, (b) ebeveyn-eğitim/anadil arka-planı, (c) her hastanın kendi baseline'ı (Fig 1a ERT-süresine karşı, Fig 1b kronolojik-yaşa karşı), (d) işitme/görme test-sırasında kompanse (gözlük/işitme-cihazı)
- **Randomizasyon:** yok (nadir-hastalık kohortu) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (3 pediatrik nöropsikolog değerlendirmesi)
- **Birincil sonlanım (önceden belirlenmiş):** prospektif kognitif gelişim (total-IQ seyri) + beyin-MRI anormallikleri (kayıt: sonlanım-kayması yok — K9 temiz)
- **Ölçüm yöntemi:** standart zeka testleri (yaşa-uygun: SON-R/Wechsler/Bayley türevleri, Tab 1 şerhi) + beyin-MRI (Virchow-Robin, beyaz-madde fokal/diffüz, FOHWR, sinüs-rektus, korpus-kallozum, spinal-kompresyon) + üriner GAG + ARSB genotipi
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel kohort; K9 — sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (insan kohortu)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| S_VA144-üçlü | `TITLE_ABS:(retinoic) AND TITLE_ABS:(arcuate OR AgRP OR hypothalamus) AND TITLE_ABS:(PNN OR perineuronal OR aggrecan)` | 2026-11-04 | `resultType=core` | **0** |
| S_VA144-geniş | `"retinoic acid" AND arcuate AND AgRP` | 2026-11-04 | `resultType=core` | **175** (gürültülü) |
| S_VA145-hedefli | `TITLE_ABS:(ARSB OR arylsulfatase) AND TITLE_ABS:(hypothalamus OR arcuate OR intranasal)` | 2026-11-04 | `resultType=core` | **4** (tamamı konu-dışı: 38880242 + 3× ARSA-lökodistrofi) |
| S_VA145-geniş | `ARSB AND hypothalamus AND insulin` | 2026-11-04 | `resultType=core` | **27** (gürültülü) |
| S_VA146-hedefli | `TITLE_ABS:(STRA6) AND TITLE_ABS:(tanycyte OR transcytosis OR insulin OR blockade)` | 2026-11-04 | `resultType=core` | **26** (üçlü-kombinasyon isabeti YOK) |
| S_VA146-dar | `STRA6 AND tanycyte AND insulin AND transcytosis` | 2026-11-04 | `resultType=core` | **1** (künye borcu) |
| S_K5-EXT | `EXT_ID:26450354` (Evers-2016) | 2026-11-04 | yok | **1** (`inPMC=Y`) |
| S_K5-EXT-destek | `EXT_ID:22289849 / 36117162 / 24421389 / 41035698` | 2026-11-04 | yok | **1/1/1/1** |

- **Dağılım ölçüsü:** medyan + aralık (range) + Stuart-kardeş-medyanı (SD/SEM verilmedi — olduğu gibi alındı, çevrim YOK)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — V2-tablolarında)
- **Doz–yanıt (K4):** tek-doz (1 mg/kg/hafta); monotonik değerlendirme YOK (nadir-hastalık kohortu)
- **Zaman seyri:** 0 → 1 → 2 → 3 yıl medyan-serisi + 0–4.8 yıl bireysel Fig 1a/1b eğrileri
- **Etki büyüklüğü (standardize):** hesaplanmadı (gözlemsel seyir; mutlak medyan + aralık yukarıda)
- **Dropout / kayıp veri:** hasta-11 yalnızca-baseline; 3-yıl n=7 (n=11→10→10→7); nasıl ele alındı — eksik-veri-dışlama (gözlemlenen-vaka); ITT yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1a/1b eğri-piksel-değerleri okunmadı (metin-medyanları alındı); Fig 1c/1d GAG-mutasyon dağılım-piksel-değerleri okunmadı (metin-özeti alındı); Fig 2 lezyon-piksel-ölçümü YOK (niteliksel_before/after)

### V2. EN GÜÇLÜ tek Fig-kanıtı ★ (Evers 2016 — VA-145-IV kolunu kapatan insan verisi)

**V2a. Kognisyon seyri — Fig 1a/1b + metin-medyanları (IV-ARSB santralde ETKİSİZ, progresif düşüş YOK):**

| Sonlanım (total-IQ; standart testler) | Kontrol (kardeş/iç-kontrol) | Müdahale-kolu (IV-ERT altında MPS VI, santral-maruziyet ~0) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baseline total-IQ | — | medyan **87**, aralık **73–129**, **n=11** | — | — | yok | Results-metin + Fig 1a/1b |
| 1-yıl total-IQ | — | medyan **88**, aralık **59–123**, **n=10** | +1 puan | — | yok | Results-metin + Fig 1a |
| 2-yıl total-IQ | — | medyan **89**, aralık **52–123**, **n=10** | +2 puan | — | yok | Results-metin + Fig 1a |
| 3-yıl total-IQ | — | medyan **94**, aralık **60–131**, **n=7** | +7 puan | — | yok | Results-metin + Fig 1a |
| Tüm-izlemde normal-sınır-üstü (>84) | — | **6/11** hasta tüm-zaman-noktalarında | — | — | yok | Results-metin |
| Stabil-kalan | — | **~%90** (10/11; 1 istisna) | — | — | yok | Abstract + Results |
| Kötüleşen-tek-vaka (hasta-3) | — | **>30 puan** düşüş (**2 SD**), 17 ayda, baseline-yaş **1.9**; otizm-tanısı; kafatası 0→**+2.5 SD** (20. ay), frontal-bossing + dolikosefali; belirgin ventriküller, lomber-ponksiyonda basınç-artışı YOK | — | — | yok | Results-metin + Fig 1a/1b şerhi |
| Kardeş-karşılaştırması (özet) | kardeş-medyanı **88** (Abstract; test-edilen 7 kardeş) | hasta-medyanı **104** (Abstract) — Results-baseline-medyanı **87** ile FARKLIDIR (aşağıda not) | — | — | yok | Abstract |

- **Abstract↔Results notu (sayı uydurmadan):** Abstract "hasta-medyanı 104 vs kardeş-medyanı 88" der; Results/Fig-1 metni baseline-medyanı **87 (73–129, n=11)** + izlem **88/89/94** verir. İkisi aynen kayda geçirildi; farkın nedeni makalede açıklanmadı (havuz-tanımı borcu — V5). Hüküm, iki okumada da aynı yöndedir: progresif santral-kötüleşme YOK, kardeş-aralığında stabilite.
- **Dağılım ölçüsü:** medyan + range (SD/SEM yok)
- **Baz değer (K8):** baseline 87 (73–129, n=11); ölçek: normal-eşik >84

**V2b. Beyin-MRI — Tab 2 + Fig 2 (progresif depolanma YOK, aksine gerileme/kaybolma):**

| Sonlanım (MRI; baseline→son) | Hızlı-progresif (n=4) | Yavaş-progresif (n=7) | Mutlak fark | % fark | CI / p | Kaynak |
|---|---|---|---|---|---|---|
| Toplam anormallik | **20/43 → 21/43** | **12/77 → 16/77** | +1 / +4 hücre | — | yok | Tab 2 |
| Yama-beyaz-madde lezyonu | **4/4 → 2/4** (dipnot: 2 hastada kayboldu, 2 hastada azaldı) | **1/7 → 1/7** | −2 hızlı-kolda | — | yok | Tab 2 + dipnot-1 |
| Virchow-Robin beyaz-madde | **3/4 → 4/4** | **0/7 → 1/7** | — | — | yok | Tab 2 |
| İnce korpus-kallozum | **3/4 → 3/4** | **2/7 → 2/7** | değişim YOK | — | yok | Tab 2 |
| Genişlemiş sinüs-rektus | **3/4 → 3/4** | **2/7 → 3/7** (dipnot-2: 1/7 teknik-fark-olabilir hafif-artış) | — | — | yok | Tab 2 + dipnot-2 |
| Diffüz lezyon | **0/4 → 0/4** | **1/7 → 1/7** | değişim YOK | — | yok | Tab 2 |
| Atrofi (tüm-fissür/sulkus) | **0/4 → 0/3** | **0/7 → 0/7** | YOK | — | yok | Tab 2 |
| Fig 2 vaka (2 yaş → 4.5 yaş) | oksipital-miyelinizasyon-gecikmesi okları; 2. MRI'da beyaz-maddede YENİ Virchow-Robin boşlukları (1. MRI'da YOK) | — | niteliksel | — | yok | Fig 2 + başlığı |

- **Metin-hükmü (sayı-değil, yön):** "yama ve diffüz beyaz-madde anormallikleri zamanla daha az-belirginleşti, bazen tamamen kayboldu (Fig 2)" — IV-ERT'nin BBB'yi aşamadığı bir kohortta progresif-santral-depolanma paterni GÖRÜLMEDİ.
- **Şiddet-gradyanı (hastalık-etkisi şerhi):** şiddetli-kolda anormallik daha-sık (VR-beyaz-madde MRI-2: 4/4 vs 1/7; yama-lezyon MRI-1: 4/4 vs 1/7; ince-CC: 3/4 vs 2/7) — ağır-fenotipte hastalık-katkısı dışlanmaz (yazar-şerhi, V-YAZAR).

**V2c. Hastalık-şiddeti ayırıcıları — Fig 1c/1d + metin (etkisizlik-hükmünün sınırları):**

| Sonlanım | Değer | Kaynak |
|---|---|---|
| En-düşük-2-IQ + yüksek-GAG eşiği | baseline üriner-GAG **>300 µg/mg kreatinin** + erken-başlangıç (<5 yaş) + ağır-mutasyon (homozigot **1142+2T>C** splice; homozigot **p.G324V**) | Results-metin + Fig 1c |
| En-iyi-genotip | **p.Y210C** grubu (4 çocuktan 3'ünde 2. alel null **p.R327X**'e rağmen hafif-fenotip — 2. mutasyon fenotipi etkilemedi) | Results-metin + Fig 1d |
| Fiziksel-karıştırıcılar (test-günü kompanse) | gözlük **7/11** (hepsi hipermetrop; 4/4 hızlı + 3/7 yavaş); iletim-tipi işitme-kaybı **4** hasta (sağ **7–43 dB**, sol **2–53 dB**); karpal-tünel **5**; VP-şant (hasta-4, 5 yaş); girişim-sayısı **1–11** (medyan **5**); özel-eğitim **%73** (normal-pop **%5**) | Results-metin + Tab 1 |

### V3. Diğer VA avları (kapatmayan — dürüstlük kaydı, VERİ-sayısı YOK)

- **VA-144 (AgRP×RA negatif):** S_VA144-üçlü **0** isabet → arkuat-AgRP-PNN × lokal-RA doğrudan-negatif ölçüm başlık-düzeyinde BULUNAMADI. Tam-metin adayları (VAD-hipotalamus transkriptomu vb.) erişimsiz/Fig-borcu → **VA-144 bu kayıtla KAPANMAZ** (açık kalır; kapanış yalnızca doğrudan arkuat ölçümle olur).
- **VA-146 (STRA6-blokaj etkisizliği):** S_VA146-hedefli **26** isabette üçlü-kombinasyon (fenretinid/RBP4-disruptörü + tanycytic-transsitoz-hızı + BOS-insülin-kinetiği) YOK; S_VA146-dar **1** isabetin künyesi borca bırakıldı (lehte-borç). İkinci-güçlü aday PMID 24421389 (adiposit-STB %70–95 downregülasyonu + adipoz-KO'da yalnızca-hafif duyarlılık-kazancı) tanycyte ölçümü içermez → **VA-146 bu kayıtla KAPANMAZ** (sayıları bu kayda yazılmadı — tek-Fig kuralı + tanycyte-dışı-analoji; gelecek-kayıt borcu).
- **VA-145 intranazal/intratekal kolu:** S_VA145-hedefli **4** isabetin tamamı konu-dışı → doğrudan intranazal-ARSB AgRP-etkinlik-negatifi BULUNAMADI. Auclair-2012 (intratekal-gereklilik) tam-metinsiz → Fig-borcu. **İntranazal/intratekal/tanycytic ARSB kolu AÇIK kalır.**

### V4. KARŞILAŞTIRMA işareti (hangi VA kapanır?) ★

- ★ **VA-145-IV-sistemik KAPANIR:** 1 mg/kg/hafta IV galsulfase (E1-sistemik) santrale ulaşamazken (BBB), 11 ARSB-null çocukta 0–4.8 yıllık izlemde kognisyon **stabil** (medyan 87→88→89→94; 6/11 hep >84; ~%90 stabil) ve beyaz-madde yama-lezyonları **geriler/kaybolur** (hızlı-kolda 4/4→2/4) → sistemik-ARSB'nin hipotalamik-C4S-PNN hedefi için ne hastalık-temeli (progresif-santral-depolanma) ne de santral-etki-kanalı vardır. VA-145'in "IV" alt-kolu çürütüldü (zaten tur-231/iddia-900'de elenmişti — bu kayıt Fig-düzeyinde mühürler).
- ★ **VA-145-intranazal/intratekal KAPANMAZ:** Evers kohortu intranazal/intratekal ARSB test etmez; BOS-C4S AgRP-PNN sonlanımı YOK → aday-formülasyon kolu açık.
- ★ **VA-144 KAPANMAZ:** AgRP×RA doğrudan-negatif Fig bulunamadı (S-üçlü 0).
- ★ **VA-146 KAPANMAZ:** STRA6-blokaj → transsitoz/BOS-kinetiği doğrudan-negatif Fig bulunamadı (26 isabette üçlü YOK; 1-dar-isabet borcu).

### V5. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- Auclair-2012 (PMID 22289849): intratekal-rhASB dural-vakuolizasyon + BOS-HNAc(+S) Fig'leri tam-metinsiz → borç (yalnızca abstract-hüküm: IT-tolere, dural-depolanma-önlenir; parankim-sonlanımı abstractta YOK).
- MPS-BBB derlemesi (PMID 36117162): D0-derleme → veri DEĞİL, yalnızca "IV-enzim BBB'yi aşamaz" gerekçe-cümlesi.
- PMID 24421389 (adiposit-STB): tam-metni açık ancak tanycyte-dışı → bu K5-tek-Fig kaydına sayı-taşınmadı (VA-146 gelecek-kayıt borcu).
- PMID 41035698 (Stra6-KO kardiyak): ana-metin eko-sayıları supplement-Tablo-S3'te → borç ("bazalde etki-YOK" cümlesi abstract-düzeyi).
- VAD-hipotalamus adayları (örn. PMID 33827391): `inPMC=N` → Fig-borcu (VA-144 karşı-yönü bu turda rakamsız).
- S_VA146-dar 1-isabetin künye/Fig'i → borç.
- Evers-ESM1 (DOCX) → borç (ana-metin hükmü etkilenmez).
- S-dizeleri-hitCount'ları literatür-büyüklüğü DEĞİLDİR (S_VA144-geniş-175 + S_VA145-geniş-27 başlık-kısıtsız gürültü taşır; V1-dürüstlük-notu).
- Abstract-medyanı (104 vs 88) ile Results-medyan-serisi (87→88→89→94) arasındaki havuz-farkı → borç (yön-hükmü iki okumada da aynı).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V2a) İnsan ARSB-null durumunda sistemik-ARSB replasmanı santrali etkilemez: IV galsulfase BBB'yi aşamazken 11 çocukta 42 test/0–4.8 yıl izlemde total-IQ medyanı 87→88→89→94 seyreder, 6/11 hep >84'tedir, ~%90 stabil kalır. Tek-kötüleşen vaka (hasta-3, >30-puan/2-SD, otizm + makrosefali-süreci) istisnadır, kural değildir.
  - (V2b) Progresif santral GAG-depolanma paterni YOKTUR: hızlı-kolda yama-beyaz-madde 4/4→2/4'e geriler (2 kaybolma + 2 azalma), toplam-anormallik 20/43→21/43 ve 12/77→16/77 ile kabaca sabittir, atrofi 0'dır, yazar-metin "azaldı/bazen kayboldu (Fig 2)" der. ARSB-kaybı beyinde biriken-progresif-C4S-PNN tablosu üretmez → VA-145'in sistemik-koldaki hastalık-varsayımı çöker.
  - (V2c) Sınır-koşul: en-düşük-2-IQ yalnızca ağır-fenotipte (GAG >300 µg/mg + <5-yaş-başlangıç + ağır-mutasyon) görülür; p.Y210C (+ null-2.-alel) en-iyi seyreder → santral-etki varsa bile eşiği yüksektir ve ailesel-karıştırıcılar (anadil/eğitim/kardeş-aralığı, %73-özel-eğitim vs %5, 1–11 girişim) tabloyu kirletir.
  - (V4) Sonuç: VA-145'in IV-sistemik alt-kolu Fig-düzeyinde KAPANIR; intranazal/intratekal/tanycytic kolu + VA-144 + VA-146 AÇIK kalır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "ARSB hipotalamusta İŞE-YARAMAZ" DEMEK DEĞİLDİR (kohort hipotalamik-C4S/AgRP-PNN/BOS-insülin ölçmedi; intranazal/intratekal yol test-edilmedi).
  - "MPS VI kognisyonu TAMAMEN-normaldir" DEMEK DEĞİLDİR (aralık 52–131 geniştir; 5/11 özel-okulda; ağır-fenotipte hastalık-katkısı yazar-şerhiyle dışlanmaz).
  - "MRI-lezyon-gerilemesi ERT-etkisidir" DEMEK DEĞİLDİR (ERT BBB'yi aşamaz; gerileme doğal-seyir/miyelinizasyon-maturasyonu olabilir — nedensellik YOK).
  - "VA-145 TAMAMEN-kapandı" DEMEK DEĞİLDİR (yalnızca IV-sistemik alt-kol kapandı; aday-formülasyon kolu açık).
  - hitCount'lar (0/4/26/175/27/1) "bu-kadar-kanıt-var" DEMEK DEĞİLDİR (V1/V5-elektronik-notu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** tek-kol prospektif kohort; maruziyet (IV-ERT) santrale ulaşmaz → santral-sonlanımlardaki stabilite, etkinin-YOKLUĞU ile uyumludur ama intranazal-kol için nedensel-hüküm vermez; ağır-fenotip/IQ-ilişkisi kohort-içi Gradyan, manipülasyon DEĞİL.
- **Ters nedensellik kontrolü (K7):** uygulanabilir (ağır-sistemik-hastalık → düşük-IQ: hastalık-sonucu mu, santral-depolanma mı?) ; ayrıştırıcı veri kısmen-var (kardeş-IQ-aralığı + ebeveyn-eğitim/anadil düzeltmesi + GAG-eşik-ayrışması + null-2.-alel-doğal-deneyi) ama tam-değil.
- **İnsana çeviri mesafesi:** doğrudan-insan (MPS VI çocukları, ruhsatlı-ERT) YAKIN; DIO-hipotalamik-AgRP-PNN + intranazal-ARSB mesafesi BÜYÜK (tür/hastalık-modeli + hedef-bölge + iletim-yolu farkı — ekolojik-analoji, bireysel-tahmin DEĞİL).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - "Kognitif gelişim yalnızca ailesel/sosyal-arka-planla değil, ağır-formda hastalığın kendisiyle de belirlenir; ağır-prezentasyonlu çocuklarda kognisyon yakından izlenmelidir." + "MPS VI'da kognisyon normalden gecikmişe uzanan spektrumdur; diğer-BBB-etkilenen-MPS'lere göre daha-hafiftir." + "Beyin-MRI anormallikleri hafif, nonspesifik; şiddetlide biraz-daha-sık; diğer-lizozomal-hastalıklardaki progresif-patern GÖRÜLMEDİ."
  - Auclair-2012 (borç): "tekrar-IT-rhASB dural-GAG-depolanmasını güvenle önler." (D0-derleme 36117162: "IV-enzim BBB'yi aşamaz, nörolojik-semptomlar zorluk-olmaya-devam-eder.")
- **Veriyle uyumlu mu:** evet (medyan-serisi + Tab-2-sayımları + Fig-2-vakası metin-hükmüyle birebir) · **Fark nerede:** yazar-cümleleri ARSB-hipotalamik-PNN veya intranazal-ARSB mekanizma-iddiasına çevrilemez (kohort bu sonlanımları ölçmedi); NCHS-benzeri kurumsal-güvence YOK (tek-merkez n=11); Abstract-104 ile Results-87 havuz-farkı yazar-metninde açıklanmadı (V5-borcu).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - (1) Tek-merkez nadir-hastalık kohortu (n=11, Hollanda-tek-popülasyonu; 5 ayrı-köken + %64 akrabalık) — genellenebilirlik SINIRLI; kardeş-kontrol yalnızca 7 ailede.
  - (2) Plasebo/körleme YOK; test-tekrarı pratik-etkisi dışlanmadı; 3 farklı nöropsikolog + yaşa-göre-farklı-test-bataryaları (ölçüm-değişimi Fig 1b-yaş-ekseniyle karışır).
  - (3) Dropout/eksik-veri: n=11→10→10→7; hasta-11 tek-nokta; 3-yıl-medyanı (94) sağkalım-seçilimi taşıyabilir.
  - (4) Karıştırıcı-yükü ağır: %73-özel-eğitim (fiziksel-devamsızlık/ağrı/yorgunluk), 1–11 anestezili-girişim (medyan 5), işitme/görme-kompanzasyonu test-günü-düzeltmesi.
  - (5) Hipotalamik-sonlanım YOK: AgRP-PNN/C4S/BOS-insülin/RETINOID ölçülmedi → VA-144/146'ya doğrudan-hüküm VEREMEZ.
  - (6) ERT-maruziyeti sistemik-E1, santral-E0 — E-kodu bu ayrışmayı taşır; tek-E-etiketi santral-soruda yanıltır (gerekçe-satırı zorunlu).
- **İstatistik sorunları:** medyan+range yalnızca (SE/CI/p YOK); çoklu-alt-grup (hızlı-4 vs yavaş-7) güçsüz; segment-eğim-testi YOK; GAG-eşiği (>300) veriden-sonra (2-vakaya-dayalı); ns≠eşdeğerlik (V2c-eşik okuması hipotez-üretir).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** EU 7. Çerçeve Euclyd (201678) + MeuSIX (304999) + ZonMw (152001003/152001004); yazar-beyanı çıkar-çatışması YOK.
- **Tekrarlanabilirlik (K10):** makale-içi-atıf-tutarlılığı VAR (Azevedo/Borlot/Palmucci/Rasalkar/Thorne/Vedolin/Zafeiriou serileri "hafif-nonspesifik-MRI" yönünde; yazar-metin). Bağımsız-tekrar Fig'i bu kayda TAŞINMADI (atıf-düzeyi, Fig-borcu). Auclair-felin-IT ile yön-tutarlı (dura-hedefi), parankim-bağımsız-tekrarı YOK.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (yeni iddia yok; adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** VA-145-IV-sistemik ("sistemik ARSB hipotalamik-C4S-PNN'yi hedefler" alt-kolu — V2a+V2b ile Fig-düzeyinde çürütüldü; tur-231:Ö5/iddia-900'deki IV-eleme hükmü mühürlendi) ; "ARSB-kaybı beyinde progresif-C4S-birikimi üretir" varsayımı (V2b: lezyon-gerilemesi/kaybolması + atrofi-0) ; "MPS VI kognisyonu ERT-ile-santral-düzelir" beklentisi (stabilite = santral-etkisizlik, düzelme DEĞİL)
- **Bu çalışmanın zayıflatMAdığı (dürüstlük-sınırı):** VA-144 (S-üçlü-0; doğrudan arkuat ölçüm şartı durur) ; VA-145-intranazal/intratekal/tanycytic (kohort bu yolları test-etmedi; Auclair-IT Fig-borcu) ; VA-146 (üçlü-kombinasyon 26-isabette YOK; 24421389-analojisi tanycyte-dışı) ; ağır-fenotip-santral-katkısı (GAG>300 + ağır-mutasyon 2-vakası yazar-şerhiyle dışlanmaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Auclair-2012 tam-metni (kurumsal-erişimle IT-dura Fig/Tab sayıları — VA-145-intratekal kolunun Fig-kapanış adayı) · PMID 24421389 tam-metin Fig/Tab'ları (adiposit-STB %70–95 + adipoz-KO klemp — VA-146 gelecek-K5 kaydının adayı; tanycyte-ölçümü içermez) · S_VA146-dar 1-isabetin tam-metni (künye-borcu) · VAD-hipotalamus PMID 33827391 tam-metni (VA-144 karşı-yön adayı — Fig-borcu) · Campbell-2017/HypoMap (VA-144 zemini; bu kayda Fig-taşınmadı)
- **Açtığı veri açığı:** VA-145-IV kapanışı `veri-aciklari.md` VA-154 borcuna işlenmek üzere (sentez-ekibince; bu kayıt §C-kapanış-önerisi: "VA-145-IV-sistemik KAPANDI, intranazal/intratekal AÇIK") ; VA-144/146 açık-kalır (doğrudan-negatif Fig borcu).

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(retinoic)%20AND%20TITLE_ABS:(arcuate%20OR%20AgRP%20OR%20hypothalamus)%20AND%20TITLE_ABS:(PNN%20OR%20perineuronal%20OR%20aggrecan)&format=json&pageSize=1&resultType=core
# hitCount=0 (2026-11-04) · VA-144 dogrudan-negatif baslik-duzeyinde YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(ARSB%20OR%20arylsulfatase)%20AND%20TITLE_ABS:(hypothalamus%20OR%20arcuate%20OR%20intranasal)&format=json&pageSize=10&resultType=core
# hitCount=4 (2026-11-04) · tamami konu-disi (38880242 kokain-glikomik + 26401154/19380076/10593679 ARSA-lokodistrofi)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(STRA6)%20AND%20TITLE_ABS:(tanycyte%20OR%20transcytosis%20OR%20insulin%20OR%20blockade)&format=json&pageSize=30&resultType=core
# hitCount=26 (2026-11-04) · uclu-kombinasyon (blokaj + transsitoz-hizi + BOS-kinetigi) YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=STRA6%20AND%20tanycyte%20AND%20insulin%20AND%20transcytosis&format=json&pageSize=1&resultType=core
# hitCount=1 (2026-11-04) · kunye-borcu (lehte-borc)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:26450354&format=json&resultType=core
# hitCount=1 (2026-11-04) · Evers vd. 2016, DOI 10.1007/s10545-015-9895-8, PMC4754322, inPMC=Y
# Fig1-medyanlar: bazal 87 (73-129, n=11) / 1y 88 (59-123, n=10) / 2y 89 (52-123, n=10) / 3y 94 (60-131, n=7); 6/11 hep >84; ~%90 stabil; hasta-3 >30-puan/2-SD 17-ayda
# Tab2: hizli 20/43->21/43, yavas 12/77->16/77; yama 4/4->2/4 (2-kaybolma+2-azalma); atrofi 0; Fig2 2y->4.5y gerileme
# ERT: 1 mg/kg/hafta IV galsulfase, BBB-asamaz (makale-onculu); GAG-esigi >300 ug/mg (2-en-dusuk); p.Y210C-en-iyi (3/4 + null-2.-alel)

WEB (birincil, Europe PMC-disi yok — tamami PMC):
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4754322/fullTextXML (Evers-2016 tam-metin XML: Results + Fig 1a-d + Fig 2 + Tab 1/2 bu kayda alindi)
```

(End of file — T319-K5, 2026-11-04; tek-Fig kilidi: Evers-2016 → VA-145-IV KAPANDI; VA-144/146 + VA-145-intranazal AÇIK.)
