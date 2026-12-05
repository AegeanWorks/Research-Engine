# S01.14 L1 ARAMA TARAMASI — Europe PMC (2026-11-04)

**Tur:** 281 · **Soru:** S01.14 makrobesin tercihi dağılımı (tirzepatid)
**Plan:** `01_SORULAR/tur-281-makro-tercih-dagilimi-s01-14-PLAN.md` (operasyonel tanımlar: wanting = VAS/kraving skoru; intake = tartı/kayıt g/gün veya %E; dağılım = bireysel Δ(karb %E) SD + range + waterfall)
**Kural:** figürler + supplementler, asla abstract. Yazar sonucu iddia sayılır, veri sayılmaz.

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(tirzepatide OR semaglutide OR "GLP-1") AND TITLE_ABS:(macronutrient OR "food preference" OR "food choice" OR carbohydrate) AND TITLE_ABS:(intake OR preference OR selection)
```

## ÇAĞRI

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>+AND+PUB_YEAR:[2020+TO+2026]&format=json&pageSize=25&resultType=core`
- **Tarih:** 2026-11-04
- **Filtre:** `PUB_YEAR:[2020 TO 2026]`; sıralamada RCT/prospektif önce (manuel rank)
- **hitCount:** **127** (resultType=core, pageSize=25 ilk dilim çekildi)
- **Not:** L2/L3/K5/K5b bu dosyada ÇALIŞTIRILMADI (plana göre Dalga-A/B ayrı geçişler).

## SIRALAMA İLKESİ (S01.14)

Dağılım/SD/waterfall/wanting-intake-birlikteliği taşıyanlar üstte; derleme/kesitsel/hayvan/olgu altta; abstract-only kayıtlar hariç (kural).

## ADAYLAR (11, S01.14 relevans sırasıyla)

### R1. Tirzepatid faz-1 RKÇ sekonder — craving + preference (RCT, wanting+intake birlikte)
- **Başlık:** Impact of tirzepatide treatment on participant-reported food craving and food preference: Secondary analyses of a phase 1 randomised controlled trial in people with obesity with dietary restriction.
- **PMID:** 40874370 · **DOI:** 10.1111/dom.70063 · **Dergi:** Diabetes, Obesity & Metabolism · **Yıl:** 2025
- **Tasarım:** kör RKÇ, tirzepatid 15 mg/hafta (n=27 rand) vs plasebo (n=28), 18 hafta + düşük-kalori danışmanlığı; FPQ (72 madde, 9'lu Likert, 2×3 matris + yağ-tercih skoru) + FCI (33 madde, 5'li Likert) + ad-lib öğün enerji alımı; MMRM, p çoklu-düzeltmesiz.
- **Neden R1:** S01.14'ün istediği wanting (FCI/FPQ) + intake (ad-lib kcal) AYNI kohortta; süre tabakası (8 vs 18 hf, Ö3'e malzeme); Fig 1C bireysel saçılım var.
- **Dağılım verisi:** VAR (kısmi — grup SD/SE + Fig 1C saçılım; waterfall/IPD yok) → mini-ekstraksiyon aşağıda.

