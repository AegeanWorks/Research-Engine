# S01.9 L1 FRUKTOZ-GLUKOZ ARAMA — Europe PMC (2026-11-04)

**Tur:** 283 · **Soru:** S01.9 fruktoz mu, matriks mi (izole-fruktoz vs glukoz-eşleşmiş kontrol, ilaç-zamanlaması sabit)
**Plan:** `01_SORULAR/tur-283-fruktoz-matriks-s01-9-PLAN.md` (operasyonel tanımlar: fruktoz-özgüllüğü = izokalorik glukoz-kontrole karşı iştah/istek farkı; matriks = NOVA + ED + HPF + sıvı/katı; geri-açılma = wanting-yükselişi + alım-artışı birlikte, wanting-tek-başına yetmez — T281 dersi)
**Kural:** figürler + supplementler, asla abstract. Yazar cümlesi iddia sayılır, veri sayılmaz. **Wanting (skor/fMRI) ve intake (ölçülen gıda) ayrı satırlarda; asla birleştirilmez.**
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (VERİ-sayıları olmadan kayıt tamamlanmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metinden, abstract'tan değil).

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(fructose) AND TITLE_ABS:(glucose) AND TITLE_ABS:(appetite OR hunger OR satiety OR "food intake" OR craving OR "brain")
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(fructose)%20AND%20TITLE_ABS:(glucose)%20AND%20TITLE_ABS:(appetite%20OR%20hunger%20OR%20satiety%20OR%20%22food%20intake%22%20OR%20craving%20OR%20%22brain%22)%20AND%20FIRST_PDATE:[2012-01-01%20TO%202026-12-31]&format=json&pageSize=25&resultType=core`
- **Tarih:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2012-01-01 TO 2026-12-31]` (≈ 2012–2026; plan L1 filtresi)
- **hitCount:** **452** (resultType=core, ilk dilim pageSize=25 çekildi; sıralama Europe PMC varsayılan relevance)
- **Not:** Bu dosyada YALNIZCA L1 çalıştırıldı. L2/L3/K5/K5b bu dosyada ÇALIŞTIRILMADI (plana göre Dalga-A/B ayrı geçişler). Bu tarama iddia-defterine iddia YAZMAZ.

## SIRALAMA İLKESİ (S01.9)

Kontrollü fructose-vs-glucose challenge + wanting (VAS/kraving/fMRI) ve intake (ölçülen ad-lib/tartı) Fig/Tab'ı taşıyanlar üstte; wanting-tek-başına (T281 gereği yetmez) ve intake-yok kayıtlar açıkça etiketlendi; derleme/kesitsel/hayvan/mekanistik alta; abstract-only kayıtlar hariç (kural).

## ADAYLAR (10, S01.9 relevans sırasıyla)

### R1. Page vd. 2013 JAMA — hipotalamik-CBF + açlık/tokluk (kurucu, wanting-var / intake-yok)
- **Başlık:** Effects of fructose vs glucose on regional cerebral blood flow in brain regions involved with appetite and reward pathways.
- **PMID:** 23280226 · **DOI:** 10.1001/jama.2012.116975 · **Dergi:** JAMA 2013;309(1):63-70
- **Tasarım:** kör randomize crossover, sağlıklı yetişkin n=20, 75 g fruktoz vs 75 g glukoz içeceği, Yale MR; 2 MR oturumu.
- **Wanting:** VAR (VAS açlık/tokluk/doygunluk + hipotalamik-CBF + whole-brain harita + connectivity) — sayılar metin + Fig1A/Fig2/Fig3'te.
- **Intake:** YOK (ad-lib öğün ölçülmedi) → S01.9 geri-açılma tanımını tek başına kapatmaz (T281).
- **Neden R1:** Ö2'nin kurucu kanıtı; izole-fruktoz vs glukoz beyin/istek ayrışması Fig-seviyesinde → mini-ekstraksiyon aşağıda.

### R2. Luo vd. 2015 PNAS — gıda-ipucu reaktivitesi + istek + WTP (wanting-var / gerçek-intake-yok)
- **Başlık:** Differential effects of fructose versus glucose on brain and appetitive responses to food cues and decisions for food rewards.
- **PMID:** 25941364 · **DOI:** 10.1073/pnas.1503358112 · **Dergi:** Proc Natl Acad Sci USA 2015;112(20):6509-14
- **Tasarım:** çift-kör randomize crossover, sağlıklı gönüllü n=24 (su-alt-örneklemi n=18), 75 g fruktoz vs 75 g glukoz; blok-dizayn yüksek-kalorili gıda vs non-food ipucu + açlık/yemek-isteği VAS + immediate-food vs delayed-money karar görevi; hormon 0/30/60 dk.
- **Wanting:** VAR (Fig2 kompozit iştah + FigS1 açlık/istek ayrı + Fig3 visual-cortex + FigS2 OFC ROI + WTP-proxy).
- **Intake:** YOK (gerçek ad-lib gıda alımı ölçülmedi; WTP-delayed yalnızca karar-proxysi, intake ile birleştirilmedi).
- **Neden R2:** Ö2'nin ikinci kurucu; wanting+fMRI birlikte → mini-ekstraksiyon aşağıda.

### R3. Ao vd. 2020 Nutr Res — liking/wanting + SONRAKİ ad-lib alım (İKİSİ BİRLİKTE; ters-yön)
- **Başlık:** Fructose vs glucose decreased liking/wanting and subsequent intake of high-energy foods in young women.
- **PMID:** 32516689 · **DOI:** 10.1016/j.nutres.2020.05.002 · **Dergi:** Nutr Res 2020;78:60-71
- **Tasarım:** çift-kör crossover, genç kadın n=59 (sağlıklı-ağırlık n=31 / fazla-kilo n=28), açlık-sonrası glukoz vs izoenerjetik fruktoz içeceği × 2 gün; liking + wanting skorları + 2 karar görevi + ardından ad-lib gıda alımı.
- **Wanting:** VAR (liking + wanting skorları, Fig/Tab).
- **Intake:** VAR (ölçülen ad-lib enerji alımı, Fig/Tab) — **bu listedeki wanting+intake'ı AYNI kohortta ölçen nadir kayıt.**
- **Neden R3:** Fruktoz (glukoza karşı) fazla-kilolularda liking+wanting'i AZALTTI ve tüm grupta enerji alımını AZALTTI (Ö2-yönünün TERSİ) → Ö4/null-aleyhte + Ö1-matriks tartışmasına doğrudan malzeme; Stage-3'te tam Fig-ekstraksiyonu zorunlu.

### R4. Kuzma vd. 2015 AJCN — 8-gün ad-lib enerji (intake-var / wanting-yok; izokalorik-NULL)
- **Başlık:** No difference in ad libitum energy intake in healthy men and women consuming beverages sweetened with fructose, glucose, or high-fructose corn syrup: a randomized trial.
- **PMID:** 26537945 · **DOI:** 10.3945/ajcn.115.116368 · **Dergi:** Am J Clin Nutr 2015;102(6):1373-80 (PMCID PMC4658464; NCT00475475 + NCT01424306)
- **Tasarım:** 2 randomize kontrollü çift-kör crossover: Çalışma-A n=9 (fruktoz/glukoz/aspartam) + Çalışma-B n=24 (fruktoz/glukoz/HFCS); 8 gün, SSB %25 tahmini-enerji (zorunlu), katı-gıda %125 sağlanıp ad-lib tartıldı.
- **Wanting:** YOK (VAS/kraving ölçülmedi).
- **Intake:** VAR (tartılan 8-gün toplam enerji): A: fruktoz %120±%10 vs glukoz %117±%12 vs aspartam %102±%15 (fruktoz/glukoz vs aspartam p<0.003 her biri; fruktoz-vs-glukoz p=0.462); B: fruktoz/HFCS/glukoz %116±%14/%16/%16 (p=0.880).
- **Neden R4:** En temiz izokalorik-intake NULL'u (T272 hattı MD −0.14 kg ile uyumlu yön); Ö4 + K5-ayrı-geçişe taşınır; wanting olmadığı için S01.9 geri-açılmasını tek başına kapatmaz.

### R5. Wölnerhanssen vd. 2015 PLoS One — rsFC + VAS + hormon (wanting-var / intake-yok; pilot)
- **Başlık:** Dissociable Behavioral, Physiological and Neural Effects of Acute Glucose and Fructose Ingestion: A Pilot Study.
- **PMID:** 26107810 · **DOI:** 10.1371/journal.pone.0130280 · **Dergi:** PLoS One 2015;10(6):e0130280 (PMCID PMC4481317)
- **Tasarım:** randomize plasebo-kontrollü çift-kör crossover, sağlıklı zayıf erkek n=12, fruktoz/glukoz/plasebo × 3 ayrı gün (≥7 gün ara); resting-state fMRI bazal-ganglia/limbik ağ + VAS + plazma glukoz/insülin/GLP-1/GIP.
- **Wanting:** VAR (Fig2 VAS: tokluk AUC 0-15 dk glukoz>fruktoz p=0.04; ileriye-dönük-tüketim glukoz<fruktoz p=0.017; açlık/doygunluk NS) + Fig5 rsFC (glukoz: sol kaudat/putamen + prekuneus/lingual > fruktoz; fruktoz: sol amigdala/hipokampus + sağ parahipokampus + OFC + presentral > glukoz) + Fig6 insülin-rsFC korelasyonu (r=0.65 p=0.02, çoklu-düzeltmesiz).
- **Intake:** YOK.
- **Neden R5:** Page/Luo'yu rsFC ekseninde tamamlar; n=12 pilot + korelasyon düzeltmesiz (K9 uyarısı) → Stage-3'te Fig2/Fig5/Fig6 + S1 Tablo doğrulanacak.

### R6. Evans vd. 2018 Front Nutr — yarı-katı matriks (matriks-doğrudan; wanting-var / intake-yok)
- **Başlık:** The Effect of Glucose or Fructose Added to a Semi-solid Meal on Gastric Emptying Rate, Appetite, and Blood Biochemistry.
- **PMID:** 30364080 · **DOI:** 10.3389/fnut.2018.00094 · **Dergi:** Front Nutr 2018;5:94 (PMCID PMC6191474)
- **Tasarım:** crossover, sağlıklı erkek n=7, 300 mL süt + 40 g yulaf (CON) vs +40 g glukoz (GLU) vs +40 g fruktoz (FRU); 2-saat VAS (açlık/tokluk/PFC) + 13C-nefes gastrik-boşalma.
- **Wanting:** VAR ama NULL (açlık p=0.136; tokluk p=0.432; PFC p=0.311 — Fig1/Fig2).
- **Intake:** YOK.
- **Neden R6:** S01.9 matriks-ekseni için kritik: sıvıda ayrışan şekerler yarı-katı matrikste SIFIRLANIYOR (T1/2: CON 159±51 vs GLU 197±46 vs FRU 198±67 dk, p=0.117) → Ö1 (matriks-baskın) lehine Fig-malzemesi; yazarın "matriks önemli" cümlesi iddia sayıldı, veri sayılmadı.

### R7. Yau vd. 2017 Nutrients — 3-gün fruktoz-yüklemesi + VAS (wanting-var / intake-yok)
- **Başlık:** The Effect of Short-Term Dietary Fructose Supplementation on Gastric Emptying Rate and Gastrointestinal Hormone Responses in Healthy Men.
- **PMID:** 28287413 · **DOI:** 10.3390/nu9030258 · **Dergi:** Nutrients 2017;9(3):258
- **Tasarım:** tek-kör randomize crossover, sağlıklı erkek n=10, 4 deneme (FS/FC/GS/GC: 3-gün 120 g/gün fruktoz-supplementi vs su-kontrolü × 36 g fruktoz vs 39.6 g glukoz-monohidrat challenge); 13C gastrik-boşalma + ghrelin/GLP-1/GIP/insülin + VAS Fig6.
- **Wanting:** VAR ama büyük ölçüde NULL (Fig6: açlık FS-vs-FC p=0.090 eğilim; tokluk NS; PFC'de supplement ana-etkisi p=0.027, post-hoc 30-50 dk FS<FC).
- **Intake:** YOK (gastrik-boşalma hızlanması FRU T1/2 59±13→51±10 dk p=0.004, GLU değişmedi — ama alıma köprü yok).
- **Neden R7:** Kısa-süreli fruktoz-maruziyeti adaptasyonu; wanting'e çevrilmeden mekanizma yazılmaz (K9).

### R8. Akut-şeker pilotu 2017 Nutrients — tipik-miktar 36 g (wanting-NULL / intake-yok)
- **Başlık:** The Acute Effects of Simple Sugar Ingestion on Appetite, Gut-Derived Hormone Response, and Metabolic Markers in Men.
- **PMID:** 28216550 · **DOI:** 10.3390/nu9020135 · **Dergi:** Nutrients 2017;9(2):135 (PMCID PMC5331566)
- **Tasarım:** tekrarlı-ölçüm pilot, sağlıklı erkek n=7, 5-kollu (su + 39.6 g glukoz-monohidrat + 36 g fruktoz + 36 g sukroz + kombine); 60-dk ghrelin/GIP/GLP-1/insülin/laktat + VAS Fig4.
- **Wanting:** VAR ama NULL (açlık deneme-etkisi p=0.337; tokluk p=0.455; PFC p=0.652 — Fig4a/b/c); GIP-farkına rağmen iştaha yansımadı (F+S vs G GIP-iAUC düşük p<0.05; GLP-1/ghrelin NS; laktat F/S/C>W+G p<0.05).
- **Intake:** YOK.
- **Neden R8:** Tipik-miktar dozunda (36 g) hormon-ayrışması ≠ wanting-ayrışması → doz-trifecta (G03 §5 borcu) için malzeme; n=7 + geniş BMI-aralığı (K9).

### R9. McKnight vd. 2026 Neuron — fruktoza-özgü bağırsak-beyin yolu (mekanistik; wanting-yok / intake-yok)
- **Başlık:** Attenuated hypothalamic response to fructose via a dedicated gut-brain pathway.
- **PMID:** 42269609 · **DOI:** 10.1016/j.neuron.2026.05.013 · **Dergi:** Neuron 2026
- **Tasarım:** Bu L1 diliminde başlık/özet-düzeyinde yakalandı; tam-metin Fig-doğrulaması Stage-3'e borç (bu dosyada Fig-sayısı YAZILMADI).
- **Wanting:** YOK (bu taramada doğrulanmış VAS/fMRI sayısı yok).
- **Intake:** YOK (ölçülen alım yok).
- **Neden R9:** Fruktoz-özgü vagal/hipotalamik yol iddiası; Ö2'ye mekanik aday ama wanting+intake köprüsü kurulmadan S01.9'a taşınmaz (kural + K12e ikame yasağı).

### R10. Martin & Lim 2025 Appetite — açlığa-bağlı tat-duyarlılığı (yöntemsel; wanting-operasyonel)
- **Başlık:** Selective increases in taste sensitivity to glucose as a function of hunger status.
- **PMID:** 39933656 · **DOI:** 10.1016/j.appet.2025.107901 · **Dergi:** Appetite 2025
- **Tasarım:** Bu L1 diliminde başlık-düzeyinde; VAS-tat kalibrasyonuna yöntem malzemesi; tam-metin Fig-doğrulaması Stage-3'e borç.
- **Wanting:** KISMEN (tat-duyarlılığı; S01.9 wanting-tanımına doğrudan eşdeğer DEĞİL — `tanimlar.md` Stage-3'te işlenecek).
- **Intake:** YOK.
- **Neden R10:** Açlık-durumunun glukoz-tat eşiğini seçici değiştirmesi, VAS-kalibrasyon heterojenliğine (K8 baz-ölçek) malzeme; düşük öncelik.

### Hariç (kural gereği, kayıt açılmadı)
- Alkol-kokteyl sıçan çalışması (PMID 42762106, DOI 10.1097/fbp.0000000000000901): TITLE_ABS'ta "brain/appetite" geçtiği için yakalandı ama S01.9 matriks-sorusu dışı (etanol-ödül, izokalorik-fruktoz-glukoz değil).
- Mindful-Eating derlemesi (PMID 40297675): derleme, Fig/Tab birincil-veri yok.
- Esrar/preprint kayıtları (DOI 10.64898/…): hakem-dışı + abstract-only → figür yok, kural gereği hariç (Stage-3'te hakemli-sürüm çıkarsa yeniden).
- 1993 FBP1-eksiklik kaydı (PMID 31804789): filtre-dışı yıla rağmen TITLE_ABS eşleşmesi; konjenital metabolizma, S01.9 dışı.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin)

### M1. R1 — Page vd. 2013 JAMA (PMID 23280226, PMCID PMC4076145) — Fig1A + Fig2/eTablo1 + Fig3/eTablo2 + Fig4 + metin-VAS

- **Sayıları tutan yer:** **Fig1A** (hipotalamik-CBF zaman-eksi + plazma-glukoz/insülin eğrileri; %95 CI barlı) + **Fig2 + eTablo1** (whole-brain FWE p<0.05-harita: glukoz-sonrası ↓ bölgeler vs fruktoz-sonrası ↓ bölgeler) + **Fig3 + eTablo2** (hipotalamus-tohumlu fonksiyonel-connectivity) + **Fig4** (insülin-Δ ↔ kaudat/putamen-CBF korelasyonu) + **VAS-sayıları METİNDE** (Fig'de VAS-paneli YOK — açıkça not edildi).
- **n:** randomize-crossover **n=20** (tümü Fig1A/Fig2/Fig3); **Fig4 n=19** (1 katılımcıda kan-örnekleme sorunu, lejantta belirtilmiş).
- **Sayılar (Fig/Tab/metinden, dağılım-ölçüsü aynen):**
  - **Satır-A — Wanting (VAS + beyin-proxy; intake ile BİRLEŞTİRİLMEDİ):**
    - VAS açlık-Δ (pre-post, glukoz-vs-fruktoz farkı): **+0.7 [%95 CI −0.4 ila +1.7], p=0.22 (NS)** — metin.
    - VAS tokluk-Δ farkı: **−0.9 [−2.1 ila +0.2], p=0.09 (NS)** — metin.
    - VAS doygunluk-Δ farkı: **−1.0 [−2.3 ila +0.4], p=0.15 (NS)** — metin.
    - Glukoz-içi: tokluk **+1.6 p=0.005**, doygunluk **+1.2 p=0.03**; Fruktoz-içi: tokluk **+0.7 p=0.20 (NS)**, doygunluk **+0.3 p=0.64 (NS)** — metin (glukozda VAS-artışı var, fruktozda yok; ama gruplar-arası fark NS → aşırı-okuma yasak).
    - Hipotalamik-CBF ana-etki (Fig1A, tüm zamanlar): **glukoz −5.45 vs fruktoz +2.84 mL/g/dk; fark 8.3 [1.87–14.70], p=0.01**; bazal: 39.7 (SD 2) vs 38.6 (SD 4) (fark yok); 15-dk: glukoz **−6.84 [−11.85 ila −1.84] p=0.008** vs fruktoz **+5.10 [−0.67 ila +10.88] p=0.08 (NS)**.
    - Whole-brain (Fig2/eTablo1, FWE p<0.05): glukoz-sonrası ↓ **hipotalamus/talamus/insula/anterior-singulat/striatum**; fruktoz-sonrası ↓ **talamus/hipokampus/posterior-singulat/fusiform/visual-korteks**; **direkt fruktoz-vs-glukoz whole-brain kontrastı FWE-düzeltmeden sonra ANLAMLI DEĞİL** (keşifsel-seri uyarısı).
    - Connectivity (Fig3/eTablo2): glukoz hipotalamus↔talamus+kaudat+putamen ↑; fruktoz hipotalamus↔talamus ↑ (striatum YOK).
  - **Satır-B — Intake (ölçülen gıda; wanting ile BİRLEŞTİRİLMEDİ):**
    - **ÖLÇÜLMEDİ — Fig/Tab YOK.** Ad-lib öğün, tartı, kcal/g kaydı yok. Bu nedenle S01.9 geri-açılma (wanting + intake birlikte) bu makaleyle KAPANMAZ.
- **S01.9 hükmü:** Ö2-yönünde beyin-ayrışması VAR ama VAS-farkı NS + intake YOK → fruktoz-özgüllüğü iddiası ÜRETMEZ; Ö1-matriks testine zemin (izole-içecek, matriks-eşleşmesi yok); K5'e null-malzeme olarak da taşınır (VAS-null + direkt-kontrast-null).

### M2. R2 — Luo vd. 2015 PNAS (PMID 25941364) — Fig2 + FigS1 + Fig3 + FigS2/TabS2

- **Sayıları tutan yer:** **Fig2** (2×2 içecek×ipucu kompozit-iştah + WTP-delayed) + **FigS1** (açlık ve yemek-isteği ayrı paneller, aynı örüntü) + **Fig3** (whole-brain içecek×ipucu visual-korteks) + **FigS2 + TabS2** (8-ROI gıda-vs-nonfood: sol-OFC + sol-ventral-striatum) + içecek-beğenilirliği metinde.
- **n:** çift-kör crossover **n=24** (tümü Fig2/Fig3/FigS2); **su-karşılaştırması + beğenilirlik alt-örneklemi n=18** (metinde).
- **Sayılar (Fig/Tab/Suppl'dan, dağılım-ölçüsü aynen):**
  - **Satır-A — Wanting (skor + fMRI; intake ile BİRLEŞTİRİLMEDİ):**
    - Kompozit iştah (açlık+yemek-isteği, Fig2; 2×2 ANOVA): içecek-ana-etki **F(1,23)=5.851 p=0.024 (fruktoz>glukoz)**; ipucu-ana-etki **F(1,23)=12.393 p=0.002 (gıda>non-food)**; etkileşim **F p=0.12 (NS**, yön fruktozda gıda/non-food ayrışması lehine).
    - Açlık ve istek ayrı (FigS1, keşifsel): aynı örüntü (birleşik-p verilmedi, ayrı-p FigS1'de).
    - İçecek-beğenilirliği (karıştırıcı-kontrol, metin): fruktoz-vs-glukoz **−0.389±0.325, t(1,17)=−1.197 p=0.248 (NS, n=18)** → lezzet-farkı wanting-farkını açıklamıyor (matriks-karıştırıcısına kısmi kontrol).
    - Whole-brain içecek×ipucu (Fig3, Z>2.3 p<0.05-düzeltilmiş, n=24): **visual-korteks gıda-ipucu yanıtı fruktoz>glukoz**.
    - ROI (FigS2, 8-bölge; içecek×bölge F(7,161)=2.698 p=0.011; bölge-ana-etki F=7.113 p<0.001): **sol-OFC t(1,23)=2.909 p=0.008**; sol-ventral-striatum **t=2.070 p=0.050 (marjinal)**; diğer 6 ROI'de benzer fark YOK.
  - **Satır-B — Intake (ölçülen gıda; wanting/WTP ile BİRLEŞTİRİLMEDİ):**
    - **Gerçek ad-lib gıda alımı ÖLÇÜLMEDİ — intake-Fig/Tab YOK.**
    - Karar-proxysi (WTP-delayed, Fig2 ikinci panel — INTAKE DEĞİL, ayrı satırda tutuldu): fruktoz-vs-glukoz **+1.45±0.45 dolar Z=2.305 p=0.015**; karma-lojistik **+1.23±0.24 dolar Z=2.278 p<0.0227**; su-karşılaştırması (n=18): glukoz-vs-su **Z=−2.245 p=0.025 (azalma)**, fruktoz-vs-su **Z=−0.346 p>0.05 (NS)**.
- **S01.9 hükmü:** Ö2-yönünde wanting+fMRI+WTP üçlüsü UYUMLU (fruktoz>glukoz) ama gerçek-intake YOK → T281 gereği geri-açılma KAPANMAZ; WTP intake-sütununa TAŞINMAZ (proxy-intake ikamesi yasak); Stage-3'te R3 (gerçek-intake) ile çaprazlanacak.

## SONUÇ (S01.9'a geçiş)

- **Wanting-intake birlikte mi:** HAYIR (top-2'de ikisi de wanting-var/intake-yok; listedeki TEK birlikte-kayıt R3 Ao-2020, üstelik ters-yön) → Ö2 tek-başına S01.9'u kapatmaz; R3 + R4 Stage-3 Fig-doğrulamasına borç.
- **Fruktoz-özgüllüğü var mı:** KISMEN (Page: beyin-ayrışması var + VAS-null + direkt-kontrast-null; Luo: wanting+fMRI+WTP uyumlu ama n=24 + gerçek-intake yok) → Ö2 "izole-fruktoz farklı" kısmi-destek, Ö4-null (R4 + R6 + R8 VAS-null'ları) ile dengede; K5-ayrı-geçiş ZORUNLU.
- **Matriks notu:** R6 yarı-katıda farkın sıfırlanması Ö1-matriks lehine ilk Fig-malzemesi; ama NOVA/ED/sıvı-katı trifecta'sı (hangi-gıda/doz/gecikme) bu dosyada KAPALI DEĞİL → G03 §5 borcu VA'ya kalır.
- **Sonraki:** L2 + L3 (plan) + zorunlu ayrı K5/K5b; bu dosya L1 taramasıdır, iddia-defterine iddia YAZILMADI; GLP-1×fruktoz etkileşimi bu L1'de YOK (L2'ye borç, NCT03500484 yokluk-hükmü tavanı korunur).
- **VA notu:** R3-Fig (liking/wanting + ad-lib kcal, grup×BMI) + R4-Tab (8-gün %E) Stage-3 figür-doğrulamaya borç; R9/R10 tam-metin Fig-borcu ile düşük öncelik.
