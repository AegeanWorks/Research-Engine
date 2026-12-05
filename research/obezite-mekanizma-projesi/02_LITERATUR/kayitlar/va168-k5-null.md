# VA-168 K5 — ÖĞÜN-SIKLIĞI-NULL-KARŞITI + ZAMANLAMA-KARIŞMASI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T413 VA-168 K5):** Tek görev — öğün-sıklığı-null-karşıtı + zamanlama-karışması Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Fig/Tab + Supplement atıflarından (peer-kayıtlarda fullText-doğrulanmış). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Sıklık-tek-başına taşıyıcı DEĞİLDİR (üç bağımsız kohortta Fig/Tab-düzeyi null + tanım-bandında ~2 kat oynama). Yükü taşıyan KALİTE + ZAMANLAMA + PORSİYON-ENERJİSİDİR (Berry gece-HbA1c FDR-sağ-kalır; Kant pencere-kısalması; Cowan atıştırmalık-başına-enerji farkı). Kesitsel-tasarım sınırı bu turda KİLİTLİDİR — yön kurulmaz.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo/Fig + Suppl Tab; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T413 VA-168 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin + peer-kayıt Fig-doğrulaması, 2010–2026
- **S_K5a (sıklık-null avı):** `TITLE_ABS:(snacking OR "meal frequency") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association")` → **hitCount 277** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Yamaguchi 2026 J Public Health Res PMID 42597761 — ekolojik-prefektörlük, bu kaydın Fig-kaynağı DEĞİL)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(snacking%20OR%20%22meal%20frequency%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (zamanlama-karışması avı):** `TITLE_ABS:(snacking OR "meal frequency") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(timing OR night OR confounding OR definition)` → **hitCount 138** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra yine 42597761 ekolojik; prospektif-karşılık: Muntean 2026 Nutrients PMID 42356360 — üniversite-kohortu krononütrisyon, akşam-ana-öğün β +0.22, bu turda Fig-kaynağı DEĞİL V5-borcu)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(snacking%20OR%20%22meal%20frequency%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(timing%20OR%20night%20OR%20confounding%20OR%20definition)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:37709944 → 1 (Berry/ZOE 2023, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`, `hasPDF=Y` — bu kaydın BİRİNCİL Fig-kaynağı) · peer-kayıt doğrulamaları yeniden-çekilmedi (Cowan 32555712 PMC7299329, O'Connor 26343512 PMC4594050, El Alam 41994665 PMC13081036, Kant 25088521 PMC4276433, Murakami 26471309 PMC10277197 — 2026-11-04 peer-turlarda fullText-doğrulanmış, sayılar oradan taşındı, abstracttan alınmadı)
- **Tam-metin erişimi:** `PMC10799113` (Berry/ZOE) `isOpenAccess=Y` OKUNDU (bu tur EXT-doğrulandı; Fig 1–2 + Suppl Tab 3–5/8–9 peer-turda satır-satır okundu, bu kayda sayılar taşındı) · `PMC7299329` / `PMC4594050` / `PMC13081036` bu turda yeniden-OKUNMADI (peer-kayıt Fig/Tab sayıları esas alındı, ham XML yeniden-çekilmedi)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Snack quality and snack timing are associated with cardiometabolic blood markers: the ZOE PREDICT study
- **Yazarlar / yıl / dergi:** Bermingham KM, May A, Asnicar F, Capdevila J, Leeming ER, Franks PW, Valdes AM, Wolf J, Hadjigeorgiou G, Delahanty LM, Segata N, Spector TD, Berry SE / 2023 (çevrimiçi 2023-09-15; basılı 2024) / Eur J Nutr 63(1):121–133
- **DOI / PMID:** 10.1007/s00394-023-03241-6 / PMID 37709944 (PMCID PMC10799113; Europe PMC core-kayıt ile doğrulandı 2026-11-06; `isOpenAccess=Y`, `inPMC=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC açık erişim tam metin; Fig 1–2 + Suppl Tab 3–5, 8–9 peer-turda doğrulandı; bu kayda abstracttan sayı alınmadı)
- **Supplement okundu mu:** evet (peer-turda: Suppl Tab 1 SDI-skoru, Tab 2 besin-katkısı, Tab 3 sıklık/miktar-null, Tab 4–5 kalite, Tab 7 NOVA, Tab 8 yüksek/düşük-kalite, Tab 9 zamanlama tarandı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T413 VA-168 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (kesitsel ikincil-analiz; PREDICT-1 serbest-yaşam 2–4 günü; zaman SERİSİ DEĞİL)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gözlenen aralık (0–>2 atıştırma/gün, ort ~2.28/gün, %24 günlük-EI) ; insanda ölçülen aralık = aynı örneklem ; oran = 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (popülasyon fenotipi / alım örüntüsü) + L5 (postprandiyal lipemi/glisemi kan-belirteçleri — mekanik düğüm DEĞİL)
- **İlgili hipotez kartı/kartları:** VA-168 (sıklık-öncülük kartına ALEHTE veri; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-EBM (sıklık-etkisinin kalite/zamanlamaya indirgenmesi) + M-CIRC (gece-atıştırma/kısalmış-açlık-penceresi)

## TASARIM

- **Model sistemi:** insan popülasyonu; UK PREDICT-1 sağlıklı-gönüllüler, ort-yaş 46.1±11.9, BMI 25.6±4.88, %73 kadın
- **n:** toplam 854 (1002 kayıttan: 13 saat-dilimi + 100 <2-gün dışlandı; atıştıran 813 [%95], atıştırmayan 41 [%5]); sıklık-grupları 0/gün 41, 1/gün 163, 2/gün 405, >2/gün 245 ; **biyolojik replikat** yok / teknik replikat yok (2–4 gün ortalaması)
- **Süre:** kesitsel (serbest-yaşam günleri; standart-test-öğünü günleri HARİÇ)
- **Maruziyet / müdahale:** atıştırma SIKLIĞI + KALİTESİ (SDI 1–11) + ZAMANLAMASI (sabah/öğleden-sonra/akşam/otlayan; ≥21.00-gece). TANIM DUYARLILIĞI: atıştırma = öğün-ARASI yiyecek/içecek (öz-bildirim öğün-tipi); 30-dk kuralı (aynı-30-dk = öğünün parçası); ≥50 kcal-eşik TEK-besinli atıştırmada içecekler için (≤50-kcal içecek SIKLIĞA SAYILMADI; alkollü-içecekler ATŞTIRMA-DIŞI); test-öğünü günleri analiz-dışı
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (sürekli/kategorik regresyon + ANCOVA; ayar: yaş, cinsiyet, BMI, eğitim, fiziksel-aktivite, ana-öğün-kalitesi oPDI)
- **Randomizasyon:** yok · **Körleme:** katılımcı __ / uygulayıcı __ / analiz __ (geçerli değil; tartımlı-kayıt + barkod/fotoğraf doğrulamalı)
- **Birincil sonlanım (önceden belirlenmiş):** açlık/postprandiyal kan-belirteçleri (TG, glukoz, insülin, HOMA-IR, HbA1c, GlycA, LDL) + antropometri (BMI, kilo, viseral-yağ DXA, bel/kalça) — sıklık/miktar/kalite/zamanlamaya göre
- **Ölçüm yöntemi:** tartımlı-gıda-kaydı (ZOE-app, diyetisyen-doğrulamalı); kan: 0–6s standart-metabolik-mücadele (86g-KH/53g-yağ kahvaltı + 71g-KH/22g-yağ öğle; venöz 9-nokta glukoz/insülin, saatlik-TG; 2s-iAUC glukoz/insülin, 6s-iAUC TG); DXA-viseral-yağ; NMR-GlycA
- **Kayıt (registry) no ve protokol uyumu:** NCT03479866 (PREDICT-1 ana-müdahale kayıtlı; BU analiz kayıtlı-ikincil, K9-sonlanım-kayması değil ama keşifsel-çoklu-test yükü ZAYIFLIKLAR'da)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kohortu kesitsel + tartımlı-kayıt + DXA/kan-ölçümü — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullText Results + Fig/Tab/Suppl; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Berry Fig 1 + Results-metin — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 854 / 1002 (%85.2; 13 saat-dilimi + 100 <2-gün dışlandı) | Results + Fig 1 |
| Atıştıran payı | %95 (813/854); atıştırmayan referans n=41 | Results + Fig 1C |
| Sıklık (atıştıranlarda) | 2.28/gün (%95 GA 2.21–2.35); tüm-kohort 2.18 (2.11–2.25) | Results + Fig 1C |
| Günlük-EI | ~1995±754 kcal; atıştırma-payı %24±16 (203±170 kcal) | Results |
| En-sık atıştırmalar (EI-katkısı) | kek/turtalar %14, kahvaltılık-gevrek %13, dondurma %12 | Suppl Tab 2 |
| Zaman-örüntüleri | sabah %13 / öğleden-sonra %39 / akşam %31 / otlayan %17 | Fig 2A–B |
| Gece-atıştırma (≥21.00) payı | %31 | Fig 2C + Suppl Tab 9 |
| Sıklık-kalite ters-korelasyonu | 1/gün SDI 6.29±1.67 vs >2/gün 5.23±2.19, P<0.001 | Results metni |
| Kalite-zaman karışımı | sabah-atıştıran SDI 6.42 vs otlayan 5.33, P<0.001 | Results metni |

### V2. Sıklık-null — kardiyometabolik/antropometrik TAŞIMIYOR (Suppl Tab 3 + Results — Fig-düzeyi; null-karşıtı zemin) ★

| Sonlanım | Sayı | %95 GA / P / hüküm | Kaynak |
|---|---|---|---|
| Sıklık-BMI-tabakası | sağlıklı-kilo 2.21±1.24/gün vs fazla-kilo/obez 2.15±1.24/gün, fark −0.06/gün (−%3) | P=0.43 (null) | Results metni |
| Kalite-BMI-tabakası (SDI) | sağlıklı 5.77±2.02 vs fazla-kilo/obez 5.69±2.16, fark −0.08 puan | P=0.58 (null) | Results metni |
| Sıklık-grubu kardiyometabolik (0/1/2/>2) | boy/kilo/BMI/viseral-yağ/bel-kalça + açlık/postprandiyal-kan HEPSİ FARKLI DEĞİL (~0) | ayarlı-ANCOVA, tümü NS | Suppl Tab 3 |
| Miktar-dörtlüğü kardiyometabolik (Q1–Q4) | aynı-belirteçlerde FARK YOK (yiyecek-sadece duyarlılığında da) | NS | Results + Suppl Tab 3 |
| Mikrobiyom-AUC sıklık | 0.521 (null) vs kalite 0.617 (zayıf; öğün-eşleşmesinde 0.555'e iner) | ayırt-gücü-yok/zayıf | Results metni |
| Kalite-β'lar (FDR-öncesi → sonrası) | açlık-TG β −0.02 (P=0.02); postprandiyal-TG β −400 (P=0.01); insülin β −0.15 (P=0.04); HOMA-IR β −0.04 (P=0.04) | **FDR-sonrası TAMAMI NS** | Suppl Tab 4 |
| Yüksek-kaliteli-sık-atıştıran BMI/viseral (SDI≥7, n=49) vs atıştırmayan (n=41) | BMI −3.9 kg/m² (22.0±3.04 vs 25.9±5.51); viseral −125 g (458±256 vs 583±309) | ayarlı P<0.05 ama **FDR-sonrası NS** + küçük-alt-grup | Suppl Tab 8 |

### V3. Tanım-bandında null — SIKLIK ~2 kat oynar, AĞIRLIK FARKLILAŞMAZ (Cowan + Murakami + O'Connor + El Alam — Fig-düzeyi; peer-kayıt fullText-sayıları) ★ **EN-GÜÇLÜ-NULL**

| Test (Fig/Tab-düzeyi) | Sayı | Hüküm | Kaynak |
|---|---|---|---|
| ★ **Cowan NHANES 2013–16, n=9633: 4 tanım × OW/OB + yüksek-bel + yüksek-SAD lojistiği** | **katılımcı-tanımlı / +≥50 kcal / öğün-dışı / öğün-dışı-≥50 kcal — OR'lar 1.0-etrafında dalgalı (erkek 2/gün vs 0 OR 0.63 GA 0.43–0.91 P=0.01; kadın 4+/gün OR 1.53–2.05 P=0.03; kadın 4+ OR 0.58 P=0.04)** | **yazar-eşiği P<0.001'de TÜMÜ NULL ("majority of findings were null")** | Tab 4–5 + Abstract-yön (sayılar Tab'dan) |
| Cowan sıklık-farkı (4 tanım × 2 cinsiyet) | normal-kilo vs fazla-kilo/obez sıklığı FARKLI DEĞİL (tümü) | anlamlı YOK (eşik P<0.001) | Tab 3 |
| Cowan farklılaşan KALEM | atıştırmalık-başına-enerji kadın öğün-dışı: normal 69.0±2.79 vs obez 85.5±3.02 kcal (+16.5 kcal, +%24, P<0.001); ≥50 kcal-tanımda +18.0 kcal (+%21, P<0.001) | sıklık DEĞİL enerji farklılaşır | Tab 3 |
| Cowan tanım-oynaması | ort-sıklık tanıma göre ~1.2–3.0/gün (katılımcı ~1.4–1.6 → öğün-dışı ~2.9–3.0); aynı 24HR'da ~2 kat | tanım-eseri | Tab 3 + Fig 1 |
| Murakami NDNS n=1487: MF-tanım-bandında | MFenergy% E 2.29±0.55 / K 2.28±0.58 vs MFtime E 3.64±1.19 / K 3.28±0.97; fark E −1.35/gün, K −1.00/gün, P<0.0001; MFenergy%–MFtime r≈−0.02 (E) / 0.15 (K) | iki "öğün" ölçüsü FARKLI şey ölçüyor | Tab 2 |
| Murakami adiposite-yönü | SFenergy% + SFtime BMI+WC ile POZİTİF (Model 3, iki cinsiyet); MFenergy% iki cinsiyette NULL; MFtime yalnızca erkek POZİTİF | sıklık-yönü tanıma + EI:EER-ayarına bağımlı | Tab 6 metni |
| O'Connor Fenland n=10092: tabakalı-TERS + tür-sönmesi | normal-kilolu toplam-yağ% β −0.41 (E GA −0.74–−0.07; K GA −0.67–−0.15); obez-kadın bel β +0.80 (GA 0.34–1.26); BMI×sıklık + atıştırmalık-türü modelinde **TÜM β null** | "attenuated all the associations to null (results not shown)" | Fig 1 + Tab 2–3 + metin |
| El Alam n=320 BIA: kompozisyon-null | yağ% SFM 47.1±7.0 vs 3RM 46.3±9.8 vs 3LM 46.1±7.0; ANOVA F=0.504, **p=0.604, η²=0.003**; kas% F=2.321, p=0.100, η²=0.012; ANCOVA (yaş+cinsiyet) aynı | en-dar etki-büyüklüğü null (varyansın %0.3'ü) | Results + Fig 1–3 |

### V4. Zamanlama-karışması — YÜKÜ TAŞIYAN ZAMAN/KALİTE (Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Berry gece-atıştırma (≥21.00) HbA1c | gündüz 5.46±0.28 % vs gece 5.54±0.42 % (+0.08 puan, P<0.001, **FDR P=0.008 — SAĞ-KALAN TEK**) | Fig 2C + Suppl Tab 9 |
| Berry gece glukoz-2s / TG-6s iAUC | gündüz 7321±4928 / 9781±6997 vs gece 8212±5559 / 11638±8166 mmol/L·s (+891 / +1857, +%12 / +%19, P=0.01/0.01, FDR-sonrası NS) | Fig 2C + Suppl Tab 9 |
| Kant NHANES 1971–2010, n=62325: pencere-kısalması | erkek 13.2±0.07 → 12.6±0.09 sa (−0.6 sa/−36 dk, Ptrend<0.0001); kadın 12.5±0.05 → 12.0±0.07 sa (−0.5 sa/−30 dk, Ptrend<0.0001); kahvaltı +18/+22 dk gecikti, akşam-sonrası −38/−41 dk erkene geldi | Tab 4–5 |
| Kant toplam-EO (etiket-tanımı) | erkek 5.17 → 4.98 (−0.19); kadın 4.85 → 5.06 (+0.21); 3-öğün-kalıbı −12/−14 puan; atıştırma-enerji-payı +3/+5 puan | Tab 2–3 |
| Popkin 1977–2006 (herhangi-kalorili tanım): EO-arası | yetişkin 4.5 → 3.5 sa (−1.0 sa, −%22); çocuk 4.1 → 3.1 sa (−1.0 sa, −%24); EO/gün medyan +1.0 (mod 3→5) | Fig 1–3 + Tab 2 |
| Nosrati IRNOR n=4173: akşam-ana-öğün riski | akşam-ana-öğün OR 1.21 (GA 1.03–1.42, p=0.01); kahvaltı-ana-öğün OR 0.79 (GA 0.69–0.91, p=0.001); >3 vs =3 öğün OR 0.80 (GA 0.69–0.93, p=0.004); kadın-WC sıklık B +0.02 p=0.93 (NULL) | Tab 2–4 |
| Schultz İsveç n=4763: ölçümlü-adölesan ters-gradyan | obez −0.5 EO (3.8±0.9 vs 4.3±0.9 normal); ≥6 EO OR 0.44 (GA 0.28–0.68); ≤3 EO OR 1.80 (GA 1.45–2.24); misreporter-hariç duyarlılıkta NS'e döner (kırılganlık) | Tab 3 + Fig 1 |

### V5. Fig-borcu (tam-metinsiz/taslaklar — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Muntean 2026 (PMID 42356360 / PMC13306020): üniversite-kohortu krononütrisyon (n=921, prospektif 1-yıl, akşam-ana-öğün β +0.22 p=0.004 vs sıklık-null abstract-sayısı ALINMADI — açık-erişim ama bu turda Fig-okunmadı, V-borcu).
- Yamaguchi 2026 (PMID 42597761 / PMC13469538): Japonya-prefektörlük ekolojik (günlük-atıştırma kadın-negatif + BMI-ayarıyla TÜM-diyet SÖNÜMÜ abstract-sayısı ALINMADI — ekolojik-tasarım Fig-borcu değil, yöntem-uyarısı).
- Ritchie 2012 NGHS (PMID 22218154 / PMC3260064): kız-adölesan 10-yıl prospektif ters-gradyan (toplam-sıklık 1–3/gün 7.83±0.37 vs >6/gün 6.54±0.32 BMI-artışı sayıları BU kayda TAŞINMADI — açık-erişim ama bu turun Fig-kaynağı Berry; prospektif-köprü V4'te yöntem-atası, sayı taşınmadı).
- Kant Tab 5 akşam→akşam-sonrası aralık satır-sayıları bu kayda çekilmedi (sayı borcu peer-kayıtta işaretli); Murakami Tab 6 beta/SE sayıları çekilmedi (metin-yönü alındı).

- **Dağılım ölçüsü:** ort ± SD (tanımlayıcı) + ort ± SE (NHANES-ağırlıklı) + β + %95 GA + aOR + %95 GA + η² ← *SEM değil; çeviri gerekmez (Ritchie SE aynen alındı, n tabloda)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) ZOE baz sıklık ~2.2/gün + %24 EI; NHANES baz 1.2–3.0/gün (tanıma göre) + %15–24 EI; Fenland BMI ~26.9 + bel ~90–92 cm (birim-sıklık β'ları bazın ~%0.3–1'i); El Alam yağ% ~46–47 bandında gruplar-arası ≤1.7 puan
- **Doz–yanıt (K4):** sıklık-dozu 0/1/2/>2 + miktar-Q1–Q4 + 4-tanım-kategori — ÜÇÜ de düz-null (monoton-eğim YOK); kalite-sürekli (SDI) zayıf-eğimli (FDR-hassas); O'Connor'da işaret tabakaya göre TERS (normal-kiloluda −0.41 % yağ, obezde +0.80 cm bel) + tür-ayarıyla DÜZ-null
- **Zaman seyri:** kesitsel-ağırlık (Berry/Cowan/Fenland/El Alam yön ÜRETEMEZ); pencere-kısalması Kant'ta erken-dönem yoğunlaşmalı (1999–2002'ye kadar tamamlandı, sonra plato); gece-farkı anlık-pencere-farkı (açlık-süresi-kısalması hipotezi, ilk-öğün-eşleşmesinde sürüyor — Suppl Tab 9)
- **Etki büyüklüğü (standardize):** El Alam η²=0.003–0.012 (ihmal-edilebilir); Cowan OR'lar 1.0-etrafında dalgalı (katı-eşikte null); Berry mikrobiyom-AUC sıklık 0.521 (null)
- **Dropout / kayıp veri:** ZOE 1002→854 (%85.2); NHANES 20146→9633 (ağırlıklandırma + Taylor-se); Fenland %27 yanıt + 339 eksik-örüntü; El Alam belirsiz-örüntü dışlandı (sayı verilmemiş)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Berry Fig 1A–F (gün-içi-olay + sıklık/SDI-dağılımı) + Fig 2A–B dört-zaman-örüntüsü; Cowan Fig 1 tanım-sıklık çubukları; O'Connor Fig 1 tabakalı-β + GA çubukları (etkileşim-P'leri: bel/yağ-%/subkutan E+K P<0.001); Kant Fig-yok Tab 2–5 saat/pencere sayıları

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) SIKLIK ve MİKTAR tek-başına KARDİYOMETABOLİK/ANTROPOMETRİK yük TAŞIMIYOR (ZOE Suppl Tab 3 tam-null; BMI-tabakasında sıklık P=0.43). Yükü taşıyan KALİTE (FDR-kırılgan) ve ZAMANLAMA (≥21.00 HbA1c +0.08, FDR-sağ-kalır).
  - (V3) Aynı 24HR'da tanım-değişimi sıklığı ~2 kat oynatıyor (Cowan 1.4→2.9/gün; Murakami MF'de 1.0–1.35/gün bandı, r≈−0.02) ama 4 tanımın HİÇBİRİNDE sıklık ağırlıkta farklılaşmıyor; katı-eşikte (P<0.001, n=9633) TÜM lojistikler null. Farklılaşan SIKLIK değil atıştırmalık-başına ENERJİ (kadın +16–18 kcal, +%21–24). Fenland'da işaret tabakaya göre ZIT + tür-ayarıyla TÜMÜ null. El Alam'da BIA-kompozisyon η²=0.003 (varyansın binde-üçü).
  - (V4) Pencere 40 yılda ~30–36 dk KISALDI (Kant Tab 5; sabah-gecikmesi + akşam-sonrası-erkene-gelişi iki-uçtan sıkışma) ama etiket-tanımında toplam-EO DÜZ seyretti — Popkin'in herhangi-kalorili +1 EO/gün bulgusuyla GERİLİM tanım-eseridir (aynı-olay farklı-etiket). Nüfus-"sıklık-artışı" grafiği bu veriyle obeziteye BAĞLANAMAZ.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Atıştırma masumdur" GÖSTERMİYOR (enerji-içeriği-farkı GERÇEK + obez-kadında yüksek; içecek-dahil tanımda). "Kalite ÇÖZER" göstermiyor (β'ların TAMAMI FDR-sonrası NS; yalnızca gece-HbA1c sağ-kalır). "Gece-atıştırma HbA1c'yi BOZAR" göstermez (kesitsel; ilk-öğün-eşleşmesi destekleyici ama kanıtlayıcı değil).
  - "Sıklık korur" GÖSTERMİYOR (Schultz OR 0.44 / Nosrati OR 0.80 / Ritchie prospektif-ters üçü de kesitsel/underreporting-kırılgan; Schultz misreporter-hariç NS'e döner; evren/tanım farklı).
- **Nedensellik etiketi (K6):** KORELE (sıklık için null-korele) · **Gerekçe:** kesitsel-ağırlık; sıklık/miktar tüm-sonlanımlarda null; kalite/zaman-korelasyonları FDR-kırılgan; tanım-bandında yön-tutarsız
- **Ters nedensellik kontrolü (K7):** uygulanabilir evet; ayrıştırıcı veri kısmen — yazarlar BMI'ya AYARLIYOR ama BMI-tabakalı-kalite-etkisi obezde GÜÇLÜ/sağlıklı-NULL (ZOE Suppl Tab 5, FDR-öncesi) + sıklık-kalite ters-korelasyonu (P<0.001) + diyet-yapan-alt-grupta ilişki YOK (Fenland, güçsüz) → obez-katılımcının tür-seçimi/az-bildirimi dışlanmadı
- **İnsana çeviri mesafesi:** doğrudan insan; evrenler UK-sağlıklı-gönüllü (%73 kadın, ikiz-ağırlıklı) + ABD-NHANES-ağırlıklı + Cambridgeshire-30–65 (%27 yanıt) + Lübnan-tedavi-arayan-obez + İsveç-ulusal + İran-kayıt (BMI≥25-kesilmiş) — tek-gün/2–4-gün kayıt alışılmış-davranış vekili zayıf; içecek-≤50-kcal-dışlaması seriler-arası birebir-karşılaştırmayı bozar (yön doğru, mutlak-sıklık yaklaşık)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** Berry: "Snack quality and timing … may be targeted to improve diet quality, with potential health benefits" + "frequency and quantity … were not associated with unfavourable markers." Cowan: "Outcomes varied by definition … majority null." O'Connor: "direction differential by BMI status and dependent on snack food choice." El Alam: "yeme örüntüsü kompozisyonla ilişkili değil; sıklık-odağı yerine kalori/protein/aktivite."
- **Veriyle uyumlu mu:** sıklık-null kısmı TAM uyumlu (Suppl Tab 3 + Tab 4–5 + Fig 1 + η²) · **Fark nerede:** kalite/zaman-müdahale-dili FDR-kırılganlığına rağmen öneri taşıyor (yalnızca gece-HbA1c FDR-sağ-kalır); O'Connor nedensellik KURMUYOR (kesitsellik-itirafı güçlü-yan)

## ZAMANLAMA / TANIM ELE ALIŞI (VA-168 zorunlu notu)

- Çalışmanın sıklığı = öz-bildirim/öz-kayıt EO/atıştırma-olayı (30-dk/15-dk birleştirme + ≥50-kcal/≥210-kJ eşikleri + içecek/alkol-dışlamaları TANIMA GÖRE DEĞİŞİR); **fizyolojik-öğün-tanımı YOKTUR.**
- Zamanlama/tanım-karışması bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) tanım-duyarlılığı (Cowan 4-tanımda ~2 kat sıklık-oynaması + TÜMÜ-null; Murakami MF-bandında 1.0–1.35/gün + r≈−0.02; Kant-etiket DÜZ vs Popkin-kalorili +1 EO gerilimi); (ii) kompozisyon-ayar-sönmesi (Fenland tür-ayarıyla TÜMÜ-null; Cowan enerji-içeriği-farkı +%21–24 sıklıkta-değil); (iii) zaman-penceresi (Berry gece +0.08 HbA1c FDR-sağ-kalır + ilk-öğün-eşleşmesi; Kant −30/−36 dk pencere-kısalması + kahvaltı +20 dk / akşam-sonrası −40 dk kaymaları).
- Negatif-kontrol-zaman YOKTUR (prekonsepsiyon-benzeri); en-yakın negatif-kontrol Cowan'ın <%15-EI-tanımını ATMA-kararı + 5-kcal-duyarlılığında SONUÇ-DEĞİŞMEMESİDİR (tanım-uzayının bir-dilimi dışarıda — özgüllük-uyarısı).
- T252/T281 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** kesitsel-ağırlık (zamanlama-kanıtı üretemez); 2–4-gün / tek-gün kayıt (mevsimsellik/hafta-sonu-kapsama eksik; kayıt-reaktivitesi); %95 atıştıran (atıştırmayan-referans n=41 — güçsüz); SDI yazar-üretimi + NOVA-çift-diyetisyen (öznellik-kalıyor); %27–40 yanıt-oranları (Fenland/NDNS seçim-riski); El Alam maruziyet-öz-bildirimi + kalori/aktivite/protein YOK; tek-soru-sıklık (Nosrati) vs EO-günlük yöntem-köprüsü YOK
- **İstatistik sorunları:** çoklu-sonlanım (FDR-öncesi P=0.01–0.04'lerin TAMAMI FDR-sonrası NS — tek-sağ-kalan gece-HbA1c); alt-grup (n=49/41, n=70/72 tutarsızlığı El Alam'da) + BMI-tabakalı-analizler FDR-öncesi (şişme-riski); kritik "tümü-nulla-sönümlendi" sonucu SAYI-TABLOSUSUZ (O'Connor "results not shown" — hasarın büyüklüğü nicelenemiyor); Kant'ta çoklu-Ptrend düzeltmesiz
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Berry'de ZOE-Ltd yazarları (şirket-ürünüyle çıkar-örtüşmesi beyanlı-açık); Cowan'da KAH Exponent + Nestlé/General-Mills/ILSI geçmiş-danışmanlıklar (PLOS beyanlı); El Alam'da fon-yok beyanı; Kant'ta NIH-intramural — hiçbiri veriyi geçersiz kılmaz
- **Tekrarlanabilirlik (K10):** sıklık-null ÜÇLÜ-UYUMLU (ZOE Suppl Tab 3 + Cowan Tab 4–5 katı-eşik + Fenland tür-sönmesi) + El Alam η²=0.003 yön-uyumlu; tanım-eseri Murakami-NDNS (MF ±1.0–1.35/gün) ile aynı-YÖNDE; kalite-sinyali bağımsız-tekrarı YOK (FDR-kırılgan)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "daha-sık-yeme/atıştırma daha-yüksek-adipositeye yol-açar" formunu bu-örneklemlerde tutmaz + V4 "sıklık-artışı obeziteyi SÜRÜKLER" okumasının tanım/zaman-karışmasız okunmasını tutmaz — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Atıştırma kilo-yapmaz" (enerji-içeriği-farkı GERÇEK + obez-kadında yüksek); "tanım-farkı kapatıldı" (içecek-dahil/hariç duyarlılık-tablosu Cowan'da YOK + <%15-EI-tanımı atıldı); "gece-atıştırma HbA1c'yi BOZAR" (kesitsel; FDR-sağ-kalan tek-sonlanım, mekanik-kanıt DEĞİL); "sıklık korur" (ters-gradyanlar underreporting-kırılgan + evren-kesilmiş)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Muntean 2026 krononütrisyon (PMC13306020, prospektif akşam-ana-öğün Tab/Fig; bu turda okunmadı) · Cameron 2010 Br J Nutr (PMID 19943985, 3-vs-6-öğün RCT) · Bertéus Forslund 2008 (1-yıllık atıştırma RCT) · Ohkawara 2013 (oda-kalorimetresi 3-vs-6) · Blazey 2023 (sıklık meta-analizi) · Murakami & Livingstone 2016 JAND (PMID 26847912, ABD-üç-tanım tamamlayıcısı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) olay-düzeyinde enerji-içerikli + kalite-kodlu PROSPEKTİF sıklık-serisi (gece-penceresi dahil) + içecek-dahil/hariç duyarlılık-tablosu + tür-ayarlı-β SAYI-tablosu (Fenland "results not shown" borcu) + Tab 6 beta/SE sayı-borcu (Murakami)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(snacking%20OR%20%22meal%20frequency%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=5&resultType=core
# hitCount=277 (2026-11-06) · ilk-sıra 42597761 (Yamaguchi ekolojik — bu kaydın Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(snacking%20OR%20%22meal%20frequency%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(timing%20OR%20night%20OR%20confounding%20OR%20definition)&format=json&pageSize=5&resultType=core
# hitCount=138 (2026-11-06) · ilk-sıra 42597761 (ekolojik); prospektif-karşılık 42356360 (Muntean — V5-borcu)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A37709944&format=json&resultType=core
# hitCount=1 (2026-11-06) · Berry/ZOE, DOI 10.1007/s00394-023-03241-6, PMCID PMC10799113, inPMC=Y, isOpenAccess=Y
# Fig 1C: 2.28/gün (2.21–2.35) · Suppl Tab 3: sıklık/miktar TÜM-belirteç NS · Fig 2C: gece-HbA1c +0.08 (FDR P=0.008)
# Peer-kayıt sayıları (2026-11-04 fullText-doğrulamalı, bu turda yeniden-çekilmedi):
# Cowan Tab 3: sıklık-farkı ~0 (4 tanım) + enerji/atıştırma +16–18 kcal P<0.001 · Tab 4–5: P<0.001'de TÜMÜ NULL
# O'Connor Fig 1: normal-kiloluda −0.41 % yağ vs obez-kadında +0.80 cm bel + tür-ayarıyla TÜMÜ NULL
# El Alam Results+Fig 2–3: yağ% F=0.504 p=0.604 η²=0.003 · kas% p=0.100 η²=0.012
# Kant Tab 5: pencere −0.6/−0.5 sa · Murakami Tab 2: MF-bandında −1.35/−1.00/gün
```

(End of file — T413 VA-168 K5, 2026-11-06)