### R2. CRAVE — 24-hafta prospektif gözlemsel (wanting + intake + diyet kalitesi birlikte)
- **Başlık:** Changes in food cravings, dietary quality, body composition, and dietary intake during GLP-1 receptor agonist therapy: The CRAVE study.
- **PMID:** 42440974 · **DOI:** 10.1016/j.obpill.2026.100292 · **Dergi:** Obesity Pillars · **Yıl:** 2026
- **Tasarım:** prospektif gözlemsel, semaglutid veya tirzepatid başlayan obezite hastaları, 24 hafta, yapısal beslenme müdahalesi YOK; food-record + HEI-2020 + FCI-III + BIA; analitik n=28 (kayıt N=43).
- **Neden R2:** wanting (FCI-III) + intake (food-record, makro g + %E) + HEI AYNI kohortta 24 haftada; bireysel-nokta figürleri (Fig 2/3) heterojeniteye (Ö1) doğrudan malzeme; makro-%E null sinyali (Ö4 adayı).
- **Dağılım verisi:** VAR (kısmi — bireysel saçılım Fig 2/3 + Δ SD'leri; karb-%E waterfall yok) → mini-ekstraksiyon aşağıda.

### R3. Japon T2D semaglutid besin tercihi (retrospektif gözlemsel)
- **Başlık:** Effects of semaglutide, a GLP-1 receptor agonist, on food preferences in Japanese subjects with type 2 diabetes and visceral fat accumulation.
- **PMID:** 41605684 · **DOI:** 10.1507/endocrj.EJ25-0402 · **Dergi:** Endocrine Journal · **Yıl:** 2026
- **Tasarım:** retrospektif gözlemsel, n=32 obez T2D; makro-tercih anketi.
- **Neden:** doğrudan makro-tercih; ama retrospektif + küçük + wanting/intake ayrımı yok → R3.

### R4. Oral semaglutid prospektif gözlemsel (Japon T2D, makro-dağılım + vücut kompozisyonu)
- **Başlık:** Effects of Oral Semaglutide on Dietary Intake and Body Composition in Japanese People With Type 2 Diabetes: A Prospective Observational Study in Clinical Practice.
- **PMID:** 42552642 · **DOI:** 10.1002/edm2.70295 · **Dergi:** Endocrinology, Diabetes & Metabolism · **Yıl:** 2026
- **Tasarım:** prospektif gözlemsel; besin-grubu + makro-enerji payı + BIA.
- **Neden:** intake %E dağılımı adayı; wanting skalası yok → Ö2'yi kapatmaz.

### R5. Sistematik derleme — RKÇ'lerde diyet-raporlama boşlukları
- **Başlık:** A Systematic Review Identifying Critical Evidence Gaps in Reporting Dietary Change in Randomized Controlled Trials Prescribing Liraglutide, Semaglutide, or Tirzepatide.
- **PMID:** 41491340 · **DOI:** 10.1111/obr.70077 · **Dergi:** Obesity Reviews · **Yıl:** 2026
- **Tasarım:** sistematik derleme (Medline/Embase, liraglutid/semaglutid/tirzepatid RKÇ'leri).
- **Neden:** S01.14'ün "ortalama-raporlama" riskine yöntem kanıtı; VA gerekçesi üretir; birincil dağılım verisi YOK.

### R6. Duyusal-liking-wanting çerçevesi (derleme, teori)
- **Başlık:** Altered eating experience during GLP-1 receptor agonist therapy: a sensory-liking-wanting framework for food preference and nutritional behaviour.
- **PMID:** 42539396 · **DOI:** 10.3389/fnut.2026.1870484 · **Dergi:** Frontiers in Nutrition · **Yıl:** 2026
- **Tasarım:** derleme (çerçeve önerisi).
- **Neden:** wanting/liking ayrımını (Ö2 operasyonel tanımı) teorik olarak destekler; veri YOK → şablonla kayıt açılmaz, arka-plan.

### R7. Kesitsel — GLP-1RA kullanan T2D'de diyet alımı + Akdeniz diyeti
- **Başlık:** Exploring Dietary Intake in Adults with Type 2 Diabetes Using GLP-1 Receptor Agonists: A Cross-Sectional Analysis.
- **PMID:** 41228390 · **DOI:** 10.3390/nu17213318 · **Dergi:** Nutrients · **Yıl:** 2025
- **Tasarım:** kesitsel (GLP-1RA vs diğer oral ajan).
- **Neden:** intake kesiti var; dağılım/SD ikincil; nedensellik YOK → düşük öncelik.

### R8. IJO derleme — teknikler ve fırsatlar
- **Başlık:** Changes in food preferences and ingestive behaviors after glucagon-like peptide-1 analog treatment: techniques and opportunities.
- **PMID:** 38454010 · **DOI:** 10.1038/s41366-024-01500-y · **Dergi:** International Journal of Obesity · **Yıl:** 2025
- **Tasarım:** derleme (ölçüm teknikleri).
- **Neden:** L3 kaynak-madenciliği için teknik liste; birincil dağılım YOK.

### R9. Annual Review — cerrahi + ilaç yeme-davranışı (objektif yöntem vurgusu)
- **Başlık:** Effects of Bariatric Surgery and Obesity Medicines on Human Eating Behavior.
- **PMID:** 42139151 · **DOI:** 10.1146/annurev-nutr-070225-105258 · **Dergi:** Annual Review of Nutrition · **Yıl:** 2026
- **Tasarım:** derleme (objektif/verbal-olmayan yöntemlere odak).
- **Neden:** intake ölçüm standardı için arka-plan; S01.14 birincil kayıt değil.

### R10. Uzamış semaglutid fare — evre-bağımlı beslenme (süre gradyanı, hayvan)
- **Başlık:** Prolonged Semaglutide Treatment Reveals Stage-Dependent Changes to Feeding Behavior and Metabolic Adaptations in Male Mice.
- **PMID:** 41329075 · **DOI:** 10.2337/db25-0678 · **Dergi:** Diabetes · **Yıl:** 2026
- **Tasarım:** hayvan (obez erkek fare, uzamış semaglutid + toparlanma).
- **Neden:** Ö3 süre-gradyanına mekanik analoji; türe çeviri mesafesi büyük (E-kodu tavanı) → düşük öncelik.

### R11. SURMOUNT-1–4 post-hoc beslenme durumu (tirzepatid)
- **Başlık:** Nutritional status with tirzepatide in obesity: A post hoc analysis of the SURMOUNT-1-4 randomized clinical trials.
- **PMID:** 41640675 · **DOI:** 10.1016/j.obpill.2026.100248 · **Dergi:** Obesity Pillars · **Yıl:** 2026
- **Tasarım:** RKÇ post-hoc (besin-öğesi durumu).
- **Neden:** makro-tercih dağılımı değil, mikro-besin yeterliliği; S01.14'e dolaylı.

### Hariç (kural gereği, kayıt açılmadı)
- Niacin/karbonhidrat-egzersiz RKÇ (PMID 42567359): moleküler bağlam dışı.
- Olgu sunumları (PMID 42859665, 41840480): dağılım sorusuna malzeme değil.
- 7279 hamster free-choice abstract (J Endocr Soc 2024, PMID yok): **abstract-only → figür yok, kural gereği hariç**.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin XML)

### M1. R1 — Kennedy vd. 2025 (PMID 40874370, PMC12515769) — Tab 1 + Fig 1A/B/C + Tab S1

- **Dağılımı tutan yer:** **Tablo 1** (bazal mean (SD) + 8/18-hf LS-mean değişim (SE) + fark %95 CI/p; dipnot: hf8 n=28/26, hf18 n=24/24) + **Fig 1A** (FPQ LS-mean±SE bar) + **Fig 1B** (FCI LS-mean±SE bar) + **Fig 1C** (ağırlık-Δ vs toplam-FCI-Δ bireysel saçılım + korelasyon) + **Tablo S1** (ağırlık-Δ ile FPQ/FCI-Δ korelasyonları).
- **n:** rand 55 (TZP 27 / PBO 28); tamamlayan 48 (24/24); analiz hf8 54, hf18 48.
- **Sayılar (Fig/Tab'dan, mean±SD/SE aynen):**
  - FPQ high-fat: bazal 5.68 (1.53) PBO vs 5.71 (1.26) TZP; Δ18hf −0.23 (0.27) vs −1.30 (0.27); fark −1.07 (−1.84,−0.30), p=0.0072.
  - FPQ high-simple-sugar: bazal 5.30 (1.63) vs 5.05 (1.32); Δ18hf −0.10 (0.27) vs −1.16 (0.27); fark −1.06 (−1.82,−0.29), p=0.0075.
  - Yağ-tercih skoru: bazal 108.21 (17.59) vs 118.16 (28.83); Δ18hf −3.05 (3.01) vs −11.34 (3.03); fark −8.28 (−16.91,0.34), p=0.0594 (ns).
  - FCI toplam: bazal 2.80 (0.51) vs 2.49 (0.64); Δ18hf −0.17 (0.09) vs −0.52 (0.09); fark −0.35 (−0.61,−0.09), p=0.0098.
  - FCI sweets: fark −0.49 (−0.81,−0.16) p=0.0041; CHO/starch: fark −0.43 (−0.73,−0.12) p=0.0068; fast-food fats: fark −0.39 (−0.76,−0.02) p=0.0384; high-fat craving: fark −0.14 (−0.41,0.13) p=0.3085 (ns).
  - Ağırlık-Δ ↔ craving-Δ (TZP kolu): toplam-FCI anlamlı; high-fat + sweets anlamlı; CHO/starch r≈0.38 p=0.0660 (ns); fast-food r≈0.37 p=0.0789 (ns); PBO'da korelasyon yok. Ana çalışma: ağırlık −16.7 kg (%17) vs −8.3 kg (%8); ad-lib −856 kcal ek azalma (TZP).
- **S01.14 hükmü:** wanting (FPQ/FCI) genel düşüş TZP'de seçici DEĞİL yaygın (10/12 FPQ, 4/6 FCI anlamlı; yağ-tercih oranı ns) → Ö1 heterojenite için **bireysel Δ SD/waterfall YOK** (yalnız grup SE + Fig 1C saçılım); **Ö2 birlikte-ölçüm VAR** (aynı kohortta craving + intake) ama intake burada kcal, makro-%E değil. Dağılım sorusu bu makaleyle KAPANMAZ; Vivli IPD VA adayı.

### M2. R2 — CRAVE 2026 (PMID 42440974, PMC13334816) — Fig 2/3 + Suppl Tab 2–5 + mmc1.docx

- **Dağılımı tutan yer:** **Fig 2** (N=28 bireysel nokta: FCI bazal → 24-hf Δ saçılım + regresyon + %95 CI) + **Fig 3** (N=28 HEI identity-plot, her nokta bir katılımcı) + **Fig 4** (iskelet-kası Δ saçılım) + **Suppl Tab 3** (madde-baz FCI) + **Suppl Tab 4** (makro/mikro alım) + **Suppl Tab 5** (kompozisyon) + **mmc1.docx** (eşli sayılar); ana metin Tab 1 yalnızca bazal (N=43: 18 sema / 25 tirz).
- **n:** kayıt 43; midpoint 35; 24-hf tamamlayan 28 (%65.1, attrisyon %34.9); eşli craving/diyet n=28; kompozisyon/protein n=23; aktivite n=14.
- **Sayılar (görüldüğü kadarıyla, ± işaretleri XML'de korunamadı — supplementten doğrulanacak):**
  - Toplam FCI-III: değişim Δ=3.39, P=0.727 (ns) — grup-ortalama null; AMA bireysel heterojenite BÜYÜK: bazal ↔ Δ r=0.69, P<0.001 (yüksek-bazal daha çok düşüyor).
  - Madde: brownie 2.321±1.442 → 1.607±0.956; Δ 0.714±1.675; P=0.043 (nominal, tek anlamlı madde).
  - Enerji: toplam kcal anlamlı düşüş + paralel makro-gram düşüşleri; AMA makro-%E DEĞİŞMEDİ (Suppl Tab 4, hepsi ns — örn yağ ~%37.2 vs ~%37.0, P=0.991; karbonhidrat/protein P ns).
  - Ağırlık (n=23): −%9.4±%5.0; ≥%5: %82.6; ≥%10: %47.8; ≥%15: %17.4; ≥%20: %4.3 (ağırlıkta SD/waterfall-benzeri dağılım VAR, makroda YOK).
  - HEI-2020: anlamlı iyileşme YOK (Fig 3 identity altı/üstü dağınık).
- **S01.14 hükmü:** Ö1'e kısmi malzeme (craving-Δ'da bireysel yayılım Fig 2'de GÖRÜNÜR, SD'li); Ö2'ye malzeme VAR (craving + intake aynı kohortta, ama craving null + intake paralel-azalma → ayrışma DEĞİL paralel-küçülme); Ö4 null-dağılım adayı GÜÇLÜ (makro-%E seçici kayma YOK → sıkı null'a yakın, K5'e taşınır). Karb-%E bireysel waterfall YOK → VA sürer.

## SONUÇ (S01.14'e geçiş)

- **Dağılım verisi var mı:** KISMEN — grup SD/SE + 2 bireysel saçılım figürü (R1-Fig1C, R2-Fig2/3) var; **karb-%E bireysel waterfall/SD/range YOK** (her iki top adayda da eksik).
- **Wanting-intake birlikte mi:** EVET (her iki kohortta da aynı kişilerde iki düzey ölçülmüş) — Ö2 test edilebilir durumda.
- **Sonraki:** L2 + L3 (plan) + zorunlu ayrı K5/K5b; bu dosya L1 taramasıdır, iddia-defterine iddia YAZILMADI.
- **VA notu:** R1 Vivli IPD (bireysel FPQ/FCI-Δ) + R2 mmc1.docx eşli makro-%E (bireysel Δ SD hesabı) Stage-3 figür-doğrulamaya borç.
