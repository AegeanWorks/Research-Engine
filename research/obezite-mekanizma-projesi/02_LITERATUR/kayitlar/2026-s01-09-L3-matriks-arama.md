# S01.9 L3 ARAMA KAYDI — matriks-kontrollü fruktoz (sıvı-katı × ED × NOVA × palatabilite) (TUR-283, Dalga-A)

`#s019` `#fruktoz` `#matriks` `#G03`

## ARAMA KÜNYESİ
- **Tam sorgu dizesi (tek, değiştirilmeden):**
  `TITLE_ABS:(fructose OR sugar) AND TITLE_ABS:(matrix OR "food form" OR liquid OR beverage OR "energy density" OR palatability)`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2015-01-01 TO 2026-12-31]` (2015–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=...&format=json&pageSize=100&resultType=core` (cursorMark ile 4 dilim × 100 = 400 kayıt çekildi, matriks-relevansa göre yeniden sıralandı)
- **hitCount:** **9079** (resultType=core; sorgudaki `liquid OR beverage` terimleri SSB-politika/vergi/görüntüleme literatürünü de çektiği için şişik — planın ~100–200 beklentisinin çok üstünde)
- **Dondurulan:** 400 kayıt tarandı; aşağıda S01.9-relevansa göre 8 matriks-kontrollü fruktoz adayı listelendi (fix-fruktoz × değişken-matriks veya izokalorik matriks-eşleşmeli tasarımlar önde)
- **Kaydeden:** L3 arama ajanı · Plan: `01_SORULAR/tur-283-fruktoz-matriks-s01-9-PLAN.md` (L3 satırı; Ö1 matriks-rakibi × Ö5 trifecta)
- **Şablon:** `99_SABLONLAR/calisma-kaydi.md` ilkeleri uygulandı
- **Kural (bağlayıcı):** figürler + supplementler kanıt sayılır, abstract asla kanıt sayılmaz. Aşağıdaki mini-çıkarımlardan yalnızca tam-metni açılanlar (Han 2025) figür-seviyesindedir; kapalı-erişim kayıt (van Oeteren 2025) abstract-seviyesi ÖN-NOTtur, figür doğrulaması yapılmadan iddia üretmez. **Matriks eksenleri ayrı tutuldu: NOVA (işlenme) vs ED (enerji yoğunluğu) vs sıvı-katı (fiziksel form) vs palatabilite (duyusal) — tek "matriks" etiketine çökertilmedi.**

## MATRİKS-EKSEN HARİTASI (bu kaydın sütun disiplini)
| Eksen | Ne ayrıştırır | Hangi aday |
|---|---|---|
| Sıvı-katı (fiziksel form) | Aynı fruktoz dozu, içecek-vs-katı taşıyıcı | #1 (elma/elma-püresi/elma-suyu/su), #2 (Sprite-vs-%60-fruktuz-chow), #5 (portakal-suyu matriksi) |
| ED (enerji yoğunluğu) | UPF'tan bağımsız kcal/g etkisi | #3 (UPF×ED 2×2) |
| NOVA (işlenme) | ED-makro-lif-şeker eşleşince kalan UPF etkisi | #3 (UPF ana-efekti), #8 (derleme) |
| Palatabilite (duyusal) | Tatlılık-algısı vs enerji-alımı ayrışması | #4 (SWEET alt-çalışması), #7 (yoğurt-şeker-tat) |

## ADAY LİSTESİ (8; S01.9-relevans sırasıyla — her satırda eksen etiketi ZORUNLU)

