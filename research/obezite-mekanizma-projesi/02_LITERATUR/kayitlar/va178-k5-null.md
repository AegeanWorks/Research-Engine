# VA-178 K5 — SİGARA-KİLO-NULL-KARŞITI + NİKOTİN-KONFOUNDER (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T420 VA-178 K5):** Tek görev — sigara-kilo-null-karşıtı + nikotin-konfounder Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Table 1–3 + Fig 2/3/4/5 + Results-metin §'ten (`PMC4700433/fullTextXML`). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu turda TEK Fig-kaynağı vardır (Russo 2016 ECLAT-kilo-izlemi, PMID 26729619 / PMCID PMC4700433, açık erişim, 300 → 145 Fig 2/3 akışı + Table 1 demografik + Table 2 fenotip + Table 3 regresyon + Fig 2 doz-null + Fig 3 fenotip-zaman + Fig 4 iştah + Fig 5 kotinin). Doğrudan popülasyon-PAF Fig-kanıtı YOKTUR (bırakma-trend × obezite-trend eklemli-seri bu kayıtta TEST-EDİLEMEDİ — VA-178 trend-borcu sürer); nikotin-mekanizması yalnızca doz-kolu + kotinin + iştah-regresyonu ile TEST-EDİLDİ (diyet/aktivite YOK — yazar-limiti → V4'te kilitlidir).
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Table 1/2/3 + Fig 2/3/4/5 + §Results-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T420 VA-178 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2016–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:(smoking cessation OR quit smoking) AND TITLE_ABS:(weight OR BMI) AND TITLE_ABS:(null OR "no association" OR "no weight gain")` → **hitCount 17428** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Murphy 2026 PMID 42667650 PATH-W6 — kapalı-erişim olduğu için Fig-kaynağı DEĞİL, V5-borcu)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(smoking%20cessation%20OR%20quit%20smoking)%20AND%20TITLE_ABS:(weight%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20%22no%20weight%20gain%22)&format=json&pageSize=5&resultType=core`
- **S_K5b (nikotin-konfounder avı):** `TITLE_ABS:(nicotine) AND TITLE_ABS:(weight OR BMI OR obesity) AND TITLE_ABS:(confounding OR confounder OR adjusted OR sibling)` → **hitCount 202** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra Jiang 2026 Çin-kesiti — kesit + konu-dışı, Fig-kaynağı bu ilk-sıradan SEÇİLMEDİ; bu kaydın Fig-kaynağı sorgu-kümesinde doğrulanmış açık-erişim nikotin-doz-null kohortudur: Russo 2016 PMID 26729619)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(nicotine)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20TITLE_ABS:(confounding%20OR%20confounder%20OR%20adjusted%20OR%20sibling)&format=json&pageSize=5&resultType=core`
- **S_K5c (EC-kilo-kesişim daraltması):** `TITLE_ABS:(electronic cigarette) AND TITLE_ABS:(weight gain) AND TITLE_ABS:(cessation)` → **hitCount 7** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra Rose 2026 BUP/ZON-RKÇ kapalı + La Rosa SR kapalı + Russo 2018 PMCID PMC5923623 açık + Alqahtani EMR açık; bu kaydın Fig-kaynağı bu kümede doğrulanmış açık-erişim RKÇ'dir: Russo 2016 PMID 26729619)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(electronic%20cigarette)%20AND%20TITLE_ABS:(weight%20gain)%20AND%20TITLE_ABS:(cessation)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:26729619 → 1 (Russo 2016, `inPMC=Y`, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`, DOI 10.1038/srep18763) · EXT_ID:22782848 → 1 (Aubin 2012, `inPMC=Y`, `isOpenAccess=Y` — komparatör, bu turda yeniden-OKUNMADI, sayı TAŞINMADI) · EXT_ID:29570695 → 1 (Russo 2018, `inPMC=Y`, `isOpenAccess=Y` — destekleyici-retrospektif, bu turda yeniden-OKUNMADI, sayı TAŞINMADI) · EXT_ID:42667650 → 1 (Murphy 2026, `inPMC=N`, `isOpenAccess=N` — kapalı, sayı ALINMADI)
- **Tam-metin erişimi:** `PMC4700433/fullTextXML` OKUNDU (bu tur, Table 1–3 + Fig 2/3/4/5 + §Results-metin + §Discussion-metin; sayıların tamamı buradan) · `PMC3393785/fullTextXML` bu turda yeniden-OKUNMADI (Aubin Fig-borcu değil — V5-köprüde yalnızca yöntem-atası olarak anıldı, sayı taşınmadı) · `PMC5923623/fullTextXML` bu turda yeniden-OKUNMADI (Russo-2018 destekleyici — V5-borcu)
- **Geri çekilme notu:** Russo 2016 Europe PMC core: `publicationStatus=epublish`, retraction/erratum YOK; `commentCorrectionList` boş; webde geri-çekme duyurusu arandı, bulunamadı (2026-11-06)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Evaluation of Post Cessation Weight Gain in a 1-Year Randomized Smoking Cessation Trial of Electronic Cigarettes.
- **Yazarlar / yıl / dergi:** Russo C, Cibella F, Caponnetto P, Campagna D, Maglia M, Frazzetto E, Mondati E, Caruso M, Polosa R / 2016 (epub 2016-01-05) / Sci Rep 6:18763
- **DOI / PMID:** 10.1038/srep18763 / 26729619 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC4700433, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`, `hasData=N`, CC BY)
- **Tam metne erişildi mi:** evet (PMC4700433 serbest tam-metin XML; Table 1–3 + Fig 2/3/4/5 + §Results-metin okundu; Fig-düzeyi kanıt)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=N`)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T420 VA-178 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D2 (insan, randomize ama serbest-yaşam; bırakma-niyeti-olmayan içicilerde 12-hf EC-tedarik + 52-hf izlem; objektif kilo-tartımı + biyo-doğrulamalı abstinans; metabolik-koğuş DEĞİL)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = rutin EC-pratiği terapötik kartuş (Original %2.4 [2.27±0.13% nikotin] / Categoria %1.8 [1.71±0.09%] / %0 nikotinsiz, ad-lib max 4 kartuş/gün; kotininle doğrulanmış düşük-emilim); insanda ölçülen aralık = aynı-dönem EC-kullanım pratiği (Categoria 401, 3.7V-90mAh); oran ≈ 1 kat (gözlemsel-değil deneysel-maruziyet)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: kilo + % -değişim + BMI-bazal-kovaryet) + L2 (merkezi iştah: MNWS-artmış-iştah) + L8 (ksenobiyotik: nikotin-doz-kolu + kotinin-kinetiği)
- **İlgili hipotez kartı/kartları:** VA-178 (sigara-bırakma → kilo-alım sürücüsü; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-tedavi-kümesi (nikotin-doz-etkisi modeli — bu kayıt bu modele karşı test edilir; davranışsal-ritüel + iştah + kotinin-ayrıştırması)

## TASARIM

- **Model sistemi:** insan popülasyonu; Catania düzenli-içici havuzu (Haziran-2010–Şubat-2011 davet; bırakma-niyeti-olmayan, son-30-günde bırakma-isteksizliği taramalı); yaş 18–70, ortalama 44.0±12.5; erkek 190 / kadın 110; paket-yıl medyan 24.9 [IQ 14.0–37.0]; iyi-genel-sağlık, semptomatik-KV/solunum/psikiyatri-dışı, düzenli-ilaçsız, alkol-kötüye-kullanımsız
- **n:** toplam 300 randomize (Grup A/B/C) → 225 (%75.0) 12-hf + 211 (%70.3) 24-hf + 183 (%61.0) 52-hf tamamlayan; sürekli-fenotip sınıflanabilir 145 (Quitter/Reducer/Failure); sürekli-quitter alt-grup 18 (yalnızca 4 kadın — Table 2 atfı + Discussion-metin); **biyolojik replikat** yok (gözlemsel-değil deneysel-ama birey-düzeyi) / teknik replikat yok
- **Süre:** maruziyet-penceresi 12 hf kartuş-tedariği (Grup A %2.4×12hf / Grup B %2.4×6hf + %1.8×6hf / Grup C %0×12hf); sonlanım-penceresi bazal → 12/24/52-hf kilo (birincil: bazal→52-hf % -değişim)
- **Maruziyet / müdahale:** Categoria EC model 401 (3-parçalı, sigara-benzeri, 3.7V-90mAh lityum-iyon; ~50–70 puf); disposable kartuş 3-tip görünüm-özdeş (Original %2.4 / Categoria %1.8 / Original %0 tatlı-tütün aromalı); toksikoloji/nikotin-içerik İtalyan-Sağlık-Enstitüsü-sertifikalı laboratuvar; ad-lib max 4 kartuş/gün + günlük içim/kartuş günlüğü; 12-hf-sonrası kartuş-tedariği YOK (kullanmak-isterse-devam)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo-kol YOK-ama doz-kontrolü VAR (yüksek/orta/sıfır-nikotin kolları arası); fenotip-kontrolü VAR (sürekli-Failure vs Reducer [≥%50 azalma] vs Quitter [önceki-ziyaretten-beri tam-abstinans, eCO ≤7 ppm]); diyet/egzersiz kontrolü YOK (yazar-limiti)
- **Randomizasyon:** var (hastane-eczanesi bilgisayar-dizisi) · **Körleme:** katılımcı var (kartuş görünüm-özdeşliği) / uygulayıcı belirtilmemiş / analiz belirtilmemiş (ölçüm: ayakkabısız/ince-kıyafet Seca mekanik-kolon terazi + boy bazal-ayaklı-kaydırak + eCO Micro CO + tükürük-kotinin GC + FTCD + MNWS)
- **Birincil sonlanım (önceden belirlenmiş):** bazaldan 52-hf-son-ziyarete vücut-ağırlığı % -değişimi (Methods §Smoking Phenotypes and Study Outcomes)
- **Ölçüm yöntemi:** mekanik-kolon terazi kilo (Seca) + boy + eCO (≤7 ppm abstinans-eşiği) + tükürük-kotinin (hafta-6/12, pamuk-rulo 60-sn, −20°C, GC-dublike) + MNWS-artmış-iştah (0 normal / ≥1 artmış) + repeated-measures-ANOVA (içi-dışı) + çoklu-lineer-regresyon (yaş/cinsiyet/yüksek-FTND≥7/bazal-sigara-sayısı/bazal-BMI/iştah/fenotip)
- **Kayıt (registry) no ve protokol uyumu:** (K9) ECLAT-ana-RKÇ'ye atıflı (Caponnetto 2013); ERB Policlinico-Vittorio Emanuele onayı + yazılı-onam; registry-no bu tam-metinde raporlanmadı — ön-kayıt değerlendirilemedi; Methods'ta sonlanım önceden tanımlı (52-hf % -değişim)

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan randomize EC-RKÇ + fenotip-izlem + kotinin/iştah-kovaryetli — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Table/Fig/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Table 1 + §Results-metin ¶1–3 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / % / medyan) | Kaynak |
|---|---|---|
| Tarama → randomize | 300 [E 190 / K 110; yaş 44.0±12.5; paket-yıl medyan 24.9 IQ 14.0–37.0] | §Results ¶1 + Table 1 |
| Bazal-karakteristik grup-farkı | A/B/C benzer; tek-fark yaş A vs C 45.9±12.8 vs 42.2±12.5, p=0.04 Fisher-LSD; vücut-ağırlığı farkı YOK | §Results ¶1 |
| İzlem-tamamlama | 12-hf 225/300 (%75.0) + 24-hf 211/300 (%70.3) + 52-hf 183/300 (%61.0) | §Results ¶2 |
| Kayıp-izlem farkı | kayıp-bazal benzer (cinsiyet-hariç); grup-arası dropout-farkı YOK (her-ziyarette) | §Results ¶2 |
| 52-hf bırakma-oranı (ECLAT) | Grup A %13 / Grup B %9 / Grup C %4 (grup-arası fark NS) | §Results ¶2 |
| Sürekli-fenotip analiz-kümesi | 183 tamamlayandan 145 sınıflanabilir (Quitter/Reducer/Failure) | §Results ¶3 |
| 145-kümesi kilo-yörüngesi (ham) | bazal 70.9±15.6 kg → 12-hf 71.6±15.9 kg → 24-hf 71.5±13.0 kg → 52-hf 71.3±13.0 kg | §Results ¶3 |
| Sürekli-quitter n (cinsiyet) | 18 quitter, yalnızca 4 kadın (kadın-katılım %36.7 taramada) | Discussion-metin + Table 2 atfı |

