# S01.06 T302 L1 PROSPEKTİF — Europe PMC (2026-11-04)

**Tur:** VA-194 · **Soru:** S01.06 disinhibisyon → kilo (prospektif/boylamsal eğim) · **Katman:** L1 (ölçüm-tarama; davranış yordayıcıları L3'e köprülenir)
**Kural:** figürler + tam-metin + supplementler, asla abstract. Yazar cümlesi (abstract/discussion) VERİ sayılmaz, iddia sayılır. Abstract-only kayıt taslak sayılır, iddia üretmez. Sayı UYDURULMADI.
**Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (2026-11-04). Bu dosya TEK arama-dizesi taramasıdır; KÜNYE/SINIFLANDIRMA/TASARIM/VERİ/YAZAR İDDİASI/ZAYIFLIKLAR/BAĞLANTILAR mantığı Fig-düzeyi mini-ekstraksiyon bloklarında (M1–M2) aynen korunur; VERİ tablosuna yalnızca Fig/Tab/supplement/metinden sayı girer, abstracttan sayı girmez.

## TAM SORGU (tek dize, aynen)

```
TITLE_ABS:(disinhibition) AND TITLE_ABS:(weight) AND TITLE_ABS:(prospective OR longitudinal)
```

## ÇAĞRI

- **Veritabanı:** Europe PMC REST (`resultType=core`)
- **Endpoint (sayfa 1):** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(disinhibition)%20AND%20TITLE_ABS:(weight)%20AND%20TITLE_ABS:(prospective%20OR%20longitudinal)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=25&resultType=core`
- **Sayfa 2 cursor:** `cursorMark=AoIIP2gDtygzODg1MzY5Ng==` · **Sayfa 3 cursor:** `cursorMark=AoIIPvFSMCgyMjI3ODQyNg==`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `PUB_YEAR:[2000 TO 2026]` (2000–2026; VA-194 plan filtresi)
- **hitCount:** **66** (3 dilimde çekildi: 25 + 25 + 16 = 66; `nextPageUrl` cursor zinciri doğrulandı)
- **Kayıt:** `02_LITERATUR/kayitlar/2026-s01-06-T302-L1-prospektif.md`
- **Not:** Bu dosyada YALNIZCA yukarıdaki tek dize çalıştırıldı. K5/K5b/L2/L3 bu dosyada ÇALIŞTIRILMADI. Bu tarama iddia-defterine iddia YAZMAZ; M1–M2 dışındaki tüm sayılar yazar-iddiası düzeyindedir.

## SIRALAMA İLKESİ (S01.06-T302-L1)

Prospektif/boylamsal ID-eğim (başlangıç disinhibisyonu → sonraki kilo/BMI değişim eğimi) taşıyanlar üstte; içsel (ID) vs dışsal (ED) ayrımı yapanlar ayrıca öne alınır; kesitsel/derleme/hayvan/olgu alta; abstract-only hariç (kural). Fig/Tab görülenler (M1–M2) mini-ekstraksiyona girer; tam-metinsizler Fig-borcuna yazılır, sayıları VERİ'ye girmez.

## ADAYLAR (sorgu-dili: 66; S01.06 relevans sırasıyla, prospektif ID-eğim öne)

### R1. Lillis vd. 2016 — NWCR 5-yıllık içsel-disinhibisyon geri-alım yordayıcısı (prospektif ID-eğim; Fig-kanıtlı → M2)
- **Başlık:** Internal disinhibition predicts 5-year weight regain in the National Weight Control Registry (NWCR).
- **PMID:** 27812382 · **PMCID:** PMC5066638 (açık erişim) · **DOI:** 10.1002/osp4.22 · **Dergi:** Obes Sci Pract 2:83–87 · **Yıl:** 2016
- **ARAMA-KAPSAMI (şablon-bölümü):** Nasıl bulundu: sorgu-hiti (sayfa 1, sıra 20). Tam-metne erişim: EVET (PMC5066638 fullTextXML çekildi, Fig 1 + Tab 1 görüldü). Supplement: yok (`hasSuppl N`). Fig kontrolü: YAPILDI → M2.
- **Tasarım (özet):** NWCR (≥13.6 kg vermiş, ≥1 yıl korumuş) n=5320; yıllık kilo + EI (ID 8 madde / ED 6 madde) başlangıç, 1/3/5. yıl; linear mixed model (baseline-yordayıcı + prospektif-yordayıcı analizleri).
- **Prospektif ID-eğim notu (Fig-kanıtlı):** Başlangıç ID hem düzey hem eğim yordar; prospektif ID (1-yıl önceden) sonraki-yıl kaybı yordar; ED tek başına eğim yordamaz, ID×ED etkileşimi prospektifte anlamlı. Detay M2'de.

### R2. Brunner vd. 2021 — Whitehall II 20-yıllık GRS × disinhibisyon BMI-trajektorisi (prospektif; disinhibisyon=düzey, eğim=null; Fig-kanıtlı → M1)
- **Başlık:** Appetite disinhibition rather than hunger explains genetic effects on adult BMI trajectory.
- **PMID:** 33446837 · **PMCID:** PMC8005371 (açık erişim) · **DOI:** 10.1038/s41366-020-00735-9 · **Dergi:** Int J Obes 45:758–765 · **Yıl:** 2021
- **ARAMA-KAPSAMI (şablon-bölümü):** Nasıl bulundu: sorgu-hiti (sayfa 1, sıra 11). Tam-metne erişim: EVET (PMC8005371 fullTextXML çekildi, Tab 1 + Tab 2 + Fig 1 + Fig 2 görüldü). Supplement: var (`hasSuppl Y`; docx, bu turda açılmadı — borç değil, kapsam-dışı). Fig kontrolü: YAPILDI → M1.
- **Tasarım (özet):** Whitehall II, n=2464 (1896 erkek + 568 kadın), 45–65 yaş, 4 klinik BMI (5-yıl aralık, 1997–2013); başlangıç EI disinhibisyon/hunger + 92-SNP GRS (medyan-split); linear mixed model + bootstrap mediation.
- **Prospektif ID-eğim notu (Fig-kanıtlı):** Yüksek disinhibisyon ≈ +2.96 kg/m² düzey farkı (eğim etkileşimi p=0.49, null); açlık +1.20 düzey + eğim 0.023/yıl (p=0.0021); disinhibisyon GRS-BMI ilişkisinin %33.7'sini açıklar. Yani ID = düzey-çapası, eğim-kanıtı DEĞİL. Detay M1'de.

### R3. Halliday vd. 2020 — aşırı-beslenme yanıtı + boylamsal kilo (OP/OR; Fig-borcu)
- **Başlık:** Appetite-Related Responses to Overfeeding and Longitudinal Weight Change in Adults Classified as Obesity-Prone or Obesity-Resistant.
- **PMID:** 31970906 · **PMCID:** PMC6986307 (`inPMC Y`, `hasPDF Y`, `isOpenAccess N`) · **DOI:** 10.1002/oby.22687 · **Dergi:** Obesity · **Yıl:** 2020
- **ARAMA-KAPSAMI (şablon-bölümü):** Nasıl bulundu: sorgu-hiti (sayfa 1, sıra 12). Tam-metne erişim: HAYIR (bu turda fullTextXML 500 döndü; PDF Fig-seviyesinde açılmadı). Supplement: var ama açılmadı. Fig kontrolü: YAPILAMADI (borç). Aşağıdaki sayılar abstract-düzeyidir, VERİ sayılmaz.
- **Tasarım (abstract-düzeyi):** OP n=22 / OR n=30; 3-gün ökalorik + 3-gün %140 aşırı-beslenme + 3-gün ad-lib; VAS + 24-saat ghrelin/PYY; yıllık kilo 4.0±1.3 yıl.
- **Prospektif ID-eğim notu (abstract-iddiası, hüküm değil):** Yazar ifadesiyle başlangıç disinhibisyonu boylamsal kilo ile korele (n=48; r=0.35; p=0.02); OP'da kısıtlama/disinhibisyon daha yüksek; OR'da aşırı-beslenme-sonrası alım düşerken OP'da düşmedi.

### R4. Chaput vd. 2011 — kısa-uyku × disinhibisyon 6-yıllık kilo (Quebec Family Study; Fig-borcu)
- **Başlık:** The association between short sleep duration and weight gain is dependent on disinhibited eating behavior in adults.
- **PMID:** 21966060 · **PMCID:** PMC3174831 (`inPMC Y`) · **DOI:** 10.5665/sleep.1264 · **Dergi:** Sleep · **Yıl:** 2011
- **ARAMA-KAPSAMI (şablon-bölümü):** Nasıl bulundu: sorgu-hiti (sayfa 2). Tam-metne erişim: HAYIR (bu turda açılmadı). Fig kontrolü: YAPILAMADI (borç). Sayılar abstract-düzeyi, VERİ değil.
- **Prospektif ID-eğim notu (abstract-iddiası):** ≤6 saat + yüksek-disinhibisyon 6-yılda kilo/bel artışı; düşük-disinhibisyonlu kısa-uyuyanlar ortalama-uyuyanlardan farklı değil; yüksek-ID kısa-uyuyanlarda overweight/obezite insidansı ~2.5 kat (yazar ifadesi).

### R5. Drapeau vd. 2003 — 6-yıllık yeme-davranışı değişimi → kilo değişimi (Quebec Family Study; Fig-borcu)
- **Başlık:** Do 6-y changes in eating behaviors predict changes in body weight? Results from the Québec Family Study.
- **PMID:** 12821966 · **DOI:** 10.1038/sj.ijo.0802303 · **Dergi:** Int J Obes · **Yıl:** 2003
- **ARAMA-KAPSAMI:** sorgu-hiti (sayfa 3). Tam-metin: HAYIR (`inPMC N`). Fig-borcu. Sayılar VERİ değil.
- **Prospektif not (abstract-iddiası):** 6-yıllık kısıtlama değişimi kilo değişimiyle negatif korele (p<0.05); kadınlarda yüksek kısıtlama kilo-alım yönünde, erkeklerde ters yön (yazar ifadesi); disinhibisyon-skorunda kadınlarda düşüş (duygusal/habitüel duyarlılık kaynaklı).

### R6. Konttinen vd. 2015 — SOS 10-yıllık yordayıcılar (cerrahi + konvansiyonel; Fig-borcu)
- **Başlık:** Psychological aspects of eating behavior as predictors of 10-y weight changes after surgical and conventional treatment of severe obesity: results from the Swedish Obese Subjects intervention study.
- **PMID:** 25527746 · **DOI:** 10.3945/ajcn.114.095182 · **Dergi:** Am J Clin Nutr · **Yıl:** 2015
- **ARAMA-KAPSAMI:** sorgu-hiti (sayfa 2). Tam-metin: HAYIR (`inPMC N`). Fig-borcu.
- **Prospektif not (abstract-iddiası):** Cerrahide başlangıç-öncesi davranışlar sonraki değişimi yordamadı; 6-ay/1-yıl düşük disinhibisyon+açlık ve 1-yıllık büyük düşüşler 2/6/10-yıl daha çok kaybı yordadı (β≈0.11–0.51); kontrolde 1-yıllık kısıtlama-artışı 2-yıl kaybı yordadı.

### R7. Chaput vd. 2009 — Quebec risk-faktörleri kesit + 6-yıl boylamsal (Fig-borcu)
- **Başlık:** Risk factors for adult overweight and obesity in the Quebec Family Study: have we been barking up the wrong tree?
- **PMID:** 19360005 · **DOI:** 10.1038/oby.2009.116 · **Dergi:** Obesity · **Yıl:** 2009
- **ARAMA-KAPSAMI:** sorgu-hiti (sayfa 2). Tam-metin: HAYIR. Fig-borcu.
- **Prospektif not (abstract-iddiası):** 6-yılda kısa-uyku + yüksek disinhibisyon/kısıtlama + düşük kalsiyum kilo-alım/obezite yönünde (yazar ifadesi).

### R8. Neumann vd. 2018 — Alman Kilo-Kontrol-Kaydı 2-yıllık trajeleri (WS vs WUS; Fig-borcu)
- **Başlık:** Features and Trajectories of Eating Behavior in Weight-Loss Maintenance: Results from the German Weight Control Registry.
- **PMID:** 30230246 · **DOI:** 10.1002/oby.22270 · **Dergi:** Obesity · **Yıl:** 2018
- **ARAMA-KAPSAMI:** sorgu-hiti (sayfa 1, sıra 24). Tam-metin: HAYIR (`inPMC N`, `hasPDF N`). Fig-borcu.
- **Prospektif not (abstract-iddiası):** Stabil (WS n=280) vs stabil-olmayan (WUS n=160); başlangıçta WS'de kısıtlama/duygusal/dışsal daha düşük; kısıtlama her iki kolda düştü (yüksek kaldı); duygusal/dışsal WS'de stabil, WUS'da arttı.

### R9. Ostendorf vd. 2021 — 18/24-ay davranışsal kilo-verme trajektörleri (regainer vs maintainer; Fig-borcu bu turda)
- **Başlık:** Predictors of long-term weight loss trajectories during a behavioral weight loss intervention: An exploratory analysis.
- **PMID:** 34631135 · **PMCID:** PMC8488452 (açık erişim) · **DOI:** 10.1002/osp4.530 · **Yıl:** 2021
- **ARAMA-KAPSAMI:** sorgu-hiti (sayfa 1). Tam-metin: EVET-olabilir (`inPMC Y`, `hasPDF Y`) ama bu turda Fig-seviyesinde açılmadı → Fig-borcu (sayı UYDURULMADI). Supplement açılmadı.
- **Prospektif not (abstract-iddiası):** n=140 kümeli (regainer 91 / maintainer 49); maintainer'da disinhibisyonda daha büyük düşüş + kısıtlamada artış (p<0.05, yazar ifadesi).

### R10. Falck vd. 2017 — genç-erişkin 12-ay disinhibisyon × fiziksel-aktivite (Fig-borcu)
- **Başlık:** Physical activity, eating traits and weight in young adulthood: a cross-sectional and longitudinal study.
- **PMID:** 31516724 · **PMCID:** PMC6727841 (açık erişim) · **Yıl:** 2017
- **ARAMA-KAPSAMI:** sorgu-hiti (sayfa 2). Tam-metin bu turda açılmadı → Fig-borcu.
- **Prospektif not (abstract-iddiası):** Bazalde DI kilo ile ilişkili (B=0.942, p<0.01); PA × DI etkileşimi (B=−0.008, p=0.02); CR-değişimi × PA kilo-değişimini yordadı (B=0.004, p<0.01) — yazar ifadesi, VERİ değil.

### Diğer sorgu-hitleri (S01.06'ya doğrudan ID-eğim malzemesi değil; tek-tek kayıt açılmadı, sayı YAZILMADI)
- Yergey vd. 2026 bariatrik + ADHD/duygusal-yeme boylamsal (PMID 42660782); TRE-iştah-enflamasyon RKÇ (42508996); CALERIE kilo-değişkenliği prospektif (42316515); retatrutid iştah faz-2 (40916725); mindful-eating RKÇ meme-kanseri (42801445); duygusal-yeme-Akdeniz (41599869); ADNI-nöropsikiyatri (40261292); gebelik-kilo çift-sağlıklı-yeme (38542733); EMA-reaktivite 12-ay prospektif ×2 kayıt (36849665 + ISSN-kaydı); ALS-hipotalamus (38875517); kesitsel-ilişkiler (38187125, 31759280, 32667840); bariatrik-tat-ödül 1-yıl (34836201); RYGB-13-yıl hedonik (35505168); POUNDS-Lost uyku-enerji (35202469); leptin-menopoz-anoreksiya (33721233); ergen-RRV/delay-discounting (31875519); çocuk-BMI 5-15→24 yaş (30053676); SOS-dışı psikolojik-kilo-verme serisi (20541573, 19942018, 25053582, 20302986, 24331108, 16989704, 19857626); kısıtlama-PYY (20541573); ilaç-yeme-davranışları (23557818); abiliti-GES 27-ay (25771794); ergen-diyet-kısıtlama (30466435 + CDN-kaydı); everolimus-kardiyak-rabdomiyom (30745769); stres-anhedoni kilo (27002702); AHEAD-kısa-kilo-değişkenliği (26354535); hedef-odak kilo (21678179); derleme (22796186); Quebec-aile-aşırı-kilo riski (20975298); postmenopoz 4-yıl açlık-yordayıcı (16799144 — disinhibisyon null, açlık pozitif; aleyhte-çapa); çocuk-kontrol-pratikleri (18166535); DMPA-ergen (15050987); 5-yaş riskli-kızlar (15215771); HAES kısa-etki (17426331); zonisamid/BED açık-etiket ×2 (14744168, 17194267); memantin-BED (18433015); psikososyal-yordayıcı derlemesi (15655038); psikobiyolojik-erkek kilo-verme (16112692); açlık-hissi obez/non-obez (11840185); yeşil-çay (16351782); öğün-replasmanı (23236298); Framingham-çocuk ebeveyn (11093294); Hollanda-çocuk leptin (18282590); büyük-kilo-kayıp-koruma psikolojik (19045969); şizofreni-mortalite (11217537 — konu-dışı).
- Kural gereği abstract-only / konu-dışı kayıtlara Fig-sayısı YAZILMADI.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız Fig/Tab görülen; abstract değil)

### M1. R2 — Brunner 2021 (PMID 33446837, PMC8005371) — Tab 1 + Tab 2 + Fig 1 + Fig 2

#### KÜNYE
- **Başlık:** Appetite disinhibition rather than hunger explains genetic effects on adult BMI trajectory.
- **Yazarlar / yıl / dergi:** Brunner EJ, Maruyama K, Shipley M, Cable N, Iso H, Hiyoshi A, Stallone D, Kumari M, Tabak A, Singh-Manoux A, Wilson J, Langenberg C, Wareham N, Boniface D, Hingorani A, Kivimäki M, Llewellyn C / 2021 / Int J Obes (Lond) 45:758–765
- **DOI / PMID:** 10.1038/s41366-020-00735-9 / PMID 33446837 (PMCID PMC8005371)
- **Tam metne erişildi mi:** evet (Europe PMC fullTextXML çekildi, Tab 1 + Tab 2 + Fig 1 + Fig 2 görüldü)
- **Supplement okundu mu:** hayır (docx ek bu turda açılmadı; ana-hüküm supplementten gelmiyor)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-194 turu (T302-L1)

#### SINIFLANDIRMA
- **D kodu:** D4 (gözlemsel boylamsal yordama; randomizasyon yok — tavan)
- **E kodu:** E4 (maruziyet = anket skoru + GRS; doz-karşılaştırması yapılamaz) · **Gerekçe:** kullanılan doz = yok ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** L1 (ölçüm-tarama) + L3 (ödül/davranış — EI disinhibisyon/açlık)
- **İlgili hipotez kartı/kartları:** yok (bu taramada hipotez-kartı eşleşmedi)
- **Rakip model bağlantısı:** M-OBS (gözlemsel yordama)

#### TASARIM
- **Model sistemi:** insan; Whitehall II kohortu (Londra memurları, Avrupa-kökenli), 45–65 yaş bandı; n=2464 (1896 erkek + 568 kadın)
- **n:** toplam 2464 ; grup başına GRS-düşük 1329 / GRS-yüksek 1135 ; **biyolojik replikat** 2464 / teknik replikat yok
- **Süre:** ~20 yıl (1997–99 → 2012–13; 4 klinik BMI, ~5-yıl aralık); kilo 65 yaş-sonrası plato/düşüşe girdiği için 45–65 penceresi analizlendi
- **Maruziyet / müdahale:** başlangıç EI disinhibisyon (16 madde) + açlık (14 madde) skorları (medyan-split) + 92-SNP GRS (medyan-split); müdahale YOK
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (gözlemsel; düşük-skor grupları içsel karşıtlık)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (teyitsiz)
- **Birincil sonlanım (önceden belirlenmiş):** BMI-trajektorisi (linear mixed model; yaş-doğrusal + kuadratik + doğum-kohortu + cinsiyet ayarlı)
- **Ölçüm yöntemi:** kilo/boy = klinik ölçüm (hemşire, standart protokol); iştah = EI öz-bildirim (Cronbach disinhibisyon erkek 0.77/kadın 0.84; açlık 0.72/0.76)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — kohort protokolü; sonlanım kayması değerlendirilemedi)

#### VERİ

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| BMI düzey-farkı, yüksek-GRS vs düşük-GRS (45 yaş) | düşük-GRS: BMI 25.7 (SD 3.7), n=1329 | yüksek-GRS: BMI 26.6 (SD 3.8), n=1135 | +0.9 kg/m² (model-katsayı 0.88) | — | %95 CI 0.56–1.20; p<0.0001; yaş-etkileşimi 0.005/yıl (−0.010–0.019), p=0.54 (eğim-null) | Tab 1 + Tab 2 |
| BMI düzey-farkı, yüksek-disinhibisyon vs düşük (45 yaş) | düşük-DI | yüksek-DI | +2.96 kg/m² | — | %95 CI 2.66–3.25; p<0.0001; yaş-etkileşimi 0.005/yıl (−0.009–0.020), p=0.49 (eğim-null) | Tab 2 + Fig 1B |
| BMI düzey-farkı, yüksek-açlık vs düşük (45 yaş) | düşük-açlık | yüksek-açlık | +1.20 kg/m² | — | %95 CI 0.82–1.59; p<0.0001; yaş-etkileşimi +0.023/yıl (0.008–0.038), p=0.0021 (eğim-pozitif) | Tab 2 + Fig 1C |
| GRS-disinhibisyon skorları (başlangıç) | düşük-GRS: DI 4.38 (SD 3.11); açlık 3.37 (SD 2.59); yüksek-DI %48.3 | yüksek-GRS: DI 4.95 (SD 3.42); açlık 3.62 (SD 2.73); yüksek-DI %55.3 | DI +0.57 puan | — | DI p<0.0001; açlık p=0.018 | Tab 1 |
| 20-yıllık ortalama BMI-artışı | erkek +2.1 kg/m² (~6.1 kg @1.7 m); kadın +2.6 kg/m² (~7.5 kg @1.7 m) | — | — | — | — | metin (P18) |
| Mediation: GRS-BMI ilişkisini açıklayan pay | — | disinhibisyon %33.7 | — | — | %95 CI 29.1–42.9 (bootstrap 2000); açlık eklenince ek-attenüasyon YOK | Fig 2 + metin (P19) |

- **Dağılım ölçüsü:** SD (Tab 1) + model %95 CI (Tab 2/Fig 1–2); SEM değil (çeviri gerekmedi)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) başlangıç BMI ~25.7–26.6 kg/m²; Tab 1 mutlak ölçekli
- **Doz–yanıt (K4):** uygulanamaz (medyan-split; monoton eğri yok)
- **Zaman seyri:** 45–65 yaş paralel-trajeleri (Fig 1A/B paralel; Fig 1C açlık-yüksek hafif ıraksar); EI yalnızca başlangıçta → davranış-değişimi yakalanmadı
- **Etki büyüklüğü (standardize):** raporlanmadı (ham β + CI aynen alındı)
- **Dropout / kayıp veri:** faz-başına BMI-mevcudiyeti %84–99 (Fig S1 atfı; supplement açılmadı); GRS-bilinen %51 (n=2464/4794); seçim-biası metinde testli (DI-BMI r 0.46 vs 0.41, p=0.08)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1A/B/C eğri-CI bantları + Fig 2 mediation-%95 CI (tabloda CI var, figürde görsel)

#### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Disinhibisyon BMI-düzeyini büyük taşır (~3 kg/m²) ve GRS-etkisinin ~1/3'ünü istatistiksel olarak açıklar; ama 20-yıllık EĞİMİ taşımaz (etkileşim-null). Açlık küçük-düzey + hafif-eğim taşır. Yani prospektif ID-eğim kanıtı YOK, ID-düzey kanıtı VAR.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Disinhibisyonun kilo-alımını *hızlandırdığını* göstermez (paralel-trajeler). Genetik-aracılık nedensel-aracılık DEĞİLDİR (tek-zamanlı EI + gözlemsel mediation). Trait-ölçüm state-prodro m DEĞİLDİR.
- **Nedensellik etiketi (K6):** KORELE (düzey) / EĞİM-NULL · **Gerekçe:** randomizasyon yok; zaman-sırası GRS→BMI için var ama EI tek-nokta; eğim-etkileşimi null
- **Ters nedensellik kontrolü (K7):** uygulanabilir (kilo→disinhibisyon) ; ayrıştırıcı veri YOK
- **İnsana çeviri mesafesi:** insan kohortu ama memur-kohortu + Avrupa-kökenli + öz-bildirim EI; genel-popülasyona replikasyon gerekir (yazar da yazar)

#### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "Appetite disinhibition is most likely to be a defining characteristic of genetic susceptibility to obesity; high disinhibition rather than hunger may underlie vulnerability to obesogenic environments."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** düzey-aracılık veriyle uyumlu; ama "trajectory" başlığı eğim-çağrışımı yapar — eğim-etkileşimi null olduğu Fig 1B/Tab 2'de açık; başlık düzey-farkını trajektori-düzleminde gösterir, hız-farkını değil

#### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** EI tek-zamanlı (davranış-değişimi yok); GRS DNA'sı bazal-sonrası fazda (seçim-biası testi yapılmış ama kalıntı-risk var); Whitehall II meslek-kohortu (genellenebilirlik kısıtlı); öz-bildirim EI
- **İstatistik sorunları:** medyan-split (güç-kaybı); çoklu-model (Tab S1–S4 supplementte, bu turda doğrulanmadı); mediation %33.7 gözlemsel-attenüasyon (nedensel okunmamalı)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** BHF + MRC + NIA + NHLBI + ESRC (makale-içi Funding; çıkar-çatışması beyanı supplementte teyitsiz)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu turda aranmadı; çocuk/genetik-iştah literatürüyle tutarlılık yazar-tartışmasında var ama Fig-kanıtı bu dosyaya taşınmadı

#### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (bu tarama iddia-defterine satır düşürmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (eğim-null bir zayıflatma değil, kapsam-notudur)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Whitehall II iştah-genetik serisi (Bryant/Wardle atıfları); çocuk-iştah GRS çalışmaları (metin R8–R14)
- **Açtığı veri açığı:** VA-194 (EI-tekrarlı-ölçüm + plato-öncesi state-ID izlemi; düzey-vs-eğim ayrımı)

### M2. R1 — Lillis 2016 (PMID 27812382, PMC5066638) — Tab 1 + model-katsayıları + Fig 1

#### KÜNYE
- **Başlık:** Internal disinhibition predicts 5-year weight regain in the National Weight Control Registry (NWCR).
- **Yazarlar / yıl / dergi:** Lillis J, Thomas JG, Niemeier H, Wing RR / 2016 / Obes Sci Pract 2:83–87
- **DOI / PMID:** 10.1002/osp4.22 / PMID 27812382 (PMCID PMC5066638)
- **Tam metne erişildi mi:** evet (PMC5066638 fullTextXML çekildi, Tab 1 + Fig 1 görüldü)
- **Supplement okundu mu:** hayır (yok; `hasSuppl N`)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-194 turu (T302-L1)

#### SINIFLANDIRMA
- **D kodu:** D4 (gözlemsel kayıt-içi prospektif yordama; öz-seçimli kayıt — tavan)
- **E kodu:** E4 (maruziyet = ID/ED skoru) · **Gerekçe:** kullanılan doz = yok ; insanda ölçülen aralık = yok ; oran = hesaplanamaz
- **İlgili katman(lar):** L1 (ölçüm-tarama) + L3 (içsel-tetikleyici yeme)
- **İlgili hipotez kartı/kartları:** yok
- **Rakip model bağlantısı:** M-OBS

#### TASARIM
- **Model sistemi:** insan; NWCR (≥13.6 kg vermiş, ≥1 yıl korumuş), ortalama yaş 47.0±12.2, %75 kadın, %95 Beyaz, yüksek-eğitimli
- **n:** toplam 5320 (5-yıl tamamlayan 2574, %48.4) ; prospektif-analiz n=4853 (%91.2) ; **biyolojik replikat** 5320 / teknik replikat yok
- **Süre:** 5 yıl (yıllık kilo; EI başlangıç + 1/3/5. yıl)
- **Maruziyet / müdahale:** EI-disinhibisyon alt-boyutları: ID (8 madde, içsel-ipucu) + ED (6 madde, dışsal-ipucu); müdahale YOK
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (ID/ED birbirine içsel karşıtlık)
- **Randomizasyon:** yok · **Körleme:** katılımcı — / uygulayıcı — / analiz — (teyitsiz)
- **Birincil sonlanım (önceden belirlenmiş):** percent-weight-loss (% kayıp; [güncel – lifetime-maks]/lifetime-maks) ve 1-yıl-sonraki kayıp (prospektif)
- **Ölçüm yöntemi:** kilo = öz-bildirim (validasyonu atıflı); disinhibisyon = EI öz-bildirim
- **Kayıt (registry) no ve protokol uyumu:** (K9 — kayıt-protokolü; sonlanım kayması değerlendirilemedi)

#### VERİ

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| %kilo-kaybı seyri (Tab 1, mean±SD) | başlangıç 30.2±9.2 (n=5320; ~32.7±16.8 kg) | 1-yıl 28.2±10.0; 2-yıl 26.5±10.5; 3-yıl 25.4±10.9; 4-yıl 24.3±11.4; 5-yıl 23.6±11.5 | ~1.6 kg/yıl geri-alım | — | p<0.001 (zaman) | Tab 1 + metin |
| ID/ED seyri (Tab 1) | ID-başlangıç 2.7±2.2; ED 2.4±1.7 | ID-5yıl 3.1±2.4; ED-5yıl 2.6±1.7 (ara: ID-1y 2.8±2.4, ID-3y 2.9±2.5) | ID +0.4; ED +0.2 | — | p'ler<0.001 (küçük-artış) | Tab 1 |
| Bazal-yordayıcı (5-yıl kayıp-düzeyi) | — | ID-katsayı −0.36 (SE 0.05), t=7.132 | — | — | p<0.001 | metin (baseline predictors) |
| Bazal-yordayıcı (5-yıl kayıp-düzeyi) | — | ED-katsayı −0.26 (SE 0.06), t=4.105 | — | — | p<0.001 | metin |
| Bazal-eğim (kayıp-kötüleşme-hızı) | — | ID×zaman −0.10 (SE 0.02), t=4.781 | daha-hızlı geri-alım | — | p<0.001 | metin |
| Bazal-eğim | — | ED×zaman +0.02 (SE 0.03), t=0.676 | — | — | p=0.499 (null) | metin |
| Prospektif (1-yıl-sonraki kayıp) | — | ID −0.27 (SE 0.06), t=2.963 | — | — | p=0.003 | metin (prospective) |
| Prospektif | — | ED −0.03 (SE 0.05), t=0.741 | — | — | p=0.459 (null) | metin |
| Etkileşim | — | ID×ED (bazal) −0.02 (SE 0.01), t=1.882 | — | — | p=0.060 (ns) | metin |
| Etkileşim (prospektif) | — | ID×ED −0.05 (SE 0.01), t=3.842; Fig 1: yüksek-ID + yüksek-ED'de daha-dik geri-alım | — | — | p<0.001 | metin + Fig 1 |

- **Dağılım ölçüsü:** SD (Tab 1) + SE (model-katsayıları); SEM değil
- **Baz değer (baseline) ve mutlak ölçek:** (K8) giriş BMI 25.07±4.5; giriş-kaybı %30.2±9.2 (~32.7 kg); giriş-koruma-süresi 5.2±6.9 yıl
- **Doz–yanıt (K4):** uygulanamaz (sürekli-skor; Fig 1 etkileşim-eğrisi doz-eğrisi değildir)
- **Zaman seyri:** yıllık; prospektif-pencereler bazal→1y, 1y→2y, 3y→4y (2y→3y EI yok)
- **Etki büyüklüğü (standardize):** raporlanmadı (ham katsayı + t aynen)
- **Dropout / kayıp veri:** yıllık-tamam %84/%77/%68/%50/%48 (1–5y); 5-yıl-tamamlayanlar daha-yaşlı/daha-düşük-BMI (seçim-farkı metinde); mixed-model ML ile kayıp-veri tolere edildi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 ID×ED etkileşim-eğrileri (sayısal-eksen bu turda rakama dökülmedi; eğim-yönü metinle uyumlu)

#### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu kohortta ID hem kayıp-düzeyini hem geri-alım-HIZINI yordar (eğim-kanıtı VAR); ED tek-başına hız yordamaz ama yüksek-ID varlığında geri-alımı derinleştirir (prospektif etkileşim).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Genel-popülasyon kilo-alımını göstermez (NWCR öz-seçimli koruyucular); ID-müdahalesinin geri-alımı önleyeceğini göstermez (randomizasyon yok); state-prodro m göstermez (yıllık trait-ölçüm).
- **Nedensellik etiketi (K6):** KORELE (prospektif-yordayıcı, eğimli) · **Gerekçe:** zaman-sırası yordayıcı-önce-sonlanım-sonra ama randomizasyon yok + ters-nedensellik açık
- **Ters nedensellik kontrolü (K7):** uygulanabilir ; ayrıştırıcı veri YOK (geri-alım ID'yi yükseltebilir; ID de 5-yılda +0.4 arttı)
- **İnsana çeviri mesafesi:** insan ama %95 Beyaz + yüksek-eğitim + başarılı-koruyucu seçilimi; öz-bildirim kilo/EI

#### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "ID scale could be a useful screening measure for risk of weight regain; improved psychological coping could be a useful target for maintenance/booster interventions (acceptance/mindfulness)."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** tarama-önerisi veriyle uyumlu (kısa-ölçek + prospektif-eğim); müdahale-önerisi (coping/mindfulness) bu çalışmada test edilmedi — atıf-düzeyi öneri, VERİ değil

#### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** öz-seçim + %51.6 5-yıl-kayıp (tamamlayan-farkı var); öz-bildirim kilo (validasyon atıflı ama kalibrasyon teyitsiz); EI 2/4. yıllarda yok (pencere-boşluğu); NWCR-dışı genelleme kısıtlı (%95 Beyaz)
- **İstatistik sorunları:** çoklu-model (bazal + prospektif + etkileşim) düzeltmesiz α=0.05; 1.6-kg/yıl ortalama-etki bireysel-SD'siz okunmamalı (Tab 1 SD'leri ±10–11.5 puan)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** beyan: "No conflict of interest was declared"
- **Tekrarlanabilirlik (K10):** Niemeier 2007 (1-yıl NWCR ID-yordayıcı) + Butryn 2009 (ID-azalması→koruma) ile aynı-yönde; bağımsız-tekrar Fig-kanıtı bu dosyaya taşınmadı (Fig-borcu)

#### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (bu tarama iddia-defterine satır düşürmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Niemeier 2007 (PMID 17925475 — Fig-borcu, öncelikli); Butryn 2009 (PMID 19180064, PMC5524144 — açık-erisim-adayı); McGuire 1999 (geri-alım-yordayıcıları)
- **Açtığı veri açığı:** VA-194 (ID-kesim-noktası + state-ID vs trait-ID + ED-eşik-etkileşimi)

---

## PROSPEKTİF ID-EĞİM KANITLARI (öne çıkar — Fig vs abstract ayrımıyla)

1. **Eğim-VAR (Fig-kanıtlı): Lillis 2016 (M2).** Başlangıç-ID × zaman −0.10 (p<0.001) + prospektif-ID −0.27 (p=0.003); ED-eğim null; prospektif ID×ED p<0.001. VA-194 için en-temiz prospektif ID-eğim çapasıdır (kayıt-içi koruma-kohortu; genelleme-tavanlı).
2. **Düzey-VAR / eğim-YOK (Fig-kanıtlı): Brunner 2021 (M1).** ID-düzey +2.96 (p<0.0001), eğim-etkileşim p=0.49; GRS-aracılık %33.7. ID'yi eğim-kanıtı diye okumak AŞIRI-OKUMADIR.
3. **Eğim-iddiası (Fig-borcu, abstract-düzeyi): Halliday 2020 (r=0.35, p=0.02, n=48) + Chaput-uyku 2011 (~2.5-kat insidans) + Drapeau 2003 (cinsiyet-spesifik kısıtlama-korelasyonu) + SOS 2015 (post-tedavi 1-yıl-değişim → 10-yıl; β 0.11–0.51) + Alman-Kayıt 2018 (WUS-duygusal/dışsal-artış) + Ostendorf 2021 (maintainer'da ID-düşüşü).** Hiçbiri bu dosyada VERİ sayılmaz; Fig-borcundadır.
4. **Aleyhte-çapa (Fig-borcu): Hays 2006 postmenopoz-4-yıl (n=36): kısıtlama/disinhibisyon null, açlık-hissi pozitif (r=0.386, p=0.020).** ID-her-zaman-yordar genellemesini sınırlar.

## ALEYHTE-BULGULAR (ayrı başlık — VA-194)

1. **Brunner-eğim-null (Fig-kanıtlı):** Yüksek-disinhibisyon 20-yılda daha-hızlı artmaz (p=0.49); hız-farkı açlıkta (p=0.0021). "Disinhibisyon → hızlanma" iddiası bu kohortta TUTMAZ.
2. **ED-tek-başına-null (Fig-kanıtlı, Lillis):** ED-eğim p=0.499 (bazal), p=0.459 (prospektif). Toplam-disinhibisyon-skoru değil SADECE ID (+ koşullu ID×ED) konuşulabilir.
3. **Trait-vs-state (Fig-kanıtlı tasarım-kısıtı):** Her iki Fig-kayıtta da EI başlangıç/yıllık-trait; plato-öncesi state-sıçrama ölçümü YOK. VA-194 "plato-prodrom ölçüm seti" amacına doğrudan cevap vermez; risk-sınıflar.
4. **Öz-seçim-tavanı (Fig-kanıtlı):** NWCR başarılı-koruyucular (%95 Beyaz); Whitehall memur-kohortu. Genel-popülasyon eğimine taşınamaz.
5. **Hays-null (abstract-çapa, Fig-borcu):** Yaşlı-postmenopoz küçük-örnekte (n=36) disinhibisyon kilo-değişimini yordamazken açlık yordar — ID-evrenselliğine karşıt-örnek (Fig-borcu olduğu için tavanlı).

## FİG-BORCU (ulaşılamayan / bu turda açılmayan tam-metinler; sayı UYDURULMADI)

- **Halliday 2020 (PMID 31970906, PMC6986307):** `inPMC Y`, `hasPDF Y` ama fullTextXML 500; PYY-EAA Fig/Tab'ları + r=0.35 saçılımı Stage-3'e borç.
- **Chaput-uyku 2011 (PMID 21966060, PMC3174831):** `inPMC Y`; 6-yıllık uyku×ID Fig/Tab'ı + enerji-alım-tablosu borç.
- **Ostendorf 2021 (PMID 34631135, PMC8488452):** `inPMC Y`, `hasPDF Y`; latent-trajektori Fig'i + ID-değişim SD'si borç (bu turda açılmadı).
- **Falck 2017 (PMID 31516724, PMC6727841):** `inPMC Y`; PA×DI etkileşim Fig'i borç.
- **Neumann/Alman-Kayıt 2018 (PMID 30230246):** `inPMC N`, `hasPDF N`; WS/WUS DEBQ-trajeleri borç.
- **SOS 2015 (PMID 25527746):** `inPMC N`; 10-yıllık SEM-yolu + 1-yıl-değişim tabloları borç.
- **Drapeau 2003 (PMID 12821966) + Chaput 2009 (PMID 19360005) + Hays 2006 (PMID 16799144):** `inPMC N`; Quebec/Hays Fig/Tab'ları borç.
- **Kalan 50+ sorgu-hiti:** S01.06 ID-eğim sorusuna doğrudan malzeme değil (tek-tek Fig-kontrolü yapılmadı; ihtiyaçta Stage-3'te açılır).
- **Brunner supplement (PMC8005371 docx: Tab S1–S4 + Fig S1–S3):** bu turda açılmadı; ana-hüküm etkilenmez (borç değil, not).
- **Lillis Fig 1 sayısal-eksen dökümü:** yön metinle teyitli; piksel-okuma yapılmadı (u-durulmadı).

## SONUÇ (S01.06'ya geçiş; bu dosyada iddia-defterine iddia YAZILMADI)

- **Sorgu-sonucu:** 66 hit (2000–2026). Yokluk-hükmü DEĞİL (yüksek-geri-dönüşlü, düşük-özgüllüklü TITLE_ABS OR-genişlemesi).
- **Prospektif ID-eğim Fig-kanıtı var mı:** EVET — 1 kohort (Lillis NWCR 5-yıl: ID-eğim + prospektif-ID + ID×ED).
- **ID-düzey Fig-kanıtı var mı:** EVET — 1 kohort (Brunner Whitehall 20-yıl: +2.96 düzey, eğim-null, GRS-aracılık %33.7).
- **Eğim-iddiası olup Fig-borcu olanlar:** Halliday/Chaput-uyku/Drapeau/SOS/Alman-Kayıt/Ostendorf/Falck (sayıları VERİ sayılmaz).
- **Sonraki:** Fig-borcu kayıtları `99_SABLONLAR/calisma-kaydi.md` ile makale-başına Fig-kayıtları olarak Stage-3'e borç; en-son ana-oturum S01.06-hükmü + VA-194 notu.
- **VA notu:** Bu tur L1-ölçüm taramasıdır; plato-prodrom ölçüm seti (VA-194) için trait-ID risk-çapası Fig-kanıtlıdır (Lillis-eğim + Brunner-düzey), plato-başlangıcını tespit eden state-sinyal kanıtı YOKTUR.
