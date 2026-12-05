# VA-196 UNIFORM WITHDRAWAL — TEK-SORGU TARAMASI (T359 VA-196 L2) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga yeniden okunmadı (T298/1205-1206 + peer-1213 + T303/1221-1222; aynı Fig'e yeni iddia no yok); yeni dosya.
> Kural: figures+supplements only, never abstracts. Şablon: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: PROSPEKTİF-WITHDRAWAL (withdrawal/treatment-withdrawal maruziyeti + regain/weight sonlanımı + trial/randomized/cohort tasarım üçlüsünün AYNI kohortta Fig/Tab joint'i) + **WITHDRAWAL-TAVANI (withdrawal-regain doğal-plato-kanıtı DEĞİL; randomize-withdrawal ≠ gözlemsel-bırakma)** + **R1-TAVANI (R1-ayarsız-kontrast nedensel-kanıt DEĞİL)**. Her satırda uygulandı.
> Tek-çalışma değil; arama-tur kaydıdır.

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Başlık:** VA-196 — prospektif-withdrawal TEK arama-dizesi taraması (withdrawal-kontrast: SURMOUNT-4/STEP-1-ext + NWCR/LookAHEAD zemini)
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-04
- **DOI / PMID:** yok (tarama kaydı; aday PMID'ler TARAMA'da)
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 (UTC) / T359-VA-196-L2 worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma Fig sayısı yok)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (Fig-düzeyinde doğrulanmış withdrawal → regain joint'i yok)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi (L-kayıt; L1–L10 biyoloji katmanına bulgu taşınmaz)
- **İlgili hipotez kartı/kartları:** yok (gather-only; H-kartına bulgu taşınmaz)
- **Rakip model bağlantısı:** yok (M-EBM/M-CIM ayrımı yapılmadı)
- **Tavan notu (tüm satırlara uygulanır):** **WITHDRAWAL-TAVANI** — withdrawal-sonrası regain eğrisi doğal-plato kanıtı DEĞİL; randomize-withdrawal (ilaç→plasebo re-randomizasyon) ≠ gözlemsel bırakma/non-random stop; abstract bırakma-oranı Fig-regain sayısı DEĞİL; Fig/supplement eğrisi görülmeden plato/şekil hükmü YOK. **R1-TAVANI** — R1-ayar-durumu etiketsiz kontrast nedensel-kanıt DEĞİL; R1-ayarsız tablo nedensellik taşımaz; R1-uneliminated ayrı-satırda tutulur, senteze taşınmaz. Her satırda WITHDRAWAL-TAVANI + R1-TAVANI uygulandı (tablo son sütunu).

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `(withdrawal OR "treatment withdrawal") AND TITLE_ABS:(regain OR weight) AND TITLE_ABS:(trial OR randomized OR cohort)`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%28withdrawal%20OR%20%22treatment%20withdrawal%22%29%20AND%20TITLE_ABS%3A%28regain%20OR%20weight%29%20AND%20TITLE_ABS%3A%28trial%20OR%20randomized%20OR%20cohort%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 6090
- **Tarih (UTC):** 2026-11-04 (hitCount anlıktır; indeks değişir)
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core (ilk sayfa) · **cursorMark:** `*` (ilk sayfa)
- **Not:** İlk kloz `(withdrawal OR "treatment withdrawal")` TITLE_ABS-kısıtsızdır; `weight + trial` çok-yaygın terimlerdir. Bu yüzden 6090 isabetin çoğu yanlış-pozitiftir: çalışma-çekilmesi (study-withdrawal/dropout), yoksunluk-semptomu (withdrawal-symptoms, örn. #22 UPF-yoksunluğu), ilaç-dışı alanlar. `regain` literali başlıkta azınlıktadır. Omurga-kesişimi: #3/#10/#15/#18/#25 T298-L2 ızgarasıyla örtüşür — bu turda YENİDEN OKUNMADI, yalnızca grid-vuruşu olarak listelendi.

---

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). Withdrawal-maruziyeti + regain/weight-sonlanımı + trial/randomized/cohort tasarım üçlüsü arandı (T359 §0 prospektif-withdrawal tanımı).
- **n:** sorgu-hitCount **6090** + ilk-25 dilimi başlık+meta düzeyinde elendi.
- **Süre:** tarama-anlık (2026-11-04).
- **Maruziyet / müdahale:** yok (tarama).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tarama düzeyi).
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış withdrawal → regain joint'i var mı?" → **YOK (withdrawal-YOK, Fig-düzeyi, bu tur)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList.result[].id/title/journal` + `doi/pmid/pmcid` + `isOpenAccess/inPMC` üstverisi). Tam-metin/Fig okunmadı.
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok).

