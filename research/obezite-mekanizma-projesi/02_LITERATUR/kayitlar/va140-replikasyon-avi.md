# ÇALIŞMA KAYDI — VA-140 T446 bağımsız-replikasyon-avı (Europe PMC + web, 2026-11-06 damgalı)

> TUR-446 (VA-140 turu) bağımsız-replikasyon-avı · Hedef: Severi vd. 2021 Arc-ME Raman 2248 cm⁻¹ "siyanür bandı" bulgusunun bağımsız tekrarı var mı — figür düzeyi · TEK görev-sorgusu + destek-yokluk/karşıt-veri kolları · Şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu ava uygulandı: sayı Europe PMC/PubMed sayaçları + Fig/Tab sayılarıdır, abstract-cümlesi DEĞİL. Aday Fig'i bu dosyada AÇILMADI → kayıt **taslak**, iddia üretmez. Sayı UYDURULMADI; Fig-borcu açık bırakıldı.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer. Abstract'tan hüküm YOK (D4/E3 tavanı).
> Kapsam-dışı dokunulmadı: ledger / Z / sentez YOK; chunk / INDEX / peer / trap YOK.

---

## KÜNYE
- **Başlık:** High-Fat Diet Impairs Mouse Median Eminence: A Study by Transmission and Scanning Electron Microscopy Coupled with Raman Spectroscopy — replikasyon-avı (tohum; birincil çalışma bu dosyada yeniden çıkarılmadı)
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tohum: Severi I, Fosca M, Colleluori G, Marini F, Imperatori L, Senzacqua M, Di Vincenzo A, Barbatelli G, Fiori F, Rau JV, Giordano A / 2021 / Int J Mol Sci 22(15):8049
- **DOI / PMID:** Tohum DOI: 10.3390/ijms22158049 / PMID: 34360816 / PMCID: PMC8347199 (tohum Fig-detayı `2026-va140-T304-P1-severi-2021.md`'de; buraya sayı TAŞINMADI)
- **Tam metne erişildi mi:** hayır (bu av dosyası için: Europe PMC REST core sayaçları + PubMed esearch sayacı kullanıldı; aday Fig/tam-metni bu dosyada açılmadı → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-06 / VA-140 T446 bağımsız-replikasyon-avı

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/av kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacaktı; replikasyon adayı çıkmadı)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L2 (merkezi regülasyon — Arc-ME / hipotalamus / tanisit) + L6 (hücresel enerjetik — siyanür/COX-toksisite spekülasyonu; tohum bağlamı, bu dosyada ölçülmedi)
- **İlgili hipotez kartı/kartları:** VA-140 Ö1 (Raman Fig'inde siyanür-piki) / Ö3 (örneklem-doku + "first time" Fig-desteği) — bu dosya kart AÇMAZ, karta sayı YAZMAZ
- **Rakip model bağlantısı:** yok (bu avda kurulmadı; aday YOK)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search` + `/citations`) + NCBI PubMed esearch (`eutils/esearch.fcgi?db=pubmed`) + web-denemesi (Exa araması 402 ile düştü, aşağıda); insan/hayvan/hücre yok (literatür avı)
- **n:** toplam replikasyon adayı **0** (görev-sorgusu hitCount=0; aşağıda aynen) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün avı (2026-11-06 damgası); maruziyet süresi yok
- **Maruziyet / müdahale:** GÖREV-sorgusu (aynen, T446):
  - `TITLE_ABS:(Raman) AND TITLE_ABS:(cyanide OR cyano) AND TITLE_ABS:(hypothalamus OR tanycyte OR brain)`
  - Destek-kollar (yokluk + aleyhte-veri, aynen): `TITLE_ABS:(Raman AND cyanide)` · `TITLE_ABS:(cyanide) AND TITLE_ABS:(hypothalamus)` · `TITLE_ABS:(Raman) AND TITLE_ABS:(hypothalamus)` · `TITLE_ABS:(tanycyte AND Raman)` · `"2248" AND cyanide` · tam-metin `Raman cyanide hypothalamus` · PubMed `Raman AND cyanide AND (hypothalamus OR tanycyte OR brain)` · tohum forward-citation `MED/34360816/citations`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) görev-sorgusuyla bağımsız Raman-siyanür-hipotalamus replikasyonunu figür düzeyinde ara; (2) replikasyon-YOK-ise yokluğu sayaçlarla açık yaz; (3) aleyhte-veriyi (karşıt/uyumsuz Raman-bulguları + atıf-bağlamı) dolu listele; (4) tam-metinsizleri Fig-borcu bırak, sayı uydurma, abstract'tan hüküm çıkarma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=25` (konu-kollarında 25; geniş-kolda 10), `format=json`; sıralama Europe PMC varsayılan relevance (manuel rank yok); PubMed `retmode=json&retmax=10`; yıl filtresi görev-sorgusunda YOK (görev aynen uygulandı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; av kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (av)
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

### V1. Çağrılar (aynen — arama kaydı)
| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| (G) GÖREV-sorgusu | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Raman)%20AND%20TITLE_ABS:(cyanide%20OR%20cyano)%20AND%20TITLE_ABS:(hypothalamus%20OR%20tanycyte%20OR%20brain)&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(Raman) AND TITLE_ABS:(cyanide OR cyano) AND TITLE_ABS:(hypothalamus OR tanycyte OR brain)` | 2026-11-06 | yok | **0** |
| (D1) Raman+cyanide | `.../search?query=TITLE_ABS:(Raman%20AND%20cyanide)&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(Raman AND cyanide)` | 2026-11-06 | yok | **221** |
| (D2) cyanide+hypothalamus | `.../search?query=TITLE_ABS:(cyanide)%20AND%20TITLE_ABS:(hypothalamus)&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(cyanide) AND TITLE_ABS:(hypothalamus)` | 2026-11-06 | yok | **18** |
| (D3) Raman+hypothalamus | `.../search?query=TITLE_ABS:(Raman)%20AND%20TITLE_ABS:(hypothalamus)&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(Raman) AND TITLE_ABS:(hypothalamus)` | 2026-11-06 | yok | **7** |
| (D4) tanycyte+Raman | `.../search?query=TITLE_ABS:(tanycyte%20AND%20Raman)&format=json&pageSize=25&resultType=core` <br> Sorgu: `TITLE_ABS:(tanycyte AND Raman)` | 2026-11-06 | yok | **0** |
| (D5) 2248+cyanide | `.../search?query=%222248%22%20AND%20cyanide&format=json&pageSize=25&resultType=core` <br> Sorgu: `"2248" AND cyanide` | 2026-11-06 | yok | **230** |
| (D6) geniş tam-metin | `.../search?query=Raman%20cyanide%20hypothalamus&format=json&pageSize=10&resultType=core` <br> Sorgu: `Raman cyanide hypothalamus` (alan-filtresi yok) | 2026-11-06 | yok | **58** |
| (W1) PubMed-web | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Raman+AND+cyanide+AND+(hypothalamus+OR+tanycyte+OR+brain)&retmode=json&retmax=10` | 2026-11-06 | yok | **count=1, idlist=[34360816]** (yalnızca tohum) |
| (W2) web-arama denemesi | Exa `Raman cyanide hypothalamus Severi 2021` | 2026-11-06 | — | **HATA 402** (`Exa free allowance exhausted`, `$10.00/$10.02`) — sonuç ALINAMADI, yerine (W1) PubMed-web kullanıldı |
| (C) forward-citation | `https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34360816/citations?format=json&pageSize=25` | 2026-11-06 | yok | **12** |

### V2. GÖREV-sorgusu (G → 0 kayıt; replikasyon-YOK)
| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bağımsız replikasyon adayı (Raman + siyanür/siyano + hipotalamus/tanisist/beyin, TITLE_ABS) | — | **0 kayıt** (hitCount=0; listelenecek PMID YOK) | — | — | — | Europe PMC core 2026-11-06 (Fig-sayısı YOK — aday YOK) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı; aday YOK)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz; aday YOK)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü yok (aday YOK)
- **Etki büyüklüğü (standardize):** yok (aday YOK)
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz (aday YOK)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (bu kolda Fig/Tab açılmadı çünkü aday çıkmadı; abstract'tan hüküm ÇIKARILMADI)
- **Figür-düzeyi şerh:** Replikasyon hükmü için gereken Fig-kanıtı (ikinci çalışmada 2100–2300 cm⁻¹ silent-zone eğrisi + 2248 ataması + kontrol-karşılaştırması + n/dağılım) bu kolda KONTROL EDİLEMEDİ — aday YOK, edilecek Fig YOK. Tohum Fig-kanıtı bu dosyaya TAŞINMADI (P1'de: Fig 5E ortalama-spektrum + SD bandı, 2248 şiddet-sayısı YOK; Fig 5F VIP>1 listesi metinde YOK — Fig-borcu P1'dedir).

### V3. Forward-citation listesi (C → 12 kayıt; başlık-düzeyi, Fig-sayısı YOK — atıf ≠ replikasyon)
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
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK (C1–C12'den Fig-sayısı alınmadı; başlık-düzeyinde 12 kaydın HİÇBİRİNİN başlığında `cyanide` / `Raman` / `2248` geçmiyor — sayaç-düzeyi gözlem, abstract-hüküm DEĞİL)
- **Figür-düzeyi şerh:** C1–C12'nin Severi-2248 bandını yeniden ölçüp ölçmediği bu dosyada Fig-seviyesinde DOĞRULANMADI (tam-metin açılmadı). Başlık-tarama replikasyon-kanıtı DEĞİLDİR; yalnızca "başlık-düzeyinde doğrudan Raman-siyanür tekrarı YOK" sayaç-gözlemidir.

### V4. Aleyhte-veri / uyumsuz-veri kolları (dolu — Fig-borcu şerhiyle, abstract-hüküm YOK)
| Kol | Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|---|
| (D3) Raman+hipotalamus → 7 kayıt | Hipotalamik Raman'da siyanür/2248 bildiren | — | **0 kayıt** (7 kaydın başlık/özet-düzeyinde siyanür/2248 geçmiyor; Fig-sayısı bu dosyaya YAZILMADI) | — | — | — | Europe PMC core (PMID 42366519, 37738762, PPR593876, 33768569, 29713165, 23231908, 4197495 — Fig-borcu) |
| (D2) cyanide+hipotalamus → 18 kayıt | Hipotalamik siyanür-Raman kesişimi | — | **0 Raman-replikasyonu** (18 kayıt kemoreseptör/KCN-mikroenjeksiyon/nörotransmitter ekseni; örn. 37888721, 28987939, 20929056, 7974498, 9369328; Raman-2248 Fig'i başlık/özette YOK) | — | — | — | Europe PMC core (Fig-sayısı YOK — Fig-borcu) |
| (D1) Raman+cyanide → 221 kayıt | Beyin/hipotalamus dışı Raman-siyanür | — | İlk-15'te beyin/hipotalamus replikasyonu YOK (baijiu-SERS 42576774, derin-deniz-SERS 42600033, su/içki-Raman 39775388, Prusya-mavisi/koordinasyon-polimeri 41906454/42752798/40215527, Titan-HCN 40699932/41811966 — tümü analitik-kimya/astro-kimya; Fig-sayısı YAZILMADI) | — | — | — | Europe PMC core (Fig-borcu) |
| (D4) tanycyte+Raman → 0 kayıt | Tanisit-Raman kesişimi | — | **0 kayıt** (hitCount=0) | — | — | — | Europe PMC core (Fig-sayısı YOK — aday YOK) |
| (D5) 2248+cyanide → 230 kayıt | 2248-siyanür kesişimi | — | İlk-15'te beyin-Raman replikasyonu YOK (oksalil-disiyanid 41716010, tardigrad-KCN 40685386, ASIC1a-siyanür 40305197, Bennu-nükleobaz 41927914 — Fig-sayısı YAZILMADI) | — | — | — | Europe PMC core (Fig-borcu) |
| (D6) geniş tam-metin → 58 kayıt | `Raman cyanide hypothalamus` (alansız) | — | İlk-10'da tohum-dışı replikasyon YOK (1. sıra tohum 34360816; 2–10 AgRP/Nogo 40334659, mikroglia-spike 34599743, ter-cihazı 38133495, DGAT1-mikroglia 41546868 — Fig-sayısı YAZILMADI) | — | — | — | Europe PMC core (Fig-borcu) |
| (W1) PubMed-web → count=1 | PubMed `Raman AND cyanide AND (hypothalamus OR tanycyte OR brain)` | — | **1 kayıt: yalnızca tohum 34360816** (çeviri: `cyanide→cyanides[MeSH]` + `tanycyte→ependymoglial cells` genişletmeli; yine TEK isabet) | — | — | — | PubMed esearch JSON 2026-11-06 (Fig-sayısı YOK) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımları; Fig-dağılımı bu dosyada açılmadı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — bu dosyada açılmadı, Fig-borcu)
- **Doz–yanıt (K4):** kaç doz seviyesi — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** etki kaçıncı günde/saatte görüldü — (Fig-borcu)
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; sayı yok)
- **Dropout / kayıp veri:** — % ; nasıl ele alınmış — (Fig-borcu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** (i) D3-7'deki hipotalamik-Raman kayıtlarının silent-zone (2100–2300 cm⁻¹) eğrileri bu dosyada AÇILMADI — Ge 2023 (PMID 37738762) özette 300–1700 + 2800–3000 cm⁻¹ raporluyor, 2100–2800 sessiz-bölge Fig'i borç; Kandavelkumar 2026 (PMID 42366519) talamus/hipotalamus 21–22 pik + 6 ortak metabolit (doymamış-YA, lipid, trigliserid, protein/amid-III, triptofan, treonin) listeliyor, siyanür/2248 özette YOK — Fig-borcu; (ii) D2-18'in KCN-dozları/hipotalamik-HCN ölçümleri bu dosyaya SAYI OLARAK TAŞINMADI (abstract-hüküm yasağı); (iii) hiçbir adaydan pik-şiddeti/ort±SD/p/CI taşınmadı — Sayı UYDURULMADI.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (G) görev-sorgusu 2026-11-06 damgasıyla Europe PMC TITLE_ABS düzeyinde **0 kayıttır** — `Raman + (cyanide OR cyano) + (hypothalamus OR tanycyte OR brain)` kesişiminde bağımsız replikasyon adayı bu dizeyle bulunamadı.
  - (W1) PubMed-web aynı eksende **count=1, yalnızca tohum (34360816)** döndü — MeSH-genişletmeli (`tanycyte→ependymoglial`) aramada bile ikinci kayıt YOK.
  - (C) tohum forward-citation **12 kayıt**tır; başlık-düzeyinde 12'sinin HİÇBİRİNDE `cyanide`/`Raman`/`2248` geçmiyor — başlık-tarama replikasyon-kanıtı değildir, yalnızca sayaç-gözlemdir.
  - (D4) `tanycyte AND Raman` TITLE_ABS **0**; (D3) `Raman AND hypothalamus` 7 kayıtta özet-düzeyinde siyanür/2248 YOK; (D2) 18 siyanür-hipotalamus kaydı kemoreseptör/KCN eksenindedir, Raman-2248 Fig'i özette YOK; (D1/D5) 221/230'luk Raman-siyanür ve 2248-siyanür havuzlarının ilk-15'i analitik-kimya ağırlıklıdır, beyin-Raman replikasyonu ilk-15'te YOK; (D6) alansız 58'lik havuzun ilk-10'unda tohum-dışı replikasyon YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=0 / count=1 "literatürde replikasyon YOKTUR" kanıtı DEĞİLDİR; yalnızca bu sorguların bu veritabanlarındaki bu tarihteki TITLE_ABS/All-Fields-düzeyi sonucudur. Tam-metinde `2248 / CN band / thiocyanate / nitrile / fixation artefact` diliyle yazan kayıtlar TITLE_ABS'a takılmaz (duyarlılık tavanı — T304-K5'te de kayıtlı).
  - Sıfır-sonuç tohum P1'deki 2248 Fig-bulgusunu güçlendirmez ya da zayıflatmaz (Fig-borcu P1'de duruyor; 2248 şiddet-sayısı/p/VIP-listesi hâlâ borç).
  - Atıf-sayısı (=12) replikasyon-sayısı DEĞİLDİR. Başlıkta "tanycyte / hypothalamic inflammation / HFD" geçmesi 2248 bandının doğrulandığı anlamına GELMEZ.
  - D3/D2/D1/D5/D6'daki "özette siyanür YOK" gözlemi Fig-düzeyinde uyumsuzluk-kanıtı DEĞİLDİR (Fig'ler açılmadı; abstract-hüküm yasak — D4/E3 tavanı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya av kaydıdır; nedensellik adayı üretmez. Tohumdaki HFD→2248-şiddeti ilişkisi için K6 bu dosyada VERİLMEDİ (Fig-borcu P1'dedir).
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil ; ayrıştırıcı veri var mı yok (aday YOK)
- **İnsana çeviri mesafesi:** bu dosyada açılmadı (aday YOK; tohum fare CD1 erkek, 6/7-hf HFD — çeviri YOK)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - Tohum (PMID 34360816, P1'de kayıtlı; buraya TAŞINMADI): "reveal for the first-time hypothalamic cyanide presence following high dietary lipids consumption" (Bu cümle VERİ değildir; lehte/aleyhte başlığa devşirme YOK).
  - Adaylar (G/D1–D6/C/W1): bu dosyada yazar-iddiası ÇIKARILMADI (tam-metin okunmadı; abstract'tan iddia taşınmadı — D4/E3 tavanı).
  - (W2) web-arama: sonuç ALINAMADI (402) — iddia YOK.
- **Veriyle uyumlu mu:** değerlendirilemedi (Fig-sayısı yok; aday YOK) · **Fark nerede:** Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu av TITLE_ABS-ağırlıklıdır (G/D1–D4 görev+TİTLE_ABS; D6 alansız ama ilk-10 taramalı); tam-metinde geçen varyantlar (`cyano`, `CN band`, `thiocyanate`, `nitrile`, `2248 cm⁻¹`, `silent region`, `fixation artefact`) başlık/özete yazılmadıkça yakalanamaz (duyarlılık tavanı — sıfırın başlıca açıklaması budur).
  - (G) üçlü TITLE_ABS kesişimi dardır; tohumun kendisi bile başlığında `Raman`/`cyanide` geçmediği için dar dizelere takılmaz — sıfır, tohumun yokluğu anlamına GELMEZ (PubMed W1'de tohum All-Fields ile yakalandı).
  - Aday Fig'leri AÇILMADI → lehte/aleyhte Fig-hükmü TASLAKTIR (hüküm YOKTUR); D3'teki Ge-2023/Kandavelkumar-2026 silent-zone Fig'leri özellikle borçtur.
  - (W2) Exa web-arama 2026-11-06'da 402 ile düştü (`free allowance exhausted`); web-ayağı PubMed esearch (W1) ile ikame edildi — genel-web kapsamı eksiktir.
- **İstatistik sorunları:** uygulanamaz (aday YOK; Fig/Tab sayısı YOK; çoklu karşılaştırma / n<5 analizi bu dosyada açılmadı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** aday YOK; çıkarılmadı (tohum fonu P1'dedir, buraya taşınmadı)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **bu sorgularla bulunan YOK** (G=0, W1=yalnızca-tohum, C-başlıklarında Raman-siyanür YOK; Fig-doğrulaması borç) ; etki büyüklüğü tekrarda — (sayı YOK)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (YAZILMADI; av dosyası iddia yazmaz; lehte cephede bulgu YOK)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI; aleyhte Fig-hükmü YOK — D4/E3 tavanı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Fig-borcu, replikasyon dışlaması/doğrulaması için tam-metin şart): Ge M vd. 2023 (PMID 37738762 — sıçan hipotalamus+hipokampus Raman, 300–1700 + 2800–3000; silent-zone Fig'i var mı, 2100–2300 raporlanmış mı), Kandavelkumar V vd. 2026 (PMID 42366519 / PMC13383274 OA — talamus/hipotalamus Raman 21–22 pik; 2248/siyanür Fig'de var mı), Ramser K vd. 2012 (PMID 23231908 — MPN rezonans-Raman hemoprotein; silent-zone zemini), Banerjee S vd. 2021 (PMID 33768569 — hipotalamus dahil 5 bölge Raman + HPLC-karnozin; 2100–2300 bandı).
  - Öncelik-2 (atıf-bağlamı doğrulama): C1 (PMID 42811021 — Arc/VMH snRNA-seq; siyanür/Raman geçiyor mu Fig+metin taranacak), C5 (PMID 40222438 — tanisit derlemesi; Severi-2021'i nasıl aktardığı: replikasyon mu atıf mı), C10 (PMID 35966104 — ME glia derlemesi), C12 (PMID 35203274 — aynı-grup öz-atıf).
  - Öncelik-3 (yöntem-karşıtı, Fig-borcu): Long L vd. JACS 2018 (PMID 29337546 — mitokondri-HCN floresan probu, ortogonal-yöntem adayı; P1'den devir, bu dosyada açılmadı), Hérault P vd. Sci Rep 2018 (PMID 29426935 — 2248-atamasının dayanağı sorgum-dhurrin; bitki→beyin taşınabilirliği).
  - Tohum Fig-borcu devri (bu dosyada AÇILMADI, P1'de duruyor): `2026-va140-T304-P1-severi-2021.md` (2248 Fig 5E + VIP Fig 5F + Supp S1A,B + süre-borcu 6/7 hf + 5 aleyhte-notu).
- **Açtığı veri açığı:** Siyanür-Raman bandının bağımsız tekrarı görev-sorgusuyla (G=0) ve PubMed-web ile (W1=yalnızca-tohum) bulunamadı; tam-metin Fig-borcu (P1 + yukarıdaki Öncelik-1/2) kapatılmadan VA-140 replikasyon/kritik ayrışması TASLAK kalır. Sonraki tur tam-metinde `2248 / CN / thiocyanate / nitrile / silent region / fixation` varyantlarını taramalıdır.

### Ek: sınıflandırma özeti (replikasyon / atıf / kritik — Fig-borcu şerhiyle)
- **Replikasyon (G):** 0 (görev-dizesiyle bulunan bağımsız siyanür-Raman tekrarı YOK; Fig-doğrulaması borç — borç kapatılacak aday YOK)
- **Atıf (passing / bağlamsal):** 12 (C1–C12 bu dosyada "atıf" sayıldı; başlık-düzeyinde siyanür-Raman replikasyonu YOK → bağlamsal/atıf; Fig-doğrulaması borç)
- **Kritik (doğrudan çürütme / sınır-koyma / başarısız-tekrar):** 0 (bu dizelerle bulunan kritik YOK; D2/D3'teki uyumsuz-görünümlü kayıtlar Fig-açılmadan kritik SAYILMADI — D4/E3 tavanı)
- **Tam-metinsizler (Fig-borcu):** G-aday YOK + C1–C12 TÜMÜ + D1-ilk15/D2-18/D3-7/D5-ilk15/D6-ilk10 (yukarıda). Sayı UYDURULMADI.
- **Dokunulmayanlar:** ledger / Z / sentez YAZILMADI; chunk / INDEX / peer / trap AÇILMADI.

(End of file — T446 bağımsız-replikasyon-avı; Europe PMC REST + PubMed esearch 2026-11-06; G hitCount=0 + W1 count=1 (yalnızca-tohum) + C hitCount=12; Exa-web 402; tam-metinsiz Fig-borcu; sayı uydurulmadı; abstract-hüküm YOK.)
