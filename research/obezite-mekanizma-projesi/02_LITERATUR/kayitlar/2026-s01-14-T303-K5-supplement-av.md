# ÇALIŞMA KAYDI — S01.14 T303-K5 supplement-AV ADVERSARİAL NEGATİF-KANIT (VA-196 turu)

> VA-196 adversarial karşı-kanıt avı · Hedef hipotez: bireysel makro-%E Δ dağılımı heterojendir (Ö1) · Brifing: supplement/ek-dosyalarda SIKI-UNİMODAL bireysel dağılım gösteren en güçlü GLP-1RA kaydını bul (SD/range/waterfall ile herkesin aynı yönde hareket ettiği Fig-kanıtı) VEYA hiçbir supplementte dağılım-verisi olmadığını GÖSTEREN en güçlü negatif-kanıtı belgele · Soru S01.14 Ö1/Ö4 · şablon: `99_SABLONLAR/calisma-kaydi.md` · kural: figürler + tablolar + supplement kanıt sayılır, abstract asla kanıt sayılmaz; tam-metnine ulaşılamayan aday Fig-borcu yazılır, sayı uydurulmaz; heterojenite-lehte hiçbir bulgu bu kayda YAZILMADI (brifing kuralı).
> Bu kayıt heterojenite hipotezine KARŞI yazıldı. Her şeyle hemfikir dönen av yeniden-brifinglenir.

---

## ARAMA KÜNYESİ (VA-196 T303-K5, 2026-11-04)

- **Tam sorgu dizesi (tek, değiştirilmeden — görev dizesi):**
  `TITLE_ABS:(GLP-1) AND TITLE_ABS:(dietary intake OR macronutrient) AND TITLE_ABS:(individual OR waterfall OR distribution) AND TITLE_ABS:(supplement*)`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2020-01-01 TO 2026-12-31]` (2020–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=<yukarıdaki>+AND+FIRST_PDATE:[2020-01-01+TO+2026-12-31]&format=json&pageSize=25&resultType=core`
- **hitCount:** **14** (filtresiz, 2026-11-04, `resultType=core`); **9** (2020–2026 filtreli, 2026-11-04, `resultType=core`); **9/9 başlık tarandı** (14/14 filtresiz de tarandı)
- **Tekrar-üretim URL'si (filtresiz, GET):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28GLP-1%29%20AND%20TITLE_ABS%3A%28dietary%20intake%20OR%20macronutrient%29%20AND%20TITLE_ABS%3A%28individual%20OR%20waterfall%20OR%20distribution%29%20AND%20TITLE_ABS%3A%28supplement%2A%29&format=json&pageSize=25&resultType=core`
- **Tekrar-üretim URL'si (2020–2026 filtreli, GET):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28GLP-1%29%20AND%20TITLE_ABS%3A%28dietary%20intake%20OR%20macronutrient%29%20AND%20TITLE_ABS%3A%28individual%20OR%20waterfall%20OR%20distribution%29%20AND%20TITLE_ABS%3A%28supplement%2A%29%20AND%20FIRST_PDATE%3A%5B2020-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core`
- **Bu kaydın seçimi:** Literal 9 vuruşta (14 filtresizde) S01.14-ölçütünü (GLP-1RA + bireysel makro-%E Δ SD/range/waterfall/IPD-tablosu + supplement-düzeyi Fig-kanıtı) karşılayan **0 kayıt** vardır. En güçlü negatif-kanıt bu yüzden 9 içinden `hasSuppl:Y` olan TEK GLP-1RA-relevant kayıttan kürate edildi: **Johnson vd. 2025 (PMID 41368199, PMCID PMC12685510, OA)** — aşağıdaki detay kayıt bu makalenindir. Gerekçe: sorgunun supplement-klozuna takılan tek GLP-1RA derlemesi + tam-metni + eki açık; ekinde bireysel-dağılım OLMADIĞI Fig/Tab-enventeriyle gösterilebilir. Literal dizeye TAKILMAYAN en-güçlü primer-supplementler (STEP-1, SURMOUNT-1) bu kaydın konusu DEĞİL — onlar T303-P1/P2'de ayrı kapatıldı, buraya sayı TAŞINMADI (K12e).
- **Özgüllük tuzağı notu:** Dört-klozlu TITLE_ABS dizisi beslenme başlıklarında neredeyse hiç literal geçmez; literal hit'lerin çoğu `TITLE_ABS` text-mining eşleşmesidir (özet-içi `supplement*` / `individual` / `distribution` kelimeleri). Örnek: kedi-izflavon çalışması (PMID 39765478), Google-Trends popülerlik analizi (PMID 38103152), BS50 probiyotik RKÇ'si (PMID 36269141), propiyonat-kolon çalışması (PMID 25500202). Bu kayıtların sayıları VERİ'ye girmedi.

