# VA-193 UNIFORM PROSPEKTİF KUŞAK — TEK-SORGU TARAMA (T356) — TASLAK

> **DURUM: TASLAK** — figür + supplement doğrulanmadı; abstracttan iddia üretilmez.
> Gather-only. Ledger / Z / sentez / iddia-defteri / INDEX'e dokunulmadı.
> Omurga yeniden okunmadı; yeni dosya.
> Kural: figures+supplements only, never abstracts. Template: `99_SABLONLAR/calisma-kaydi.md`.
> Ölçüt: PROSPEKTİF-KUŞAK (§0 tur-356) + SEÇİM-TAVANI (sağlıklı-göçmen-seçilimi kuşak-gradyanı-nedeni DEĞİL; seçim-ayarsız-gradyan nedensel-kanıt DEĞİL). Her satırda SEÇİM-TAVANI uygulandı.

---

## KÜNYE (arama-tur kaydı — tek-çalışma değil)
- **Başlık:** VA-193 L2 — prospektif-kuşak TEK arama-dizesi taraması (migration/acculturation/length-of-stay + weight/BMI/obesity + prospective/cohort/longitudinal)
- **Yazarlar / yıl / dergi:** tarama kaydı (deney değil); kaydeden: literature-swarm-worker / 2026-11-04
- **DOI / PMID:** yok (tarama kaydı; aday PMID'ler TARAMA'da)
- **Tam metne erişildi mi:** hayır (arama-tur kaydı → **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 (UTC) / T356-VA-193-L2 worker
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (VERİ bölümü boş — tek-çalışma Fig sayısı yok)

## SINIFLANDIRMA
- **D kodu:** belirlenemedi (Fig-düzeyinde doğrulanmış prospektif kuşak/süre → adipozite çifti yok)
- **E kodu:** belirlenemedi · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat
- **İlgili katman(lar):** belirlenemedi (L-kayıt; L1–L10 biyoloji katmanına bulgu taşınmaz)
- **İlgili hipotez kartı/kartları:** yok (gather-only; H-kartına bulgu taşınmaz)
- **Rakip model bağlantısı:** yok (M-DEV/M-EBM ayrımı yapılmadı)
- **Tavan notu (tüm satırlara uygulanır):** **SEÇİM-TAVANI** — sağlıklı-göçmen-seçilimi / dönüş-seçilimi / kayıt-kapsama-farkı kuşak-gradyanı-nedeni DEĞİL; seçim-ayarsız gradyan nedensel-kanıt DEĞİL. Seçim-duyarlılık-analizli gradyan dahi tavan-aşımı DEĞİL, tavan-belirtimidir.

---

## ARAMA — EXACTLY ONE STRING
- **Search string (tek, değiştirilmedi):**
  `TITLE_ABS:((migration OR acculturation OR "length of stay") AND TITLE_ABS:(weight OR BMI OR obesity) AND TITLE_ABS:(prospective OR cohort OR longitudinal))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28migration%20OR%20acculturation%20OR%20%22length%20of%20stay%22%29%20AND%20TITLE_ABS%3A%28weight%20OR%20BMI%20OR%20obesity%29%20AND%20TITLE_ABS%3A%28prospective%20OR%20cohort%20OR%20longitudinal%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 4009
- **Tarih (UTC):** 2026-11-04 (hitCount anlıktır; indeks değişir)
- **API version:** 6.9 (Europe PMC `version` alanı)
- **pageSize:** 25 · **resultType:** core (başlık-taraması lite ile çapraz-doğrulandı) · **cursorMark:** `*` (ilk sayfa)
- **Not:** `"length of stay"` terimi hastane-yatış-süresi anlamında baskındır; ilk-25'in ~22'si hastane-LOS + BMI/operatif-sonlanım kaydıdır (göç-kalış-süresi DEĞİL).

---

## TASARIM
- **Model sistemi:** insan-literatür taraması (deney değil). Kuşak-durumu/kalış-süresi ölçülmüş + sonlanımı kilo/BMI/yağ-değişimi olan ileriye-dönük izlem (kesitsel DEĞİL) + seçim-ayar-durumu arandı.
- **n:** sorgu-hitCount **4009** + ilk-25 dilimi başlık+meta düzeyinde elendi.
- **Süre:** tarama-anlık (2026-11-04).
- **Maruziyet / müdahale:** yok (tarama).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (tarama düzeyi).
- **Randomizasyon:** yok · **Körleme:** yok.
- **Birincil sonlanım (bu taramanın):** "Fig/Tab düzeyinde doğrulanmış prospektif kuşak/kalış-süresi → kilo/BMI/yağ-değişimi var mı?" → **YOK (prospective-YOK, Fig-düzeyi)**.
- **Ölçüm yöntemi:** Europe PMC REST `search?query=...&format=json` (`hitCount` + `resultList.result[].id/title/journal`) + `hasSuppl/inPMC/inEPMC` üstverisi. Tam-metin/Fig okunmadı.
- **Kayıt (registry) no ve protokol uyumu:** yok (registry sorgusu bu görevde yok; K5c ayrı dalga).

### Tasarım kontrol listesi
Hayvan (§3.3) / hücre (§3.4) uygulanamaz (insan-literatür taraması).
> Not: bu kayıt prospektif-kuşak taraması olduğundan §3.3/§3.4 işletilmedi.

---

## TARAMA — İLK 25 (başlık + meta; abstract kanıt sayılmaz; her satırda SEÇİM-TAVANI)

| # | EuropePMC ID | Yıl | Başlık | Dergi | DOI | Eleme gerekçesi (figür bakılmadı) | SEÇİM-TAVANI |
|---|---|---|---|---|---|---|---|
| 1 | MED:42956894 | 2026 | GLIM-Defined Malnutrition at Hospital Admission Is Common, Frequently Missed by Body Mass Index, and Is Associated with Length of Stay and Readmission: A Prospective Cohort Study. | Clin Nutr ESPEN | 10.1016/j.clnesp.2026.105218 | ELENDİ: `length of stay` = hastane-yatış; göç/kuşak yok | uygulanır — gradyan yok; seçim-ayar aranmadı |
| 2 | MED:42866736 | 2026 | Impact of body mass index on operative efficiency and outcomes in parathyroid surgery. | Ann Med Surg (Lond) | 10.1097/ms9.0000000000005623 | ELENDİ: operatif-sonlanım; göç maruziyeti yok | uygulanır — gradyan yok |
| 3 | PMC:PMC13651759 | 2026 | Gestational Age and Birth Weight as Predictors of NICU Admission Probability and Length of Stay in a Jordanian Neonatal Cohort | Cureus | — | ELENDİ: neonatal LOS; göç/kuşak yok | uygulanır — gradyan yok |
| 4 | MED:42751407 | 2026 | Body mass index and hospital mortality in mechanically ventilated patients with acute hypoxaemic respiratory failure: A retrospective cohort study. | Crit Care Resusc | 10.1016/j.ccrj.2026.100216 | ELENDİ: yoğun-bakım mortalite; göç yok | uygulanır — gradyan yok |
| 5 | MED:42890580 | 2026 | Pretreatment body mass index as a prognostic factor for clinical course and survival in primary surgically treated oral squamous cell carcinoma - a retrospective study. | Front Oncol | 10.3389/fonc.2026.1894543 | ELENDİ: kanser-sağkalım; göç yok | uygulanır — gradyan yok |
| 6 | MED:42754455 | 2026 | Obesity and domain-specific postoperative outcomes after liver resection for cancer: a real-world analysis. | HPB (Oxford) | 10.1016/j.hpb.2026.08.2007 | ELENDİ: postoperatif-sonlanım; göç yok | uygulanır — gradyan yok |
| 7 | MED:42961219 | 2026 | Do hospitalized children with obesity lose more weight than eutrophic ones? | Rev Assoc Med Bras | 10.1590/1806-9282.20251923 | ELENDİ: hastane-kilo; göç/kuşak yok | uygulanır — gradyan yok |
| 8 | PPR:PPR1264627 | 2026 | Double Burden of Malnutrition among Hospitalized Adults and Length of Hospital Stay in Hanoi, Vietnam: A Multicentre Prospective Cohort Study | — (preprint) | 10.64898/2026.07.01.26356915 | ELENDİ: hastane-LOS; göç-kuşak yok | uygulanır — gradyan yok |
| 9 | MED:42771206 | 2026 | Simultaneous Versus Interval Sleeve Gastrectomy on Patients Requiring Left Ventricular Assist Devices for End-stage Heart Failure: A Retrospective, Single-Center Cohort Study. | Obes Surg | 10.1007/s11695-026-08936-3 | ELENDİ: cerrahi-kohort; göç yok | uygulanır — gradyan yok |
| 10 | MED:42339001 | 2026 | Obesity Definitions and Hospital Stay in Older Adults with Heart Failure: A Post Hoc Analysis of a Prospective Cohort. | Card Fail Rev | 10.15420/cfr.2025.59 | ELENDİ: hastane-yatış + obezite-tanımı; göç yok | uygulanır — gradyan yok |
| 11 | MED:42204387 | 2026 | Obesity and the experienced cultural, economic, and climate variations among immigrants to high-income countries: An umbrella review of the literature. | Public Health Nutr | 10.1017/s1368980026102687 | ELENDİ: şemsiye-derleme; prospektif-kuşak birincil-veri YOK, joint Fig yok | uygulanır — derleme-seviyesi gradyan nedensel-kanıt DEĞİL |
| 12 | MED:42631144 | 2026 | Food acculturation and nutrient intake among international students in India: an exploratory cross-cultural study. | Front Nutr | 10.3389/fnut.2026.1865569 | ELENDİ: kesitsel/keşifsel; ileriye-dönük kilo-izlemi yok | uygulanır — seçim-ayarsız kesit nedensel-kanıt DEĞİL |
| 13 | MED:42644457 | 2026 | Revisiting the Obesity Paradox in Burns: A Retrospective Cohort Study of Burn Patients Requiring Surgical Excision. | J Burn Care Res | 10.1093/jbcr/irag153 | ELENDİ: yanık-kohortu; göç yok | uygulanır — gradyan yok |
| 14 | MED:42262836 | 2026 | Impact of ideal vs actual body weight on analgesic and sedative requirements in critically ill patients with obesity. | Am J Health Syst Pharm | 10.1093/ajhp/zxag159 | ELENDİ: yoğun-bakım-doz; göç yok | uygulanır — gradyan yok |
| 15 | MED:41832393 | 2026 | Safety Profile of Primary Intragastric Balloon Placement in Class III Obesity: An MBSAQIP Analysis of 4,555 Patients. | Obes Surg | 10.1007/s11695-026-08575-8 | ELENDİ: balon-güvenlik; göç yok | uygulanır — gradyan yok |
| 16 | MED:42849242 | 2026 | Patient centered outcomes after surgical stabilization of rib fractures: A prospective cohort study. | Injury | 10.1016/j.injury.2026.113743 | ELENDİ: travma-sonlanım; göç yok | uygulanır — gradyan yok |
| 17 | MED:42484826 | 2026 | Early Termination of a First-in-Human Trial of a Swallowable Self-Expanding Intragastric Balloon (IGBalloon©) Due to Small Bowel Obstruction. | Obes Surg | 10.1007/s11695-026-08845-5 | ELENDİ: cihaz-denemesi; göç yok | uygulanır — gradyan yok |
| 18 | MED:41937445 | 2026 | The Influence of Cultural Dietary Patterns on Global Obesity Trends: A Comprehensive Review. | J Food Sci | 10.1111/1750-3841.70993 | ELENDİ: derleme; prospektif-kuşak verisi yok | uygulanır — derleme gradyanı nedensel-kanıt DEĞİL |
| 19 | MED:41945302 | 2026 | An Examination of African Immigrants With Overweight or Obesity: Weight, Lifestyle Behaviors, and Body Image Following Immigration. | J Racial Ethn Health Disparities | 10.1007/s40615-026-02954-8 | ELENDİ (en-yakın göç-adayı, sayılmadı): başlıkta göç + kilo var ancak ileriye-dönük kuşak/süre-izlemi başlıkta kurulmuyor; kesitsel-inceleme görünümü; Fig/supplement görülmeden sayılmaz | uygulanır — seçim-ayarsız göç-kesiti nedensel-kanıt DEĞİL; sağlıklı-göçmen-seçilimi dışlanamaz |
| 20 | MED:41774951 | 2026 | Association of body mass index and length of stay in patients undergoing minimally invasive surgery for uterine cancer: a National Surgical Quality Improvement Program (NSQIP) study. | Int J Gynecol Cancer | 10.1016/j.ijgc.2026.104555 | ELENDİ: cerrahi-LOS; göç yok | uygulanır — gradyan yok |
| 21 | MED:42697853 | 2026 | Socioeconomic Disadvantage, Body Mass Index, Rurality and Postoperative Outcomes Following Hip and Knee Arthroplasty in a Regional Australian Cohort. | ANZ J Surg | 10.1111/ans.70953 | ELENDİ: artroplasti-kohortu; göç yok | uygulanır — gradyan yok |
| 22 | MED:42475886 | 2026 | Arm circumference as a predictor of cancer outcomes: validity of proposed cutoff points and BMI adjustment factors. | Nutrition | 10.1016/j.nut.2026.113335 | ELENDİ: kanser-belirteç; göç yok | uygulanır — gradyan yok |
| 23 | MED:42860461 | 2026 | Comparative operative performance of three robotic platforms in benign gynecologic surgery: a single-surgeon retrospective cohort study. | J Robot Surg | 10.1007/s11701-026-04023-y | ELENDİ: cerrahi-platform; göç yok | uygulanır — gradyan yok |
| 24 | MED:42120310 | 2026 | Rethinking Risk in Glossectomy: Obesity and Overweight Status Linked to Fewer Complications and Shorter Hospital Stays. | Head Neck | 10.1002/hed.70316 | ELENDİ: hastane-LOS; göç yok | uygulanır — gradyan yok |
| 25 | MED:42498796 | 2026 | Defining the associations between weight, obesity and outcomes of posterior fossa decompression for Chiari malformation in adolescents. | Childs Nerv Syst | 10.1007/s00381-026-07401-x | ELENDİ: nöroşirürji-sonlanım; göç yok | uygulanır — gradyan yok |

Not: Eleme yalnızca başlık+meta düzeyinde ön-tarama; abstract kanıt sayılmadı. Figür/supplement okunmadı. En-yakın göç-adayları (#11 derleme, #12 kesitsel, #19 kesitsel-görünümlü) dahi prospektif-kuşak Fig'i taşımadığından sayılmadı.

---

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

- **Dağılım ölçüsü:** belirtilmemiş
- **Baz değer (baseline) ve mutlak ölçek (K8):** yok
- **Doz–yanıt (K4):** yok (kuşak/süre dozu Fig'de kurulmadı)
- **Zaman seyri:** yok
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok (tarama; kohort-kayıp Fig-düzeyinde çekilmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — K1)
- **Sorgu-izi:** tek-sorgu dizesi birebir yukarıda; 2026-11-04 anlık hitCount=4009 geçerlidir, indeks zamanla değişir.
- **Geri çekilme:** tarama düzeyinde çekilmedi (aday Fig yok).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Hiçbir şey (figür doğrulanmadı). hitCount=4009 olan TEK-string taramada ilk-25'te doğrulanmış prospektif-kuşak/süre → kilo/BMI/obezite joint'i **YOK (prospective-YOK, Fig-düzeyi)**. Terim-kirliliği baskındır: `"length of stay"` hastane-yatış anlamıyla eşleşiyor; göç-kalış-süresi anlamı ilk-25'te Fig-düzeyinde kurulamadı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Bu YOKLUK, prospektif-göç→kilo ilişkisinin yokluğunu GÖSTERMEZ; yalnızca Fig-düzeyinde-doğrulanmış üçlünün bu TEK-sorguda ilk-25'te bulunamadığını gösterir. #11/#18 derlemelerinden ve #12/#19 kesitsel-görünümlü kayıtlardan etki çıkarılamaz (K1). #19'daki göç + kilo birlikteliği prospektif-kuşak kanıtı DEĞİL (yön + seçim-tavanı).
- **Nedensellik etiketi (K6):** KORELE bile verilemez — **belirlenemedi** · **Gerekçe:** Fig-düzeyinde maruziyet-sonuç çifti görülmedi; aynı-popülasyon kuşak/süre × adipozite joint figürü yok; SEÇİM-TAVANI uygulanmadan nedensellik kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi **hayır (bu turda)** ; ayrıştırıcı veri var mı **yok** — Fig-düzeyinde yön-testi yok; göç-önceliği abstract-iddiasından kurulamaz.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK; Fig-düzeyi sıfır).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** kayda geçirilmedi (figures+supplements only, never abstracts).
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** —

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) Sorgu `TITLE_ABS`-kısıtlıdır ancak `"length of stay"` hastane-LOS'u çeker; göç-kalış-süresi özgüllüğü YOK — 4009 isabetin çoğu yanlış-pozitiftir. (2) 4009 isabetin yalnızca ilk-25'i başlık+meta ile elendi; 3984 isabet tek-tek elenmedi. (3) En-yakın göç-adayları derleme/kesitsel-görünümlü (#11/#12/#18/#19); prospektif-kuşak üçlüsünü kurmuyor. (4) Omurga + mevcut-va193-kayıtları bilerek okunmadı (görev yasağı); zincir-bağı kurulmadı.
- **İstatistik sorunları:** hitCount anlıktır; abstract-sayılarına CI/güç uygulanamaz. Sıfır-Fig-bulgusu, yokluğun-kanıtı değildir.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (tarama düzeyi) → değerlendirilemez.
- **Tekrarlanabilirlik (K10):** REST URL + hitCount + tarih ile tekrarlanabilir; sonuç kümesi tarih-bağımlı.

## PROSPEKTİF-SAYIM (SEÇİM-TAVANI + PROSPEKTİF-KUŞAK)
- **prospective-count (Fig-düzeyinde doğrulanmış):** 0 — **prospective-YOK**
- **Figür-kontrol adayı (sayılmadı):** 1 (#19 African-immigrants examination — yalnızca başlık uyumu; Fig/supplement görülmeden prospektif-kuşak sayılmaz) + 2 derleme (#11 umbrella-review, #18 comprehensive-review — birincil prospektif-veri değil)
- **SEÇİM-TAVANI uygulaması:** tüm 25 satırda uygulandı (tablo son sütunu); seçim-ayarsız gradyan nedensel-kanıt sayılmadı. Fig görülse dahi seçim-duyarlılık-analizi tavan-aşımı değil tavan-belirtimidir.
- **PROSPEKTİF-KUŞAK uygulaması:** kuşak + izlem-süresi + kilo/BMI/yağ-değişimi + seçim-ayar dörtlüsünden biri eksikse kısmi-etiketli; ilk-25'te dördü birden başlıkta kuran Fig-doğrulanmış kayıt yok.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK, iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (Fig-düzeyi YOK; aleyhte-kanıt taşınmadı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #19 — Fig+supplement okuması için aday (bu turda okunmadı)
- **Açtığı veri açığı:** göç-kalış-süresi/kuşak + ileriye-dönük kilo/BMI/yağ-değişiminin aynı-popülasyon joint Fig'iyle gösterilmesi açığı sürüyor; `"length of stay"` terim-kirliliği nedeniyle göç-özgül sorgu-iyileştirmesi ayrı tur konusu (bu görev TEK-sorgu ile sınırlı)

## SONRAKİ ADIM (bu turda yapılmadı)
1. #19 için tam-metinsel Fig + supplement prospektif-kuşak kontrolü (seçim-ayarıyla).
2. Gerekirse cursorMark ile 26–4009 taraması (bu tur kapsam dışı — exactly ONE string, first-25 screen).
