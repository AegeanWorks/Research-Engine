# ÇALIŞMA KAYDI — Ebert 2024: neonatal germ-free dönem uzatması + HFD'de adiposite-null (kolonizasyon-tam) ama glukoz-intoleransı-VAR

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T456 VA-166 K5 ALEHTE):** Tek görev — aşağıdaki TEK aleyhte arama dizesi çalıştırıldı, EN İYİ 1 aleyhte birincil kaynak figür+supplement düzeyinde okundu, bu kayıt yazıldı. Lehte arama YOK.
> **Aleyhte arama dizesi (2015–2026):** `germ-free obesity null OR microbiota causality challenged (colonization OR humanized OR diet-confounded)` — yürütüldü (NCBI E-utilities esearch `germ-free+obesity+microbiota+colonization`, count=81, 2026-11-06; esummary ilk-20 tarandı; en-net adiposite-null: PMID 39360185 seçildi; ikinci aday Schoeler 2024 PMID 38258357 humanized-diyet-karıştırıcı bağlamı — bu kayda sayı taşınmadı).
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab/Supplement sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Fig 1–4 + Fig S1A–C + Fig S2A–C + Fig S3 + Tablo S1-atıflı Results-metin, PMC11446614 tam-metin; abstracttan sayı alınmadı).
> **Dürüstlük notu:** Bu turun doğrudan Fig-kanıtı Ebert 2024 J Obes'tir (açık erişim, germ-free→gecikmiş-kolonizasyon + 17-hf HFD, adiposite-null + kolonizasyon-tamam + glukoz-bozukluğu-pozitif-kontrol aynı makalede). Trap/chunk/peer/ledger/Z/sentez/iddia-defterine yazılmadı — çıktı yalnızca bu dosyadır.

---

## ARAMA KÜNYESİ (T456 VA-166 K5-gf-null, 2026-11-06)

- **Kapsam:** NCBI PubMed E-utilities (`esearch` + `esummary`) + PMC tam-metin, 2015–2026 filtresi dizeyle uygulandı
- **S_K5 (aleyhte-tek-dize):** `germ-free obesity null OR microbiota causality challenged (colonization OR humanized OR diet-confounded)` → PubMed `esearch` çevirisi `germ-free AND obesity AND microbiota AND colonization`, **count=81** (2026-11-06, `retmax=20`); ilk-20 `esummary` başlık-taraması
  - Tekrar-üretim: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=germ-free+obesity+microbiota+colonization&retmax=20&retmode=json`
  - Seçim gerekçesi: ilk-20'de başlığında `but Not Adiposity` geçen TEK primer deneysel-null PMID 39360185 (Ebert 2024); diğerleri lehte/mekanizma/ilişkisiz (örn. Cesarean-Microbiome, defined-microbiota, FMT-adiposite, Akkermansia-RKÇ) — bu kayıt yalnızca 39360185'ten sayı taşır
- **S_K5-D (künye-doğrulama):** PMID 39360185 → Ebert MBB, J Obes 2024;5846674, DOI 10.1155/2024/5846674, PMCID PMC11446614, `isOpenAccess=Y`
- **Tam-metin erişimi:** `https://pmc.ncbi.nlm.nih.gov/articles/PMC11446614/` OKUNDU (bu tur: Abstract + §1–5 + Fig 1–4 + Methods-istatistik + Results-metin + Supplement-atıfları; sayılar Results-metin + Fig'lerden, abstracttan sayı YOK)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır

---

## KÜNYE
- **Başlık:** Delayed Gut Colonization Changes Future Insulin Resistance and Hepatic Gene Expression but Not Adiposity in Obese Mice
- **Yazarlar / yıl / dergi:** Ebert MBB, Mentzel CMJ, Brunse A, Krych L, Hansen CHF / 2024 / J Obes 2024:5846674
- **DOI / PMID:** 10.1155/2024/5846674 / 39360185 (PMCID PMC11446614; E-utilities ile doğrulandı 2026-11-06)
- **Tam metne erişildi mi:** evet (PMC11446614 tam-metin; Methods + Results + Fig 1–4 + tartışma okundu; sayı alıntısı abstracttan değil)
- **Supplement okundu mu:** evet (Fig S1A mutlak-kilo + S1B–C PCoA Bray-Curtis/Jaccard + Fig S2A–C enrichment/PaGenBase/hastalık + Fig S3 karaciğer-sitokinleri + Tablo S1 DESeq2-çıktısı — ana-metin §3.4–3.5 atıflarıyla; GEO GSE249397 + BioProject PRJNA1048180 erişim-notu görüldü; ayrı ZIP açılmadı, sayı Results-metin + Fig-atıflarından)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T456 VA-166 K5-gf-null (aleyhte-tek-kayıt)