---

## LİTERAL ADAYLAR (9/9 filtreli; Fig-hükmü YOK — tamamı ölçüt-dışı)

| # | Kayıt | Tasarım (Europe PMC) | Neden ölçüt-dışı / Fig durumu |
|---|---|---|---|
| L1 | Soric vd. 2026, Nutrients (PMID 42738931 / PMCID PMC13567228, OA) — Hidden Malnutrition in the GLP-1 Era | Narrative review; `hasSuppl:N / inPMC:Y` | **Supplement YOK + primer bireysel-%E-Δ YOK (derleme).** Fig-hükmü kurmaz. |
| L2 | Kwasny vd. 2026, Adv Clin Exp Med (PMID 42823936, OA-değil) — Polish Society of Dietetics statement | Bilimsel bildiri; `hasSuppl:N / inPMC:N` | **Supplement YOK + primer veri YOK (uzlaşı-metni).** Fig-hükmü kurmaz. |
| L3 | **Johnson vd. 2025, Obes Pillars (PMID 41368199 / PMCID PMC12685510, OA) — Dietary supplement considerations during GLP-1RA** | Narrative review; `hasSuppl:Y / inPMC:Y / hasData:Y` | **Seçilen NEGATİF-KANIT (aşağıda). Primer bireysel-%E-Δ YOK; ekinde dağılım YOK.** |
| L4 | Jimenez-Varas vd. 2026, Nutrients (PMID 42942969 / PMCID PMC13708409) — RYGB vs SADI-S safra-asidi | Prospektif vaka-kontrol (RYGB 37 + SADI-S 31 + kontrol 19); `hasSuppl:N` | **GLP-1RA-müdahalesi DEĞİL (bariatrik cerrahi) + supplement YOK.** S01.14'e taşınamaz. |
| L5 | tDNA framework 2026 (PMID 42963492, OA-değil) — Transcultural diabetes nutrition algorithm | Çerçeve/uyarlama; `hasSuppl:N / inPMC:N` | **Primer dağılım YOK + supplement YOK.** Fig-hükmü kurmaz. |
| L6 | Isoflavone-cat 2024, Animals (PMID 39765478 / PMCID PMC11672616) — Neutered Adult Cats | Kedi besleme çalışması; `hasSuppl:N` | **Tür-dışı + GLP-1RA YOK.** Izgara-dışı. |
| L7 | Google-Trends 2024, Obes Surg (PMID 38103152 / PMCID PMC10899289) — Popularity of Surgical/Pharma Methods | Google-Trends retrospektifi; `hasSuppl:Y` | **Supplement anket-ekidir; makro-%E-Δ / waterfall YOK; GLP-1RA-alım-dağılımı DEĞİL.** Konu-dışı. |
| L8 | PSUN82 2022 (PMCID PMC9624573) — Gut Microbiome FFA2 | Kongre özeti; `hasSuppl:N` | **Özet-düzeyi + GLP-1RA-makro-dağılımı DEĞİL.** Fig-hükmü kurmaz. |
| L9 | BS50 probiyotik 2022, Gut Microbes (PMID 36269141 / PMCID PMC9590435) — Bacillus subtilis BS50 | Randomize plasebo-kontrollü (sağlıklı yetişkin); `hasSuppl:Y` | **GLP-1RA YOK; sonlanım GI-semptom (makro-%E-Δ DEĞİL).** S01.14'e taşınamaz. |