### V2. Sigara-kilo-null-karşıtı — fenotip-zaman sönmesi (Fig 3 + §Results ¶4–5 + Table 3 — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma | Sayı | Kaynak |
|---|---|---|
| Fig 2 tüm-145 % -eğri (repeated-measures) | içi-faktör (zaman) p=0.006 anlamlı; dışı-faktör (çalışma-kolu) NS | §Results ¶4 + Fig 2 |
| Fig 3 fenotip-etkisi 12-hf | quitter +2.4±4.3 kg, p=0.010 (Failure/Reducer'a-karşı) | §Results ¶4 + Fig 3 |
| Fig 3 fenotip-etkisi 24-hf | quitter +2.9±4.4 kg, p=0.012 | §Results ¶4 + Fig 3 |
| ★ **Fig 3 fenotip-etkisi 52-hf (en-güçlü-null)** | **quitter +1.5±5.0 kg, NS (Failure/Reducer'a-karşı fark YOK; fenotip-etkisi kayboldu)** | **§Results ¶4 + Fig 3** |
| Quitter-içi kol-ayrımı (A–C ayrı, her-zaman) | hiçbir-zamanda anlamlı DEĞİL | §Results ¶4 |
| EC-bırakmış-quitter vs EC-sürdüren-quitter (A–C birleşik, her-zaman) | daha-fazla-kazanç yönünde ama hiçbir-zamanda anlamlı DEĞİL | §Results ¶4 |
| Regresyon-düzeltmeli fenotip (Table 3) | Failure/Reducer vs quitter (referans): 12-hf beta-negatif p<0.0001 + 24-hf p=0.004 koruyucu; 52-hf etki YOK (önceki-anlamlılık kayboldu) | §Results ¶6 + Table 3 |
| 52-hf geri-dönüş yorumu (ham) | 12/24-hf anlamlı-kazanç 52-hf'de 1.5 kg'a geriledi + NS (kış-kalori/mevsimsellik + dikkat-artışı spekülasyonu Discussion'da, veri-değil) | §Results ¶4 + Discussion-metin |

### V3. Nikotin-konfounder null — doz + kotinin + iştah (Fig 2/4/5 + Table 3 + §Results ¶4/6/7 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Doz-kolu arası kilo-farkı (Fig 2 dışı-faktör) | grup-etkisi YOK (yüksek/orta/sıfır-nikotin arası fark NS; bu-yüzden veriler birleştirildi) | §Results ¶4 + Fig 2 |
| Tükürük-kotinin 12-hf (abstinent, eCO ≤7 ppm) | Grup A medyan 91.0 ng/ml (16.3–169.4) vs Grup B 69.8 (0.9–104.9), fark NS | §Results ¶7 + Fig 5A |
| Kotinin-kartuş-korelasyonu | Grup A Rho=0.93 p=0.003; Grup B Rho=0.95 p=0.0004 (yüksek-korelasyon) | §Results ¶7 + Fig 5B |
| Sıfır-nikotin kolu kotinin | saptama-sınırına-yakın (beklendiği-gibi) | §Results ¶7 + Fig 5A |
| EC-nikotin-emilim notu (yorum-değil ölçü) | EC-kotinin normal-içici / deneyimli-EC aralığının-belirgin-altında (Discussion-atfı 29/30, sayı-taşınmadı) | Discussion-metin |
| MNWS-artmış-iştah sıklığı (quitter) | 12-hf %21.1 + 24-hf %27.7 + 52-hf %27.7 (skor ≥1) | §Results ¶5 + Fig 4 |
| İştah-regresyonu (Table 3) | MNWS ≥1 yalnızca 12-hf'de anlamlı p=0.036; 24/52-hf NS | §Results ¶6 + Table 3 |
| Konfounder-paketi (Table 3) | yaş + cinsiyet + yüksek-FTND≥7 + bazal-sigara-sayısı + bazal-BMI: hiçbir-zamanda anlamlı DEĞİL | §Results ¶6 + Table 3 |
| Yazar-kotinin-şerhi (veri-dışı) | düşük-nikotin-emilimine-rağmen kilo-kazancı-iştahla-tutarlı-ilişkili-değil (ölçü: iştah-NS + konfounder-NS) | Discussion-metin |

### V4. Fig-borcu (tam-metinsiz/kapalılar — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Aubin 2012 (PMID 22782848 / PMCID PMC3393785): 62-çalışma bırakma-kilo-metasentezi (12-ay +4.67 kg + %13 >10 kg + farmako-kol-benzerliği abstract-sayıları ALINMADI — bu turda yeniden-okunmadı; komparatör-iskelet olarak anıldı, V2-null'un ölçek-karşılığıdır).
- Russo 2018 (PMID 29570695 / PMCID PMC5923623): retrospektif-tıbbi-kayıt eşleştirme (86 EC / 93 içici / 44 bırakan; 12-ay % +4.8 vs +%1.5 abstract-sayıları ALINMADI — bu turda yeniden-okunmadı; EC-destekleyici-yön V2'deki 52-hf-sönmeyle-aynı-yönde).
- Murphy 2026 (PMID 42667650 PATH-W6, n=2454): EC-ile-bırakma-daha-düşük-başarı + EC-özgül-kilo-artışı-yok + aromasız-fark-yok abstract-sayıları ALINMADI (`inPMC=N`, `isOpenAccess=N` — kapalı).
- Tian 2015 (PMID 26114839): 35-kohort bırakma-MD +2.61 kg abstract-sayısı ALINMADI (bu turda çekilmedi — VA-178 omurga-sayısıdır, yeniden-okuma-yok).
- Flegal 1995/2007 PAF-tavanı + NBER-IV-zarfı + CHNS-Çin-sıfır-etki sayıları BU kayda TAŞINMADI (popülasyon-atıf-köprüsü bu-RKÇ'de kurulamaz — V5-borcu).

- **Dağılım ölçüsü:** ort ± SD (kilo) + medyan + IQ (paket-yıl, kotinin) + % (tamamlama/iştah/bırakma) + repeated-measures-p + regresyon-beta-p + Rho-p ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 145-kümesi bazal 70.9±15.6 kg (mutlak-ankraj); 12/24/52-hf ham-ortlar 71.6±15.9 / 71.5±13.0 / 71.3±13.0 kg; quitter-mutlak-delta 12-hf +2.4±4.3 / 24-hf +2.9±4.4 / 52-hf +1.5±5.0 kg (SD > ort — geniş-dağılım); bazal-BMI regresyon-kovaryeti (Table 3) ama mutlak-BMI-tablosu bu kayda taşınmadı
- **Doz–yanıt (K4):** 3-doz-basamağı var (%2.4 / %1.8 / %0) AMA Fig 2 dışı-faktör NS + quitter-içi A–C-ayrımı her-zamanda NS → doz-eğrisi DÜZ/null; kotinin-kartuş-korelasyonu monoton-pozitif (Rho 0.93/0.95) AMA kilo-kotinin-doz-köprüsü KURULAMAZ (kilo-doz-farkı YOK)
- **Zaman seyri:** tek-maruziyet → 3-ara-nokta (12/24/52-hf); fenotip-etkisi 12-hf p=0.010 + 24-hf p=0.012 → 52-hf NS (sönme-eğrisi); iştah-sıklığı %21.1 → %27.7 → %27.7 (plato)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar ort±SD + p + beta-p + Rho verdi; ham-farkın havuz-SD ile d'si uydurulmadı; 52-hf +1.5 kg / SD 5.0 ≈ 0.3 SD — küçük-ve-NS)
- **Dropout / kayıp veri:** 300 → 225 → 211 → 183 (%39 kayıp 52-hf'de); 183'ten 145 fenotiplenebilir (%79.2); kayıp-bazal benzer (cinsiyet-hariç); grup-arası dropout-farkı YOK; ITT/per-protocol kavramı fenotip-koşullu-analizde kırılır (sürekli-fenotip-seçilimi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 % -eğri (dışı-NS, içi-p=0.006); Fig 3 fenotip-çubukları (12/24-anlamlı, 52-NS); Fig 4 iştah-dağılımı (%21.1/%27.7/%27.7); Fig 5A kotinin-kutu (A 91.0 vs B 69.8 NS + C saptama-sınırı) + Fig 5B kartuş-kotinin-saçılımı (Rho 0.93/0.95); Table 2 sürekli-fenotip-bazalları (bu kayda ham-satır taşınmadı — 18-quitter/4-kadın atfı); Table 3 beta-tablosu (yön + p, katsayı-sayısı taşınmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) Aynı-RKÇ'de bırakma-kilo-etkisi ZAMANDA-SÖNER: 12-hf +2.4±4.3 kg p=0.010 + 24-hf +2.9±4.4 kg p=0.012 → 52-hf +1.5±5.0 kg NS (Failure/Reducer'a-karşı fark YOK) + regresyon-düzeltmeli-fenotip 12-hf p<0.0001 + 24-hf p=0.004 → 52-hf YOK (Table 3). Nikotin-dozu AÇIKLAMAZ: 3-doz-kolu-arası kilo-farkı YOK (Fig 2 dışı-NS) + quitter-içi A–C-ayrımı her-zamanda NS + EC-sürdüren-vs-bırakan-quitter farkı her-zamanda NS + kotinin A-vs-B NS (91.0 vs 69.8) + iştah-regresyonu yalnızca 12-hf p=0.036 + diğer-konfounderlar (yaş/cinsiyet/FTND/bazal-sigara/bazal-BMI) hiçbir-zamanda NS (Table 3).
  - (V1) Maruziyet E1-köprüsü kuruludur (oran ≈1; Categoria 401 + %2.4/%1.8/%0 kartuş + max-4/gün + kotinin-doğrulamalı-düşük-emilim) — doz-bilinmiyor borcunun bu-kayıt-içi karşılığı kapanır (bu-kayıt-içi; mg-etkisine taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "EC kilo-aldırmaz" göstermez. 12/24-hf'de quitter-kazancı ANLAMLIDIR (+2.4/+2.9 kg); 52-hf NS'liği yokluk-kanıtı DEĞİLDİR (n=18 quitter, SD 5.0 kg — güç-sınırlı-null; CI geniş, iki-yönü-dışlamaz; %39-kayıp + sürekli-fenotip-seçilimi).
  - "Nikotin etkisizdir" göstermez. Doz-null'u EC-düşük-emilim-koşulundadır (kotinin normal-içici-aralığının-altında — Discussion-notu); yüksek-verimli-EC/ NRT-yüksek-doz'a taşınamaz; kotinin-kartuş-korelasyonu (Rho 0.93/0.95) nikotin-maruziyetini doğrular ama kilo-köprüsü kurmaz.
  - "İştah açıklamaz" göstermez. MNWS-artmış-iştah yalnızca 12-hf'de anlamlıdır (p=0.036) + sıklık %21–28 (azınlık); iştah-ölçümü tek-madde (0–4) + diyet/aktivite ÖLÇÜLMEDİ (yazar-limiti) → davranışsal-kanal KİLİTLENEMEZ.
  - "Popülasyon-sürücüsü çöktü" göstermez. Bu-RKÇ bırakma-niyeti-olmayan-Sicilya-örneklemidir (n=300 → 145, %61-tamamlama) + eklemli-bırakma-trend × obezite-trend serisi YOK + PAF-köprüsü YOK (bırakma-hızı × prevalans-çarpımı yapılmadı).
  - "Kadın-erkek-eşittir" göstermez. Quitter'da yalnızca 4 kadın (18'de) + taramada %36.7 kadın → cinsiyet-etkileşimi test-edilemez.
- **Nedensellik etiketi (K6):** KATKILI (12/24-hf) → 52-hf'de NULL · **Gerekçe:** randomize-doz + biyo-doğrulamalı-fenotip + zaman-önceliği var AMA doz-farkı YOK + 52-hf'de fenotip-farkı SÖNER + diyet/aktivite-kovaryeti YOK + sürekli-fenotip-koşullu-analiz (collider-riski)
- **Ters nedensellik kontrolü (K7):** uygulanabilir-kısmen; ayrıştırıcı-veri VAR-ama-kilitli-değil — prospektif-RKÇ zaman-önceliği kurar (bırakma → kilo) AMA EC'ye-geçenlerin farklı-profil-seçilimi (bırakma-niyetsiz-gönüllü + %39-kayıp + sürekli-fenotip-filtreli) + mevsimsellik-karışması (sonbahar-alım → kış-ölçüm → yaz-gerileme, Discussion-spekülasyonu) dışlanamaz. K7 **kapatılamadı**.
- **İnsana çeviri mesafesi:** doğrudan insan + klinik-EC-dozu + 52-hf (E1 — farmakolojik-mesafe KISA); ancak popülasyon-mesafesi ORTA-BÜYÜK (Catania-bırakma-niyetsiz + düşük-verimli-401-cihaz + %39-kayıp + n=18-quitter + diyet/aktivite-YOK + kadın-azlığı); sonlanım-mesafesi KISA (terazi-kilo + eCO + kotinin).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "Yüksek/orta/sıfır-nikotin ürünleri-arasında vücut-ağırlığı-değişimi YOK; sürekli-fenotipler-arası fark yalnızca 12-hf (p=0.010, +2.4±4.3 kg) + 24-hf (p=0.012, +2.9±4.4 kg) anlamlı; 52-hf'de (+1.5±5.0 kg) artık Failure/Reducer'a-karşı anlamlı DEĞİL; konfounderlar anlamlı-etkiyi-açıklamadı; EC'ye-geçerek-bırakanlar bırakma-kilo-alımını-sınırlayabilir, geç-dönemde-belirgin-gerileme olur; düşük-nikotin-emilimine-rağmen iştah-artışıyla-tutarlı-ilişki-yok; mevsimsellik + oral-tatmin/ritüel + güven-artışı spekülasyonları."
- **Veriyle uyumlu mu:** evet (Table 1/2/3 sayılarıyla + Fig 2 içi-p=0.006/dışı-NS + Fig 3 12/24-p + 52-NS + Fig 4 %21.1/%27.7/%27.7 + Fig 5A 91.0-vs-69.8-NS + Fig 5B Rho-0.93/0.95 + Table 3 12-hf-p<0.0001/0.036 + 24-hf-p=0.004 + 52-hf-YOK ile birebir) · **Fark nerede:** "EC kilo-alımını-sınırlar / kardiyometabolik-riski-iyileştirir" tedavi-önerisi Tablo-dışıdır (bu-tasarımda test-edilmedi; 52-hf-NS yokluk-kanıtı-değil); "mevsimsellik + ritüel-tatmin + güven" mekanik-yorumu veri-ötesi-çerçevedir (diyet/aktivite ölçülmedi); "daha-fazla-araştırma-gerekir" şerhi bu-kayıtla-aynı-yöndedir.
- **Farkın yönü:** Yazar nedensellik KURMUYOR; doz-null + 52-hf-sönme + düşük-kotinin + diyet/aktivite-YOK + küçük-quitter-n + ürün-özgüllüğü + Sicilya-özgüllüğü limitlerini açıkça yazıyor (§Discussion-limitasyon 5-madde) — bu-kayıt yazar-şerhini doğrular, genişletmez.

## NİKOTİN ELE ALIŞI (VA-178 zorunlu notu)

- Çalışmanın maruziyeti = nikotin-doz-kolu (yüksek %2.4 / orta %2.4→%1.8 / sıfır %0, görünüm-özdeş, max-4/gün) + kotinin-doğrulamalı-emilim; **diyet-kalori/aktivite-maruziyeti yok, obezite-endikasyonu yok, kilo-diyet-stratifikasyonu yok.**
- Nikotin-konfounder bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) doz-kolu (yüksek/orta/sıfır-arası kilo-farkı YOK — Fig 2 dışı-NS + quitter-içi A–C her-zamanda NS); (ii) kotinin-kinetiği (A 91.0 [16.3–169.4] vs B 69.8 [0.9–104.9] NS + C saptama-sınırı + kartuş-korelasyon Rho 0.93 p=0.003 / 0.95 p=0.0004 — Fig 5A/B; düşük-emilim-notu Discussion'da); (iii) iştah-aracılığı (MNWS-artmış-iştah %21.1/%27.7/%27.7 — Fig 4 + yalnızca-12-hf p=0.036 + diğer-konfounderlar Table 3'te NS).
- Davranışsal-ritüel-negatif-kontrolü VAR-ama-TAMAMLANMADI (EC-sürdüren-vs-bırakan-quitter farkı her-zamanda NS — yön-var güç-YOK; diyet/aktivite ÖLÇÜLMEDİ §Discussion-limiti — V4-borcu).
- T243 omurgası yeniden okunmadı; H-kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** bırakma-niyeti-olmayan-gönüllü (genelleme-yok — yazar-notlu); düşük-verimli-401-cihaz (~50–70 puf, kotinin normal-içici-altı — ürün-özgül, genellenemez); diyet/egzersiz ÖLÇÜLMEDİ (§Discussion-limiti — en-güçlü-konfounder eksik); sürekli-fenotip-koşullu-analiz (collider/seçim-yanlılığı: 300 → 145 + 52-hf %39-kayıp + 18-quitterle-karar); tek-merkez-Sicilya (Catania) + sonbahar-alım-kış-ölçüm mevsimselliği (yazar-spekülasyonu); kadın-quitter-azlığı (18'de 4).
- **İstatistik sorunlar:** küçük-quitter-n (18, SD 4–5 kg — güç-sınırlı-null; 52-hf +1.5±5.0 kg CI geniş); çoklu-zaman/çoklu-kol/çoklu-kovaryet (12/24/52-hf × 3-doz × 3-fenotip × 6-kovaryet — düzeltme YOK); repeated-measures + regresyon-uyumu (dağılım-normallikVarsayımı denetlenemez); Table 2 ham-satırları bu kayda taşınmadı (quitter-bazal-detayı eksik); Fig 2/3 yalnızca-p + ort±SD (etki-büyüklüğü-d'si uydurulmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Arbi Group Srl ücretsiz-EC-kit/kartuş + teknik-destek + Catania-Gümrük-Laboratuvarı GC-MS + CASAA-kısıtsız-bağış (funder-rolü-yok beyanı §Ack); yazar-beyanlı competing-interest notları bu fullTextXML'te çekilmedi — borç.
- **Tekrarlanabilirlik (K10):** yön-uyumlu-kısmi-tekrar VAR — Russo 2018 retrospektif (12-ay quitter +%4.8 vs EC +%1.5 + dual-NS — V5-borcu, sayı ALINMADI) + La Rosa SR (8-çalışma n<1000 zayıf-kanıt — V5-borcu) + Murphy PATH (EC-özgül-kilo-artışı-yok — kapalı, sayı ALINMADI) → tam-replikasyon DEĞİL (52-hf-sönme tek-RKÇ + düşük-verimli-cihaz + küçük-n), sinyal-çoğaltma.

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3+V4 Fig-sayıları "bırakma-kilo-etkisi 12-ayda-sabit +4–5 kg'dır" formunu bu-örneklemde tutmaz + "nikotin-dozu kilo-farkını-açıklar" formunun doz-ayarlı-okumasını tutmaz olduğunu gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) 52-hf-sönme (quitter +1.5±5.0 kg NS vs Failure/Reducer + regresyon-52-hf-YOK — Fig 3 + Table 3; 12/24-hf +2.4/+2.9 kg anlamlıdan gerileme),
  - (ii) doz-null (yüksek/orta/sıfır-arası fark YOK — Fig 2 dışı-NS + quitter-içi A–C her-zamanda NS + EC-sürdüren-vs-bırakan NS),
  - (iii) kotinin-null (A 91.0 vs B 69.8 NS + C saptama-sınırı + Rho 0.93/0.95'e-rağmen kilo-köprüsü-YOK — Fig 5A/B),
  - (iv) iştah/konfounder-sınırlılığı (MNWS yalnızca-12-hf p=0.036 + yaş/cinsiyet/FTND/bazal-sigara/bazal-BMI hiçbir-zamanda NS + diyet/aktivite-YOK — Fig 4 + Table 3).
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Sigara-bırakma kilo-yapmaz/yaptırmaz" (12/24-hf ANLAMLI-kazanç var; 52-hf-NS güç-sınırlı + %39-kayıp + n=18-quitter + SD-5.0 — yokluk-kanıtı DEĞİL); "nikotin-karışması VA-178'de kapatıldı" (bu-örneklem düşük-verimli-401 + diyet/aktivite-YOK + kadın-azlığı — yüksek-verimli-EC/NRT-yüksek-doz + diyet-kayıtlı + aile-kontrollü prospektif-kohorta taşınamaz); "Aubin/Tian/Flegal çözüldü" (62-RKÇ-metasentez + 35-kohort-MD + PAF-tavanı Fig-borcu — bu-RKÇ popülasyon-ölçeğine taşınamaz); "EC-eşdeğerdir" (3-doz-null eşitlik DEĞİLDİR — CI/geniş-SD küçük-etkiyi-dışlamaz).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Aubin 2012 tam-metin (62-RKÇ Tab/Fig 12-ay-dağılım + farmako-alt-grup; PMC3393785 açık) · Russo 2018 tam-metin (86-EC/93-içici/44-bırakan Tab/Fig 6/12-ay % -değişim + kg-farkı; PMC5923623 açık) · Tian 2015 tam-metin (35-kohort Tab2/Fig2 bölge/izlem-alt-grup; paywall borcu) · Flegal 1995/2007 tam-metin (NHANES Tab4/PAF-tavanı; kütüphane borcu) · Murphy 2026 tam-metin (PATH-W6 n=2454 Fig/Tab ayarlı-null; paywall borcu) · La Rosa 2025 SR tam-metin (8-çalışma GRADE-tablosu; paywall borcu)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) diyet/aktivite-kayıtlı + yüksek-verimli-EC/NRT-yüksek-doz-kollu + kadın-dengeli + ön-kayıtlı-adiposite-birincil-sonlanımlı (DXA/BMI-süreklisi) + eklemli-bırakma-hızı × obezite-prevalansı-trend-serili + PAF-tahminli tekrar gerekli — VA-178'in açık-borcu sürer (eklemli-seri + PAF + doz-gün + genel-popülasyon-insidansı — `va178-k5a` + `va178-birakma-trend-eklemli` satırları aynen durur)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(smoking%20cessation%20OR%20quit%20smoking)%20AND%20TITLE_ABS:(weight%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22%20OR%20%22no%20weight%20gain%22)&format=json&pageSize=5&resultType=core
# hitCount=17428 (2026-11-06) · ilk-sıra 42667650 (Murphy 2026, kapalı — bu kaydın Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(nicotine)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity)%20AND%20TITLE_ABS:(confounding%20OR%20confounder%20OR%20adjusted%20OR%20sibling)&format=json&pageSize=5&resultType=core
# hitCount=202 (2026-11-06) · ilk-sıra Jiang 2026 Çin-kesiti (konu-dışı; Fig-kaynağı ilk-sıra DEĞİL, bu kayıt PMID 26729619)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(electronic%20cigarette)%20AND%20TITLE_ABS:(weight%20gain)%20AND%20TITLE_ABS:(cessation)&format=json&pageSize=5&resultType=core
# hitCount=7 (2026-11-06) · kümede 29570695 (Russo 2018, açık) + 26729619-atfı (bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A26729619&format=json&resultType=core
# hitCount=1 (2026-11-06) · Russo, DOI 10.1038/srep18763, PMCID PMC4700433, inPMC=Y, isOpenAccess=Y, hasPDF=Y, hasSuppl=N

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4700433/fullTextXML
# Russo tam-metin (bu turda okundu)
# Table 1: n=300, 44.0±12.5y, E190/K110, paket-yıl medyan 24.9 IQ 14.0-37.0; A/B/C benzer (yaş A-vs-C 45.9±12.8 vs 42.2±12.5 p=0.04; kilo-farkı YOK)
# İzlem: 225 (%75.0) 12-hf / 211 (%70.3) 24-hf / 183 (%61.0) 52-hf; 145 fenotiplenebilir; 52-hf bırakma A %13 / B %9 / C %4 NS
# 145-kümesi: bazal 70.9±15.6 → 71.6±15.9 → 71.5±13.0 → 71.3±13.0 kg
# Fig 2: içi p=0.006 / dışı NS (doz-null → veriler birleştirildi)
# Fig 3: 12-hf +2.4±4.3 p=0.010 / 24-hf +2.9±4.4 p=0.012 / 52-hf +1.5±5.0 NS ★
# Quitter-içi A–C her-zamanda NS; EC-sürdüren-vs-bırakan her-zamanda NS
# Fig 4: iştah ≥1 %21.1 / %27.7 / %27.7
# Table 3: iştah yalnızca-12-hf p=0.036; Failure/Reducer 12-hf p<0.0001 + 24-hf p=0.004 koruyucu → 52-hf YOK; yaş/cinsiyet/FTND/bazal-sigara/bazal-BMI NS
# Fig 5A: kotinin A 91.0 (16.3-169.4) vs B 69.8 (0.9-104.9) NS + C saptama-sınırı; Fig 5B Rho 0.93 p=0.003 / 0.95 p=0.0004
# 18 quitter (4 kadın); diyet/aktivite YOK; Discussion-limit 5-madde
```

(End of file — T420 VA-178 K5, 2026-11-06)