## SINIFLANDIRMA
- **D kodu:** D1 (in vivo hayvan-deneyi; germ-free→gecikmiş-kolonizasyon + HFD-DIO; erkek Swiss Webster fare)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = doz-değil (varlık/yokluk-zamanlaması: GF 0–1hf vs 0–3hf vs yaşam-boyu-SPF + 10–27hf %60-HFD); insanda ölçülen aralık = yok (kolonizasyon-zamanlaması doz-ölçeğine çevrilemez) ; oran = hesaplanamaz → tavan E3
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: kilo/eWAT/besin-tüketimi/yem-etkinliği/leptin/HbA1c/OGTT/insülin/diyabet-insidansı/karaciğer-steatozu) + L7 (mikrobiyota: 16S-V3V4 + nanopore near-full-16S, alfa/beta-diversite, PCoA + karaciğer RNA-seq 31031-gen)
- **İlgili hipotez kartı/kartları:** VA-166 (erken-yaşam mikrobiyota-zaman-kapısı adayı; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-MB (test edilen: erken-kolonizörler → geç-HFD-adiposite-programlaması / mikrobiyota yağ-depolama-sürücüsü) + M-EBM (alternatif: diyet-enerjisi/beslenme verimi açıklaması — Fig 1c–d NS)

## TASARIM
- **Model sistemi:** hayvan; erkek Swiss Webster fare (Taconic Germantown), germ-free izolatör (HEPA, 110 Pa, 23 °C, Altromin 1314 + steril-su) → bariyer-SPF tesise transfer; en-az 3 rastgele-batından erkek-yavrular; sütten-kesim-sonrası 2–3/kafes açık-kafes, araştırmacıya-kör; 22±2 °C, %45–55 nem, 15–20 hava-değişimi/saat, 12/12 aydınlık/karanlık; insan popülasyonu YOK
- **n:** toplam 35 (SPF 10 / 1W 14 / 3W 11 başlangıç); OGTT-nondiyabetik SPF 8 / 1W 9 / 3W 9; ötanazi-nondiyabetik aynı; mikrobiyota-10hf SPF 9 / 1W 12 / 3W 10; karaciğer-RNA-seq ayrı-kol (chow, 7hf) SPF 5 / 3W 5 ; **biyolojik replikat** fare / teknik replikat yok (16S + RNA-seq)
- **Süre:** doğum→1hf (1W-kolonizasyon) veya →3hf/sütten-kesim (3W-kolonizasyon, kirli-yatak + SPF-ko-barınma ile konvansiyonelleştirme); 10hf'ye kadar üreme-diyeti; 10–27hf HFD 17 hafta (tartım 14hf'ye kadar 2-haftada-bir)
- **Maruziyet / müdahale:** gecikmiş-kolonizasyon (1hf veya 3hf'ye kadar germ-free) + geç-HFD-challenge (Research Diets, 5,21 kcal/g; %60 yağ / %20 karbonhidrat / %20 protein); kontrol-kolonizasyon yaşam-boyu-SPF
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** SPF-kontrol (yaşam-boyu-kolonize, aynı diyet-sırası); diyet-kontrolü reçete-değil (aynı HFD ad-libitum; kafes-başına tartım 2×/hafta); çözücü-kontrolü yok (hayvan-deneyi)
- **Randomizasyon:** var (güç-hesabı %80, min 10/grup; nihai sayı batındaki-erkek-sayısına bağlı; kafes-ataması kör) · **Körleme:** katılımcı — / uygulayıcı kör (kafes) / analiz kör (histoloji + steatoz-Fiji + PCoA)
- **Birincil sonlanım (önceden belirlenmiş):** kilo + glukoz-toleransı (güç-hesabı bu ikisine göre; registry-kayıt yok)
- **Ölçüm yöntemi:** tartı + kafes-başına yem-tüketimi/yem-etkinliği + ötanazide epididimal-WAT tartımı + OGTT (6-saat-açlık, 75 mg glukoz-monohidrat 500 mg/mL oral-gavaj, 0/15/30/60/90/120-dk glukometre) + HbA1c (DCA Vantage, açlık-dışı) + açlık-glukozu/insülin/leptin + serum-19-pleks sitokin/kemokin (MSD QuickPlex) + karaciğer-sitokin (MSD V-PLEX + Bradford-normalizasyon) + H&E-steatoz (Leica 2,5× + Fiji ROI, kör) + 16S-V3V4-PCR + nanopore near-full-16S GridIONx5 + Qiime2-v2018.11 (13000-read rarefaksiyon, Bray-Curtis/Jaccard-PERMANOVA) + karaciğer-RNA-seq (RNeasy-Lipid, RIN>7, Novogene Illumina, DESeq2, Metascape-enrichment)
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok (hayvan-deneyi; lisans 2017-15-0201-01262, EU-2010/63 + Danimarka-474); birincil-sonlanım kayması değerlendirilemez; diyabet-tanımı önceden (HbA1c>%6,5 → ötanazi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [x] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **evet-kısmi: HFD sentetik-Research-Diets (%60-kcal) + üreme-dönemi aynı-Altromin-1314; SPF/1W/3W arası eşleştirilmiş**
- [x] Yağ kaynağı/kompozisyonu belirtilmiş — **kısmi: %60-kcal + 5,21-kcal/g + Research-Diets; yağ-asidi-kaynağı ayrıntısı yok**
- [ ] Sükroz/nişasta eşlenmiş — **belirtilmemiş (%20-karbonhidrat toplam)**
- [ ] Termonötralite belirtilmiş (___ °C) — **hayır: 22±2 °C (izolatör 23 °C); termonötr-değil**
- [x] Işık döngüsü / besleme zamanı belirtilmiş — **evet: 12/12, ad-libitum**
- [x] Barındırma (tekli/çoklu) belirtilmiş — **evet: sütten-kesim-sonrası 2–3/kafes**
- [ ] Her iki cinsiyet — **hayır: yalnızca erkek (dişiye genellenemez)**

Hücre çalışması ise (§3.4): uygulanamaz (hayvan-deneyi)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı PMC11446614 Results-metin + Fig 1–4 + Fig S1–S3 + Tablo S1-atıflı-metin; abstracttan sayı YOK*

**Pencere + doz birimi + endikasyon notu:** pencere = doğum→1hf/3hf GF + 10→27hf HFD (17hf-challenge; tartım-analizi ilk-14hf); doz birimi = GF-süresi (0hf-SPF / 1hf / 3hf) — gram-doz YOK; endikasyon işleme = erkek-Swiss-Webster + ≥3-batın/grup; antibiyotik işleme = yok (antibiyotiksiz-GF-modeli); diyet işleme = aynı-HFD ad-libitum (kafes-tartımlı).

| Sonlanım | Kontrol (yaşam-boyu-SPF) | Müdahale (gecikmiş-kolonizasyon 1W / 3W) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Mutlak-vücut-ağırlığı HFD-boyunca (14hf-tartım) | SPF eğrisi (n=10 başlangıç) | 1W (n=14) / 3W (n=11) eğrileri üst-üste | fark-YOK (NS) | — | NS (repeated-measures-ANOVA; diyabet-kilo-kaybı-noktalar hariç) | Fig S1A + §3.1 |
| Rölatif-kilo-kazanımı (bazala-göre, 14hf-HFD) | SPF referans | 1W + 3W bazala-göre daha-fazla-kazanım (sütten-kesimde GF-daha-hafif → yetişkin-kilosuna-yetişme) | — | — | — | Fig 1b + §3.1 |
| Epididimal-WAT ağırlığı (17hf-HFD-sonu ötanazi) | SPF (nondiyabetik) | 1W / 3W benzer | fark-YOK (NS) | — | NS (one-way-ANOVA-Dunnett) | Fig 1e + §3.1 |
| Haftalık-yem-tüketimi (kafes-başına, ilk-14hf-HFD) | SPF (5–6 kafes/grup) | 1W / 3W benzer | fark-YOK (NS) | — | NS | Fig 1c + §3.1 |
| Yem-etkinliği (toplam-tüketim/toplam-kazanım, kafes) | SPF | 1W / 3W benzer | fark-YOK (NS) | — | NS | Fig 1d + §3.1 |
| HbA1c nondiyabetikte (17hf-sonu, açlık-dışı) | SPF | 1W / 3W aynı | fark-YOK (NS) | — | NS | Fig 2b + §3.2 |
| Diyabet-insidansı (15–17hf-HFD, HbA1c>%6,5) | SPF 2/10 | 1W 5/14 / 3W 2/11 | — | — | NS (ki-kare) | Fig 2c + §2.3/§3.2 |
| Açlık-glukozu (ötanazi, 6-saat-açlık) | SPF (nondiyabetik 8) | 1W (9) / 3W (9) benzer-eğilim (insülin-direnç-yönlü) | — | — | NS-eğilim (insülin-üretim-değil) | Fig 2d + §3.2 |
| Açlık-insülini (ötanazi) | SPF | 1W / 3W benzer-eğilim | — | — | NS-eğilim | Fig 2e + §3.2 |
| Leptin nondiyabetikte (ötanazi) | SPF | 1W / 3W fark-YOK (eWAT-ile-uyumlu) | fark-YOK (NS) | — | NS | Fig 2f + §3.2 |
| ★ **OGTT-pik-yükselmesi (15hf-HFD, bazala-göre rölatif, 75-mg sabit-doz)** | **SPF referans (n=8)** | **1W +56% / 3W +66% daha-yüksek-pik (n=9/9)** | — | **+%56 / +%66** | **p<0,05 / p<0,01 (pozitif-kontrol: assay-duyarlı)** | **Fig 2a + Abstract/§3.2** |
| Serum IL-10 (ötanazi nondiyabetik) | SPF | 1W −%45 (3W NS) | −%45 (1W) | −%45 | p<0,05 (1W) | Fig 3b + §3.3 |
| Serum IL-17 (ötanazi) | SPF | 1W + 3W düşük | — | — | anlamlı-düşük (her-iki-grup) | Fig 3a + §3.3 |
| Serum diğer-18-analit (IFN-γ/IL-1β/IL-2/IL-4/IL-5/IL-6/IL-9/IL-12p70/IL-15/TNF-α/IL-17A-F/IL-30/IL-33/CXCL-1/CXCL-2/CXCL-10/CCL-2/CCL3) | SPF | 1W / 3W yukarı-regülasyon YOK | — | — | NS | Fig 3c–j + §3.3 |
| Fekal-mikrobiyota-10hf (HFD-öncesi, 13000-read) PCoA | SPF (n=9) kümesi | 1W (n=12) + 3W (n=10) aynı-kümede (tam-kolonize) | — | — | PERMANOVA-fark-YOK (Jaccard + Bray-Curtis) | Fig S1B–C + §3.4 |
| Karaciğer-RNA-seq-7hf-chow (SPF vs 3W, n=5/5) PCA | SPF kümesi | 3W ayrı-küme | 728 DEG (adj-p<0,05 + FC±1,5; 407-yukarı/321-aşağı; Methods-metin 738 yazar; 31031-eksprese-gen) | — | adj-p<0,05 | Fig 4a–b + Tablo S1 + §3.5 |
| 22-çekirdek insülin/glukoz-geni (≥2-yolak) | SPF referans | yukarı: Nr1d1/Sucnr1/Trib3; aşağı: Ceacam2/Sort1 (log2FC-bar + adj-p) | — | — | adj-p<0,05 | Fig 4c + §3.5 |
| Karaciğer-steatoz-alanı (10hf-HFD, H&E-kör-Fiji) | SPF (n=8) | 1W (n=10) / 3W (n=9) benzer; inflamasyon/fibrozis YOK | fark-YOK (NS) | — | NS | Fig 4d–f + §3.5 |
| Karaciğer-sitokinleri (10hf-HFD, Bradford-normalize) | SPF | 1W / 3W benzer; istisna 3W-IL-6-düşük | — | — | NS (IL-6 p<0,05-düşük hariç; IL-10 tespit-altı) | Fig S3 + §3.5 |

- **Dağılım ölçüsü:** Fig 1b + S1A SD (hata-bar SD) / Fig 1c SD; Fig 1d–e + Fig 2–4 + S3 ort ± SEM (yazar-beyanlı); OGTT-pik %56/%66 Abstract-metin; CI bu makalede raporlanmadı (ANOVA/Dunnett-p) ← *SEM→SD çevirisi gerekmedi/yapılmadı*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) sütten-kesimde GF-daha-hafif (Fig 1b-rölatif-farkın nedeni); analitik-pencere mutlak-kilo Fig S1A-NS + eWAT Fig 1e-NS + leptin Fig 2f-NS üçlüsü; bazal-OGTT Fig 2a-rölatif (%-ölçek); HbA1c-eşik %6,5 (§2.3)
- **Doz–yanıt (K4):** GF-süresi 3-seviye (0/1hf/3hf): adiposite-sıfır-gradyan (S1A-NS + 1e-NS + 1c-NS + 1d-NS + 2f-NS); glukoz-toleransı monoton-kötüleşme (SPF<1W<3W, Fig 2a) — adiposite-doz-etki-YOK / glukoz-doz-etki-VAR ayrışması
- **Zaman seyri:** kolonizasyon 1hf/3hf'de tamamlandı (10hf-PCoA-tam, S1B–C); HFD 10→27hf; OGTT-bozukluğu 15hf'de, adiposite-null 14–17hf'de eşzamanlı (etki-ayrışması aynı-pencerede)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar vermedi; bu kayıt üretmedi); yön-büyüklük: eWAT/leptin/HbA1c/diyabet klinik-sıfır (NS); OGTT-pik +%56/+%66 (p<0,05/0,01) assay-duyarlılığını kanıtlar
- **Dropout / kayıp veri:** 9 fare diyabet-nedeniyle 15hf-sonrası analiz-dışı (SPF-2 + 1W-5 + 3W-2) + kilo-kaybı-noktalar tartım-dışı; %26-kayıp ITT-değil (per-protocol-nondiyabetik); RNA-seq-kolu ayrı (kayıp-yok 5/5)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1a deney-şeması (10hf-HFD-başlangıç + 15hf-OGTT + 17hf-ötanazi); Fig S1A mutlak-kilo-eğrileri (SD); Fig S2A top-20-GO + S2B PaGenBase-karaciğer-spesifik + S2C insan-hastalık-eşlemede diyabet; Fig S3A–J karaciğer-sitokin-panelleri (IL-6-düşüklüğü)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (Adiposite-null ★) Erken GF-süresi (0 vs 1hf vs 3hf) geç-HFD-adipositesini programlamaz: mutlak-kilo Fig S1A-NS + eWAT Fig 1e-NS + yem-tüketimi Fig 1c-NS + yem-etkinliği Fig 1d-NS + leptin Fig 2f-NS + HbA1c Fig 2b-NS + diyabet-insidansı Fig 2c-NS (2/10 vs 5/14 vs 2/11, ki-kare-NS). Rölatif-kazanım Fig 1b'deki 1W/3W-fazlalığı catch-up'tır (GF sütten-kesimde daha-hafif), mutlak-ölçekte obezite-farkı YOKTUR.
  - (Kolonizasyon-tamam — null'un yorumu için kritik) 10hf-fekal-PCoA Jaccard + Bray-Curtis'te 1W/3W SPF-kümesiyle çakışır (Fig S1B–C): ex-GF tam-kolonize; gruplar-arası fark yalnızca erken-GF-penceresidir, kalıcı-disbiyozis-değil. Yani null, başarısız-kolonizasyonla açıklanamaz.
  - (Assay-duyarlı — null'un güç-şerhi) Aynı hayvanlarda glukoz-toleransı BOZUKTUR (Fig 2a pik +%56 p<0,05 / +%66 p<0,01) + karaciğer-RNA-seq'te 728-DEG + 22-çekirdek-insülin/glukoz-geni (Fig 4a–c) + serum IL-10 −%45 (1W p<0,05) + IL-17-düşüklüğü: sistem fenotipi-görmeye-duyarlıdır; adiposite-null güçsüzlük-artefaktı DEĞİLDİR.
  - **Neden aleyhte olduğu açık:** M-MB'nin gerektirdiği `erken-kolonizör → geç-DIO-adiposite` zinciri burada koptu: maruziyet (gecikmiş-kolonizasyon) belgelendi, ekoloji eşitlendi (S1B–C), HFD-challenge 17hf uygulandı — sonuç (adiposite) oynamadı; oynayan yalnızca glukoz/insülin-ekseni (Fig 2a + Fig 4). Bu, `mikrobiyota = yağ-depolama-çevresel-faktörü / erken-disbiyozis → çocukluk-obezitesi` driver-okumasına doğrudan karşıttır ve adiposite–glukoz-ayrışmasını kanıtlar (steatoz Fig 4d–f-NS + karaciğer-sitokin Fig S3-NS eşliğinde).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Mikrobiyota metabolizmada-işe-yaramaz" göstermez — glukoz-toleransı + 728-karaciğer-DEG + IL-10/IL-17 değişti; başarısız olan ADİPOSİTE-transferidir, metabolik-sinyal değil.
  - "GF-koruması çürütüldü/kanıtlandı" göstermez — bu tasarım Bäckhed-2004-tipi GF-vs-konvansiyonel-HFD-koruması DEĞİL, neonatal-pencere + erişkin-HFD modelidir; kalıcı-GF + antibiyotikli-modeller ayrı-kayıt.
  - "Humanized/diyet-karıştırıcı çürütüldü" göstermez — insan-dışkısı-humanizasyon kolu YOK; diyet tüm-gruplarda aynı-HFD (karıştırıcı-eşitlendi, test-edilmedi).
  - "Dişi/kronik-diyabette de nulldur" göstermez — yalnızca-erkek Swiss-Webster + nondiyabetik-per-protocol + 22 °C (soğuk-stresli) + tek-HFD-formülü; dişi/termonötr/farklı-suştan genelleme YOK.
- **Nedensellik etiketi (K6):** KORELE-null / YETERSİZLİK-kanıtı (adiposite için) · **Gerekçe:** randomize-olmayan ama kontrollü GF-zamanlama + tam-kolonizasyon-doğrulamalı (S1B–C) + sham-benzeri-SPF-kontrol + 17hf-HFD-challenge var; maruziyet gerçekleşti, ekoloji eşitlendi, adiposite-sonlanım oynamadı — driver-iddiasının gerektirdiği maruziyet→adiposite zinciri koptu (glukoz-ekseni-pozitif-kontrol altında)
- **Ters nedensellik kontrolü (K7):** uygulanabilir (kolonizasyon-zamanı→adiposite yönü test edildi) ; ayrıştırıcı veri var (eşit-HFD/yem-tüketimi altında OGTT-bozuk/karaciğer-DEG-VAR + adiposite-YOK ayrışması + PCoA-tam-kolonizasyon)
- **İnsana çeviri mesafesi:** uzak (tür + tek-cinsiyet + neonatal-GF-izolasyon + 22 °C + tek-HFD + per-protocol-nondiyabetik + n=8–14/grup): sezaryen/postnatal-antibiyotik-tartışmasına mekanik-şerh koyar ama doğrudan-bebek-hükmü vermez; insanda doz/yol-eşdeğeri YOK (E3)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Absence of gut microbiota in early weeks plays no role in regulating weight gain later in life" + "no differences in body weight / eWAT / food consumption / feed efficiency" + "metabolic response rather than adiposity is regulated by first colonizers" + "germ-free/antibiotic-treated may gain less fat even on HFD, but traits disappear when conventionalized" + karaciğer-gut-ekseni-hipotezi (Nr1d1/Sucnr1/Trib3/Ceacam2/Sort1) + Swiss-Webster-diyabet-duyarlılığı-notu (§4–5 tam-metinden; abstract cümlesi taşınmadı, sayı abstracttan alınmadı)
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — özet-cümle Fig 1b–e + S1A–C + Fig 2b–c/f ile birebir uyumlu; tek çekince Methods-738 vs Results-728 DEG-sayı-farkı (407/321-alt-toplam aynı; eşik-açıklaması eksik — veri-hükmü değişmez)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** yalnızca-erkek (dişi-YOK); tek-suş (Swiss-Webster, C57BL/6J-değil); termonötr-değil (22±2 °C); yağ-asidi-kaynağı + sükroz/nişasta-eşleşmesi raporlanmadı; HFD-başlangıcı geç (10hf); diyabetli-%26 analiz-dışı (per-protocol, ITT-değil); ilave-RNA-seq-kolu chow + 7hf (HFD-karaciğeri-değil); antibiyotik-kolu/humanized-kolu YOK
- **İstatistik sorunlar:** küçük-n (8–14/grup; mikrobiyota 9–12; RNA-seq 5/5); çoklu-karşılaştırma (19-pleks + 31031-gen; enrichment Metascape-çıktısı Tablo-S1'e bağımlı); OGTT sabit-75-mg-doz (kilo-normalize-değil); diyabet-dışlama sonrası güç-kaybı; CI raporlanmadı (yalnızca ANOVA-p)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** University-of-Copenhagen işveren-fonu; çıkar-çatışması beyanı YOK (none-declared)
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-uyumu kaynak-madenciliğinde: Moretti 2021 Acta-Physiol (GF-not-protected, PMID-33222397) + Fleissner 2010 Br-J-Nutr (absence-not-protect, PMID-20441670) + Logan 2020 Microorganisms (GF-Swiss-Webster-HFD-obese, PMID-32260528) + Kübeck 2016 Mol-Metab (diet×microbiota-interaction, PMID-27900259) — sayılar BU kayda TAŞINMADI (yeniden-okuma-YOK)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (aleyhte-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Erken-kolonizörler geç-DIO-adipositeyi programlar / mikrobiyota yağ-depolama-sürücüsüdür" iddiası — (i) mutlak-kilo S1A-NS + eWAT Fig-1e-NS + yem Fig-1c-NS + verim Fig-1d-NS + leptin Fig-2f-NS + HbA1c Fig-2b-NS + diyabet Fig-2c-NS dörtlüsü aynı-makalede, (ii) kolonizasyon-tamam S1B–C (başarısız-transfer-değil), (iii) OGTT-pik +%56/%66 p<0,05/0,01 + 728-DEG + 22-çekirdek-gen + IL-10-−%45 aynı-hayvanda (duyarlı-assay). [K5-aleyhte: bu "zayıflatma", mikrobiyota-driver-değil hükmü için ALEHTE-veridir.]
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Moretti 2021 (PMID 33222397, GF-not-protected); Fleissner 2010 (PMID 20441670, absence-not-protect); Logan 2020 (PMID 32260528, GF-Swiss-Webster-HFD); Kübeck 2016 (PMID 27900259, diet×microbiota); Schoeler 2024 (PMID 38258357, humanized-diyet-karıştırıcı — bu turun ikinci-adayı)
- **Açtığı veri açığı:** dişi + termonötr + C57BL/6J-paralel + ITT-dahil + humanized-kol + antibiyotikli-kol karşılaştırmalı, ön-kayıtlı-birincil-adiposite (eWAT/DXA) güçlü-RKÇ-hayvan-deneyi gerekli — bu kayıt erkek/Swiss-Webster/per-protocol/tektir

---
*Tekrar-üretim: `esearch` count=81 + `esummary` ilk-20 + PMC11446614 Fig 1–4 + S1A–C + S2A–C + S3 + Tablo-S1-atıflı-metin (2026-11-06). Fig-borcu YOK (abstracttan sayı YOK).*
