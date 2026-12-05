# S01.22 L2 SEMPTOM-ALIM ARAMA — Europe PMC (2026-11-04)

**Tur:** 286 · **Soru:** S01.22 fruktoz malabsorpsiyonu: nefes-testi ile semptom ve alım/BMI ayrışabilir mi? (S01.20-sonrası ikincil soru)
**Plan:** `01_SORULAR/tur-286-fruktoz-malabsorpsiyon-s01-22-PLAN.md` (operasyonel tanımlar: malabsorpsiyon = yük-sonrası nefes-H2 artışı ≥20 ppm, metan-üreticilerde CH4 ayrı, H2-üretmeyen ~%15 ayrı; eşik-doz = tek-challenge gramı 25g vs 50g ayrı sütun; nefes-testi = H2/CH4 geçerliği, semptom-korelasyonu ayrı, alım/obezite-korelasyonu ayrı; mekanizma-köprüsü = malabsorpsiyon→GI-semptom fenotip vs malabsorpsiyon→alım/BMI mekanizma ayrı hüküm)
**Kural:** figürler + supplementler, asla abstract. Yazar cümlesi iddia sayılır, veri sayılmaz. **Semptom-korelasyonu ve alım/BMI-korelasyonu ayrı satırlarda; fenotip ile mekanizma asla birleştirilmez.**
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (VERİ-sayıları Fig/Tab/supplementten, abstract'tan değil ilkesi bu taramaya uygulandı).

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(fructose) AND TITLE_ABS:(breath) AND TITLE_ABS:(symptom OR intake OR BMI OR obesity)
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(fructose)%20AND%20TITLE_ABS:(breath)%20AND%20TITLE_ABS:(symptom%20OR%20intake%20OR%20BMI%20OR%20obesity)%20AND%20FIRST_PDATE:[2010-01-01%20TO%202026-12-31]&format=json&pageSize=25&resultType=core`
- **Tarih:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2010-01-01 TO 2026-12-31]` (≈ 2010–2026; plan L2 filtresi)
- **hitCount:** **65** (resultType=core, ilk dilim pageSize=25 çekildi; sıralama Europe PMC varsayılan relevance)
- **Not:** Bu dosyada YALNIZCA L2 çalıştırıldı. L1/K5/K5b bu dosyada ÇALIŞTIRILMADI (plana göre Dalga-A/B ayrı geçişler). Bu tarama iddia-defterine iddia YAZMAZ.

## SIRALAMA İLKESİ (S01.22)

Nefes-H2/CH4 + eşik-doz (25g vs 50g, H2-eşiği Fig/Tab) + semptom (intolerans/GI-semptom Fig/Tab) ve alım/BMI (habitüel-fruktoz g/gün + antropometri/BIA/BMI Fig/Tab) İKİSİNİ AYRI SATIRDA taşıyanlar üstte; semptom-tek-başına ve alım/BMI-tek-başına açıkça etiketlendi; derleme/hayvan/mekanistik alta; abstract-only kayıtlar hariç (kural). Fenotip (semptom) mekanizma (alım/BMI) ile birleştirilmedi.

## ADAYLAR (8, S01.22 relevans sırasıyla)

### R1. Faria vd. 2026 Arq Gastroenterol — adolesan adipozite-köprüsü (İKİ SATIR BİRLİKTE; ters-yön null)
- **Başlık:** IS THERE A RELATIONSHIP BETWEEN INTESTINAL FRUCTOSE MALABSORPTION, GASTROINTESTINAL SYMPTOMS AFTER FRUCTOSE OVERLOAD, AND BODY ADIPOSITY IN ADOLESCENTS?
- **PMID:** 42207072 · **DOI:** 10.1590/s0004-2803.24612025-078 · **Dergi:** Arq Gastroenterol 2026;63:e25078 (PMCID PMC13200566, OA)
- **Tasarım:** kesitsel gözlemsel, asemptomatik adolesan n=37 (10-19y), fruktoz 1g/kg max 50g + laktuloz 10g 1 hafta arayla, 8 nokta 180 dk + 24sa semptom, habitual-diyet anketi + antropometri + BIA + zonulin.
- **Semptom:** VAR (Tablo1 + Kappa; Fig değil Tab) — detay mini-ekstraksiyonda Satır-A.
- **Alım/BMI:** VAR (Tablo2 BIA/BMI + habitual g/gün + Tablo3 zonulin; Fig1 laktuloz-H2 AUC) — detay Satır-B.
- **Neden R1:** Ö3/Ö4 + FALSİFİKATÖR'ün doğrudan testi (alım/BMI farkı YOKSA mekanizma ölür); S01.20 hattına köprü → mini-ekstraksiyon aşağıda.

### R2. Kwiecien vd. 2021 Nutrients — çocuk FGID semptom-null (semptom-satırı null, alım-satırı eksik)
- **Başlık:** No Correlation between Positive Fructose Hydrogen Breath Test and Clinical Symptoms in Children with Functional Gastrointestinal Disorders: A Retrospective Single-Centre Study.
- **PMID:** 34445050 · **DOI:** 10.3390/nu13082891 · **Dergi:** Nutrients 2021;13(8):2891 (PMCID PMC8401680, OA)
- **Tasarım:** retrospektif tek-merkez, FGID Rome IV n=323 (2-18y, ort 10.7±4.3), fruktoz 1g/kg max 25g, Gastrolyzer 0/30/60/120/180 dk, pozitiflik >20 ppm.
- **Semptom:** VAR ama NULL (Tablo2 tüm semptomlar p>0.05 + Tablo3 FGID-alttip dağılımı ns + Fig1 frekans) — detay Satır-A.
- **Alım/BMI:** YOK (habitüel alım ölçülmedi; BMI-SDS benzer ns yalnızca; retrospektif limitasyon) — detay Satır-B.
- **Neden R2:** En temiz semptom-null (n=323); Ö3'ün semptom-ayağını zayıflatır, Ö4-aleyhte serisine taşınır → mini-ekstraksiyon aşağıda.

### R3. Wilder-Smith vd. 2018 United Eur Gastroenterol J — metan + obezite-belirteci (alım/BMI-satırı, semptom-yok)
- **Başlık:** Breath methane concentrations and markers of obesity in patients with functional gastrointestinal disorders.
- **PMID:** 29881615 · **DOI:** 10.1177/2050640617744457 · **Dergi:** United European Gastroenterol J 2018 (PMCID PMC5987281)
- **Tasarım:** FGID kohortu n=1647, fruktoz/laktoz-sonrası 5-saat nefes CH4+H2, bel-çevresi + BMI ile ilişki.
- **Semptom:** YOK (bu taramada doğrulanmış semptom-Fig yok).
- **Alım/BMI:** VAR (CH4-BMI/bel-çevresi korelasyonu, Fig/Tab) — metan-üretici ayrımı + H2-üretmeyen tavanı için kritik; tam-metin Fig-doğrulaması Stage-3'e borç.
- **Neden R3:** Ö4'ün mekanizma-ayağına doğrudan malzeme (CH4-obezite); H2-negatif ≠ emilim-normal uyarısı (D3 tavanlama).

### R4. Melchior vd. 2020 Clin Nutr — 25g eşik + diyet-yanıtı öngörüsü (eşik-doz satırı)
- **Başlık:** Is abnormal 25 g fructose breath test a predictor of symptomatic response to a low fructose diet in irritable bowel syndrome?
- **PMID:** 31113646 · **DOI:** 10.1016/j.clnu.2019.04.031 · **Dergi:** Clin Nutr 2020;39
- **Tasarım:** prospektif kontrollü, IBS Rome III n=88 (73 kadın, medyan 45.5y), 25g fruktoz nefes-testi → düşük-fruktoz diyet yanıtı.
- **Semptom:** VAR (diyet-sonrası semptom yanıtı, 25g-pozitif öngörür mü).
- **Alım/BMI:** YOK (habitüel alım/BMI köprüsü yok).
- **Neden R4:** Ö2 (~25g eşik) için eşik-doz Fig-malzemesi; 25g vs 50g sütununa girer; Stage-3'te Fig-doğrulama borç.

### R5. Hammer vd. 2018 Dig Dis Sci — kronik karın-ağrılı çocukta semptom-ingesyon ayrımı
- **Başlık:** Relationship Between Abdominal Symptoms and Fructose Ingestion in Children with Chronic Abdominal Pain.
- **PMID:** 29511898 · **DOI:** 10.1007/s10620-018-4997-4 · **Dergi:** Dig Dis Sci 2018 (PMCID PMC5895692, OA)
- **Tasarım:** kronik karın-ağrılı çocuk, validasyonlu Likert semptom-anketi + karbonhidrat nefes-testi, semptom vs malabsorpsiyon korelasyonu.
- **Semptom:** VAR (test-sırası semptom skoru).
- **Alım/BMI:** KISMEN (ingesyon-semptom; habitüel-g/gün değil, test-dozu).
- **Neden R5:** Semptom-malabsorpsiyon ayrışmasının yöntem-kalibrasyonu (anket validasyonu); S01.20-köprü eşleşmesine malzeme; Stage-3 Fig-borcu.

### R6. Kulandaivelu vd. 2026 WJG Pharmacol Ther — fonksiyonel şişkinlik vaka-kontrol (fenotip)
- **Başlık:** Fructose malabsorption associated with functional abdominal bloating: Case-control study.
- **PMID:** 42273237 · **DOI:** 10.4292/wjgpt.v17.i2.121264 · **Dergi:** World J Gastrointest Pharmacol Ther 2026;17(2):121264 (PMCID PMC13248145, OA)
- **Tasarım:** vaka-kontrol n=70 fonksiyonel şişkinlik (Rome III) + n=35 sağlıklı kontrol, fruktoz nefes-testi prevalans + prediktör.
- **Semptom:** VAR (şişkinlik-fenotipi).
- **Alım/BMI:** YOK (bu dilimde doğrulanmış alım/BMI-Fig yok).
- **Neden R6:** Fenotip-ucu (şişkinlik) prevalansı; mekanizmaya taşınmaz (kural); Stage-3 Fig-borcu.

### R7. Loo vd. 2025 J Gastroenterol Hepatol — IBS'te pozitif-testin semptom/QoL etkisi (çoklu-şeker)
- **Başlık:** Impact of Positive Glucose, Lactose, and Fructose Hydrogen Breath Tests on Symptoms and Quality of Life in Irritable Bowel Syndrome.
- **PMID:** 39854015 · **DOI:** 10.1111/jgh.16891 · **Dergi:** J Gastroenterol Hepatol 2025
- **Tasarım:** çok-merkezli prospektif, erişkin IBS, HBT (glukoz 75g / laktoz 25g / fruktoz 25g), pozitiflik-semptom/QoL.
- **Semptom:** VAR (semptom + QoL).
- **Alım/BMI:** YOK.
- **Neden R7:** Fruktoz-özgül değil (3-şeker karışık) ama semptom-yükü karşılaştırması; düşük öncelik, Stage-3'te fruktoz-alt-grup Fig ayrıştırması borç.

### R8. Coursan vd. 2026 Brain Behav Immun — disbiyoz + anksiyete insan+hayvan (mekanistik, düşük öncelik)
- **Başlık:** Fructose malabsorption induces dysbiosis and increases anxiety in male human and animal models.
- **PMID:** 41418890 · **DOI:** 10.1016/j.bbi.2025.106221 · **Dergi:** Brain Behav Immun 2026
- **Tasarım:** insan + hayvan, malabsorpsiyon-disbiyoz-enflamasyon-anksiyete ekseni.
- **Semptom:** YOK (GI-semptom Fig bu taramada doğrulanmadı; anksiyete S01.22-fenotipi değil).
- **Alım/BMI:** YOK (habitüel alım/BMI Fig yok).
- **Neden R8:** Mekanik aday ama S01.22 köprüsüne (semptom vs alım/BMI) doğrudan malzeme değil; vektör-hüküm yasağı gereği alta; Stage-3'e borç değil, not.

### Hariç (kural gereği, kayıt açılmadı)
- Laktoz/sükroz-DNL crossover (PMID 42641959): TITLE_ABS'ta breath geçtiği için yakalandı ama S01.22-fruktoz-malabsorpsiyon dışı (karaciğer-DNL, nefes-eşik yok).
- Fruktanaz/inulin-challenge (PMID 42580594): inulin/fruktan, fruktoz-challenge değil.
- Laktoz-intolerans semptom-değerlendirme derlemesi (PMID 40961387): derleme/test-spesifik, birincil Fig/Tab yok.
- Preprint disbiyoz-anksiyete kaydı (DOI 10.1101/2025.03.645339): hakem-dışı + R8'in preprinti → hakemli sürüm (R8) dururken alıntılanmaz.
- Anoreksiya-yatan-hasta vaka-serisi (PMID 36606130): S01.22-dışı popülasyon + malnütrisyon confound'u.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin)

### M1. R1 — Faria vd. 2026 Arq Gastroenterol (PMID 42207072, PMCID PMC13200566) — Tablo1 + Fig1 + Tablo2 + Tablo3 + metin-doz

- **Sayıları tutan yer:** **Tablo1** (yaş/cinsiyet + fruktoz-intolerans + tekil semptomlar) + **Fig1** (laktuloz-sonrası medyan-H2 + AUC, malabsorpsiyon var/yok) + **Tablo2** (habitüel enerji/fruktoz/makro + antropometri + BIA-%yağ) + **Tablo3** (açlık-glukoz/insülin/HOMA/lipid/üre/zonulin) + **metin** (challenge-dozu + laktuloz-H2-üretmeyen n=5 + SIBO-paterni n=7 + Kappa).
- **n:** kesitsel **n=37** (tümü Tablo1/Tablo2/Tablo3/Fig1); malabsorpsiyon **n=16 (%43.2)** vs emilim-normal **n=21**; laktuloz-H2-üretmeyen **n=5** (2'si fruktozda H2-üretici); SIBO-paterni **n=7**.
- **Doz/protokol (Fig/Tab/metinden):** fruktoz **1g/kg max 50g** (malabsorpsiyonlu **47.6±4.2g** vs normals **48.6±4.2g, p=0.501**); laktuloz **10g/150mL**; eşik **≥20 ppm bazal-üstü**; 15/30/45/60/90/120/150/180 dk + 24sa semptom takibi; klorheksidin + 12sa açlık.
- **Sayılar (Fig/Tab'dan, dağılım-ölçüsü aynen):**
  - **Satır-A — Semptom-korelasyonu (fenotip; alım/BMI ile BİRLEŞTİRİLMEDİ):**
    - Fruktoz-intoleransı (24sa GI-semptom): **8/16 (%50.0)** vs **5/21 (%23.8), p=0.095 (NS, Ki-kare)** — Tablo1.
    - Tekil semptom (fruktoz-testi): karın-ağrısı **7 vs 3, p=0.118**; distansiyon **2 vs 2, p=1.000**; bulantı **1 vs 2, p=0.618**; diyare **2 vs 1, p=0.567** — Tablo1 (Fisher).
    - Laktuloz-testinde GI-semptom: **14/37**; Kappa fruktoz-vs-laktuloz semptomu **0.65 [%95 CI 0.39-0.90]** (10 ikisinde-pozitif, 21 ikisinde-negatif) — metin.
  - **Satır-B — Alım/BMI-korelasyonu (mekanizma; semptom ile BİRLEŞTİRİLMEDİ):**
    - Habitüel fruktoz: **7.5±5.4 vs 7.9±4.8 g/gün, p=0.807**; enerji **1511 (1375-1560) vs 1401.5 (1214-1863) kcal/gün, p=0.828**; CHO **197.6±46.1 vs 208.8±98.3g, p=0.686** — Tablo2.
    - BMI: **22.95±6.12 vs 22.86±5.86 kg/m2, p=0.986**; BMI/A-z **0.59±1.40 vs 0.83±1.34, p=0.598**; abdominal-çevre **75.7 vs 75.7cm, p=0.936** — Tablo2.
    - BIA-%yağ kadın **34.28±4.88 vs 33.27±6.81, p=0.738**; erkek **21.00±7.73 vs 22.22±7.04, p=0.731** — Tablo2.
    - Laktuloz-H2 AUC (Fig1): malabsorpsiyonlularda **ilk-1sa + 2-3sa AUC anlamlı yüksek** (medyan-eğrisi, anlamlı fark Fig1'de); fruktoz-vs-laktuloz AUC korelasyonu **r=+0.48, p=0.003, n=37** — Fig1 + metin.
    - Zonulin **49.7 (29.6-52.3) vs 52.2 (51.0-53.3) ng/mL, p=0.116**; üre **31.7±6.3 vs 24.5±7.8 mg/dL, p=0.012** (tek anlamlı biyokimya, yorumsuz bırakıldı); diğer metabolikler NS — Tablo3.
- **S01.22 hükmü:** Ö3-yönünde ayrışma VAR (semptom %50 vs %24 eğilim ama NS + laktuloz-fermentasyon yüksekliği VAR; alım/BMI/zontamamı NULL) → falsifikatör lehine ilk Fig-malzemesi (alım/BMI-farkı YOKSA mekanizma ölür); zonulin-null + H2-üretmeyen n=5 tavanlama notu (D3) → Stage-3'te tam kayıt açılırsa D/E etiketi buradan kurulur.

### M2. R2 — Kwiecien vd. 2021 Nutrients (PMID 34445050, PMCID PMC8401680) — Tablo1 + Fig1 + Tablo2 + Tablo3

- **Sayıları tutan yer:** **Tablo1** (n=323 karakteristik: yaş/cinsiyet/boy/kilo/BMI) + **Fig1** (tüm-kohort semptom frekansı) + **Tablo2** (HBT-pozitif vs negatif semptom-dağılımı) + **Tablo3** (FGID-alttipine göre pozitiflik) + **metin** (yaş-farkı + BMI-SDS benzerliği + doz/eşik).
- **n:** retrospektif **n=323** (kız 179 / erkek 144, ort 10.7±4.3y); pozitif **n=114 (%35.3)** (kız 61 / erkek 53) vs negatif **n=209**; tüm Tablo2/Tablo3 bu n ile.
- **Doz/protokol (Fig/Tab/metinden):** fruktoz **1g/kg max 25g / 200mL su**, Gastrolyzer, **0/30/60/120/180 dk**, eşik **>20 ppm bazal-üstü** (üretici-kılavuzu).
- **Sayılar (Fig/Tab/Suppl'dan, dağılım-ölçüsü aynen):**
  - **Satır-A — Semptom-korelasyonu (fenotip; alım/BMI ile BİRLEŞTİRİLMEDİ):**
    - Karın-ağrısı **102/114 (%89.47) vs 190/209 (%90.9), ns**; diyare **46 (%40.35) vs 86 (%41.15), ns**; bulantı **23 (%20.18) vs 45 (%21.63), ns**; kusma **23 (%20.18) vs 39 (%18.75), ns**; flatulans **23 (%20.18) vs 30 (%14.35), ns**; konstipasyon **20 (%17.54) vs 46 (%22.01), ns**; gaz/geğirme **10 (%8.77) vs 28 (%13.4), ns** — Tablo2 (Ki-kare, tüm p>0.05).
    - FGID-alttip pozitiflik: IBS **35/102 (%34.3) ns**; fonksiyonel-karın-ağrısı **38/100 (%38.0) ns**; dispepsi **11/35 (%31.4) ns**; konstipasyon **9/35 (%25.7) ns**; diyare **13/33 (%39.4) ns**; siklik-kusma **8/18 (%44.4) ns** — Tablo3.
    - Fig1: kohort-geneli en sık karın-ağrısı **292/323 (%90.4)**, diyare **132/323 (%40.9)**, bulantı **68/323 (%21.05)** — Fig1.
  - **Satır-B — Alım/BMI-korelasyonu (mekanizma; semptom ile BİRLEŞTİRİLMEDİ):**
    - **Habitüel fruktoz-alımı ÖLÇÜLMEDİ — alım-Fig/Tab YOK** (retrospektif limitasyon; yazarın diyet-eksikliği notu veri sayıldı, iddia sayılmadı).
    - BMI-SDS/kilo-SDS/boy-SDS pozitif vs negatif **benzer (fark yok, metin)**; ham BMI kohort-ort **18.07±3.81** — Tablo1 + metin (BIA yok).
    - Yaş-karıştırıcısı: pozitif **9.0±4.04 vs negatif 11.6±4.17y, p<0.001** — metin (malabsorpsiyon genç-yaşla ilişkili, semptomla değil).
- **S01.22 hükmü:** Ö3'ün semptom-ayağını ZAYIFLATIR (en büyük n'li null; nefes-pozitiflik semptomu öngörmüyor) + Ö4-aleyhte serisine doğrudan malzeme; alım/BMI-ayağı bu makaleyle KAPANMAZ (alım ölçülmedi) → R1 (alım/BMI-null) ile çaprazlanmadan mekanizma-hükmü yazılmaz.

## SONUÇ (S01.22'ye geçiş)

- **Semptom-ayrı, alım/BMI-ayrı mı:** EVET (ikisi de ayrı satırlarda; M1'de semptom-eğilim + alım/BMI-tam-null; M2'de semptom-tam-null + alım-ölçülmedi) → fenotip-mekanizma birleştirilmedi (kural).
- **Köprü var mı:** KISMEN-ZAYIF (M1: malabsorpsiyon→semptom %50 vs %24 p=0.095 NS + laktuloz-Kappa 0.65; malabsorpsiyon→alım/BMI tam-null BIA/BMI/g-gün/zonulin; M2: malabsorpsiyon→semptom tam-null n=323) → Ö3 (semptom öngörür ama alım/BMI öngörmez) kısmi-destek, Ö4 (alım/BMI-null) güçleniyor; falsifikatör tetikte (mekanizma-ölümü yönü).
- **Eşik-doz notu:** M1 ~48g-challenge (%43 pozitif) vs M2 max-25g (%35 pozitif) + R4 25g-öngörü sorusu → Ö2 (~25g eşik) heterojenlik-notuyla Stage-3'e borç; doz/matris/H2-eşiği sütunu birleştirilmedi.
- **Sonraki:** Dalga-B zorunlu ayrı K5/K5b (plan); bu dosya L2 taramasıdır, iddia-defterine iddia YAZILMADI; M1+M2 Stage-3 tam-kayıt adayları (şablondan makale-başına bir kayıt).
- **VA notu:** Yeni VA YOK (plan kilidi); VA-188 satırına S01.22-notu Stage-3'te ana-oturumda düşülür.