| # | Yıl · İlk yazar · Dergi | Başlık (kısaltılmış) | PMID / DOI | Matriks ekseni | Neden alındı / not |
|---|---|---|---|---|---|
| 1 | 2025 · van Oeteren · Clin Nutr | The effects of dietary fructose on blood pressure are modified by the food matrix | PMID 41202663 / DOI 10.1016/j.clnu.2025.10.017 (kapalı erişim, PMCID yok) | **Sıvı-katı** (elma / elma-püresi / elma-suyu / suda-früktoz; 20 g fix) | Ö1'in en temiz testi: fix-fruktoz × 4-matriks crossover (n=21) + Maastricht kohortu (n=5426–6471). Tam-metin borcu var → aşağıda mini-çıkarım ABSTRACT-SEVİYESİ ÖN-NOT. |
| 2 | 2025 · Han · Biomed Res Int | Impact of Fructose-Enhanced Solid and Soft Drink Diets on Metabolism, Physiology, and Gut Microbiome in Pregnant Rats | PMID 40842939 / DOI 10.1155/bmri/6902453 / PMCID PMC12367382 (OA) | **Sıvı-katı** (Sprite-sıvı vs %60-früktoz-katı-chow) | Fruktoz formu ayrışmış: katı→KB-yükselişi, sıvı→sıvı-alımı×2 + idrar. Aşağıda mini-çıkarım (TOP-2, FİGÜR-SEVİYESİ). |
| 3 | 2026 · Gama · Nutrients | Effects of Ultra-Processed Meals with Differing Energy Density on Postprandial Glyco-Insulinemic and Appetite-Related Hormonal Responses: A Randomized Crossover Trial | PMID 42588167 / DOI 10.3390/nu18152534 / PMCID PMC13468057 (OA) | **NOVA × ED** (2×2: UPF± × ED±, serbest-şeker eşleşmiş) | NOVA-vs-ED ayrışmasının altın standardı: UPF ana-efekti var (insülin p=0.016), ED etkisi YOK. Serbest-şeker eşleştiği için fruktoz-özgüllüğü değil matriks-mekanizması kaydı (Ö1 yan-delili). Fig 1-2/Table 1 tam-metin doğrulandı. |
| 4 | 2026 · Andersen (SWEET) · Nutrients | Acute and Prolonged Effects of Sweeteners and Sweetness Enhancers on Postprandial Appetite Sensations, Palatability, and Ad Libitum Energy Intake in Humans: A SWEET Sub-Study | PMID 41901122 / DOI 10.3390/nu18060948 / PMCID PMC13029028 (OA) | **Palatabilite** (Ace-K/siklamat vs su; VAS + ad-lib) | Palatabilite-enerji ayrışması: tatlılık-algısı ayarlanınca iştah-farkı sönüyor mu? n=26→22→16 (attrisyon VA notu). Ö1 palatabilite-kolu + Ö2 wanting-intake birlikteliği adayı. |
| 5 | 2026 · García-Conesa · Food Funct | Impact of the orange juice fruit matrix on postprandial glycemia: a crossover randomized trial in healthy young men | PMID 41685398 / DOI 10.1039/d5fo04536c (kapalı erişim) | **Sıvı-katı** (%100 portakal-suyu vs %50-matriks vs %0-matriks şeker-eşleşmiş + glukoz kontrol) | Şeker-eşleşmiş matriks-gradyanı: %100 OJ Cmax'i düşürdü (vs %0). Abstract-seviyesi; tam-metin borcu (Fig: iAUC/Cmax eğrileri). |
| 6 | 2026 · Nguyen · Circulation | Consumption of Fructose-Containing Food and Beverage Sources in Childhood Through to Adulthood and Risk of Hypertension | PMID 42324999 / DOI 10.1161/circulationaha.125.077666 (kohort) | **Sıvı-katı-kaynak** (SSB vs meyve-suyu vs bütün-meyve; GUTS n=25.749, 25-yıl izlem) | Toplam-fruktoz null (Q5-vs-Q1 HR 1.07 [0.92–1.25]) ama KAYNAK ayrışıyor (SSB-hipertansiyon sinyali). G03-trifecta "hangi-gıda" borcuna malzeme. Kohort → nedensellik yok (K6: KORELE). |
| 7 | 2026 · Ahmad · Food Chem | Influence of sugar composition in yoghurt on sweet receptor activation and sensory sweetness perception | PMID 41679209 / DOI 10.1016/j.foodchem.2026.148351 | **Palatabilite** (sükroz/glukoz/fruktoz/galaktoz × TAS1R2/TAS1R3) | Reseptör-seviyesi tatlılık-farkı: fruktoz-palatabilite köprüsünün mekanik zemini. Davranışsal alım verisi YOK → tek başına S01.9'a taşınmaz. |
| 8 | 2026 · Xue · NPJ Sci Food | Sugar reduction in complex food systems: linking metabolic mechanisms, matrix engineering, and safety evaluation | PMID 42156408 / DOI 10.1038/s41538-026-00882-9 (derleme) | **NOVA/matriks-mühendisliği** (derleme) | Matriks-mühendisliği çerçevesi; birincil veri YOK → arka-plan, L3 kaynak-madenciliği için tutuldu. |

