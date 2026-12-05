# VA-184 K5 — STRES-KİLO-NULL-KARŞITI + TERS-NEDENSELLİK (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T426 VA-184 K5):** Tek görev — BPA-kilo-null-karşıtı + ters-nedensellik Figür düzeyinde tara, kayıt yaz.
> **Brifing-notu (dürüstlük):** Brifingdeki "BPA" ifadesi VA-184 bağlamında (stres/kortizol-adipozite) okundu; BPA/bisfenol sayıları bu kayda alınmadı. Bu kayıt yalnızca iş-gerginliği × prospektif-obezite-null + saç-kortizol-kesit-karşıtı + ters-nedensellik ayrıştırmasıdır.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1 + Fig 1/2/3 metninden (PMCID PMC4579559 + PMCID PMC5324577 açık tam-metin). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turun en-güçlü prospektif-null Kivimäki-2015 havuzudur (8 kohort, obezite OR 1.00 [0.89,1.13] N=42222 + kilo-alımı OR 1.04 [0.99,1.09] N=18240; tam-metin Results/Fig1); en-güçlü ters-nedensellik Fig-köprüsü Jackson-ELSA 2017'dir (n=2527 kesit r≈0.10 + 4-yıllık retrospektif-persistans F=12.70, yazarın verbatim reverse-causation limiti + tek-pencere-HCC + ilaç/uyku-ayarı-YOK). Doğrudan kilo-deltası RKÇ'si DEĞİLDİR — prospektif-null + kesitsel-tavan + K7-ayrıştırmasıdır; sınır VERİDEN ÇIKARDIĞIMIZ'da kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Kivimäki Results/Fig1 + Supplement-atfı + Jackson Tab1/Results/Fig1-3/Discussion-metin; abstracttan sayı alınmadı).
> **Kural K5:** Aleyhte-veri alanı (burası lehte = null) DOLU — V2 prospektif-null + V3 kesitsel-null/pozitif-matrisi + V4 ters-nedensellik ayrıştırması.

---

## ARAMA KÜNYESİ (T426 VA-184 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC açık tam-metin, 2006–2017 prospektif-kohort + kesit-köprüsü
- **S_K5a (stres-kilo-null avı):** `TITLE_ABS:(job strain) AND TITLE_ABS:(obesity) AND TITLE_ABS:(cohort)` karşılığı tekil-doğrulama: EXT_ID:26041697 → bu kaydın Fig-kaynağı A (Kivimäki-2015 meta)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:26041697&format=json&resultType=core`
  - Sonuç 2026-11-06: `hitCount:1`, `pmcid:PMC4579559`, `inPMC:Y`, `inEPMC:Y`, DOI 10.1038/ijo.2015.103, `citedByCount:46` bandı
- **S_K5b (ters-nedensellik avı):** `TITLE_ABS:("hair cortisol") AND TITLE_ABS:(BMI OR obesity OR adiposity)` karşılığı tekil-doğrulama: EXT_ID:28229550 → bu kaydın Fig-kaynağı B (Jackson-ELSA 2017, kesit + retrospektif-persistans-karşıtı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:28229550&format=json&resultType=core`
  - Sonuç 2026-11-06: `hitCount:1`, `pmcid:PMC5324577`, `inPMC:Y`, `inEPMC:Y`, DOI 10.1002/oby.21733, `citedByCount:101` bandı
- **Tam-metin erişimi:** `PMC4579559` HTML tam-metin OKUNDU (bu tur, Results + Fig1 + Methods/Discussion-metin; sayıların tamamı buradan) · `PMC5324577` HTML tam-metin OKUNDU (bu tur, Tab1 + Results + Fig1/2/3 + Methods/Discussion-metin; sayıların tamamı buradan)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

**Kaynak A (asıl prospektif-null — Fig/Tab düzeyi):**
- **Başlık:** Job strain and risk of obesity: systematic review and meta-analysis of cohort studies
- **Yazarlar / yıl / dergi:** Kivimäki M, Singh-Manoux A, Nyberg ST, Jokela M, Virtanen M / 2015 / Int J Obes (Lond) 39(11):1597-1600
- **DOI / PMID:** 10.1038/ijo.2015.103 / PMID 26041697 / PMCID PMC4579559 (Europe PMC ile doğrulandı, 2026-11-06; `inPMC:Y`, `inEPMC:Y`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin; Results + Fig1 + Methods/Discussion-metin okundu) / **Supplement okundu mu:** hayır (eşlik-pdf atıf-düzeyi; ham satır-satır okunmadı — ana Results/Fig1 yeterli)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T426 VA-184 K5 adversarial

