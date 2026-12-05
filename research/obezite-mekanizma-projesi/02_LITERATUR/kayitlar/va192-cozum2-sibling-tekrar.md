# ÇALIŞMA KAYDI — va192-cozum2-sibling-tekrar (T370 AJAR-resolution-2)

> Sibling-replikasyon avı (tek sorgu): `(maternal AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity) AND TITLE_ABS:(sibling))` — bu kayıt sorgu-kümesinden seçildi; PMID/DOI Europe PMC + PMC core-kayıt ile doğrulandı (PMID 21220735 / PMCID PMC4440894).
> Figures+supplements-only kuralı: hüküm yalnızca Tab/Fig + supplement-denklemine dayandırıldı; abstract/discussion iddiası VERİ'ye alınmadı.
> SIBLING-TAVANI her hit'e uygulandı: within/between-oranı + Hausman-fark testi; yalnızca Fig/Tab-seviyesinde sibling-dirençli sinyal hüküm doğurur.
> Sorgu-dışı okuma yok: omurga/T355 yeniden okunmadı; ledger/Z/sentez/iddia/INDEX'e dokunulmadı.

---

## KÜNYE
- **Başlık:** Association of maternal diabetes mellitus in pregnancy with offspring adiposity into early adulthood: sibling study in a prospective cohort of 280,866 men from 248,293 families
- **Yazarlar / yıl / dergi:** Lawlor DA, Lichtenstein P, Långström N / 2011 / Circulation 123(3):258–265
- **DOI / PMID:** 10.1161/CIRCULATIONAHA.110.980169 / PMID 21220735 (PMCID PMC4440894; NIHMS265855; publisher-versiyon Circulation'da)
- **Tam metne erişildi mi:** evet (PMC açık erişim author-manuscript tam metin; Tab 1–3 + Fig 1 doğrulandı — abstract'tan sayı alınmadı)
- **Supplement okundu mu:** evet (NIHMS265855-supplement-1.pdf: within/between xtreg denklem eki — ek Fig/Tab yok, model-tanımı doğrulandı)
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T370 va192-cozum2 sibling-tekrar işçisi

## SINIFLANDIRMA
- **D kodu:** D4 (prospektif kayıt-linkage + sibling fixed-effect/between-cluster ayrışımlı kohort — öneri)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = maternal diyabet (gebelikte ikili, doğum-kayıt) ; insanda ölçülen aralık = kohort-içi %0.5 prevalans ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi: 18-yaş BMI) + maternal-intrauterin kapı
- **İlgili hipotez kartı/kartları:** H— (sentez ekibince; va192 maternal-üçgen sibling-kolu)
- **Rakip model bağlantısı:** M-OBS (gözlemsel; within-vs-between ayrışımı konfounder-testidir)

## TASARIM
- **Model sistemi:** insan popülasyonu; İsveç Multi-Generation Register + Medical Birth Register + Askerlik yoklama linkage; 1973–1988 doğumlu singleton erkekler, 1990–2005 yoklama; yalnızca erkek
- **n:** toplam 280866 erkek (248293 aile) diyabet-analizi ; maternal-BMI alt-grup 146894 (136050 aile) ; ≥1 erkek-kardeşli 81139 (ana) / 46066 (BMI-alt-grup) ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** doğum 1973–1988 → yoklama ort 17.8–18 yaş; tek-tarama sonlanımı; kardeş-arası doğum-aralığı ort 1.71 yıl
- **Maruziyet / müdahale:** gebelikte maternal diyabet (ikili; gestasyonel vs pregestasyonel T1/T2 ayrımı YOK — kayıt ikili-kayıt)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** diyabetsiz-gebelik = AÇIK referans (within + between modellerde ref)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (kayıt-linkage; boy-kilo eğitimli-personel standart-ölçüm)
- **Birincil sonlanım (önceden belirlenmiş):** 18-yaş BMI (kg/m², sürekli; iç-çamaşırlı tartı + boy)
- **Ölçüm yöntemi:** yoklama-ölçümü boy-kilo → BMI (yağ-kütle doğrudan ölçülmedi)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel linkage; K9 ön-kayıt yok; Stata xtreg fixed + between-cluster + Hausman-karşılaştırma (supplement-denklem)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan kayıt-linkage — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: yoklama BMI | — (kohort ort ~22.7) | — | — | — | — | Tab 1 |
| Maruziyet prevalansı | diyabetsiz %99.5 | diyabetli %0.5 (1475/280866) | — | — | — | Tab 1 |
| **Overall diyabet→oğul BMI Model 1 (yıl-ayarlı)** | ref 0 | **+1.00 kg/m²** | +1.00 | — | **%95 GA 0.81–1.18** | **Tab 3** |
| **Within-sibling diyabet Model 1** | kardeş-ref | **+0.89** | +0.89 | — | **0.31–1.47** | **Tab 3** |
| **Between-nonsibling diyabet Model 1** | aile-ort ref | **+1.01** | +1.01 | — | **0.81–1.21** | **Tab 3** |
| Hausman within-vs-between Model 1 | — | — | — | — | p=0.68 (farksız) | Tab 3 |
| Overall diyabet Model 3 (+maternal-yaş/parite/eğitim+gestasyon/doğum-ağırlığı) | ref 0 | +0.88 | +0.88 | — | 0.69–1.07 | Tab 3 |
| **Within-sibling diyabet Model 3** | kardeş-ref | **+0.94** | +0.94 | — | **0.35–1.52** | **Tab 3** |
| Between-nonsibling diyabet Model 3 | aile-ort ref | +0.87 | +0.87 | — | 0.68–1.07 | Tab 3 |
| Hausman Model 3 | — | — | — | — | p=0.81 (farksız) | Tab 3 |
| Within-sibling diyabet Model 4 (+erken-gebelik BMI mutual-ayar, n=146894) | kardeş-ref | +1.23 | +1.23 | — | 0.11–2.36 | Tab 3 |
| Between-nonsibling diyabet Model 4 | aile-ort ref | +0.41 | +0.41 | — | 0.15–0.67 | Tab 3 |
| Hausman Model 4 | — | — | — | — | p=0.14 (farksız) | Tab 3 |
| Erken-gebelik BMI per-1kg/m² → oğul BMI, overall Model 1 | — | +0.31 | +0.31 | — | 0.30–0.31 | Tab 3 |
| Erken-gebelik BMI within-sibling Model 1 | kardeş-ref | −0.04 | −0.04 | — | −0.07–−0.01 (null-bant) | Tab 3 |
| Erken-gebelik BMI between-nonsibling Model 1 | aile-ort ref | +0.32 | +0.32 | — | 0.31–0.33 | Tab 3 |
| Hausman BMI | — | — | — | — | p<0.001 (farklı) | Tab 3 |
| ≤3-yıl-aralıklı kardeş duyarlılık | — | Tab 3 ile aynı | — | — | — | metin + Tab 3 notu |
| Akış/örneklem | Fig 1 akış: 390108 → 280866 (%73) / BMI-alt-grup %38 | — | — | — | — | Fig 1 |

- **Dağılım ölçüsü:** %95 GA (xtreg fixed/between, küme-düzeltmeli); Tab 1'de n (%), ort (SD)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) yoklama BMI ort ~22.7; diyabet-farkı +0.9–1.2 kg/m² küçük-orta mutlak etki (~0.25 SD)
- **Doz–yanıt (K4):** uygulanamaz (ikili maruziyet, 1 seviye; BMI-sürekli analizde within-sıfır vs between-pozitif)
- **Zaman seyri:** tek-tarama (18-yaş); etki-hızı yok
- **Etki büyüklüğü (standardize):** diyabet within/between-oranı Model 3: 0.94/0.87 ≈ 1.08 (sönüm %0 — dirençli); BMI within/between-oranı: −0.04/0.32 ≈ −0.13 (tam sönüm)
- **Dropout / kayıp veri:** 390108 → 280866 (%73 kayıt-tamlığı); BMI-alt-grup %38; within-tahmin yalnızca diskordant-kardeşlere dayanır (sayı Tab'da verilmedi — güç Hausman p ile izlenir)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 yalnızca akış-şeması (ölçüm-değeri yok); Fig-yok BMI-eğrisi yok; supplement yalnızca model-denklemi

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı-örneklemde maternal-diyabet sinyali aile-içine inince KORUNUYOR (within +0.94 vs between +0.87, Hausman p=0.81; BMI-ayarlı Model 4'te within +1.23 vs between +0.41, p=0.14 farksız). Klasik sibling-dirençli örüntü: sinyal kardeşler-ARASINDA da taşınıyor → paylaşılan-ailesel konfounder (genotip, SES, ev-diyeti) tek-açıklama olamaz. Buna karşılık erken-gebelik BMI sinyali within'da TAMAMEN sönüyor (−0.04 vs +0.32, p<0.001) → BMI-ilişkisi ailesel-karıştırıcıdır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Diyabet-kanıtlandı" göstermiyor — within-GA geniş (0.35–1.52; Model 4'te 0.11–2.36), gestasyonel/T1/T2 ayrımı yok, yalnızca-erkek, BMI yağ-kütle-vekilidir. "BMI etkisizdir" de göstermiyor — anneler lean (%2 obez), varyasyon-darlığı + BMI-vekil-hatası within-sıfırı açıklayabilir; bariatrik-aşırı-obez serisiyle çelişki çözülmedi.
- **SIBLING-TAVANI uygulaması (her hit):** Lawlor-hit: diyabet tavan-oranı ~1.08 → TAVAN-ÜSTÜ (dirençli, tekrar-BULUNDU); BMI tavan-oranı ~−0.13 → TAVAN-ALTI (null, ailesel). Diğer sorgu-hitleri Fig-kuralıyla elendi: Bohn 2022 (sibling-sayısı/BMI-SDS, maternal-intrauterin within-yok); Maslin 2024 (interpregnancy-değişim null — va192 setinde ayrı kayıtlı, Fig-kanıtı bu kayda taşınmadı); Kral 2014 (maternal-kaygı, BMI-sonlanımı yok); derleme-şemsiye (Shah 2023 türü) primer-Fig yok.
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** within≈between + maternal-BMI/doğum-ağırlığı/gestasyon-ayarına + ≤3-yıl duyarlılığa dayanıklılık intrauterin-katkıyı destekler; ancak kayıt-tipi + heterojen-diyabet + erkek-sınırlılığı NEDEN-tekliği kurdurmaz
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil — maruziyet (gebelik) sonlanımdan (18-yaş) önce; ayrıştırıcı veri yok (doğum-ağırlığı-aracılığı Model 3'te test edildi, sönüm yok)
- **İnsana çeviri mesafesi:** doğrudan insan; evren İsveç 1973–1988 doğumlu erkekler (lean-anne kohortu, %2 obez) → güncel-yüksek-obezite kohortlarına + kadın-offspring'e genelleme-sınırlı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Maternal diabetes has long-term consequences for greater BMI in offspring and this association is likely to be via intrauterine mechanisms and is independent of maternal BMI in early pregnancy."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** yazar "likely intrauterine" diyor; veri within-dirençliliği destekliyor ancak diyabet-tipi/glisemi-kontrolü + yağ-kütle-ölçümü + kadın-genellemesi veride YOK — yazarın kendisi limit olarak yazar (BMI-vekil, erkek-sınırlı, heterojen-diyabet)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** diyabet-tipi ayrımı YOK (gestasyonel/T1/T2 karışık, kontrol-düzeyi bilinmiyor); yalnızca-erkek (kadına genelleme yok); maternal-BMI alt-grup %38 (seçim); BMI yağ-vekilidir (DPP-kaynaklı yağ-fazlası BMI'da gizlenebilir); within yalnızca diskordant-kardeşe dayanır (n bildirilmedi)
- **İstatistik sorunları:** Model 4 within-GA geniş (0.11–2.36, güç-sınırlı); çoklu-model (1–4) düzeltmesiz; p-değeri yalnızca Hausman; etkileşim BMI-kategorisi p>0.8 (güç-sınırlı olabilir)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** US NIH R01-DK077659 + UK MRC G0600705 + İsveç Araştırma-Konseyi; çıkar-beyanı yok
- **Tekrarlanabilirlik (K10):** Pima-diskordant Dabelea 2000 (n=182, 52 aile) ile YÖN-tutarlı; bu kayıt ulusal-ölçekte (280866/248293 aile) tekrar-büyüklüğündedir; BMI-within-null Richmond-MR/paternal-simetri ile yön-tutarlı

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (sentez ekibi satır eşleştirecek)
- **Bu çalışmanın zayıflattığı iddia(lar):** "maternal-BMI→oğul-BMI nedenseldir" iddiası: within −0.04 vs between +0.32 (p<0.001) ile zayıflar (Tab 3); "diyabet-ilişkisi tümüyle aileseldir" iddiası: within +0.94 (0.35–1.52) vs between +0.87 ile zayıflar
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Dabelea 2000 Pima-diskordant (PMID 11118027); Gillman 2003 (BMI-ayarlı sönüm örneği); paternal-BMI-simetri + FTO-IV çalışmaları (Discussion [34][35] atıflı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) diyabet-tipi + glisemi-kontrol + maternal-BMI-sürekli + kadın-offspring + yağ-kütle-ölçümlü diskordant-kardeş tekrarı gerekli

---

*Fig/Suppl-damgası: Tab 3 (birincil-hüküm) + Fig 1 (akış) + NIHMS265855-supplement-1 (xtreg-denklem) doğrulandı; metin-içi sayı kullanılmadı. SIBLING-TAVANI: diyabet 1.08 (dirençli) / BMI −0.13 (sönümlü). K6 KATKILI (diyabet-intrauterin) + KORELE (BMI-ailesel); K7 uygulanamaz. TASLAK DEĞİL — tam-metin + supplement doğrulamalı Fig-kaydı.*