> Not: Filtresiz 14'teki fazla 5 kayıt (2010–2019: PMID 19930764 yulaf-beta-glukan, PMID 27653386 dirençli-nişasta-domuz, PMID 27761989 propiyonat-beta-hücre, PMID 31381909 adlay-polisakkarit, PMID 25500202 propiyonat-kolon) tamamı GLP-1RA-dışı + SIKI-UNİMODAL makro-%E-waterfall içermez; tarih-filtresi yokluk-hükmünü YARATMADI. Hiçbir kaydın sayısı VERİ'ye girmedi (başlık-seviyesi eleme).

---

## KÜNYE

- **Başlık:** Dietary supplement considerations during glucagon-like Peptide-1 receptor agonist treatment: A narrative review.
- **Yazarlar / yıl / dergi:** Johnson BVB, Milstead M, Kreider R, Jones R / 2025 / Obesity Pillars 16:100209
- **DOI / PMID:** 10.1016/j.obpill.2025.100209 / PMID 41368199 · PMCID PMC12685510 (açık erişim)
  - Doğrulama: `EXT_ID:41368199` → inPMC Y, OA Y, hasPDF Y, hasSuppl Y, hasData Y; `PMC12685510/fullTextXML` bu turda çekildi (len 187616 bayt, research-article).
- **Tam metne erişildi mi:** evet (Europe PMC fullTextXML: Fig undfig1 + Fig 1 + Fig 2 + Tab tbl1 + metin + `mmc1.docx` referansı; 2026-11-04. NCBI PMC sayfası çapraz-doğrulamalı)
- **Supplement okundu mu:** kısmen — varlığı + kimliği XML'de doğrulandı (`<supplementary-material id="mmc1">` + `<media xlink:href="mmc1.docx">` ×2); metin-içi atıf "For recommended micronutrient supplementation dosing ... see Appendix A" (doz-tablosu, bireysel-dağılım değil). **mmc1.docx hücre-parse yapılmadı (docx-binary) → hücre-düzeyi Fig-borcu açık, sayı uydurulmadı.**
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-196 turu (T303-K5 supplement-av)

## SINIFLANDIRMA

- **D kodu:** D0 — S01.14 makro-dağılım sorusu için (primer bireysel-%E-Δ ölçümü yok; derleme). NOT: kilo/mikro-besin-sonlanımları için bu kod kilo-kanıtı sayılmaz; bu kayıt dağılım-sorusuna kilitli.
- **E kodu:** — (verilemez) · **Gerekçe:** kullanılan doz = yok (primer müdahale yok; derleme, Mar–Ara 2024 literatür taraması: Cochrane/EMBASE/PubMed/SCOPUS + meta-analiz/sistematik-derleme/RKÇ sentezi) ; insanda ölçülen aralık = — ; oran = hesaplanamaz (maruziyet-sonlanım çifti bu kayıtta kurulmadı)
- **İlgili katman(lar):** L1 (enerji alımı — bağlam, ölçülmedi), L4 (GLP-1RA farmakolojisi — bağlam)
- **İlgili hipotez kartı/kartları:** S01.14 Ö1 (bireysel makro-%E Δ heterojenitesi — test EDİLEMEDİ) / Ö4 (sıkı-unimodal-null — grup-düzeyi bile kurulamaz, derleme)
- **Rakip model bağlantısı:** — (mekanizma kaydı değil; model testi yapılamaz)

## TASARIM