**Kaynak B (ters-nedensellik Fig-köprüsü — Fig/Tab düzeyi; KESİTSEL + retrospektif-persistans-karşıtı):**
- **Başlık:** Hair cortisol and adiposity in a population-based sample of 2,527 men and women aged 54 to 87 years
- **Yazarlar / yıl / dergi:** Jackson SE, Kirschbaum C, Steptoe A / 2017 / Obesity (Silver Spring) 25(3):539-544
- **DOI / PMID:** 10.1002/oby.21733 / PMID 28229550 / PMCID PMC5324577 (Europe PMC ile doğrulandı, 2026-11-06)
- **Tam metne erişildi mi:** evet (PMC tam-metin; Tab1 + Results + Fig1/2/3 + Methods/Discussion-metin okundu) / **Supplement okundu mu:** hayır (`hasSuppl:N`)
- **Geri çekilme notu (A+B):** Europe PMC `publicationStatus:ppublish`; retraction/erratum bayrağı YOK (2026-11-06; B'de `commentCorrection` yalnızca Comment in 10.1002/oby.21774, retraction değil)

## SINIFLANDIRMA

- **Kaynak A D kodu:** D3 (insan, prospektif kohort-meta: 8 bağımsız kohort, 5 makaleden; birey-düzeyi maruziyet + sonlanım, PRISMA-taramalı) — Ters-nedensellik kontrolü zorunlu (K7, V4'te)
- **Kaynak B D kodu:** D3-kesitsel-ağırlıklı + retrospektif-persistans (insan, ELSA 54-87 yaş panelinden kesitsel HCC-analizi + dalga-4→6 retrospektif-persistans; HCC yalnızca dalga-6) — prospektif-hükme GİREMEZ, yalnızca K7-tavan + pozitif-matrisi
- **E kodu:** E1 (ikisinde de) · **Gerekçe:** kullanılan doz = toplum-aralığı iş-gerginliği-anketi (A, Karasek) + saç-kortizol LC-MS 2-cm ≈2-ay (B); insanda ölçülen aralık = aynı matriks/anket; oran ≈ 1 kat (çevresel maruziyet, mesleki-içi)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: BMI ≥30 + kilo-alımı evet/hayır) + L9 (gelişimsel değil, erişkin-kohort izlemi — yalnızca A)
- **İlgili hipotez kartı/kartları:** H-stres (VA-184) — kart/ledger yeniden okunmadı, bağ kurulmadı
- **Rakip model bağlantısı:** M-OBS (gözlemsel psikososyal model)

## TASARIM

**Kaynak A — Kivimäki-2015 havuz (job-strain × obezite/kilo-alımı):**
- **Model sistemi:** insan; 8 bağımsız prospektif kohort (Avrupa-ağırlıklı; PubMed+Embase 21-Ağu-2014'e kadar + atıf-taraması, 3579 tarama → 8 dahil)
- **n:** toplam obezite-analizi N=42222 (4 kohort) / kilo-alımı-analizi N=18240 (4 kohort) / strain-azalması N=6507 / strain-artışı N=35715; **biyolojik replikat** kohort-düzeyi 8 / teknik replikat yok
- **Süre:** prospektif izlem (kohort-bağımlı; izlem-süresi-duyarlılığı Supplement-tabloda, sonuç-değişmez)
- **Maruziyet / müdahale:** Karasek iş-gerginliği (yüksek-talep + düşük-kontrol; çalışma-bağımlı ölçüm-farkı yazar-itiraflı) vs strain-yok; + değişim-analizi (bazal→izlem strain-artışı/azalışı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** strain-yok-referans + persistan-strain-referans (değişim-analizinde); plasebo YOK
- **Randomizasyon:** yok (gözlemsel havuz) · **Körleme:** katılımcı — / uygulayıcı — / analiz —
- **Birincil sonlanım (önceden belirlenmiş):** (i) obez-olma (evet/hayır) + (ii) kilo-alımı (evet/hayır); yaş+cinsiyet+SES ayarlı-temel-model; I²-heterojenite + fixed-effect (random-duyarlılık Supplementte benzer)
- **Ölçüm yöntemi:** kohort-boy-kilo (ölçüm/öz-bildirim karışımı, çalışma-bağımlı); Stata MP 11.2 meta
- **Kayıt (registry) no ve protokol uyumu:** (K9) PRISMA-taramalı sistematik-derleme; ön-kayıt YOK; doz-gradyanı-hükmü-kısıtlı (yalnızca 1 hariç-tutulmuş çalışma doz-baktı, iso-strain-farklı)

**Kaynak B — Jackson-ELSA 2017 (saç-kortizol × adipozite):**
- **Model sistemi:** insan; ELSA İngiltere 50+ paneli, dalga-6 hemşire-ziyareti; 54-87 yaş, %59 kadın, %98 beyaz-İngiliz
- **n:** toplam 2527 (erkek 1036 + kadın 1491); dalga-4+6 antropometrili persistans-alt-örneği n=1421 (hiç-obez-değil 1011 + 1-dalga 92 + 2-dalga 318); **biyolojik replikat** 2527 / teknik replikat yok
- **Süre:** kesitsel (HCC dalga-6) + 4-yıllık retrospektif-persistans (dalga-4 2008/09 → dalga-6 2012/13; HCC yalnızca dalga-6)
- **Maruziyet / müdahale:** saç-kortizol (ense-posterior, skalpe-en-yakın 2 cm, HPLC-MS; ~2-aylık birikim; log-dönüşümlü)
- **Kontrol grubu:** normal-kilo (BMI 18.5-25) + sağlıklı-bel referansı; obez (BMI ≥30) + yüksek-bel ile karşılaştırma
- **Randomizasyon:** yok · **Körleme:** laboratuvar körlemesi belirtilmemiş
- **Birincil sonlanım:** kilo/BMI/bel-sürekli + obezite-persistansı (0/1/2 dalga obez)
- **Ölçüm yöntemi:** hemşire-tartı (0.1 kg) + stadiometre (mm) + bel-mezura (2-ölçüm-ort, >3 cm-farkta 3. ölçüm) + HPLC-MS HCC; SPSS-23 ANCOVA/kısmi-korelasyon (yaş+cinsiyet+etnisite+servet-dilimi+saç-işlemi+sigara; duyarlılık: diyabet+artrit)
- **Kayıt / protokol:** ELSA-kohort paneli; HCC dalga-6'ya sonradan-eklenmiş (K9 ikincil-hipotez bayrağı; sampling-ağırlıklı + 2011-sensus-kalibreli)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan kohort + kesit — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı PMC tam-metin Results/Tablo/Fig-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Fig-düzeyi)

| Sayı | Kaynak |
|---|---|
| A — Tarama havuzu: 3579 tarama → 8 bağımsız kohort (5 makaleden; 1 aynı-kohort-makale çıkarıldı); obezite 4 kohort + kilo-alımı 4 kohort | A Results-metin |
| A — Maruziyet-tanım heterojenliği: Karasek-ölçümü çalışma-arası-farklı (yazar-itiraflı; genel-anlaşma-YOK) | A Discussion-metin |
| B — Analitik havuz: 9169 dalga-6 çekirdek → rastgele-alt-örnek 2685 HCC → saptanabilir 2601 → BMI-tam 2527; yaş 67.92 (7.31) y, boy 165.49 (9.53) cm, kilo 77.32 (16.12) kg, BMI 28.19 (5.20) kg/m², bel 95.86 (13.49) cm; zayıf %1.0 (26) + normal %27.1 (685) + fazla-kilolu %41.4 (1045) + obez %30.5 (771); HCC 30.48 (76.69) pg/mg; sigara %10.0, diyabet %10.3, artrit %41.1, saç-işlemi %35.6 | B Tab1 + Methods/Results-metin |
| B — Baz-kovaryetler: servet-dilimi 5-kademe + yaş/cinsiyet/etnisite/sigara/saç-işlemi-ayarlı; kilit-eksik: glukokortikoid-ilaçlar (oral/intra-artiküler/lokal) + uyku-ayarı-YOK | B Methods/Discussion-metin |

### V2. Prospektif-null — iş-gerginliği → kilo-alımı/obezite (havuzlanmış; **en-güçlü-null ★**)

| Sonlanım | Tahmin | %95 CI / heterojenite | Kaynak |
|---|---|---|---|
| ★ **job-strain vs strain-yok → obez-olma (pooled, fixed)** | **OR 1.00** | **0.89, 1.13 (null, bire-bir) N=42222, I²=%18.3 p=0.30** | **A Results-metin + Fig1** |
| ★ **job-strain vs strain-yok → kilo-alımı (pooled, fixed)** | **OR 1.04** | **0.99, 1.09 (null) N=18240, I²=%48.4 p=0.072** | **A Results-metin + Fig1** |
| strain-azalması (bazal-var → izlem-yok) vs persistan-strain → obez-olma | OR 1.13 | 0.90, 1.41 (null) N=6507 | A Results-metin + Fig1 |
| strain-artışı (bazal-yok → izlem-var) vs persistan-yok → obez-olma (eşzamanlı-değişim) | OR 1.18 | 1.02, 1.36 (pozitif-ama-eşzamanlı, zaman-tavanı) N=35715 | A Results-metin + Fig1 |
| 4 kohort-obezite alt-kırılımı (tek-tek) | 4/4 NS (anlamlı-tek-kohort YOK) | — | A Results-metin (Fig1 orman-grafiği) |
| Kadın-alt-pozitifler (Shields 1.80 [1.00,3.24] + Roos 1.25 [1.05,1.49]) | 2/4 kilo-alımı-kohortunda kadın-pozitif | CI-alt 1.00/1.05-kırılgan | A Results-metin |
| Random-effect duyarlılığı + izlem-süresi-tabakası | benzer-null (sonuç-değişmez) | — | A Results-metin (Supplement atfı) |
| Doz-gradyanı | Hiçbir dahil-kohort bakmadı (yalnızca hariç-tutulmuş Brunner-2007 baktı) | — | A Results-metin |

### V3. Kesitsel-pozitif-matrisi — eşzamanlı-HCC × eşzamanlı-adiposite (Fig-düzeyi; prospektif-hükme GİREMEZ, K7-tavan)

| Karşılaştırma | β / r / F | %95 GA / p | Kaynak |
|---|---|---|---|
| HCC × kilo (kısmi-r, kesitsel) | r=0.102 | p<0.001 | B Results-metin |
| HCC × BMI (kısmi-r, kesitsel) | r=0.101 | p<0.001 | B Results-metin |
| HCC × bel-çevresi (kısmi-r, kesitsel) | r=0.082 | p=0.001 | B Results-metin |
| Obez (log 0.983) vs normal (0.862) vs fazla-kilolu (0.904) | F=6.58 | p=0.001 (obez-normal p=0.001; obez-fazla p=0.031; normal-fazla p=0.579 NS) Fig1 | B Results-metin + Fig1 |
| Yüksek-bel (0.941) vs sağlıklı-bel (0.883) | F=4.87 | p=0.027 Fig2 | B Results-metin + Fig2 |
| Obezite-persistansı: hiç (0.870, n=1011) vs 1-dalga (0.998, n=92) vs 2-dalga (1.074, n=318) | F=12.70 | p<0.001 (hiç-vs-2-dalga p<0.001; 1-dalga-ara NS) Fig3 | B Results-metin + Fig3 |
| 1-dalga-içi: ilk-dalga-obez (1.050, n=47) vs ikinci-dalga-obez (0.942, n=45) | fark NS | p=0.444 | B Results-metin |
| Diyabet+artrit-ayarlı-duyarlılık: kilo-r 0.096 / BMI-r 0.095 / bel-r 0.075 / statü-F 5.50 / persistans-F 10.78 | — | p<0.001 / <0.001 / 0.001 / 0.004 / <0.001 (bel-statü F=3.67 p=0.056 NS'e-söndü) | B Results-metin |
| HCC-diyabet (0.991 vs 0.907) / artrit (0.926 vs 0.910) | F=3.78 / 0.35 | p=0.052 / 0.557 | B Results-metin |

### V4. Ters-nedensellik + konfounder ayrıştırması (Fig-düzeyi; K7)

| Test | Sayı / metin-karşılığı | Kaynak |
|---|---|---|
| Yazar-verbatim reverse-causation limiti (A) | "results from cross-sectional studies are known to be subject to reverse causation bias" + "these contemporaneous changes did not allow us to determine whether the change in job strain preceded the change in obesity or whether weight gain increased subsequent risk of experiencing job strain" (abstract-cümlesi VERİ'ye alınmadı, tam-metin Discussion karşılığı) | A Discussion-metin |
| Yazar-verbatim reverse-causation limiti (B) | "as BMI measurements preceded the cortisol measurement, a reverse association is also possible whereby persistent obesity could play a role in the elevation of cortisol levels, for example through altered metabolism" + "since it was not possible to analyze anthropometric changes over time in relation to baseline hair cortisol level ... not able to draw conclusions on causality. Longitudinal studies are required" + "It is not currently known whether chronically elevated cortisol levels are a cause or consequence of obesity" (abstract-cümlesi VERİ'ye alınmadı, tam-metin Discussion karşılığı) | B Discussion-metin |
| Kesitsel-tasarım tavanı | A: "demonstration of temporal sequence supports putative risk factor; such evidence was not obtained" + B: "hair samples only collected in most recent examination ... sampling of cortisol in hair was not widely known in 2008" → zaman-önceliği-YOK | A Discussion-metin + B Discussion-metin |
| Bidirectional-kanal (arama-izi, Fig-borcu) | Kivimäki-2006 Whitehall-II (PMID 16418750, n=7965): erkekte bazal-BMI-etkileşimi p≤0.03 — lean (BMI<22) kilo-VERİR, obez (BMI>27) kilo-ALIR; kadın null. Kapalı-erişim → VERİ'ye alınmadı (abstract-yasak; borç) | Europe PMC core-doğrulama + K5a-arama-izi |
| Anket-tavanı (A) | Karasek-ölçümü çalışma-arası-farklı + "no general agreement on best measure" + SES-ayarına-rağmen kalıntı; doz-gradyanı dahil-kohortlarda YOK | A Methods/Discussion-metin |
| HCC-tavanı (B) | Tek-pencere (2-cm ≈2-ay) → 4-yıllık-yük iddiasına taşınamaz; saç-yıkama/boyama + diyet/enfeksiyon-günlük-varyasyonu Methods-atfı; ilaç (glukokortikoid) + uyku-ayarı-YOK (yazar-limiti); %98-beyaz + 54+ (genellenemez); HCC-alt-örneği rastgele-ama-küçük-persistans-hücresi (1-dalga n=92) | B Methods/Discussion-metin |
| SES/ilaç/uyku-konfounderı | A-temel-model yaş+cinsiyet+SES-ayarlı (SES-yüksek-strain-düşük-SES-işlerinde + obezite-düşük-SES'te); B-servet-dilimi + sigara + diyabet/artrit-ayarlı AMA uyku/ilaç-ayar-YOK + %98-beyaz-54+ | A Methods-metin + B Methods/Discussion-metin |
| Eşzamanlı-değişim-tavanı (A) | Strain-artışı OR 1.18 eşzamanlı-BMI-değişimiyle aynı-pencerede → önce/sonra ayrışmaz | A Results/Discussion-metin |

- **Dağılım ölçüsü:** A: pooled-OR ±%95 GA (fixed-effect + I²/p) + ham kohort-sayıları Fig1'de; SD/SEM yok. B: kısmi-r + ANCOVA-ayarlı log-ort (SE Fig-barlarında) + ham pg/mg-dağılımı Tab1'de (30.48 ±76.69); SEM değil.
- **Baz değer (baseline) ve mutlak ölçek (K8):** A-baz = kohort-bağımlı obezite-insidansı (Fig1 orman-grafiğinde kohort-satırları; mutlak-risk-farkı-YOK → K8 KISMEN; odds + N-tam). B-baz = dalga-6 kilo 77.32 kg + BMI 28.19 + bel 95.86 cm + obez %30.5 + HCC 30.48 pg/mg (Tab1; mutlak log-fark +0.204 [2-dalga vs hiç] + mutlak r²≈%1.0).
- **Doz–yanıt (K4):** A: dahil-kohortlarda doz-gradyanı YOK (yalnızca hariç-Brunner-2007'de var, iso-strain-farklı) → K4 YOK. B: sürekli-HCC × sürekli-BMI korelasyonu (eğri YOK) → K4 YOK.
- **Zaman seyri:** A: prospektif izlem (kilo/obezite-sonlanımı strain-sonrası) + eşzamanlı-değişim-kolu (zaman-önceliği-YOK). B: zaman-sırası YOK (HCC yalnızca dalga-6; persistans retrospektif).
- **Etki büyüklüğü (standardize):** A-overall OR 1.00/1.04 (sıfır-merkezli, küçük-altı); B r≈0.10 (varyansın ~%1'i, küçük).
- **Dropout / kayıp veri:** A: kohort-bazında kayıp + Supplement-izlem-tablosu (sonuç-değişmez). B: 9169→2685→2601→2527 seçim-süreci + 1421-persistans-alt-örneği (seçim-bias-testi yapılmış).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A Fig1 orman-grafiği (pooled-elmas 1.00/1.04 + strain-artışı 1.18 + strain-azalması 1.13, metinle aynı); B Fig1/Fig2/Fig3 log-ort barları (sayılar metinle aynı, ek-sayı yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Prospektif-havuzda (8 kohort, N=42222 + N=18240) sürekli-adiposite **null'dur**: obez-olma OR **1.00 [0.89,1.13]** (en-sıfır-null, I² %18.3) + kilo-alımı OR 1.04 [0.99,1.09] (I² %48.4) + strain-azalması OR 1.13 [0.90,1.41] (azaltma-fayda-YOK). Strain-artışı OR 1.18 [1.02,1.36] eşzamanlı-pencerede anlamlıdır AMA zaman-önceliği-YOKTUR (yazarın-kendi-tavanı). Kadın-alt-pozitifler (1.80/1.25) CI-alt-kırılgan + erkek-bidirectional-heterojeniteyle (arama-izi) birlikte tutarsızdır.
  - (V3) Saç-kortizol-kesitinde pozitiflikler prospektif-hükme GİREMEZ ama tavanı koyar: r≈0.10 (varyans %1) + obez-log +0.121 (0.983 vs 0.862, F=6.58) + persistans-log +0.204 (F=12.70) ne kadar anlamlı olursa-olsun zaman-önceliği YOKTUR (HCC yalnızca dalga-6 + persistans retrospektif + yazar-verbatim). Bel-statü diyabet/artrit-ayarında NS'e-söner (p=0.056) → kırılganlık-tavanı.
  - (V4) Ters-nedensellik **kapatılamadı**, tersine çift-yazar-verbatim ile kilitlendi: (A) "subject to reverse causation bias" + "did not allow us to determine whether change in job strain preceded change in obesity or whether weight gain increased subsequent risk"; (B) "reverse association also possible ... through altered metabolism" + "not able to draw conclusions on causality". A'da prospektif-tasarım çocuk-adipositesi→maternal-idrar zinciri DEĞİL, erişkin-kilo→strain-algısı zincirini KIRMAZ (stigma/ayrımcılık + iştah-değişimi-çift-yönü: lean-verir/obez-alır paterni); B'de tek-pencere + ilaç/uyku-ayarsız + %98-beyaz-54+ → K7 **hiç** kapatılamaz.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Obezite OR 1.00 "stres obeziteyi-etkilemez-kanıtı" DEMEZ — güç-tavanlı-nulldur (Avrupa-ağırlıklı, N=44k-altı, küçük-etki-gücü-yetersiz yazar-itiraflı + ölçüm-heterojenliği + tek-stresör); sürücü-dışı-tavan notudur, ters-kanıt DEĞİL.
  - Jackson r=0.10 + persistans-F 12.70 "kortizol obeziteyi-sürdürür" DEMEZ — kesitsel + retrospektif + tek-HCC + ilaç/uyku-açığı + %98-beyaz-54+; nedensellik-yönü kurulamaz (yazar-uyarılı).
  - Strain-artışı OR 1.18 "stres-artışı obezite-yapar" DEMEZ — eşzamanlı-değişimdir (önce/sonra ayrışmaz); strain-azalması-fayda-YOK (1.13) ile tutarsızdır.
  - Bu kayıt eklemli-ülke-serisi DEĞİLDİR (kohort-içi + kesit-içi izlem); PAF/ekolojik-yük hesabı YOKTUR.
- **Nedensellik etiketi (K6):** KORELE (prospektif-null; sürücü-dışı) · **Gerekçe:** prospektif zaman-sırası var (A) ama müdahale yok; sürekli-null (1.00/1.04) + doz-gradyanı-YOK + kadın/erkek-tutarsızlığı + eşzamanlı-kol-zaman-tavansız; kesitsel-kol (B) yön-kuramaz; etki sıfır-merkezli + küçük-kırılgan; sürücü (GEREKLİ/YETERLİ/KATKILI) eşiğini geçemez.
- **Ters nedensellik kontrolü (K7):** uygulanabilir EVET ; ayrıştırıcı veri YOK (B) / KISMEN-AMA-TAVANLI (A) — Olumlu (A): prospektif-sıra + yaş/cinsiyet/SES-ayarlı-temel-model + I²-düşük + random-duyarlılık-benzer. Olumsuz (A+B): (i) anket-maruziyeti (Karasek-tanım-farkı, HPA-biyobelirteci-YOK); (ii) eşzamanlı-strain-artışı zaman-ayrıştırmasız; (iii) bidirectional-heterojenite (lean-verir/obez-alır, kadın-null) + stigma/ayrımcılık-ters-kanalı ayrı-satırda-tutulmadı; (iv) B'de 2-ay-HCC → 4-yıllık-yük taşınamaz + glukokortikoid-ilaç + uyku-ayarsız + %98-beyaz-54+ + küçük-persistans-hücresi (n=92). K7 **kapatılamadı** — ama null yönünde tavan, sürücü-lehine-tavan değil.
- **KESİTSEL≠PROSPEKTİF:** B kaydı prospektif-hükme GİREMEZ; bu-hüküm yalnızca A'ya (prospektif-havuz) dayanır. B yalnızca K7-tavan + pozitif-matrisi taşır. Retrospektif-persistans prediksiyon DEĞİLDİR.
- **TEK-PENCERE-TAVANI:** B 2-cm-HCC (≈2-ay) kronik-yük-kanıtı DEĞİL; tavan-aşımı hüküm-dışı. A'da tek-dönem-strain-ölçümlü kohortlar + tanım-farkı pencere-tavanını büyütür.
- **İnsana çeviri mesafesi:** Doz-mesafesi ORTA (anket-skoru + 2-ay-HCC, HPA-kronik-değil); bağlam-mesafesi ORTA-BÜYÜK (A: Avrupa-ağırlıklı çalışan-kohortlar; B: %98-beyaz-İngiliz 54-87y → genel-popülasyona genellenemez; falsifikatör için yeterlidir).
- **Neden en-güçlü-null:** (1) Sürekli + kategorik-null'u aynı-tabloda BMI-kesim-itirazını kapatır (obez-olma 1.00 + kilo-alımı 1.04 ikili-null; tek-kategorik-pozitif YOK, Brunner-tipi doz-çelişki bu-havuzda SIFIRLANDI). (2) 8-kohort + N=42222/18240 + I²-düşük + random-benzer + izlem-süresi-duyarlılığı — güç-itirazını ("n-küçük-ondandır") zayıflatır (yazarın-kendi küçük-etki-uyarısı saklı). (3) Strain-azalması-fayda-YOK (1.13) + strain-artışı-eşzamanlı-tavanı (1.18) + kadın-kırılgan-pozitif + bidirectional-heterojenite (arama-izi) sürücü-yönünü değil tutarsızlık-yönünü verir — yokluk + yön-karşıtlığı + heterojenite üçlü-tavanı. (4) Bağımsız-havuz (Whitehall-dışı 7-kohort + Whitehall-içi) + prospektif-sıra + üst-kanıt-konumu (Brunner-2007'yi SIFIRLAYAN üst-kanıt) + kesit-karşıtı (Jackson-pozitif-ama-yönsüz). Kivimäki-null + Nyberg-160k-kesit-tavanı + NoHoW-prospektif-null (arama-izi) aynı-yönde yığılır ama hiçbiri obezite-1.00 + kilo-1.04 + azalma-1.13 + eşzamanlı-tavan-dörtlüsünü tek-kayıtta birleştirmez.
- **Aleyhte-veri (burası lehte = null) dolu:** V2 (prospektif-null + strain-değişim-tavanı) + V3 (kesitsel-pozitif-matrisi) + V4 (K7-ayrıştırması) — K5 kuralı karşılandı; boş-değil.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Kivimäki-2015:** "No overall association between job strain and risk of weight gain or obesity. These longitudinal findings do not support hypothesis that job strain is important risk factor or promising target for obesity prevention." Nedensellik iddia etmez ("do not support", "cannot exclude subgroups", "small-effects-insufficient-power", "single-stressor + definition-heterogeneity" kısıtını yazar).
- **Jackson-2017:** "Chronic exposure to elevated cortisol, assessed in hair, is associated with markers of adiposity and persistence of obesity." Nedensellik iddia etmez ("associated", "reverse association also possible", "not able to draw conclusions on causality", "longitudinal research needed", "cause or consequence unknown" varyantı).
- **Veriyle uyumlu mu:** evet · **Fark nerede:** Yazarlar "associated/do-not-support/may/suggest" ihtiyat-dili kullanır; veri yalnızca prospektif-havuz-null + kesit-pozitif-karşıtıdır; popülasyon-sürücüsü/PAF genellemesi YOKTUR, yazarların-kendi-ihtiyatı var.
- **Fark nerede (kesit-tuzağı):** Jackson persistans-pozitifliğini (F=12.70) "maintenance-role" diye okur AMA kendisi "BMI preceded cortisol" diye tavanlar; Kivimäki strain-artışı-pozitifliğini (1.18) kendisi "contemporaneous, direction-unknown" diye tavanlar. İki yazar da prospektif-genelleme YAPMAZ.

## TERS-NEDENSELLİK ELE ALIŞI (VA-184 zorunlu notu)

- Çalışmaların maruziyet-matrisleri: A-prospektif-anket (strain-önce, kilo-sonra; değişim-kolu-eşzamanlı) + B-eşzamanlı-spot-HCC (sonlanımla-aynı-gün, 2-ay-pencere).
- Ters-yön kanalları bu kayıtta DÖRT koldan TEST-EDİLDİ/KİLİTLENDİ: (i) zaman-önceliği (A-kohort KIRAR, A-değişim-kolu + B-kesit KIRAMAZ — KESİTSEL≠PROSPEKTİF + EŞZAMANLI≠ÖNCEL); (ii) algı-kanalı (obezite→strain-algısı/stigma/ayrımcılık + iştah-çift-yönü lean-verir/obez-alır — Kivimäki-2006-köprüsü Fig-borcu); (iii) seyreltme/ölçüm-kanalı (A-tanım-farkı + B-tek-pencere + saç-yıkama/boyama + günlük-varyasyon); (iv) SES/ilaç/uyku-ortak-kaynak (A-SES-ayarlı-ama-kalıntı + B-servet-ayarlı-ama-uyku/ilaç-ayarsız + %98-beyaz-54+ → SES-konfounder ayrışmadı).
- Kreatinin-negatif-kontrolü YOK (bu-matrikste uygulanamaz; analog: pre-strain-negatif-kontrol + lag-analizi bu-kayıtta YOK — borç).
- T347 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** İkisi de non-randomize; A: Karasek-tanımı çalışma-arası-farklı (1979'dan-beri-anlaşma-YOK) + HPA-biyobelirteci-YOK + mutlak-risk-farkı/NNH-YOK + Avrupa-ağırlıklı + tek-stresör (effort-reward/caregiving-YOK); B: tek-pencere-HCC (2-cm ≈2-ay → 4-yıllık-yük taşınamaz) + glukokortikoid-ilaç + uyku-ayarı-YOK + %98-beyaz + 54-87y + rastgele-alt-örnek-ama-küçük-persistans-hücresi (1-dalga n=92) + BIA/DXA-değil (BMI/bel-kesimi, yağsız-kütle-ayrımı-YOK).
- **İstatistik sorunları:** A: 8-kohort × 2-sonlanım × değişim-kolu — düzeltme YOK (I²-kısmi-koruma); CI'lar dar-ama-sıfır-merkezli (1.00 [0.89,1.13] / 1.04 [0.99,1.09]); kadın-alt-CI-kırılgan (1.00/1.05-alt); doz-gradyanı-YOK (güç-itirafı: küçük-etki-dışlanamaz). B: çoklu-korelasyon (kilo/BMI/bel/obez/bel-obez/persistans) — düzeltme YOK; r≈0.10 küçük-etki; F-testleri ANCOVA-ayarlı ama ham-pg/mg-dağılımı Tab1'de (SD 76.69, çarpık); 1-dalga-ara-NS + bel-statü-duyarlılıkta-NS'e-sönme (0.056) + tek-dalga-obez-içi NS (0.444).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A: MRC + NordForsk + ESRC (kamu; beyanlı). B: Cancer Research UK + NIA (kamu; beyanlı). Beyanlı-ücretli-bilirkişilik YOK.
- **Tekrarlanabilirlik (K10):** Yön-çoğaltma VAR (A-toplam-null + Nyberg-160k-kesit-tavanı + NoHoW-prospektif-HCC-null-arama-izi + NHS-II-etkileşimli-küçük-etki) AMA TAM-replikasyon YOK: strain-tanımı (Karasek/iso-strain/değişim) + sonlanım (obez/kilo-alımı/BMI-delta) + izlem-süresi farklı; Brunner-2007-pozitif + NESDA-küçük-pozitif (+%0.58/yıl) + ELSA-Brasil-kesit-pozitif yön-karışıklığı büyütür (heterojenite-tavanı).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "iş-gerginliği prospektif-adipositeyi sürükler" formunu bu-örneklemlerde tutmaz + V4 "kesitsel-pozitif = nedensel" okumasını tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "stres kilo-yapmaz/yaptırmaz" (anket-tavan + tek-pencere-HCC + SES/uyku/ilaç-açığı + DXA-yok → ters-kanıt DEĞİL null-tavan); "ters-nedensellik VA-184'te kapatıldı" (B-kesitsel K7-açık + A-tanım-farkı + bidirectional-borcu → pre-kayıtlı tekrarlı-HCC + DXA + uyku/ilaç-ayarlı kohorta taşınamaz); "Brunner/NESDA çözüldü" (doz-kesim/pencere-karşılaştırması bu-kayıtta yapılmadı; heterojenite sürer); "BPA-köprüsü çözüldü" (bu-kayıt BPA-ölçmedi — borç-devreder)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Kivimäki-2006-bidirectional PMID 16418750 (n=7965, Fig-gerekli — kapalı, bu-kayıtta VERİ'ye alınmadı) · Nyberg-2012-160k PMID 22077620 (PMCID PMC3437471 açık — Fig-gerekli) · NoHoW-2021-prospektif-HCC PMID-borcu (n=786, Fig-gerekli) · van-der-Valk-2021-NESDA PMID 34666286 (n=1604, Fig-gerekli) · ELSA-Brasil-2024 PMID 38654925 (kesit-köprü, Fig-gerekli)
- **Açtığı veri açığı:** (1) Tekrarlı-HCC (≥3×) + DXA-yağ-kütlesi + uyku/ilaç-ayarlı + PAF-tahminli kohort YOK; (2) eklemli-stres-trend + obezite-trend joint-serisi YOK; (3) pre-kayıtlı, doz-eşik-önceden-belirlenmiş, cinsiyet-hipotezi-önceden-kilitli bağımsız-replikasyon YOK (bu-kayıt V2+V3+V4 borcu devreder)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A26041697&format=json&resultType=core
# hitCount=1 (2026-11-06) · Kivimäki-2015, DOI 10.1038/ijo.2015.103, PMCID PMC4579559, inPMC=Y, inEPMC=Y

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC4579559/
# Kivimäki-2015 tam-metin (bu turda okundu)
# Methods: PRISMA + PubMed/Embase 21-Ağu-2014 + 3579-tarama → 8-kohort (5-makale); Karasek-strain; Stata-11.2 fixed (random-Supplementte-benzer); yaş+cinsiyet+SES-temel
# Results/Fig1: obezite OR 1.00 (0.89,1.13) N=42222 I²=%18.3 p=0.30 (4/4 NS) + kilo-alımı OR 1.04 (0.99,1.09) N=18240 I²=%48.4 p=0.072 + azalma 1.13 (0.90,1.41) N=6507 + artış 1.18 (1.02,1.36) N=35715 (eşzamanlı)
# Metin: izlem-süresi-duyarlılığı-benzer + doz-gradyanı-dahil-kohortlarda-YOK (yalnızca-hariç-Brunner) + kadın-alt-Shields-1.80/Roos-1.25-kırılgan
# Discussion: "subject to reverse causation bias" + "did not allow us to determine whether change in job strain preceded change in obesity or whether weight gain increased subsequent risk" + tanım-farkı + tek-stresör + küçük-etki-gücü-yetersiz

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A28229550&format=json&resultType=core
# hitCount=1 (2026-11-06) · Jackson-2017, DOI 10.1002/oby.21733, PMCID PMC5324577, inPMC=Y, inEPMC=Y

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC5324577/
# Jackson-2017 tam-metin (bu turda okundu)
# Tab1: 2527 (1036-erkek/1491-kadın) yaş 67.92±7.31 + BMI 28.19±5.20 + kilo 77.32±16.12 + bel 95.86±13.49 + obez %30.5 (771) + HCC 30.48±76.69 pg/mg
# Results: kısmi-r kilo 0.102 + BMI 0.101 + bel 0.082 (p<0.001/0.001); statü-F 6.58 p=0.001 (0.983 vs 0.862/0.904) + bel-F 4.87 p=0.027 (0.941 vs 0.883) + persistans-F 12.70 p<0.001 (0.870/0.998/1.074); ayarlı-duyarlılık r 0.096/0.095/0.075 + F 5.50 p=0.004 + bel-NS 3.67 p=0.056 + persistans 10.78 p<0.001
# Fig1/2/3: log-ort-barları (metinle-aynı, ek-sayı-yok)
# Metin: "reverse association also possible ... through altered metabolism" + "not able to draw conclusions on causality. Longitudinal studies required" + "not currently known whether cause or consequence" + HCC-sadece-dalga-6 + ilaç/uyku-ayarsız + %98-beyaz-54+
```

(End of file — T426 VA-184 K5, 2026-11-06; ledger/Z/sentez/INDEX/chunk/peer/trap'a yazılmadı.)
