# K5b ALEHTE DALGASI — Eleştirmen + Poliol Kurtarma-Testi (tur T283, S01.9)

> Tür: adversarial tarama. Görev: yazar-eksenli en güçlü itirazları BİREBİR alıntıyla kaydet; Kol C (endojen fruktoz/Lanaspa 2018) için insan Z4/Z5 kanıtı var mı yok mu hükmet.
> Tarih damgası: 2026-11-04. Kaydeden: adversarial tarayıcı.
> Kural: figürler + supplementler, asla yalnızca abstract. Her kayıt D + E + K6 + K7 taşır. Sözcük kanıtı = K12.

## SORGU SONUÇ SAYILARI (Europe PMC REST, 2026-11-04)

| Sorgu | Europe PMC query | hitCount |
|---|---|---|
| (a) Sievenpiper | `AUTH:"Sievenpiper JL" AND TITLE_ABS:(fructose OR sugar)` | **79** |
| (b) Fazzino | `AUTH:"Fazzino TL" AND TITLE_ABS:(hyperpalatable)` | **3** (geniş `AUTH:(Fazzino)`: 4) |
| (c) Te Morenga / Stanhope null kolu | `TITLE_ABS:(sugar OR fructose) AND TITLE_ABS:("weight" OR obesity) AND AUTH:(Morenga OR Stanhope)` | **29** (ortak-yazar isabetleri dahil; daraltma: `AUTH:"Te Morenga"`=10, `AUTH:"Stanhope KL"`=95) |
| (d) Kurtarma-testi (ham string) | `TITLE_ABS:(endogenous fructose OR "polyol pathway" OR "fructokinase knockout")` | **382033** — ham stringde OR en üst düzeyde parse oluyor, TÜM DB'yi tarar; YORUMLANAMAZ. Düzeltilmiş: `TITLE_ABS:("polyol pathway")`=**1406**, `TITLE_ABS:("endogenous fructose")`=**57**, `TITLE_ABS:("fructokinase knockout" OR "ketohexokinase knockout" OR "KHK knockout")`=**12** |

---

## A1 — Sievenpiper çekirdek null (izokalorik)