- **Model sistemi:** insan literatürü derlemesi (narrative review); obezite/kilo-kaybı/bariatrik/adipozite-komplikasyon popülasyonlarından meta-analiz + sistematik-derleme + RKÇ sentezi; açık-etiket/olgu/korelasyon-dışı çalışmalar dışlanmış (Yöntem)
- **n:** toplam — (primer n yok; bu kayıt bireysel-dağılım-n'si taşımaz) ; grup başına — ; **biyolojik replikat** — / teknik replikat —
- **Süre:** literatür taraması Mar–Ara 2024; derleme-koleksiyon Ara 2025 (Aralık sayısı)
- **Maruziyet / müdahale:** yok (primer müdahale yok; sentezlenen maruziyetler: multivitamin, D-vitamini, omega-3, protein/whey, HMB, kreatin, termojenik, antioksidan, lif, probiyotik — doz-öneri düzeyi, Tab 1/Appendix A)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (derleme)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** yok (S01.14'ün bireysel makro-%E-Δ dağılımı bu derlemenin sonlanımı DEĞİL; K9 kayma yok — baştan planlanmamış)
- **Ölçüm yöntemi:** yok (literatür sentezi; tartılı-ad-lib / FFQ / 24-saat / VAS / CoEQ / waterfall bu derlemede primer-ölçüm DEĞİL)
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok (derleme; registry yok; sonlanım kayması değerlendirilemez)

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):

- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **uygulanamaz (derleme)**
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — **uygulanamaz**
- [ ] Sükroz/nişasta eşlenmiş — **uygulanamaz**
- [ ] Termonötralite belirtilmiş (___ °C) — **uygulanamaz**
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — **uygulanamaz**
- [ ] Barındırma (tekli/çoklu) belirtilmiş — **uygulanamaz**
- [ ] Her iki cinsiyet — **uygulanamaz (primer kohort yok)**

Hücre çalışması ise (§3.4):

- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — **uygulanamaz**
- [ ] Serum tipi/konsantrasyonu ___ — **uygulanamaz**
- [ ] O₂ gerilimi ___ % — **uygulanamaz**
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — **uygulanamaz**
- [ ] Hücre hattı + pasaj no ___ — **uygulanamaz**
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — **uygulanamaz**

## VERİ  ⟵ *sayılar buraya; yorum yok*

> Aşağıdaki 0-sayımları fullTextXML (187616 bayt) `<fig>` / `<table-wrap>` / `<media>` / `<supplementary-material>` etiket-enventeri + metin-içi `waterfall` / `%E` / `macronutrient` dize-taramasından kuruldu. Abstract-sayıları VERİ'ye girmedi (§6.2). Heterojenite-lehte hiçbir bulgu bu tabloya alınmadı (brifing kuralı).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Europe PMC literal sorgu hitCount (filtresiz) | — | 14 | — | — | — | Europe PMC REST JSON `hitCount` 2026-11-04 |
| Europe PMC literal sorgu hitCount (2020–2026 filtreli) | — | 9 | — | — | — | Europe PMC REST JSON `hitCount` 2026-11-04 |
| Taranan / S01.14-ölçütünü karşılayan literal kayıt | 9 tarandı | 0 karşılayan | — | — | — | Yukarıdaki L1–L9 tablosu (başlık-seviyesi) |
| `hasSuppl:Y` olan literal kayıt (2020–2026) | — | 3 (L3 Johnson + L7 Trends + L9 BS50) | — | — | — | Europe PMC `hasSuppl` bayrağı 2026-11-04 |
| `hasSuppl:Y` içinde GLP-1RA-relevant + bireysel-makro-dağılımlı | — | 0 | — | — | — | L3/L7/L9 Fig-konusu (aşağıda) |
| Toplam Fig sayısı (ana-metin, Johnson 2025) | — | 3 | — | — | — | fullTextXML `<fig>`: undfig1 (graphical abstract) + fig1 (stoplight-analoji) + fig2 (checklist) |
| Toplam Tab sayısı (ana-metin, Johnson 2025) | — | 1 (+ Appendix A atfı) | — | — | — | fullTextXML `<table-wrap id="tbl1">` (klinik-kılavuz özeti, ⊕⊕⊕/⊕⊕/⊕ kanıt-dereceli) |
| Supplement dosyası (Johnson 2025) | — | 1 (`mmc1.docx`, Appendix A) | — | — | — | fullTextXML `<supplementary-material id="mmc1">` + `<media xlink:href="mmc1.docx">` ×2 |
| Makro-%E Fig/Tab sayısı (ana-metin: Fig undfig1/1/2 + Tab tbl1) | 0 | 0 | — | — | — | Fig/Tab-enventeri (karb/yağ/protein-%E başlığı YOK) |
| Makro-%E Fig/Tab sayısı (supplement mmc1.docx / Appendix A) | 0 | 0 | — | — | — | Metin-içi atıf "see Appendix A" (mikro-besin doz-tablosu); bireysel-dağılım başlığı YOK (hücre-parse borcu) |
| Bireysel Δ(karbonhidrat %E) dağılımı (SD / range / waterfall / IPD-tablosu) | ölçülmemişlik | ölçülmemişlik | — | — | — | yok (K12f; sayı uydurulmadı) |
| Bireysel waterfall / bireysel-nokta şekli (ana-metin + ek) | yok | yok | — | — | — | fullTextXML dize-taraması: `waterfall` 0, `%E` 0; Fig'lerde bireysel-nokta YOK |
| Süre-tabakalı makro-boyut (erken ≤12 hf vs geç ≥24 hf) | ölçülmemişlik | ölçülmemişlik | — | — | — | yok (K12f) |
| Wanting + intake BİRLİKTE-ölçümü (VAS/CoEQ/Leeds + tartılı-alım) | yok | yok | — | — | — | yok (derleme-sonlanım değil) |

- **Dağılım ölçüsü:** makro için YOK. Tab tbl1 ⊕-dereceleri grup-sentez-notudur (bireysel-SD DEĞİL); Fig 1 stoplight-analojisi yazar-perspektifidir ("not based on established criteria", Fig 1 notu — standart-değil). S01.14 falsifikatörü (SD ≤2 %E-puan + range-dar + waterfall-tekillik) bu kaynakla TEST EDİLEMEZ. **SEM→SD çevirisi uygulanmadı** (çevirilecek bireysel SEM yok; sayı uydurulmadı).
- **Baz değer (baseline) ve mutlak ölçek:** (K8) diyet-makro baz değeri raporlanmadı (derleme); mutlak %E ölçeği kurulamaz. fullTextXML `macronutrient` 1 (jenerik cümle), `%E` 0.
- **Doz–yanıt (K4):** doz seviyesi YOK (primer müdahale yok); Tab 1'deki doz-öneriler (örn. protein 1.2–2.0 g/kg/gün, HMB 3 g/gün, kreatin 5 g/gün) bu kayda sayı olarak TAŞINMADI (brifing-kuralı: lehte-yorum üretmez + S01.14-dışı sonlanım).
- **Zaman seyri:** makro için etki günü/saati YOK (tek-tarama-penceresi Mar–Ara 2024, sonlanım-zamanı değil).
- **Etki büyüklüğü (standardize):** hesaplanamaz (payda yok).
- **Dropout / kayıp veri:** uygulanamaz (primer kohort yok; derleme-akış-diyagramı bu makalede raporlanmadı).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK — makro verisi figürde de yok. Fig 1/Fig 2'den görsel-tahminle sayı çıkarılmadı, dijitleme yapılmadı.
- **Fig-borcu (VA-196 erişim günlüğü):** (1) `PMC12685510/fullTextXML` çekildi (187616 bayt; Fig/Tab/media etiketleri yukarıda). (2) `mmc1.docx` binary-parse yapılmadı — hüküm XML-etiket + Appendix-A-atıf-cümlesine dayanır; docx açıldığında Appendix A'nın satır-satır başlık-tekrarı borçtur. Bu borç sayı-uydurma gerekçesi değildir.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:** Literal 9 vuruşta SIKI-UNİMODAL supplement-düzeyi bireysel-dağılım kanıtı YOKTUR (0/9; filtresiz 0/14). En-güçlü aday (Johnson 2025 — sorgunun supplement-klozuna takılan TEK GLP-1RA-relevant `hasSuppl:Y` kayıt) bile ekinde (mmc1.docx / Appendix A) ve ana-metninde (3 Fig + 1 Tab) bireysel makro-%E Δ SD/range/waterfall/IPD-şekli İÇERMİYOR. Bu, tur-303-K5 için "sıfır kanıt" değil **kayıt-düzeyinde supplement-dağılım-yokluğu**dur (ölçülmemişlik K12f — null DEĞİL): sorgulanan supplement-evreninde test-edilebilir SIKI-UNİMODAL Fig-kanıtı bulunamadı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Bu yokluk heterojeniteyi ÇÜRÜTMEZ — waterfall/SD hiç raporlanmadığı için falsifikatörün yarısı test edilmedi; (ii) Tab tbl1'deki ⊕-dereceli doz-öneriler makro-dağılım-kanıtı DEĞİLDİR (sentez-öneri, bireysel-ölçüm değil); (iii) Fig 1 stoplight-analojisi standart-kriter DEĞİLDİR (yazar-notu) — SIKI-UNİMODAL hüküm kurmaz; (iv) L7/L9'daki `hasSuppl:Y` ekleri makro-dağılım VEKİLİ DEĞİLDİR (Trends-anket-eki / BS50-GI-eki, GLP-1RA-makro-dışı); (v) 16–39 % toplam-alım-azalması gibi özet-cümleler bu kayda TAŞINMADI (abstract-hüküm yasağı + lehte-kural).
- **Nedensellik etiketi (K6):** — (verilemez) · **Gerekçe:** maruziyet-sonlanım çifti bu derlemede primer-düzeyde kurulmadı; makro-dağılım estimandı yok
- **Ters nedensellik kontrolü (K7):** uygulanamaz — ayrıştırıcı veri yok (ölçümün kendisi yok)
- **İnsana çeviri mesafesi:** çeviri gerekmiyor (derleme); mesafe SORUDADIR (bireysel-dağılım hiçbir primer-kohortta bu supplement-evreninde sorulmamış)
- **Adversarial hüküm (ne ölür, ne sağ kalır):** ÖLÜR (bu kayıt doğruysa, supplement-evreninde): "GLP-1RA supplementlerinde SIKI-UNİMODAL bireysel makro-%E-waterfall zaten yayımlandı" beklentisi (0/9 + 0/14). SAĞ KALIR (bu kayıt öldüremez): bireysel-dağılım heterojenitesi (waterfall/SD hiçbir supplementte test edilmedi) + primer-RKÇ eklerindeki olası gelecek-IPD (STEP-1/SURMOUNT-1 T303-P1/P2'de ayrı borçlu). En-güçlü kill-cümlesi: sorgunun yakaladığı tek GLP-1RA-supplementli kaydın eki doz-tablosuyken (Appendix A) dağılım-şekli içermiyorsa, VA-196'nın aradığı SIKI-UNİMODAL supplement-kanıtı bu dizede yoktur; geriye yalnızca primer-ek IPD-waterfall (VA) sorusu kalır.
- **Öz-eleştiri (yeniden-brifing testi):** Bu dosya literal 9'un boş döndüğünü gizlemedi (L1–L9'un tamamı elenme-notuyla listeli); L3'ün mmc1-hücre-borcunu itiraf etti; bireysel-SD yokluğunu kill-sınırlaması olarak yazdı; heterojenite-lehte hiçbir sayıyı (brifing kuralı gereği) bu kayda taşımadı; STEP-1/SURMOUNT-1 primer-eklerini bu kayda İKAME etmedi (K12e). Her şeye katılan ajan testine tabidir.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Yazarlar GLP-1RA-altı beslenme riskleri (mikro-besin açığı, kas-kaybı, GI-yan-etki) için ek-destekli bakım öneriyor (multivitamin/protein/whey/HMB/kreatin/omega-3/lif/probiyotik ekseninde; Tab 1 ⊕-dereceli + Appendix A doz-tablosu). Primer-veri iddiası YOK (sentez-öneri).
- **Veriyle uyumlu mu:** değerlendirilemez (makro-dağılım açısından) · **Fark nerede:** yazarlar bireysel makro-%E-dağılım iddiasında BULUNMUYOR; bu kaydın "yok" hükmü yazar-iddiasıyla ÇELİŞMİYOR (eksiklik, çelişki değil). Yazarların kendi kısıt-cümlesi ("no ... intervention study assessing multivitamin use during GLP-1RA", "large gaps ... future trials needed") yokluk-hükmüyle UYUMLU (alıntı, kanıt değil).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** S01.14 açısından tasarımda primer makro-sonlanım YOK (narrative review; Mar–Ara 2024 tarama; seçim-ölçütleri: meta-analiz/sistematik-derleme/RKÇ öncelikli, açık-etiket/olgu/korelasyon-dışı). mmc1.docx hücre-parse borcu yukarıda açık. L1–L9 başlık-elemesi tek-araştırmacılı (bu tur).
- **İstatistik sorunları:** makro için güç-hesabı YOK, çoklu-karşılaştırma YOK (test yok), bireysel-dağılım (SD/range/waterfall) YOK — S01.14/VA-196 için kritik eksik; %E-dönüşümü YOK.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** yazar-bağlantısı GNC (supplement-üreticisi) + corresponding `Brittany-johnson@gnc-hq.com`; endüstri-bağlantı notu, dağılım-yokluğunu geçersiz kılmaz.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıt için ANLAMSIZ (primer-dağılım yok). İlgili AMA AYRI ekler: STEP-1 supplement (T303-P1, PMID 33567185) + SURMOUNT-1 supplement (T303-P2, PMID 35658024) — molekül-ikamesi yasağı (K12e) gereği bu kayda sayı TAŞINMADI, yalnızca okuma-listesine yazıldı.

### Aleyhte-notu 1 — Bireysel Δ(makro %E) SD/range/waterfall supplementte YOK (Ö1 hüküm kuramaz)

Dağılım-falsifikatörü (SD ≤2 %E-puan + range-dar + waterfall-tekillik) test edilemedi: Johnson-2025 ana-metin (3 Fig + 1 Tab) + ek (mmc1.docx / Appendix A doz-tablosu) bireysel-dağılım tablosu/şekli içermiyor; fullTextXML `waterfall` 0, `%E` 0. Eksik = ölçülmemişlik (K12f), null DEĞİL. Borç: mmc1.docx hücre-tekrarı (açıldığında Appendix-A satır-başlık envanteri).

### Aleyhte-notu 2 — Süre-tabakalı makro-boyut YOK (Ö3 hüküm kuramaz)

Erken (≤12 hf) vs geç (≥24 hf) makro-%E karşılaştırması ana-metin + ekte planlanmamış ve raporlanmamış. Eksik = ölçülmemişlik (K12f). Borç: süre-tabakası ancak ayrı mekanizma-denemelerinde (Blundell 12 hf / Friedrichsen 20 hf / CRAVE — AYRI kohortlar, bu kayda taşınamaz).

### Aleyhte-notu 3 — Wanting + intake BİRLİKTE-ölçümü YOK (ayrışma hükmü kuramaz)

Bu derlemede VAS/CoEQ/Leeds/FPQ + tartılı-makro-alım çifti primer-sonlanım değil. Eksik = ölçülmemişlik. Borç: wanting-intake atfı yapılamaz.

### Aleyhte-notu 4 — Literal-dize özgüllük-sınırlaması (yokluk-hükmü tavanı)

TITLE_ABS dört-kloz dizisi text-mining gürültüsü taşır (kedi/Google-Trends/probiyotik hitleri); 0/9 yokluk-hükmü BU DİZENİN supplement-evrenine kilitlidir, tüm-GLP-1RA-literatürüne genellenemez. Genelleme bu kayıtta KURULMADI.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (dağılım için; Tab-1 doz-önerileri bu tura kilitli — deftere iddia-satırı yazılmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok ("literal supplement-evreninde SIKI-UNİMODAL waterfall yayımlandı" beklentisi ölçülmemişlik-olarak çürütüldü — K12f: yokluk-hükmü, null değil)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (1) STEP-1 supplement-madenciliği T303-P1 (`2026-s01-14-T303-P1-step1-supplement.md` — PMID 33567185, ek-içindekiler + Fig-borcu); (2) SURMOUNT-1 supplement-madenciliği T303-P2 (`2026-s01-14-T303-P2-surmount1-supplement.md` — PMID 35658024, Appendix-403-borcu); (3) Gibbons 2021 oral-sema sıkı-null RKÇ T300-K5 (`2026-s01-14-T300-K5-unimodal-null.md` — grup-null, bireysel-SD-borçlu; bu kayda sayı taşınmadı)
- **Açtığı veri açığı:** S01.14 Ö1/Ö4 bu supplement-evreniyle KAPANAMAZ — bireysel Δ(makro %E) SD/range/waterfall + süre-tabakalı-makro + wanting+intake BİRLİKTE-ölçümü için faz-1/CRAVE/SURMOUNT primer-ek IPD-analizlerine bakılmalı (`veri-aciklari.md` VA-196 satırı; bu kayıt numara almaz — VA mikro-borcuna eklenir: mmc1.docx-hücre-tekrarı + primer-ek-waterfall)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(GLP-1)
         AND TITLE_ABS:(dietary intake OR macronutrient)
         AND TITLE_ABS:(individual OR waterfall OR distribution)
         AND TITLE_ABS:(supplement*)
  &format=json&pageSize=25&resultType=core
# Tarih damgası: 2026-11-04 · hitCount: 14 · Döndürülen: 14/14 tarandı
# 2020-2026 filtreli: hitCount 9 · 9/9 tarandı (L1-L9 yukarıda)
# S01.14-ölçütünü karşılayan literal Fig-düzeyi sıkı-unimodal supplement: 0/9 (0/14)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41368199&format=json&resultType=core
# Johnson BVB et al., Obes Pillars 2025;16:100209 · PMID 41368199 · PMCID PMC12685510
# DOI 10.1016/j.obpill.2025.100209 · hasSuppl Y / hasData Y / inPMC Y / OA Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12685510/fullTextXML
# len 187616 bayt · Fig undfig1 (graphical abstract) + Fig fig1 (stoplight-analoji, yazar-notu: not standardized)
#   + Fig fig2 (checklist) + Tab tbl1 (klinik-kılavuz, ⊕-dereceli) + mmc1.docx (Appendix A doz-tablosu)
# Dize-taraması: waterfall 0 · %E 0 · macronutrient 1 (jenerik) · standard deviation 0
# Fig'lerden sayı okunmadı, dijitleme yapılmadı
# Etkileşim-p / bireysel-SD / waterfall BORÇ — sayı uydurulmadı
```

(End of file — T303-K5 supplement-av adversarial negatif-kanıt; literal 9'da 0 Fig-hükmü + kürate en-güçlü negatif Johnson 2025; bireysel-SD/waterfall borcu açık; heterojenite-lehte bulgu bu kayda yazılmadı.)