### Tasarım kontrol listesi
Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür taraması).
> Not: bu kayıt prospektif-withdrawal taraması olduğundan §3.3/§3.4 işletilmedi.

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz; her satırda WITHDRAWAL-TAVANI + R1-TAVANI)

| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) | WITHDRAWAL-TAVANI + R1-TAVANI |
|---|---|---|---|---|---|---|---|
| 1 | PMC13643368 | 2026 | Preventing Weight Regain After GLP-1 Therapy Discontinuation: A Pilot Randomized Controlled Trial (Hollis-Hansen) | Obes Sci Pract | yok (PMC) | ELENMEDİ-ancak-SAYILMADI (en-yakın prospektif-withdrawal adayı: pilot RKÇ; inPMC=Y, OA=Y): başlık üçlüyü kuruyor görünüyor ancak Fig/supplement okunmadan withdrawal-sayısı YOK | uygulanır — randomize-withdrawal adayı olsa dahi Fig-borcu; Fig-eğrisi görülmeden plato-hükmü YOK (WITHDRAWAL-TAVANI); R1-ayar-durumu bilinmiyor, nedensellik YOK (R1-TAVANI) |
| 2 | MED:42507673 | 2026 | REST trial study protocol: semaglutide withdrawal → cardiometabolic + energy-balance physiology | PLoS One | 10.1371/journal.pone.0354237 | ELENDİ: protokol (sonuç Fig'i yok; inPMC=Y OA=Y ama bu turda açılmadı) | uygulanır — protokol-sayısı kanıt DEĞİL; withdrawal-eğrisi yok (WITHDRAWAL-TAVANI); R1-ayar değerlendirilemedi (R1-TAVANI) |
| 3 | MED:42941232 | 2026 | Weight Regain After Discontinuation of GLP-1 and GIP/GLP-1 RAs: Systematic Review (Marchetti) | Metabolites | 10.3390/metabo16100757 | ELENDİ: derleme (birincil withdrawal-Fig'i değil); T298-L2 ızgara-örtüşümü — omurga-yasağı gereği YENİDEN OKUNMADI | uygulanır — derleme-seviyesi; ilaç-karışık havuz doğal-plato-hükmü ÜRETEMEZ (WITHDRAWAL-TAVANI); R1-ayar havuzda kurulamaz (R1-TAVANI) |
| 4 | MED:42733607 | 2026 | Adaptive maintenance after incretin-induced weight loss (van Bruggen) | Obes Pillars | 10.1016/j.obpill.2026.100327 | ELENDİ: paradigma/görüş-ağırlıklı (continue-or-stop çerçevesi); birincil withdrawal-kontrast Fig'i başlıkta yok | uygulanır — çerçeve-yazısı plato-kanıtı DEĞİL (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 5 | PPR:PPR1183969 | 2026 | Appetite Dysregulation as Driver of Weight Regain After GLP-1RA (preprint SR) | — (preprint) | 10.20944/preprints202604.1938.v1 | ELENDİ: preprint derleme; birincil prospektif-withdrawal Fig'i yok | uygulanır — preprint + derleme nedensel-kanıt DEĞİL; plato-hükmü YOK (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 6 | MED:42831032 | 2026 | Weight nadirs + regain during 3y tirzepatide, prediabetes (Aronne) | Obes Pillars | 10.1016/j.obpill.2026.100333 | ELENDİ: idame-İÇİ regain (tedavi-sürerken nadir-sonrası seyir); withdrawal-maruziyeti YOK | uygulanır — on-treatment regain withdrawal-kontrastı DEĞİL; plato-taşıması YASAK (WITHDRAWAL-TAVANI); R1-ayar bu soruda kurulmadı (R1-TAVANI) |
| 7 | MED:42921178 | 2026 | Durability After Discontinuation in HIV-Associated Lipohypertrophy: Phase 2b RCT (semaglutide) | Open Forum Infect Dis | 10.1093/ofid/ofag631 | ELENMEDİ-ancak-SAYILMADI (randomize-kesinti adayı: faz-2b çift-kör; inPMC=Y OA=Y): popülasyon HIV-lipohipertrofisi; Fig/supplement okunmadan withdrawal-sayısı YOK | uygulanır — Fig-borcu; popülasyon-özgüllüğü plato-genellemesine taşınamaz (WITHDRAWAL-TAVANI); R1-ayar-durumu Fig'den doğrulanmadı (R1-TAVANI) |
| 8 | MED:42588312 | 2026 | Structured Exercise During/After Incretin Discontinuation: Narrative Review | Healthcare | 10.3390/healthcare14152345 | ELENDİ: narrative review (birincil withdrawal-eğrisi yok) | uygulanır — derleme plato-kanıtı DEĞİL (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 9 | MED:41838032 | 2026 | Weight Regain Reverses CR Benefits: CALERIE-2 post-hoc (IGF-1 pathway) | Diabetes Care | 10.2337/dc25-1911 | ELENDİ: maruziyet uyumsuz (kalorik-restriksiyon-sonrası regain; ilaç-withdrawal DEĞİL) | uygulanır — CR-regain ilaç-withdrawal'a taşınamaz (WITHDRAWAL-TAVANI); R1-ayar bu maruziyette kurulmadı (R1-TAVANI) |
| 10 | MED:41284285 | 2026 | Cardiometabolic Change by Weight Regain on Tirzepatide Withdrawal: SURMOUNT-4 post-hoc (Horn) | JAMA Intern Med | 10.1001/jamainternmed.2025.6112 | GRID-VURUŞU-ancak-YENİDEN-OKUNMADI: T298-L2 KAYIT-2 Fig-doğrulamalı çekirdekle örtüşür; omurga-yasağı gereği sayı TEKRAR YAZILMADI | uygulanır — bu turda Fig-açılmadı; plato-hükmü bu kayda TAŞINMADI (WITHDRAWAL-TAVANI); tabaka randomize DEĞİL, R1-ayar Fig-borcu (R1-TAVANI, ayrı detay kayda bakılır) |
| 11 | MED:42479940 | 2026 | Naltrexone/bupropion for Weight Maintenance After Behaviour Program | Clin Obes | 10.1111/cob.70099 | ELENDİ: idame-RKÇ (davranış-programı-sonrası idame; ilaç→plasebo withdrawal-kontrastı YOK) | uygulanır — idame-etkisi withdrawal-regain DEĞİL (WITHDRAWAL-TAVANI); R1-ayar değerlendirilemedi (R1-TAVANI) |
| 12 | MED:42534203 | 2026 | Post-cessation Weight Regain After Weight Management Meds: SR-MA (Patel) | Cureus | 10.7759/cureus.111786 | ELENDİ: derleme/meta-analiz (birincil Fig değil) | uygulanır — havuz-tahmini molekül-özgü plato-hükmü ÜRETEMEZ (WITHDRAWAL-TAVANI); R1-ayar havuzda kurulamaz (R1-TAVANI) |
| 13 | PMC13443650 | — | Semaglutide in Clozapine-Treated Schizophrenia + Obesity: RCT | Eur Psychiatry | yok (PMC) | ELENDİ: birincil kilo-kaybı RKÇ'si (withdrawal-sonrası izlem başlıkta yok) | uygulanır — endikasyon-özgül popülasyon; withdrawal-eğrisi YOK (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 14 | MED:42978208 | 2026 | Next-gen incretin therapeutics (pipeline review) | Expert Opin Pharmacother | 10.1080/14656566.2026.2760042 | ELENDİ: pipeline-derlemesi (paywalled, inPMC=N; withdrawal-kontrast Fig'i yok) | uygulanır — pipeline-özeti kanıt DEĞİL (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 15 | MED:42060800 | 2026 | Semaglutide STEP 1–5 review (Khanna) | Indian J Pharmacol | 10.4103/ijp.ijp_686_25 | ELENDİ: narrative review (STEP-programı); T298-L2 KAYIT-8 örtüşümü — YENİDEN OKUNMADI | uygulanır — derleme plato-hükmü ÜRETEMEZ (WITHDRAWAL-TAVANI); R1-ayar kurulamaz (R1-TAVANI) |
| 16 | MED:42830762 | 2026 | ATTAIN-HYPERTENSION: orforglipron phase-3 design/baseline | Am J Prev Cardiol | 10.1016/j.ajpc.2026.101783 | ELENDİ: tasarım/temel-karakteristik (regain-sonuç Fig'i yok) | uygulanır — tasarım-kaydı sayı DEĞİL (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 17 | MED:42712125 | 2026 | GRABS Trial Rationale/Design/Baseline (post-bariatric GLP-1RA) | Diabetes Obes Metab | 10.1111/dom.71320 | ELENDİ: protokol/tasarım (sonuç Fig'i yok) | uygulanır — protokol plato-kanıtı DEĞİL (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 18 | MED:41909366 | 2026 | Weight Regain After GLP-1 Discontinuation: editoryal (Quimbayo-Cifuentes) | Cureus | 10.7759/cureus.104259 | ELENDİ: görüş/editoryal (birincil veri YOK); T298-L2 KAYIT-6 örtüşümü — YENİDEN OKUNMADI | uygulanır — birincil-verisiz yazı plato-kanıtı DEĞİL (WITHDRAWAL-TAVANI); R1-ayar uygulanamaz (R1-TAVANI) |
| 19 | MED:42769739 | 2026 | Long-Term Outcomes + Real-World Tirzepatide: SR | Cureus | 10.7759/cureus.114962 | ELENDİ: derleme + gerçek-dünya karışımı (randomize-withdrawal Fig'i yok) | uygulanır — gerçek-dünya bırakma randomize-withdrawal DEĞİL (WITHDRAWAL-TAVANI); R1-ayar kurulamaz (R1-TAVANI) |
| 20 | MED:41833473 | 2026 | Discontinuation of incretin-based therapies: complexity (Avogaro) | Eur J Intern Med | 10.1016/j.ejim.2026.106833 | ELENDİ: derleme/görüş (paywalled, inPMC=N; Fig-borcu) | uygulanır — Fig-borcu; plato-hükmü YOK (WITHDRAWAL-TAVANI); R1-ayar bilinmiyor (R1-TAVANI) |
| 21 | MED:42256676 | 2026 | Weight maintenance after discontinuation of GLP-1 therapies (Moiz) | EClinicalMedicine | 10.1016/j.eclinm.2026.103992 | ELENDİ: derleme-düzeyi (tam-metin bu turda açılmadı; birincil-eğri doğrulanmadı → Fig-borcu) | uygulanır — Fig-borcu; eğri-şekli hükmü YOK (WITHDRAWAL-TAVANI); R1-ayar doğrulanmadı (R1-TAVANI) |
| 22 | MED:42722153 | 2026 | UPF restriction → withdrawal symptoms (secondary analysis RCT) | Clin Nutr ESPEN | 10.1016/j.clnesp.2026.105105 | ELENDİ: terim-kirliliği — `withdrawal` = yoksunluk-semptomu (sonlanım semptom, regain DEĞİL) | uygulanır — semptom-withdrawal kilo-withdrawal DEĞİL; taşınamaz (WITHDRAWAL-TAVANI); R1-ayar bu soruda kurulmadı (R1-TAVANI) |
| 23 | MED:42736522 | 2026 | Real-World Evidence: adherence/tolerability/access (Kassem) | Diabetes Obes Metab | 10.1111/dom.71293 | ELENDİ: gerçek-dünya derlemesi (withdrawal-kontrast Fig'i yok) | uygulanır — adherens-bırakma randomize-withdrawal DEĞİL (WITHDRAWAL-TAVANI); R1-ayar yok (R1-TAVANI) |
| 24 | MED:40691794 | 2025 | Trajectory after drug discontinuation in anti-obesity meds (Wu) | BMC Med | 10.1186/s12916-025-04200-0 | ELENDİ: derleme-düzeyi (trajektori-özeti; bu turda tam-metin açılmadı → Fig-borcu) | uygulanır — Fig-borcu; model-özet eğri ÖLÇÜLMÜŞ-eğri DEĞİL (WITHDRAWAL-TAVANI); R1-ayar doğrulanmadı (R1-TAVANI) |
| 25 | MED:40903801 | 2025 | SURMOUNT-4 HRQoL (Gibble) | Obesity | 10.1002/oby.70011 | ELENDİ (yan-sonlanım): PRO-analizi, kilo-mekaniği DEĞİL; T298-L2 KAYIT-5 örtüşümü — YENİDEN OKUNMADI | uygulanır — PRO-seyri regain-eğrisi DEĞİL (WITHDRAWAL-TAVANI); R1-ayar bu analizde kurulmadı (R1-TAVANI) |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı. En-yakın adaylar #1 (pilot RKÇ) ve #7 (HIV-lipohipertrofi faz-2b) dahi Fig/supplement görülmeden sayılmadı. `treatment withdrawal` literali ilk-25 başlıkta ayrıca yakalanmadı (tümü `withdrawal/discontinuation/cessation/maintenance` varyantı).
WITHDRAWAL-TAVANI + R1-TAVANI tüm 25 satırda uygulandı (son sütun); faz-etiketi Fig/protokolden doğrulanmadan fazlar arası taşıma yapılmadı.

---

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok (withdrawal dozu Fig'de kurulmadı)
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok (tarama; kohort-kayıp Fig-düzeyinde çekilmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1)
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount=6090 geçerlidir, indeks zamanla değişir.
- **Geri çekilme:** tarama düzeyinde çekilmedi (aday Fig yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=6090 olan TEK-string taramada ilk-25'te doğrulanmış withdrawal → regain Fig/Tab joint'i **YOK (withdrawal-YOK, Fig-düzeyi, bu tur)**. Terim-kirliliği baskındır: `trial/randomized/cohort` akut + sekonder-analiz + protokol + tasarım-temel + gerçek-dünya-derlemesi çeker; `withdrawal` çalışma-çekilmesi + yoksunluk-semptomu anlamında geçer; derleme/protokol/preprint karışır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, withdrawal-sonrası regain'in yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış üçlünün bu TEK-sorguda ilk-25'te başlık+meta taramasıyla bulunamadığını gösterir. #1 pilot-RKÇ (GLP-1-kesinti-sonrası regain-önleme) ve #7 faz-2b kesinti-RKÇ (HIV-lipohipertrofisi) başlık-uyumludur ancak Fig/supplement okunmadan etki kurulamaz. #6 idame-içi-regain withdrawal-kontrastı DEĞİL (WITHDRAWAL-TAVANI). #9 CR-regain ilaç-withdrawal'a taşınamaz. #22 semptom-withdrawal kilo-withdrawal DEĞİL. #10/#25 SURMOUNT-4 ailesi omurga-yasağı gereği bu turda yeniden okunmadı — sayıları ayrı detay kayıttadır, buraya taşınmadı.
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** Fig-düzeyinde maruziyet-sonuç çifti görülmedi; aynı-popülasyon withdrawal × regain joint figürü yok; WITHDRAWAL-TAVANI + R1-TAVANI uygulanmadan nedensellik kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — Fig-düzeyinde yön-testi yok; withdrawal-önceliği abstract-iddiasından kurulamaz.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK; Fig-düzeyi sıfır).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Sorgu ilk-klozu TITLE_ABS-kısıtsızdır; `weight + trial` çok-yaygın olduğundan 6090 isabetin çoğu yanlış-pozitiftir. (2) 6090 isabetin yalnızca ilk-25'i başlık+meta ile elendi; 6065 isabet tek-tek elenmedi. (3) En-yakın adaylar #1 (pilot RKÇ, hasSupp bilinmiyor) ve #7 (faz-2b, OA) Fig-borcu taşır; withdrawal sayılmaz. (4) Omurga + mevcut-va196-kayıtları bilerek okunmadı (görev yasağı); zincir-bağı kurulmadı. (5) `treatment withdrawal` literali ilk-25 başlıkta ayrıca 0 vuruş verdi — çekirdek SURMOUNT-4/STEP-4 kayıtları bu dizeye başlıkta `withdrawal` ile değil `discontinuation/maintenance` ile takılır.
- **İstatistik sorunları:** hitCount anlıktır; abstract-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## WITHDRAWAL-SAYIM (WITHDRAWAL-TAVANI + R1-TAVANI)
- **withdrawal-count (Fig-düzeyinde doğrulanmış):** 0 — **withdrawal-YOK (Fig-düzeyi, bu tur)**
- **Figür-kontrol adayı (sayılmadı):** 2 (#1 Hollis-Hansen 2026 pilot RKÇ, GLP-1-kesinti-sonrası regain-önleme — yalnızca başlık uyumu; Fig/supplement görülmeden withdrawal sayılmaz) + 1 randomize-kesinti adayı (#7 HIV-lipohipertrofisi faz-2b — popülasyon-özgül, Fig-borcu) + derleme/protokol (#2 protokol, #3/#5/#8/#12/#15/#18/#19/#20/#21/#24 derleme, #16/#17 tasarım, #6 idame-içi, #9 CR-maruziyeti, #22 semptom-terimi)
- **Omurga-örtüşümü (yeniden okunmadı, sayılmadı):** #10 Horn SURMOUNT-4 post-hoc + #25 Gibble SURMOUNT-4 PRO + #3 Marchetti SR + #15 Khanna STEP-derlemesi + #18 Quimbayo editoryali (T298-L2 ızgarası; sayılar ayrı detay kayıtlarda)
- **WITHDRAWAL-TAVANI uygulaması:** tüm 25 satırda uygulandı (tablo son sütun); withdrawal-regain doğal-plato-kanıtı sayılmadı; randomize-withdrawal ≠ gözlemsel-bırakma ayrımı Fig/protokolden doğrulanmadan taşınmadı. Fig görülse dahi plato-şekil-hükmü tavan-aşımı değil tavan-belirtimidir.
- **R1-TAVANI uygulaması:** tüm 25 satırda uygulandı; R1-ayar-durumu etiketsiz hiçbir satır nedensel-kanıt sayılmadı; R1-uneliminated ayrı-satırda tutuldu.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #1 PMC13643368 (pilot RKÇ, OA + inPMC=Y — Fig + supplement withdrawal-regain kontrolü için aday, bu turda okunmadı); #7 PMID 42921178 (faz-2b kesinti, OA — popülasyon-tavanı notuyla Fig-borcu); #24 PMID 40691794 (BMC Med trajektori — Fig-borcu kapatılınca)
- **Açtığı veri açığı:** ilaç-withdrawal → regain hızının aynı-popülasyon Fig joint'iyle gösterilmesi açığı sürüyor; `withdrawal` terim-kirliliği + `weight+trial` yaygınlığı nedeniyle gıda-ilaç-özgül sorgu-iyileştirmesi ayrı tur konusu (bu görev TEK-sorgu ile sınırlı)

## SONRAKİ ADIM (bu turda yapılmadı)
1. #1 pilot-RKÇ için tam-metinsel Fig + supplement withdrawal-regain kontrolü (R1-ayarıyla).
2. Gerekirse cursorMark ile 26–6090 taraması (bu tur kapsam dışı — exactly ONE string, first-25 screen).