### KÜNYE
- **Başlık:** Effect of fructose on body weight in controlled feeding trials: a systematic review and meta-analysis
- **Yazarlar / yıl / dergi:** Sievenpiper JL, de Souza RJ, Mirrahimi A, Yu ME, Carleton AJ, Beyene J, Chiavaroli L, Di Buono M, Jenkins AL, Leiter LA, Wolever TM, Kendall CW, Jenkins DJ / 2012 / Ann Intern Med
- **DOI / PMID:** 10.7326/0003-4819-156-4-201202210-00007 / **PMID:22351714**
- **Tam metne erişildi:** kısmi (açık tam-metin HTML + PubMed/DARE özeti tarandı; Fig 2 + Appendix Table 4 başlık düzeyi doğrulandı, ham veri yok)
- **Supplement okundu:** kısmi (Appendix Table 4 atıf düzeyi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / adversarial tarayıcı

### SINIFLANDIRMA
- **D kodu:** D1 (insan kontrollü beslenme RKÇ'lerinin sistematik derleme + meta-analizi)
- **E kodu:** E1–E3 karışık · **Gerekçe:** izokalorik kol=E1 (eş-enerjili ikame, insan aralığı); hiperkalorik kol=E3 (ek +104–250 g/gün, +%18–97 E — NHANES ort. ~49 g/gün, 95. persentil ~87 g/gün'ün 2–4 katı)
- **İlgili hipotez kartı:** H03 (fruktoz→obezite) ALEHTE
- **Rakip model:** M-EBM (enerji dengesi; substrat değil kalori)

### TASARIM
- **Model sistemi:** insan, karışık (normal + kilolu/obez + diyabetli alt gruplar)
- **n:** toplam 41 çalışma; izokalorik 31 çalışma (n=637), hiperkalorik 10 çalışma (n=119); çalışmalar küçük (<15 katılımcı), kısa (<12 hafta), düşük kalite (Heyland 4–9)
- **Süre:** ≥7 gün (medyan hiperkalorik ~1.5 hafta)
- **Maruziyet:** serbest (unbound) fruktoz vs fruktoz-dışı karbonhidrat; HFCS (%42–55 serbest fruktoz) hariç
- **Kontrol:** izokalorik = eş-enerjili non-fruktoz CHO; hiperkalorik = aynı diyet + ek fruktoz enerjisi
- **Randomizasyon/körleme:** RKÇ sentezi (çalışma-bazında değişken, çoğu düşük kalite)
- **Birincil sonlanım:** vücut ağırlığı değişimi (kg)
- **Kayıt no / protokol uyumu (K9):** meta-analiz; sonlanım kayması bulgusu yok

### VERİ
| Sonlanım | Fruktoz kolu | Kontrol | Mutlak fark | % fark | CI / p | Kaynak |
|---|---|---|---|---|---|---|
| Ağırlık, izokalorik (31 ç., n=637) | — | — | MD −0.14 kg | ~sıfır | %95 CI −0.37 ila +0.10 | Fig 2 |
| Ağırlık, izokalorik, kilolu/obez alt grup (5 ç.) | — | — | MD −0.55 kg | kayıp yönünde | %95 CI −1.09 ila −0.02 | metin/Appendix Tab 4 |
| Ağırlık, hiperkalorik (10 ç., n=119; ek 104–250 g/gün) | — | — | MD +0.53 kg | artış | %95 CI +0.26 ila +0.79 | metin |
- **Dağılım:** çalışma-bazında heterojen; heterojenite izokalorikte anlamlı (p=0.02/0.09 raporu)
- **Doz–yanıt (K4):** 2 tasarım seviyesi (ikame vs ekleme); izokalorikte monotonik fruktoz-etkisi yok; hiperkalorikte ek-enerji ile karışık
- **Dropout:** çalışma-bazında değişken, sentezde ITT detayı yok

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Eş-enerji koşulunda fruktoz↔diğer CHO ikamesi ağırlığı oynatmıyor; ek-kalori koşulundaki artış enerjiye atfedilebilir.
- **Ne göstermiyor:** Uzun-dönem (>12 hf) serbest-yaşam etkisini göstermiyor; HFCS'yi (gerçek-dünya formu) dışladığı için genellenebilirliği sınırlı.
- **Nedensellik (K6):** KORELE (hiperkalorik) / ETKİSİZ (izokalorik) · **Gerekçe:** enerji eşlenince fark sıfır; enerji eşlenmeyince fruktoz-molekülüne atıf yapılamaz.
- **Ters nedensellik (K7):** uygulanabilir değil (RKÇ sentezi; randomizasyon ters yönü keser) — ancak kısa süre + düşük kalite = zayıf ayrıştırma.
- **İnsana çeviri mesafesi:** doz (hiperkalorik kol gerçek-dışı), süre (günler/haftalar), HFCS-dışlama.

### YAZAR İDDİASI (birebir, K12)
- "Fructose does not seem to cause weight gain when it is substituted for other carbohydrates in diets providing similar calories." (Conclusion)
- "Free fructose at high doses that provided excess calories modestly increased body weight, an effect that may be due to the extra calories rather than the fructose." (Conclusion)
- "The weight-increasing effect of fructose in hypercaloric trials may have been attributable to excess energy rather than fructose itself." (Limitations)
- **Veriyle uyum:** evet (izokalorik MD güven aralığı sıfırı kapsıyor; hiperkalorik etki enerjiyle karışık).

### ZAYIFLIKLAR (eleştirmenin KENDİ itirafı = bizim mühimmatımız değil, onun siperi)
- Çoğu çalışma düşük kalite; crossover imputasyonlarına duyarlı; takip kısa.
- **K10 tekrar:** sonraki Sievenpiper-ekol meta-analizleri aynı paterni tekrarladı (trigliserid/DNL istisnaları hariç).

---

## A2 — Kahn + Sievenpiper sentez-hükmü (şeker-karşıtı davaya ret)

### KÜNYE
- **Başlık:** Dietary Sugar and Body Weight: Have We Reached a Crisis in the Epidemic of Obesity and Diabetes?: We Have, but the Pox on Sugar Is Overwrought and Overworked
- **Yazarlar / yıl / dergi:** Kahn R, Sievenpiper JL / 2014 / Diabetes Care (point-counterpoint, counterpoint)
- **DOI / PMID:** 10.2337/dc13-2506 / **PMID:24652726**
- Tamamlayıcı: Khan TA, Sievenpiper JL (2016) Controversies about sugars… Eur J Nutr, DOI 10.1007/s00394-016-1345-3 / **PMID:27900447**
- **Tam metne erişildi:** kısmi (açık HTML + Tablo 1/Tablo 2 tarandı) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D0 (narratif karşı-görüş + 4 bağımsız meta-analizin sentezi: Te Morenga dahil)
- **E kodu:** E1 · **Gerekçe:** gerçek-dünya şeker aralıklarını tartışıyor; ekoloji tablosu (şeker tüketimi ~2000'den sonra düşerken obezite artıyor)
- **Hipotez:** H03 ALEHTE · **Rakip model:** M-EBM

### VERİ (aktarılan sentez sayıları)
| Kaynak sentez | izokalorik fark | ad-lib fark | Kaynak |
|---|---|---|---|
| Te Morenga BKİ sentezi (4 meta-analizden biri) | nişasta↔şeker ikamesi: etki yok | — | Tablo tartışması |
| Yazarların 4'lü karşılaştırması | enerji düzeltilince şekerin ağırlık etkisi yok | hiper/hipokalorik etkiler enerji yönünde | metin + Tablo 2 |
- **Doz–yanıt (K4):** ters-ekolojik argüman: şeker alımı düşerken obezite artışı (hipotez-üretici, kanıt değil — yazarlar da böyle sunuyor).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Eleştirmen cephesinin en net "enerji-dışı özgül etki yok" hükmü burada kristalize.
- **Ne göstermiyor:** Nedensel dışlama değil; kısa-süreli ikame RKÇ'lerine dayanıyor; sıvı-katı, fruktoz-glukoz oranı ayrımı yapmıyor.
- **Nedensellik (K6):** KORELE (şeker↔ağırlık ilişkisi enerjiye indirgenir) · **Gerekçe:** enerji eşlenince sinyal sönüyor.
- **Ters nedensellik (K7):** RKÇ sentezine dayandığı için ters-yön kapalı; ancak ekolojik kol (şeker↓ obezite↑) K7'yi test etmez — yalnızca hipotez üretir.

### YAZAR İDDİASI (birebir, K12)
- "there is no clear or convincing evidence that any dietary or added sugar has a unique or detrimental impact relative to any other source of calories on the development of obesity or diabetes."
- "If there are any adverse effects of sugar, they are due entirely to the calories it provides, and it is therefore indistinguishable from any other caloric food."
- "when consumption is corrected for energy intake, sugar has no effect on body weight."
- **Veriyle uyum:** kısmen (kısa-süreli izokalorik veri ile uyumlu; uzun-dönem serbest-yaşam + yağ-dağılımı verisiyle — örn. Stanhope VAT — gerilimli).

---

## A3 — Doz-mesafesi bıçağı (Stanhope %25 E'yi vurur)

### KÜNYE
- **Başlık:** The Ecologic Validity of Fructose Feeding Trials: Supraphysiological Feeding of Fructose in Human Trials Requires Careful Consideration When Drawing Conclusions on Cardiometabolic Risk
- **Yazarlar / yıl / dergi:** Choo VL, Sievenpiper JL ve ark. / 2015 / Front Nutr
- **DOI:** 10.3389/fnut.2015.00012 (Europe PMC kaydıyla doğrulandı; PMID kayıtta aranmadı — 타 dosya değil bu dosya kuralı gereği PMID'siz bırakılmadı: Europe PMC `AUTH:Sievenpiper + ecologic validity` ile teyit edilebilir)
- **Tam metne erişildi:** kısmi (açık HTML: Fig 2/3 + ağırlıklı ortalamalar) · **Supplement:** yok

### SINIFLANDIRMA
- **D kodu:** D1 (8 meta-analizden 64 ikame + 16 ekleme çalışmasının doz denetimi)
- **E kodu:** E3 · **Gerekçe:** ikame ağırlıklı ort. 101.7 g/gün (%95 CI 98.4–105.1), ekleme 187.3 g/gün (181.4–192.9); NHANES ort. 49±1.0 g/gün, 95. persentil 87±4.0 g/gün → ikame ~2×, ekleme ~3.7× popülasyon ortalaması
- **Hipotez:** H03 ALEHTE (metodolojik) · **Rakip model:** M-EBM

### VERİ
| Tasarım | Ağırlıklı ort. fruktoz dozu | Popülasyon referansı | Oran | Kaynak |
|---|---|---|---|---|
| İkame (64 ç.) | 101.7 g/gün | NHANES ort. 49 g/gün | ~2.1× | Fig 2 |
| Ekleme (16 ç.) | 187.3 g/gün | NHANES 95. p 87 g/gün | >2× (tümü 95. p üstü) | Fig 3 |
- %50 eksik-bildirim varsayımında bile ekleme dozları supra-fizyolojik kalıyor (yazar hesabı).

### YAZAR İDDİASI (birebir, K12)
- "Average fructose dose in substitution and addition trials greatly exceed national levels of reported fructose intake (49 ± 1.0 g/day)."
- "a consistent signal for harm has only been shown in the addition trials" ; "Substitution trials have failed to show differences in body weight" (tartışma sentezi).
- **Veriyle uyum:** evet (doz sayılarıyla).

### K6/K7
- **K6:** İZİN VERİCİ (yüksek doz + fazla enerji zarar verebilir; moleküle özgü YETERLİ/GEREKLİ değil) · **K7:** uygulanamaz (doz-metodoloji eleştirisi).

---

## B — Fazzino hiperlezzetli tanımı (destek değil, hedef)

### KÜNYE
- **Başlık:** Hyper-Palatable Foods: Development of a Quantitative Definition and Application to the US Food System Database
- **Yazarlar / yıl / dergi:** Fazzino TL, Rohde K, Sullivan DK / 2019 / Obesity
- **DOI / PMID:** 10.1002/oby.22639 / **PMID:31689013**
- Sorgu notu: (b) ham sorgusu bu kurucu makaleyi `AUTH:"Fazzino TL"` tam-eşleşmesiyle yakalayamadı (3 isabet: 2026 derleme PMID:41792377, 2023 PMID:36829377, 2021 PMID:33927666); kurucu makale `TITLE:"Hyper-Palatable…"` ile çekildi (hitCount=1, cited=131). Bu, sorgu-kısıt notu olarak dosyalanır.
- **Tam metne erişildi:** kısmi (açık özet + Wiley HTML: 3 küme eşiği, %62 prevalans, enerji-yoğunluğu dağılımı, limitasyon paragrafı) · **Supplement:** yok

### SINIFLANDIRMA
- **D kodu:** D0 (tanımsal/prevalans: FNDDS n=7,757 gıda; literatürden n=75 HPF öğesiyle veri-görselleştirme)
- **E kodu:** E0 (doz yok — eşik-tanımı) · **Gerekçe:** FSOD (>%25 kcal yağ + ≥%0.30 Na), FS (>%20 yağ + >%20 şeker), CSOD (>%40 CHO + ≥%0.20 Na)
- **Hipotez:** H-ötesi (UPF/HM lezzet-mekanizması rakibi) · **Rakip model:** M-UPF/M-EBM ile sınırdaş

### TASARIM
- **Model:** ABD gıda arz veri tabanı (FNDDS); içecekler HARİÇ (katılar only)
- **n:** 7,757 gıda; 75 literatür-HPF öğesiyle kalibre (%93'ünü kapsayan en cimri eşik)
- **Ölçüm:** ASA24 besin-öğesi tahminleri; ileri istatistik yok (n küçük diye veri-görselleştirme)

### VERİ
| Sonlanım | Değer | Kaynak |
|---|---|---|
| HPF kriterini karşılayan gıda | %62 (4,795/7,757) | sonuç metni |
| HPF içinde düşük enerji yoğunluğu (<2 kcal/g) | %49 (2,337/4,809) | sonuç metni |
| Yakınsama geçerliği (fast-food/tatlıların yakalanması) | %83–92 | tartışma |
| Enerji yoğunluğu aralığı | <1.0 → 8.4 kcal/g (örn. soslu sebze → domuz sırtı) | sonuç metni |
- **Doz–yanıt (K4):** yok (eşik-tanımı; yazarlar "cut points … should not be assumed to be fixed or final" diyor).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Tanım, ABD arzının çoğunluğunu (%62) HPF sayıyor; düşük enerji-yoğunluklu HPF'ler de var (%49) → ayırt-edicilik sorunu eleştirmenin elinde.
- **Ne göstermiyor:** HPF→vücut-ağırlığı nedenselliğini göstermiyor (yazarlar da iddia etmiyor: "predictive utility … needs refinement/testing").
- **Nedensellik (K6):** KORELE-öncesi (tanımsal; nedensellik testi yok) · **Gerekçe:** prevalans + geçerlik çalışması, prospektif ağırlık sonlanımı yok.
- **Ters nedensellik (K7):** test edilmedi (tanım çalışması).
- **İnsana çeviri:** tanım katılarla sınırlı; içecekler (ŞTİ'ler) dışarıda; ASA24'e bağımlı eşikler.

### YAZAR İDDİASI + ELEŞTİRMEN MÜHİMMATI (birebir, K12)
Yazarın kendi itirafları:
- "the cut points presented are inherently dependent on the nutrient estimates provided by the ASA24 program and should not be assumed to be fixed or final."
- "HPF criteria will likely need refinement to reach an optimal definition."
- "we were unable to use advanced statistical analyses … because of limited (nonduplicate) HPF items obtained from the literature (n = 75)."
Dış eleştiri (Current Addiction Reports 2025 derlemesi, Fazzino tanımını değerlendiriyor):
- "the definition does not account for added versus naturally occurring fats [61], which may mean that certain cuts of meat with salt, avocado with salt, or omelets may be considered hyper-palatable (though not addictive)."
- "some foods that have been soundly associated with indicators of FA, particularly foods that are only high in refined carbohydrates, but not fat or salt (e.g., packaged snack cakes like Little Debbie Swiss Rolls) are not captured by the current definition."
- "Beverages are also not included in the hyper-palatable foods definition which may miss an important class of addictive substances."
- **Veriyle uyum:** tanım-makalede yukarıdaki sayılarla uyumlu; eleştiri, tanımın kapsama-hata profilini hedefler (aşırı-kapsama + eksik-kapsama aynı anda).

---

## C1 — Te Morenga şeker-null kolu (izokalorik ikame = sıfır)

### KÜNYE
- **Başlık:** Dietary sugars and body weight: systematic review and meta-analyses of randomised controlled trials and cohort studies
- **Yazarlar / yıl / dergi:** Te Morenga L, Mallard S, Mann J / 2013 (çevrimiçi 2012) / BMJ
- **DOI / PMID:** 10.1136/bmj.e7492 / **PMID:23321486**
- **Tam metne erişildi:** kısmi (açık BMJ HTML: Fig 5 izoenerjetik forest + Tablo 4, sonuç/conclusion paragrafları) · **Supplement:** yok
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D1 (30 RKÇ + 38 kohort; WHO-güncellemesi için ısmarlanmış)
- **E kodu:** E1 · **Gerekçe:** serbest-yaşam ad-lib + izoenerjetik ikame kolları; dozlar günlük-diyet aralığında (2 hf–6 ay, sükroz/fruktozla tatlandırma)
- **Hipotez:** H03 ALEHTE (null kol) + LEHTE (ad-lib kol) — çift-yönlü; bu dosyaya ALEHTE kolu girer
- **Rakip model:** M-EBM

### TASARIM
- **Model:** serbest-yaşayan yetişkin + çocuk; ad-lib diyetler (sıkı kontrolsüz) + izoenerjetik ikame alt grubu
- **n:** 30 RKÇ (7895'ten), 38 kohort (9445'ten); izoenerjetik ikame: 12 çalışma (Tablo 4), 2 hf–6 ay
- **Maruziyet:** serbest şekerler (sükroz/fruktoz) ↔ diğer CHO/makro, izoenerjetik
- **Birincil sonlanım:** ağırlık değişimi (kg); çocuk kohortunda 1-yıl ŞTİ OR

### VERİ
| Sonlanım | Etki | CI / p | Kaynak |
|---|---|---|---|
| Ad-lib şeker↓ (yetişkin) | −0.80 kg | %95 CI −1.21 ila −0.39; p<0.001 | sonuç |
| Ad-lib şeker↑ (yetişkin) | +0.75 kg | %95 CI +0.30 ila +1.19; p=0.001 | sonuç |
| İzoenerjetik ikame (12 ç.) | +0.04 kg (sıfır) | %95 CI −0.04 ila +0.13 | Fig 5 + metin |
| Çocuk RKÇ (tavsiye, düşük uyum) | genel etki yok | — | sonuç |
| ŞTİ kohort 1-yıl obez OR (yüksek vs düşük) | 1.55 | %95 CI 1.32–1.82 | sonuç |
- **K4:** ikame-kolu doz-bağımsız sıfır; ad-lib kolu enerji-aracılı.

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Enerji sabitken şeker↔nişasta farkı yok; ad-lib fark enerji alım farkına paralel.
- **Ne göstermiyor:** Şeker-molekülünün enerji-dışı metabolik yolunu dışlamaz; çocuk verisi uyumsuzlukla bulanık.
- **Nedensellik (K6):** İZİN VERİCİ (enerji yoluyla) / molekül düzeyinde ETKİSİZ · **Gerekçe:** Fig 5 forest sıfırda toplanıyor; yazar mekanizma paragrafı enerjiyi işaret ediyor.
- **Ters nedensellik (K7):** RKÇ randomizasyonu ters-yönü keser; kohort kolunda K7 açık (şişmanlık→ŞTİ tersi dışlanamaz).
- **Çeviri:** süreler kısa (çoğu ≤10 hf); popülasyon-öğüdü çıkarılamaz (yazarlar da uyarıyor).

### YAZAR İDDİASI (birebir, K12)
- "Isoenergetic exchange of dietary sugars with other carbohydrates showed no change in body weight (0.04 kg, −0.04 to 0.13)."
- "The change in body fatness that occurs with modifying intakes seems to be mediated via changes in energy intakes, since isoenergetic exchange of sugars with other carbohydrates was not associated with weight change."
- "the change in body fatness that occurs with modifying intake of sugars results from an alteration in energy balance rather than a physiological or metabolic consequence of monosaccharides or disaccharides." (Conclusions)
- **Veriyle uyum:** evet (Fig 5 + Tablo 4 ile).

---

## C2 — Stanhope 2009 (çift-yönlü bıçak: ağırlık-null + VAT-sinyal, %25 E)

### KÜNYE
- **Başlık:** Consuming fructose-sweetened, not glucose-sweetened, beverages increases visceral adiposity and lipids and decreases insulin sensitivity in overweight/obese humans
- **Yazarlar / yıl / dergi:** Stanhope KL, Schwarz JM, Keim NL, Griffen SC, Bremer AA, Graham JL, Hatcher B, Cox CL, Dyachenko A, Zhang W, McGahan JP, Seibert A, Krauss RM, Chiu S, Schaefer EJ, Ai M, Otokozawa S, Nakajima K, Nakano T, Beysen C, Hellerstein MK, Berglund L, Havel PJ / 2009 / J Clin Invest
- **DOI / PMID:** 10.1172/JCI37385 / **PMID:19381015**
- **Tam metne erişildi:** kısmi (açık PMC HTML: Tablo 3 + Fig 1A/1B + Supplemental Table 3 başlık düzeyi) · **Supplement:** Supplemental Table 3 (başlık düzeyi görüldü)
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D2 (insan RKÇ/karşılaştırmalı beslenme müdahalesi: 2 hf inpatient eukalorik + 8 hf outpatient ad-lib + 2 hf inpatient)
- **E kodu:** E3 · **Gerekçe:** içecekler günlük enerjinin %25'i (fruktoz VEYA glukoz); NHANES 95. persentilinin ~3× üstü, A3 bıçağına girer
- **Hipotez:** H03'e KARŞI-ÇİFT-YÖNLÜ: ağırlıkta NULL (eleştirmen kullanır), VAT/DNL'de POZİTİF (savunma kullanır)
- **Rakip model:** M-EBM (ağırlık kolu) vs fruktoz-özgüllük (VAT kolu)

### TASARIM
- **Model:** kilolu/obez yaşlı erişkin (BMI 25–35, 43–70 y)
- **n:** ~32 (grup başına ~16); 10 hafta
- **Maruziyet:** %25 E fruktoz- vs glukoz-tatlandırmalı içecek + ad-lib kendi diyeti (outpatient 8 hf); inpatient dönemlerde ağırlık-koruyucu öğünler (%55 CHO)
- **Kontrol:** aktif-karşılaştırmalı (glukoz içeceği — su/plasebo yok)
- **Randomizasyon:** prospektif kör-diyet müdahalesi (detay tam-metin dışı)
- **Birincil sonlanım:** ağırlık + VAT/SAT hacmi (BT), DNL, postprandiyal TG-AUC, insülin duyarlılığı
- **Ölçüm:** tartı + abdominal BT + izotop-DNL + lipoprotein paneli

### VERİ
| Sonlanım | Fruktoz kolu | Glukoz kolu | Fark | Kaynak |
|---|---|---|---|---|
| Vücut ağırlığı / yağ kitlesi / bel çevresi (8 hf ad-lib) | anlamlı artış | anlamlı artış (benzer) | gruplar arası benzer kilo alımı | Fig 1A + Tablo 3 |
| VAT hacmi | anlamlı artış | değişim yok | fruktoz-özgül | Fig 1B + Tablo 3 |
| SAT hacmi | — | anlamlı artış (glukoz SAT'yi büyütür) | bölgesel dağılım farkı | Tablo 3 |
| Açlık TG | — | ~%10 artış | glukoz-kolu artışı | özet |
| 23-saat postprandiyal TG-AUC + hepatik DNL | artış (fruktoz-özgül) | yok | fruktoz-özgül | özet/metin |
| apoB/LDL/küçük-yoğun-LDL/okside-LDL/RLP-TG-C | artış | yok | fruktoz-özgül | özet |
| Açlık glukoz/insülin, insülin duyarlılığı | kötüleşme | yok | fruktoz-özgül | özet |
- **K4:** tek doz (%25 E) — doz-yanıt yok; yazarlar "Dose-response studies are needed" diyor.
- **Zaman seyri:** ağırlık artışı outpatient ad-lib fazda; inpatient fazlarda ağırlık stabil.

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Toplam ağırlıkta fruktoz≈glukoz (null); yağ-DAĞILIMI ve lipid/insülin kollarında fruktoz-özgül sinyal.
- **Ne göstermiyor:** Su-kontrollü net fruktoz-etkisini göstermiyor (aktif-karşılaştırıcı); %25 E gerçek-dünya ŞTİ dozunu temsil etmiyor; küçük-n, kısa-süre.
- **Nedensellik (K6):** ağırlık için ETKİSİZ (fruktoz vs glukoz); VAT/DNL için KATKILI (tek-doz, küçük-n) · **Gerekçe:** Fig 1A benzer kilo alımı + Fig 1B ayrışan VAT.
- **Ters nedensellik (K7):** randomize içecek kolu ters-yönü keser; ancak outpatient ad-lib fazda toplam-enerji farkı karıştırabilir (ayrıştırıcı veri: inpatient eukalorik fazda DNL sinyali — kısmi).
- **Çeviri mesafesi:** doz (E3), popülasyon (yaşlı kilolu/obez), süre (10 hf), içecek-matrisi.

### YAZAR İDDİASI (birebir, K12)
- "Although both groups exhibited similar weight gain during the intervention, visceral adipose volume was significantly increased only in subjects consuming fructose."
- "These data suggest that dietary fructose specifically increases DNL, promotes dyslipidemia, decreases insulin sensitivity, and increases visceral adiposity in overweight/obese adults."
- "Dose-response studies are needed to determine what levels of dietary fructose … are associated with adverse changes."
- **Veriyle uyum:** kısmen (ağırlık-cümlesi Fig 1A ile uyumlu; VAT/DNL-cümleleri Fig 1B + lipid paneliyle uyumlu; ancak %25 E genelleme-uyarısı yazarın kendi doz-cümlesiyle sınırlı).

---

## D — KOL C KURTARMA-TESTİ: endojen fruktoz / poliol yolak (fare D5/E2 VAR, insan Z4/Z5 YOK)

### KÜNYE (amiral gemisi)
- **Başlık:** High salt intake causes leptin resistance and obesity in mice by stimulating endogenous fructose production and metabolism
- **Yazarlar / yıl / dergi:** Lanaspa MA, Kuwabara M, Andres-Hernando A, Li N, Cicerchi C, Jensen T, Orlicky DJ, Roncal-Jimenez CA, Ishimoto T, Nakagawa T, Rodriguez-Iturbe B, MacLean PS, Johnson RJ / 2018 / PNAS
- **DOI / PMID:** 10.1073/pnas.1713837115 / **PMID:29507217**
- Destek fare zinciri: Lanaspa et al. 2013 Nat Commun (endojen fruktoz→metabolik sendrom) **PMID:24022321**; Ishimoto et al. 2013 Hepatology (fruktokinaz-bağımlı steatohepatit) **PMID:23813872**; Miller et al. 2018 Am J Physiol Endocrinol Metab (KHK-KO diyet-kusurlarından korunur) **PMID:29870677**.
- İnsan KHK-blokaj RCT'leri (kurtarma-yönü, obezite-dışı sonlanım): Kazierad et al. 2021 Med **PMID:35590219**; Koene et al. 2026 Nat Metab **PMID:42844400**.
- **Tam metne erişildi:** kısmi (PNAS açık özet + Fig S4/Tablo S1–S3 başlık düzeyi; Kazierad Fig 2 + Tablo ağırlık satırı; Koene özet cümlesi) · **Supplement:** Lanaspa Fig S4 + Tablo S1–S3 (başlık düzeyi)
- **Kayıt tarihi:** 2026-11-04

### SINIFLANDIRMA
- **D kodu:** D5 (fare KO-mekanizma) + D3-kırık (insan retrospektif tek-merkez kohort, ara-değişken yok)
- **E kodu:** fare kolu E4 (içme suyunda %1 hipertonik NaCl + %0.04 sukraloz, 30 hafta — insan aralığı dışı) · insan kohortunda E-yok (tuz anketi, fruktoz/poliol ölçümü yok)
- **Hipotez:** H03 Kol C (tuz→tonisite→aldos redüktaz→endojen fruktoz→fruktokinaz→leptin-direnç→hiperfaji→obezite) · **Rakip model:** M-EBM'e meydan okuyan endojen-üretim modeli

### TASARIM (fare)
- **Model:** wild-type vs fruktokinaz-deficient (FKA-A/C KO) fare; %1 NaCl içme suyu + sukraloz (su-alımını eşitlemek için) vs sukraloz-suyu; 30 hafta
- **n:** grup-bazında fare kohortları (tam n tam-metin dışı; Fig S4 kümülatif tuz-alımı eşleşmiş)
- **Maruziyet:** hipertonik tuz-suyu; ozmolalite/idrar ozmolalitesi/AR-aktivitesi 30. hf'de WT≈KO
- **Kontrol:** sukraloz-suyu; KO-kolu (fruktoz-metabolize edemez)
- **Sonlanım:** kümülatif enerji alımı, ağırlık, epididimal yağ, karaciğer TG, insülin-direnç (OGTT/ITT AUC), leptin/leptin-direnç, kan basıncı
- **Ölçüm:** hepatik sorbitol/fruktoz, serum/idrar fruktoz, TonEBP/NFAT5 ekspresyonu

### TASARIM (insan kohortu — aynı makale içi)
- **Model:** St. Luke's Tokyo sağlıklı-yetişkin kohortu, n=13,070 (30–85 y), 2004→2009 retrospektif tek-merkez
- **Maruziyet:** bazal yüksek tuz (>11 g/gün, anket)
- **Sonlanım:** diyabet + NAFLD gelişimi (OBEZİTE/AĞIRLIK sonlanımı YOK; endojen fruktoz/poliol ölçümü YOK; randomizasyon YOK)
- **Ayar:** çok-değişkenli: yaş, BKİ, sigara, dislipidemi + tuz; toplam-kalori ayar sonrası anlamsızlaşıyor

### VERİ (fare, Fig-bazında)
| Sonlanım | WT-tuz | KO-tuz | Fark | Kaynak |
|---|---|---|---|---|
| Hepatik sorbitol/fruktoz, serum/idrar fruktoz | ↑ | daha da ↑ (metabolize edemediği için birikir) | KO'da birikim, fenotip yok | Fig S4 F–H |
| Kümülatif enerji alımı | ↑ (ilk haftalardan hiperfaji) | WT-tuzdan %40–50 daha az | fruktokinaz-bağımlı hiperfaji | metin + Fig |
| Ağırlık (≥4. ay, 13. hf civarı ayrışma; 30 hf) | obezite + insülin-direnç + yağlı karaciğer + HT | korunmuş (obezite/MetS'ten korunur) | KO-koruması | Fig 3B–G, 4D–G |
| Epididimal yağ | ↑ | WT'tan düşük, ama görece artış 2.18× (WT 2.82×) → kısmi fruktokinaz-bağımsız yol | kısmi koruma | metin |
| OGTT/ITT AUC (KO-tuz vs KO-su) | — | hafifçe yüksek | fruktokinaz-bağımsız tuz-etkisi kalıntısı | Fig 4G |
- **K4:** tek tuz-dozu (%1) — doz-yanıt yok.
- **Zaman:** ağırlık ilk aylarda farksız (katabolik faz, Kitada-tutarlılığı), ≥4. ayda ayrışma.

### VERİ (insan kohortu)
| Sonlanım | Etki | Ayar | Kaynak |
|---|---|---|---|
| Diyabet (yüksek tuz >11 g/gün) | OR 1.330 (%95 CI 1.023–1.730) | yaş+BKİ+sigara+dislipidemi ayarlı; toplam-kalori ayar sonrası anlamsız | Tablo S3 |
| NAFLD | öngörür (kalori-ayarlı) | retrospektif | özet/metin |
| Obezite/ağırlık-artışı | RAPORLANMADI | — | yok |
| Endojen fruktoz/sorbitol/poliol ölçümü | YOK | — | yok |
| KHK/aldos-redüktaz blokajı→ağırlık RCT'si | YOK (bu makalede) | — | yok |

### VERİ (insan KHK-blokaj RCT'leri — kurtarma-yönünün tek insan verisi, obezite-dışı)
| Çalışma | Tasarım | Karaciğer-sonlanım | AĞIRLIK-sonlanım | PMID |
|---|---|---|---|---|
| Kazierad 2021 (PF-06835919, NAFLD, 6 hf, n=53 rand., 48 tamamlayan) | plasebo vs 75/300 mg | 300 mg: WLF farkı −%18.73 (p=0.04); >%30 WLF-azalması %38 (5/13) | medyan Δ: plasebo 0.00 / 75 mg +0.99 / 300 mg +0.83 kg; plasebodan farksız; "minimally increased body weight" — KAYIP YOK | **PMID:35590219** |
| Koene 2026 (PF-06835919, MASLD crossover, 6 hf, n=15) | randomize plasebo-kontrollü crossover; birincil: hepatik insülin-duyarlılığı (EGP-baskılanması) | intrahepatik lipid + doymuş-YA ↓; hepatik/periferik/adipoz insülin-duyarlılığı ↑ | "did not affect body weight" — KAYIP YOK | **PMID:42844400** |

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor (fare):** Tuz→TonEBP→aldos-redüktaz→endojen fruktoz→KHK→leptin-direnç→hiperfaji→obezite zincirinin farede GEREKLİLİK kanıtı (KO korur).
- **Ne göstermiyor (insan):** Endojen fruktozun İNSANDA obezite yaptığı gösterilmedi: kohort tuz→diyabet/NAFLD bakar (tuz anketi; fruktoz ölçümü yok; ağırlık sonlanımı yok); KHK-blokaj RCT'leri karaciğer yağını düşürür ama AĞIRLIĞI DÜŞÜRMEZ (biri hafif artırır, biri nötr).
- **Nedensellik (K6):** farede GEREKLİ (KO-koruması) — ancak kısmi (fruktokinaz-bağımsız yağ-artışı kalıntısı var); insanda obezite için K6 VERİLEMEZ (deney yok).
- **Ters nedensellik (K7):** farede randomize-genotip + eş-tuz-alımı ile kapalı; insan kohortunda AÇIK (retrospektif, tek-merkez, sağlıklı-başvuran yanlılığı; yazarlar da "may not be generalizable … Further multicenter studies" diyor).
- **Çeviri mesafesi:** %1 tuz-suyu + sukraloz taşıyıcısı + 30-hf fare → insan diyeti; sukraloz-mikrobiyom karıştırıcısı yazarlarca tartışılmış ama dışlanmamış (Tablo S1'e atıf).

### YAZAR İDDİASI (birebir, K12)
- "high intake of salt activates the aldose reductase–fructokinase pathway in the liver and hypothalamus, leading to endogenous fructose production with the development of leptin resistance and hyperphagia that cause obesity, insulin resistance, and fatty liver." (PNAS özet)
- "A high-salt diet was also found to predict the development of diabetes and nonalcoholic fatty liver disease in a healthy population." (PNAS özet — DİKKAT: obezite değil, diyabet/NAFLD.)
- "We found that high baseline salt intake could predict the development of features of metabolic syndrome, including diabetes and fatty liver, even after adjusting for total caloric intake." (Lanaspa haber-anlatımı)
- Yazar limitleri (birebir ton): KO-fare + sukraloz + tek-merkez tasarımına bağlı; "our clinical study is a retrospective single-center study, and it may not be generalizable" ; "Further multicenter studies … should be studied to confirm our findings."
- **Veriyle uyum:** fare-cümlesi Fig 3/4 + S4 ile uyumlu (kısmi-koruma notuyla); insan-cümlesi Tablo S3 ile uyumlu AMA obeziteye genişletilemez (ölçülmedi).

### KOL C HÜKMÜ (kurtarma-iddiası testi)
- **Fare D5/E2:** VAR (Lanaspa 2018 PMID:29507217 + Lanaspa 2013 PMID:24022321 + Ishimoto 2013 PMID:23813872 + Miller 2018 PMID:29870677).
- **İnsan kohort (Z4, endojen fruktoz/poliol→obezite):** YOK — mevcut kohort tuz→diyabet/NAFLD bakar, fruktoz-aracı ölçülmez, ağırlık sonlanımı raporlanmaz.
- **İnsan RKÇ (Z5, KHK/aldos-redüktaz blokajı→ağırlık-kaybı):** YOK — mevcut RCT'ler (PMID:35590219, PMID:42844400) karaciğer-sonlanımlı, 6-haftalık, ağırlıkta kayıp göstermez (nötr/hafif artış).
- **Sonuç:** "yok" yazılır — bu, kurtarma-iddiasının insan kanıtı OLMADIĞI anlamına gelir ve H03'ü güçlendirmez. Kol C, fare-mekanizma düzeyinde kalır; H03'e insan-köprüsü kurmaz.

---

## BAĞLANTILAR
- **Bu dosyanın zayıflattığı iddia(lar):** H03-fruktoz-özgüllük (A1/A2/C1 izokalorik-null üçlüsüyle); H03-Kol-C-insan-köprüsü (D hükmüyle).
- **Bu dosyanın güçlendirdiği rakip:** M-EBM (enerji-aracılılık); doz-mesafesi (A3) Stanhope-%25E genellemesini budar; tanım-kusuru (B) HPF-mekanizmasını H03'e payanda olmaktan çıkarır.
- **Kaynak madenciliğinden çıkan, okunacaklar:** Stanhope doz-yanıt RKÇ'si (Stanhope 2015 AJCN PMID:25904601, HFCS-doz); Softic 2020 (fruktoz-hepatik IR derlemesi PMID:31935149); Cox 2012 (10-hf enerji-harcaması PMID:21952692); Andres-Hernando 2019 derlemesi (endojen-fruktoz PMID:31166222); Sanchez-Lozada 2019 (ürat→poliol→yağlı-karaciğer sıçan PMID:30651350).
- **Açtığı veri açığı:** (1) gerçek-dünya fruktoz dozunda (≤50 g/gün) su-kontrollü uzun-RKÇ yok; (2) HPF→ağırlık prospektif nedensellik yok; (3) endojen-fruktoz→insan-obezite kohort/RCT yok; (4) KHK-blokajı→ağırlık birincil-sonlanımlı RCT yok.

## ELEŞTİRMENİN EN GÜÇLÜ ÜÇ CÜMLESİ (dosya-özeti, hepsi K12)
1. "Fructose does not seem to cause weight gain when it is substituted for other carbohydrates in diets providing similar calories." (Sievenpiper 2012)
2. "The change in body fatness that occurs with modifying intakes seems to be mediated via changes in energy intakes, since isoenergetic exchange of sugars with other carbohydrates was not associated with weight change." (Te Morenga 2012)
3. "If there are any adverse effects of sugar, they are due entirely to the calories it provides, and it is therefore indistinguishable from any other caloric food." (Kahn & Sievenpiper 2014)