> Not: ilk-400'ün geri kalanı esasen SSB-vergi/politika kohortları, içecek-tüketim kesitleri, analitik-kimya (fruktoz-kantifikasyon) ve fermantasyon çalışmalarıdır; fix-fruktoz × matriks-kontrolü taşımadıkları için elendi. 2015-öncesi klasikler (DiMeglio-Mattes sıvı-katı, Flood-Obbagy elma-formları) tarih-filtresi dışında kaldı — Stage-3'te gerekirse ayrı vintage-geçişte açılır, bu dosyaya karıştırılmaz.

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin XML)

### M1. R1 — van Oeteren vd. 2025 (PMID 41202663, Clin Nutr — KAPALI ERİŞİM) [ABSTRACT-SEVİYESİ ÖN-NOT; FİGÜR DOĞRULAMASI YOK]
- **Tasarım:** (a) Maastricht kohortu: enerji-ayarlı fruktoz-kaynağı (toplam / meyve / meyve-suyu / SSB) × 24-saat-ambulatuvar + 7-gün-ambulatuvar + ofis KB, n=5426–6471; (b) randomize crossover: sağlıklı bireylerde fix 20 g fruktoz × 4 matriks (elma / elma-püresi / elma-suyu / suda-çözünmüş fruktoz), n=21; serum-früktoz + KB yanıtı.
- **Matriksi fruktozdan ayıran figür (borç):** tam-metin açılamadığı için Fig numarası VERİLEMEZ — abstract'in işaret ettiği iki panel borçtur: (i) serum-früktoz ekskürsiyon eğrileri (4-matriks üst-üste), (ii) KB-yanıtı (saf-früktoz vs 3-gıda-matriksi). **Bu satır iddia üretmez; Stage-3'te kütüphane-erişimiyle Fig+Suppl doğrulanacak.**
- **n:** kohort 5426–6471; crossover 21.
- **Sayılar (abstract'tan, aynen — kanıt değil, arama-notu):**
  - SSB-früktozu: 7-gün-ambulatuvar ortalama KB + ofis KB yüksek; hipertansiyon OR 1.29 (%95 CI 1.12–1.50) / 10 g fruktoz. Meyve/meyve-suyu fruktozunda sinyal YOK.
  - Crossover: saf-früktoz en yüksek serum ekskürsiyonu (tüm karşılaştırmalar p<0.05); sistolik KB yanıtı saf-früktozda diğer matrikslerden +1.8 mmHg yüksek (%95 CI 0.02–3.5).
- **S01.9 hükmü (ön-not):** Ö1-matrikse en uygun desen (fruktoz sabit, matriks değişken). Doğrulanırsa Ö1'i güçlendirir (matriks-baskın), fruktoz-özgüllüğünü zayıflatır. Ama GLP-1-bağlamı YOK → Ö3'e (ilaç-altı kaçış) taşınamaz; G03-trifecta "hangi-gıda/doz" borcuna (elma-işlenme-gradyanı) aday.

### M2. R2 — Han vd. 2025 (PMID 40842939, PMCID PMC12367382) — Fig 2 + Fig 3 (TAM-METİN DOĞRULANDI)
- **Tasarım:** gebe Sprague-Dawley sıçan, 3 kol ad-lib: (CW) standart-chow + su; (CS) standart-chow + gazsız Sprite (%5.89 früktoz w/v, sıvı-früktoz); (FW) %60-früktoz-chow + su (katı-früktoz). İzlem: pre-preg → mid-preg (8–14. gün) → late-preg (15–22. gün); metabolik-kafes (24-s), kuyruk-manşon sistolik KB, açlık-glukoz/insülin/lipid, fekal 16S.
- **Matriksi fruktozdan ayıran figür:** **Fig 2** (fizyoloji + makro-alımı: a-ağırlık, b-chow-alımı, c-fekal, d-sıvı-alımı, e-idrar, f-toplam-kalori, g-karbonhidrat, h-protein, i-yağ; two-way ANOVA diet×time + Tukey) ve **Fig 3** (metabolik + KB: a-glukoz, b-insülin, c-HOMA-IR, d-sistolik-KB, e-total-kol, f-LDL/VLDL, g-HDL, h-TG). **Fig 2d-e sıvı-fenotipi (CS), Fig 3d+f katı-fenotipi (FW) ayrıştırır — aynı "früktoz" iki farklı sonuç verir.**
- **n:** analiz 15 (kol başına 5: CW=5 / CS=5 / FW=5); 58 BP + metabolik-kafes veri-seti (15 pre-preg + 43 gebelik).
- **Sayılar (Fig 2/Tab S2 + Fig 3'ten, mean±SD aynen):**
  - Fig 2d-e: CS mid-preg sıvı-alımı ~2× (0.284±0.111 vs pre-preg 0.178±0.079 mL/g) + idrar (0.197±0.086 vs 0.099±0.080 mL/g); late-preg'de pre-preg düzeyine döner. FW'da sıvı/idrar artışı YOK.
  - Fig 2g-i: her iki früktoz kolunda karbonhidrat-kalori payı yükseldi (FW %71.1±4.5, CS %69.2±2.1 vs CW %58.0), protein + yağ payı düştü; toplam-kaloride yalnızca FW mid-preg artışı.
  - Fig 3d: sistolik KB mid-preg'de YALNIZCA FW'da yükseldi, late-preg'de bazale döndü; CS'de KB değişimi YOK.
  - Fig 3f: LDL/VLDL late-preg'de FW belirgin yüksek (82.3±37.4 mg/dL), CW/CS'den anlamlı ayrışır; TG tüm kollarda gebelikle yükseldi (FW'da daha belirgin).
- **S01.9 hükmü:** sıvı-katı ekseninde fruktoz-özgüllüğü ÇÜRÜR (aynı molekül, form değişince KB-vs-polidipsi ayrışması). Çeviri-mesafesi BÜYÜK: gebe sıçan, n=5/kol, %60-früktoz-chow insan-dışı doz (E-kodu tavanı), Sprite HFCS ≠ saf-früktoz. GLP-1-bağlamı YOK → Ö3'e taşınamaz; Ö1-sıvı-katı koluna mekanik-analoji olarak girer (KATKILI, GEREKLİ değil).

## SONUÇ (arama-seviyesi, iddia değil)
- L3 sorgusu Ö1-matrikse en yakın iki kaydı yakaladı (van Oeteren fix-fruktoz×4-matriks; Han katı-vs-sıvı-früktoz) + NOVA×ED ayrışmasını çözen 2×2 crossover'ı (Gama: UPF p=0.016, ED ns) ve kaynak-ayrışmalı GUTS kohortunu (Nguyen) ekledi. Palatabilite-kolu (SWEET, yoğurt-reseptör) duyusal-enerji ayrışmasına malzeme verir.
- **Matriks tek-etiket yapılmadı:** KB-sinyali sıvı-katı ekseninde ayrışır (van Oeteren, Han, Nguyen), insülin-sinyali NOVA ekseninde ED'den bağımsızdır (Gama), iştah-sinyali palatabilite ekseninde test edilir (SWEET). Üç eksen birbirinin yerine konmaz (K12e-benzeri ikame yasağı).
- **Figür borcu:** van Oeteren (R1) + Garcia-Conesa (R5) kapalı-erişim → Fig+Suppl doğrulaması Stage-3'e borç; bu dosya onlar için iddia üretmez. Han (R2) + Gama (R3) tam-metin doğrulandı.
- Sonraki adım: R1/R5 tam-metin (Fig+Suppl) doğrulamaya al; Dalga-B (K5/K5b ayrı geçiş) lehte kapanıştan SONRA çalıştırılmadan O3/Ö4 hükmü verilmez.

## TEKRAR-ÜRETİM
```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(fructose OR sugar)
         AND TITLE_ABS:(matrix OR "food form" OR liquid OR beverage OR "energy density" OR palatability)
         AND FIRST_PDATE:[2015-01-01 TO 2026-12-31]
  &format=json&pageSize=100&resultType=core  (cursorMark ile 4 dilim, toplam 400 kayıt tarandı)
hitCount=9079 (2026-11-04)
```
