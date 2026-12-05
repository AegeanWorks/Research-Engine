# ÇALIŞMA KAYDI — VA-140 T304 L1+L2 ATIF TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metinden, abstract'tan değil. Sayı UYDURULMADI; tam-metinsizler Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** VA-140 turu T304 — TEK arama-dizesi taraması (L1+L2 birleşik: forward-citation + konu-taraması) — siyanür / hipotalamus-Raman / obezite-adipoz
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tohum: Severi I vd. / 2021 / Int J Mol Sci 2021;22(15):8049
- **DOI / PMID:** Tohum DOI: 10.3390/ijms22158049 / PMID: 34360816 / PMCID: PMC8347199
- **Tam metne erişildi mi:** hayır (bu tarama dosyası için: tohum abstract + Europe PMC core kaydı kullanıldı; adayların figür/tam-metni bu dosyada açılmadı → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-140 T304

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 + L2 birleşik (L1 = forward-citation; L2 = konu-taraması)
- **İlgili hipotez kartı/kartları:** VA-140 (siyanür-Raman-hipotalamus hattı; H-no henüz açılmadı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search` + `/citations`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu ___ değil, aşağıda aynen: (a) tohum-çözümleme hitCount=1; (b) konu-dizesi hitCount=1; (c) forward-citation hitCount=12 ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası); maruziyet süresi yok
- **Maruziyet / müdahale:** TEK arama-dizesi taraması, iki kol:
  - (a) `TITLE_ABS:(cyanide) AND AUTHOR:(Severi)` → PMID çözümleme, sonra `MED/34360816/citations`
  - (b) `TITLE_ABS:(cyanide) AND TITLE_ABS:(hypothalamus OR Raman) AND TITLE_ABS:(obesity OR adipose)` + filtre `PUB_YEAR:[2021 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) Severi-2021 PMID'sini çöz; (2) atıf-listesini çek; (3) konu-dizesi hitCount'unu al; (4) adayları replikasyon / atıf / kritik diye ayrıştır; tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=25`, `format=json`; sıralama Europe PMC varsayılan relevance (manuel rank yok)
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
- [ ] Besiyeni glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrılar (aynen)
| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| (a1) tohum-çözümleme | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(cyanide)%20AND%20AUTHOR:(Severi)&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(cyanide) AND AUTHOR:(Severi)` | 2026-11-04 | yok (yıl filtresi yok) | **1** |
| (a2) forward-citation | `https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34360816/citations?format=json&pageSize=25` | 2026-11-04 | yok | **12** |
| (b) konu-dizesi | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(cyanide)%20AND%20TITLE_ABS:(hypothalamus%20OR%20Raman)%20AND%20TITLE_ABS:(obesity%20OR%20adipose)%20AND%20PUB_YEAR:[2021%20TO%202026]&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(cyanide) AND TITLE_ABS:(hypothalamus OR Raman) AND TITLE_ABS:(obesity OR adipose)` | 2026-11-04 | `PUB_YEAR:[2021 TO 2026]` | **1** |

### V2. Tohum çözümleme (a1 → 1 kayıt)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlaka fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Tohum PMID | — | PMID **34360816** (Severi I vd., Int J Mol Sci 2021;22(15):8049, DOI 10.3390/ijms22158049, PMCID PMC8347199) | — | — | — | Europe PMC core (abstract-düzeyi; Fig-sayısı bu dosyaya YAZILMADI) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış (ITT / per-protocol) — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** tohum abstract'ında geçen "higher band corresponding to the cyanide group" cümlesi Fig/Tab sayısı DEĞİLDİR — Fig-borcu olarak bırakıldı (bkz. Fig-borcu listesi).

### V3. Konu-dizesi (b → 1 kayıt, tohumla aynı)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Konu hitCount | — | **1** kayıt: PMID 34360816 (yukarıdaki tohum) | — | — | — | Europe PMC core |

### V4. Forward-citation listesi (a2 → 12 kayıt; başlık-düzeyi, Fig-sayısı YOK)
| # | PMID | Yıl / dergi | Tip (Europe PMC citationType) | Başlık (aynen) |
|---|---|---|---|---|
| C1 | 42811021 | 2026 / Nat Commun 17(1):10342 | research-article | Single-cell profiling identifies obesity-disrupted brain glucose sensing. |
| C2 | 42663892 | 2026 / Rev Endocr Metab Disord | review | Hypothalamic neurovascular and extracellular matrix remodeling: Cellular niche orchestration of immune-metabolic adaptation to nutritional stress. |
| C3 | 42276060 | 2026 / Stem Cell Reports 21(7):102953 | research-article | Effects of voluntary exercise, diet, and selenium on hypothalamic adult neurogenesis. |
| C4 | 41274595 | 2025 / Prog Neuropsychopharmacol Biol Psychiatry 143:111564 | journal article | Aging increases susceptibility to high-fat diet-induced neurobehavioral and mitochondrial dysfunction in zebrafish. |
| C5 | 40222438 | 2025 / Physiol Behav 296:114917 | review | Tanycytes in the nexus of hypothalamic inflammation, appetite control, and obesity. |
| C6 | 39457000 | 2024 / Int J Mol Sci 25(20):11218 | research-article | High-Fat Diet-Induced Blood-Brain Barrier Dysfunction: Impact on Allodynia and Motor Coordination in Rats. |
| C7 | 39273348 | 2024 / Int J Mol Sci 25(17):9399 | review-article | A Review of Animal Models for Studying Bone Health in Type-2 Diabetes Mellitus (T2DM) and Obesity. |
| C8 | 38989938 | 2025 / Neural Regen Res 20(4):1069-1076 | review-article | Role of metabolic dysfunction and inflammation along the liver-brain axis in animal models with obesity-induced neurodegeneration. |
| C9 | 38342019 | 2024 / Phytomedicine 126:155297 | journal article | Jinkui Shenqi pills ameliorate diabetes by regulating hypothalamic insulin resistance and POMC/AgRP expression and activity. |
| C10 | 35966104 | 2022 / Front Endocrinol (Lausanne) 13:953995 | review | The Properties and Functions of Glial Cell Types of the Hypothalamic Median Eminence. |
| C11 | 35269720 | 2022 / Int J Mol Sci 23(5):2577 | review | Fatty Acids: An Insight into the Pathogenesis of Neurodegenerative Diseases and Therapeutic Potential. |
| C12 | 35203274 | 2022 / Cells 11(4):623 | review | Early Life Stress, Brain Development, and Obesity Risk: Is Oxytocin the Missing Link? |

- **Dağılım ölçüsü:** belirtilmemiş (bu tabloda Fig/Tab sayısı YOK — kural gereği boş bırakıldı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — bu dosyada açılmadı, Fig-borcu)
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü — (Fig-borcu)
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; sayı yok)
- **Dropout / kayıp veri:** — % ; nasıl ele alınmış — (Fig-borcu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (hiçbir adaydan Fig-sayısı alınmadı; aşağıda Fig-borcu listelendi)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (a1) tohum tekildir: `TITLE_ABS:(cyanide) AND AUTHOR:(Severi)` hitCount=1 → PMID 34360816 net çözüldü.
  - (b) konu-dizesi hitCount=1 ve tohumla aynı kayıt → 2021–2026 penceresinde Europe PMC TITLE_ABS düzeyinde siyanür+hipotalamus/Raman+obezite/adipoz kesişimi TEK kayıttan ibarettir (bu dilimde).
  - (a2) forward-citation hitCount=12 (tohum core-kaydındaki `citedByCount:10` ile endpoint `hitCount:12` farklıdır; sayı aynen korunur, yorumda eşitlenmez).
  - Başlık/özet-düzeyinde taramada 12 atıfın HİÇBİRİNİN başlığında `cyanide` veya `Raman` geçmiyor; doğrulanmış 2 özette (C1 snRNA-seq glukoz-algılama; C5 tanisit derlemesi) siyanür-Raman replikasyonu görülmedi.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Atıf sayısı (=12) replikasyon sayısı DEĞİLDİR. Başlıkta "tanycyte / hypothalamic inflammation / HFD" geçmesi siyanür bandının doğrulandığı anlamına GELMEZ.
  - Konu-dizesi hitCount=1 "literatürde başka yok" kanıtı DEĞİLDİR; yalnızca bu TEK dizenin bu veritabanındaki bu tarihteki sonucudur (tam-metinde geçen varyantlar TITLE_ABS'a takılmaz).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; nedensellik adayı üretmez. Tohumdaki HFD→siyanür-band artışı için K6 bu dosyada VERİLMEDİ (Fig-borcu).
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri var mı yok
- **İnsana çeviri mesafesi:** (doz, tür, süre, bağlam farkları — bu dosyada açılmadı; tohum fare CD1 erkek, 6-hafta HFD — çeviri YOK)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - Tohum (PMID 34360816, abstract-düzeyi): "reveal for the first-time hypothalamic cyanide presence following high dietary lipids consumption, which is a novel aspect with potential implications in the field of obesity." (Bu cümle VERİ değildir.)
  - Adaylar C1–C12: bu dosyada yazar-idiası ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı).
- **Veriyle uyumlu mu:** kısmen / hayır değil — **değerlendirilemedi** (Fig-sayısı yok) · **Fark nerede:** Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; tam-metinde "cyanide / cyano / CN band / Raman shift" geçen ama başlık/özete yazılmayan kayıtlar yakalanamaz (duyarlılık tavanı).
  - Forward-citation `/citations` listesi Europe PMC alıntı-grafiğine bağımlıdır; `citedByCount:10` vs `hitCount:12` uyumsuzluğu aynen korunur (hangisinin güncel olduğu bu dosyada çözülmedi).
  - Aday sınıflandırması (aşağıda) başlık + 2 özete dayanır; figür-seviyesi doğrulama YOK → replikasyon hükmü TASLAKTIR.
- **İstatistik sorunları:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — bu dosyada açılmadı; aday Fig-borcu)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** tohum: Marche Polytechnic Univ. + Fondazione Cariverona CINEBA; adaylar çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **bilinmiyor** ; etki büyüklüğü tekrarda — (sayı YOK; 12 atıf içinde başlık-düzeyinde doğrudan siyanür-Raman tekrarı YOK)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Fig-borcu, replikasyon dışlaması için tam-metin şart): C1 (PMID 42811021, PMC13623956 OA — Arc/VMH snRNA-seq; siyanür/Raman geçiyor mu Fig+metin taranacak), C5 (PMID 40222438 — tanisit derlemesi; Severi-2021'i nasıl aktardığı: replikasyon mu atıf mı, hangi Fig'e dayandığı), C3 (PMID 42276060 — hipotalamik nörogenez; ME/Arc Fig var mı), C6 (PMID 39457000 — HFD BBB sıçan; ME Fig var mı).
  - Öncelik-2 (atıf-bağlamı doğrulama): C10 (PMID 35966104 — ME glia derlemesi), C12 (PMID 35203274 — aynı grup öz-atıf; oksitosin hattı, siyanürle bağ kuruyor mu), C4 (PMID 41274595 — zebra balığı mitokondri), C9 (PMID 38342019 — POMC/AgRP).
  - Öncelik-3 (geçiş-atıfı, düşük): C2, C7, C8, C11 (başlık-düzeyinde konu-dışı/geçiş-atıfı görünümü; tam-metin borç listesinde en alt).
  - Tohum Fig-borcu: PMID 34360816 / PMC8347199 OA — Raman Arc-ME kompleksi siyanür bandı HANGİ Fig/Tab'da, n kaç, dağılım-ölçüsü ne (SD/SE?), baz-ölçek ne → Stage-3 figür-doğrulamaya borç (bu dosyaya sayı YAZILMADI).
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — bu dosyada satır no VERİLMEDİ) Siyanür-Raman bandının bağımsız tekrarı başlık-düzeyinde bulunamadı; tam-metin Fig-borcu kapatılmadan VA-140 replikasyon/atıf/kritik ayrışması TASLAK kalır.

### Ek: sınıflandırma özeti (replikasyon / atıf / kritik — Fig-borcu şerhiyle)
- **Replikasyon:** 0 (12 atıf içinde başlık/özet-düzeyinde siyanür-Raman bandını yeniden ölçen YOK; Fig-doğrulaması borç)
- **Atıf (passing / bağlamsal):** 12 (C1–C12 tümü bu dosyada "atıf" sayıldı; C1, C3, C4, C6, C9 birincil araştırma ama siyanür-replikasyonu başlık/özette YOK → bağlamsal/atıf; C2, C5, C7, C8, C10, C11, C12 derleme → atıf)
- **Kritik (doğrudan çürütme / sınır-koyma):** 0 (başlık/özet-düzeyinde siyanürü çürüten/sınırlayan kayıt YOK; Fig-doğrulaması borç)
- **Tam-metinsizler (Fig-borcu):** C1–C12 TÜMÜ + tohum Fig-detayı (yukarıda). Sayı UYDURULMADI.
