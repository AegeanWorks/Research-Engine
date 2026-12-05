# VA-160 K5 — H2RA-KİLO-NULL-KARŞITI + ENDİKASYON-KARIŞMASI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T406 VA-160 K5):** Tek görev — H2RA-kilo-null-karşıtı + endikasyon-karışması Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–4'ten (fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Doğrudan kilo-sonlanımlı H2RA Fig-kanıtı (1993 BMJ çifti + Poyurovsky + Abernethy + Walan) tam-metinsizdir (Fig-borcu, V4); bu turun en güçlü Fig-düzeyli null + endikasyon-ayrıştırma kanıtı Balouch 2021'dir (açık erişim, famotidin doz/süre + PPI-negatif-kontrol + obezite-kovaryetli ayarlı model). Kilo-delta Fig'i DEĞİLDİR — farmakolojik-null + endikasyon-mekanik köprüsüdür; sınır V3'te kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2/3/4 + Results-metin, abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T406 VA-160 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + yayıncı/PMC tam-metin XML, 1984–2026
- **S_K5a (null-ifade avı):** `TITLE_ABS:(famotidine OR cimetidine OR "H2 blocker") AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(null OR "no association")` → **hitCount 5** (2026-11-06, `resultType=core`, `pageSize=1`; ilk-sıra: Balouch 2021 PMID 33516648 / PMCID PMC7817459 — bu kaydın Fig-kaynağı; diğerleri: veteran-COVID kohortu, Katar-B12 kesiti + 2 konu-dışı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(famotidine%20OR%20cimetidine%20OR%20%22H2%20blocker%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=1&resultType=core`
- **S_K5b (endikasyon-karışması avı):** `TITLE_ABS:(cimetidine OR famotidine) AND TITLE_ABS:(obesity OR BMI OR weight) AND TITLE_ABS:(indication OR confounding OR GERD)` → **hitCount 9** (2026-11-06, `resultType=core`, `pageSize=1`; T329 dalgasıyla AYNI sayı — 9 isabetten mekanizma-iskeleti Barak 2002 PMID 12119661, D0-derleme, kapalı-erişim)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(cimetidine%20OR%20famotidine)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20GERD)&format=json&pageSize=1&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:33516648 → 1 (Balouch 2021, `inPMC=Y`, `isOpenAccess=Y`) · EXT_ID:8388286 → 1 (Rasmussen 1993, `inPMC=Y`, `isOpenAccess=N`) · EXT_ID:8388285 → 1 (Støa-Birketvedt 1993, `inPMC=Y`, `isOpenAccess=N`)
- **Tam-metin erişimi:** `PMC7817459/fullTextXML` OKUNDU (bu tur, Table 1/2/3/4 + Results-metin §para0008–para0015; sayıların tamamı buradan) · `PMC1677486/fullTextXML` HTTP-500 (Rasmussen tarama-PDF, metin-katmansız — T329 bulgusuyla AYNI, Fig-borcu) · `PMC1677481/fullTextXML` HTTP-500 (Støa-Birketvedt tarama-PDF — AYNI, Fig-borcu) · Barak/Abernethy/Walan/Poyurovsky kapalı-erişim (`inPMC=N` veya abonelik — abstracttan sayı ALINMADI)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Role of Famotidine and Other Acid Reflux Medications for SARS-CoV-2: A Pilot Study.
- **Yazarlar / yıl / dergi:** Balouch B, Vontela S, Yeakel H, Alnouri G, Sataloff RT / 2021 (epub 2021-01-20; basılı 2023 May) / J Voice 37(3):419–425
- **DOI / PMID:** 10.1016/j.jvoice.2021.01.007 / 33516648 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC7817459, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=N`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin XML; Tablo 1–4 + §Results-metin okundu; Fig-yok, Tablo-düzeyi kanıt)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=N`)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T406 VA-160 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3z (insan, gözlemsel kesit-anket; maruziyet öz-bildirim ilaç-kullanımı, sonlanım öz-bildirim + test-sonucu; kilo-sonlanımı YOK — H2RA-kilo sorusuna dolaylı/null-köprü)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = famotidin 33,54 ± 10,86 mg/gün (aralık 20–80 mg; Results-metin §para0013); insanda ölçülen aralık = aynı klinik GERD dozu (merkez-protokolü 40 mg/gün yatak-zamanı); oran ≈ 1 kat
- **İlgili katman(lar):** L1 (organizma-düzeyi maruziyet/sonlanım) + L7 (GERD/reflü — endikasyon-kanalı)
- **İlgili hipotez kartı/kartları:** VA-160 (yetişkin H2RA-kilo veri-açığı; T243 §2.6 + T329 doz-kapısı bağlamı — kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı; PPI-negatif-kontrol yalnızca özgüllük vekilidir)

## TASARIM

- **Model sistemi:** insan popülasyonu; erişkin KBB poliklinik havuzu (Drexel, Haziran 2016–Eylül 2020 arası görülenler; Eylül–Ekim 2020 anketi); yaş 19–92, ortalama 52,63 ± 17,03; %36,07 erkek / %63,93 kadın
- **n:** toplam 307 yanıt (3347 davet, yanıt-oranı %9,23) ; test-yapılan 133 (%43,32) ; şüpheli-COVID 67 (%21,82) ; reflü 171 (%55,70) ; famotidin-kullanan reflü 80 (reflülünün %46,78'i) ; PPI-kullanan 126 (%73,68'i) ; ranitidin 25 + simetidin 1 (karşılaştırma-dışı bırakıldı) ; ayarlı-model n=269 (38 eksik-veri dışı) ; **biyolojik replikat** yok (kesit-anket) / teknik replikat yok
- **Süre:** tek-kesit anket (Eylül–Ekim 2020); famotidin kullanım-süresi 14,28 ± 14,16 ay (Results-metin)
- **Maruziyet / müdahale:** öz-bildirim reflü-ilacı kullanımı (son 6 ayda reflülünün %85,38'i ilaçlı): famotidin, ranitidin, simetidin, 6 PPI (omeprazol/pantoprazol/lansoprazol/rabeprazol/esomeprazol/dekslansoprazol), Gaviscon; doz yalnızca famotidinde raporlu (yukarıda)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** reflüsüz + ilaçsız (n=118) vs reflü + ilaçsız (n=25) vs famotidin-tek (n=15) vs PPI-tek (n=54) vs famotidin+PPI (n=57) (Tablo 2 üst-panel); PPI-kolu farmakolojik negatif-kontrol vekili
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (anket; REDCap)
- **Birincil sonlanım (önceden belirlenmiş):** anket-öncesi belirlenmiş iki COVID-sonlanımı: (1) laboratuvar-onaylı (≥1 pozitif PCR/seroloji), (2) semptomatik-şüpheli (≥3 non-spesifik semptom; nazal-semptom hariç); kilo/BMI sonlanımı YOK
- **Ölçüm yöntemi:** web-anket (demografi + tıbbi-öykü + ilaç + semptom + temas + test-sonucu) + Fisher/ki-kare + t/Mann-Whitney + Kendall-tau-b + ikili-lojistik-regresyon (yaş/cinsiyet/maruziyet/ilaç/komorbidite ayarlı; Hosmer-Lemeshow uyum)
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt bilgisi yok; iki sonlanım Methods'ta önceden tanımlı (semptom-eşiği Lan-2020'ye atıflı) — sonlanım-kayması değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kesit-anketi — liste uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Results-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar (Tablo 1 + Results-metin §para0008–para0010 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Yanıt / davet | 307 / 3347 = %9,23 | Results-metin §para0009 |
| Yaş | 52,63 ± 17,03 (19–92) | Tablo 1 + §para0008 |
| Cinsiyet | erkek %36,07 / kadın %63,93 | Tablo 1 |
| Reflü öyküsü (LPR ve/veya GERD) | 171/307 = %55,70 | Tablo 1 + §para0008 |
| Reflülüde son-6-ay ilaçlı | 146/171 = %85,38 | §para0008 |
| Famotidin (reflülü-içi) | %46,78 | Tablo 1 alt-panel |
| PPI (reflülü-içi) | %73,68 | Tablo 1 alt-panel |
| Ranitidin / simetidin / nizatidin (reflülü-içi) | %14,62 / %0,58 / %0,00 | Tablo 1 alt-panel |
| Yüksek-risk obezite (BMI>35) | %9,45 | Tablo 1 |
| Test-yapılan | 133/307 = %43,32; pozitif %6,02 | §para0009 |
| Semptomatik-şüpheli COVID | 67/307 = %21,82 | §para0009 |
| Famotidin dozu | 33,54 ± 10,86 mg/gün (aralık 20–80) | §para0013 |
| Famotidin süresi | 14,28 ± 14,16 ay | §para0013 |

### V2. H2RA-null — ham-tabakalama (Tablo 2 üst-panel + Tablo 3 — Fig-düzeyi)

| Karşılaştırma | Onaylı-COVID | Şüpheli-COVID | Kaynak |
|---|---|---|---|
| Reflüsüz-ilaçsız vs reflü-ilaçsız vs famotidin-tek vs PPI-tek vs famotidin+PPI (yaş p=0,635) | p=0,227 (sütun %: 2,22 / 20,00 / 14,29 / 3,85 / 4,17) | p=0,159 (sütun %: 17,80 / 40,00 / 26,67 / 20,37 / 26,32) | Tablo 2 + §para0012 |
| H2-bloker (evet/hayır) | negatif %93,88 / pozitif %6,12, p=1,000 | negatif %78,72 / pozitif %21,28, p=1,000 | Tablo 3 |
| Famotidin (evet/hayır) | negatif %93,02 / pozitif %6,98, p=0,717 | negatif %77,50 / pozitif %22,50, p=0,876 | Tablo 3 + §para0013 |
| PPI (evet/hayır) | negatif %96,72 / pozitif %3,28, p=0,283 | negatif %76,98 / pozitif %23,02, p=0,676 | Tablo 3 |
| Omeprazol | p=1,000 / p=1,000 | — | Tablo 3 + §para0014 |
| Pantoprazol | p=0,596 / p=1,000 | — | Tablo 3 + §para0014 |
| Lansoprazol / rabeprazol / esomeprazol / dekslansoprazol / Gaviscon | p=1,000–0,173 / p=1,000–0,300 (tümü NS) | — | Tablo 3 (satırlar aynen) |

### V3. H2RA-null — ayarlı-model + doz/süre (Tablo 4 + Results-metin — Fig-düzeyi; **en-güçlü-null-sayı ★**)

| Model (n=269; Hosmer-Lemeshow p=0,665) | OR | %95 CI | p | Kaynak |
|---|---|---|---|---|
| ★ **Famotidin (ayarlı)** | **0,735** | **0,307–1,759** | **0,489** | Tablo 4 + §para0015 |
| Ranitidin (ayarlı) | 0,684 | 0,210–2,229 | 0,529 | Tablo 4 |
| Omeprazol (ayarlı, PPI-negatif-kontrol) | 0,829 | 0,349–1,968 | 0,671 | Tablo 4 |
| Pantoprazol (ayarlı) | 0,605 | 0,188–1,943 | 0,399 | Tablo 4 |
| Gaviscon (ayarlı) | 0,767 | 0,286–2,055 | 0,598 | Tablo 4 |
| Famotidin semptom-süresi (kullanan vs kullanmayan) | 6,31 ± 6,22 gün vs 10,00 ± 20,12 gün | — | 0,316 (NS) | §para0013 |
| Famotidin semptom-şiddeti (5 üzerinden) | 2,51 ± 0,88 vs 2,38 ± 0,82 | — | 0,316 (NS) | §para0013 |
| Famotidin doz/süre-korelasyonu (süre/şiddet × doz/süre) | Kendall-tau-b, ilişki yok | — | >0,05 | §para0013 |
| Omeprazol semptom-süresi | 8,69 ± 12,19 vs 8,98 ± 18,33 | — | 0,732 (NS) | §para0014 |
| Omeprazol semptom-şiddeti | 2,46 ± 0,85 vs 2,40 ± 0,83 | — | 0,940 (NS) | §para0014 |

### V4. Endikasyon-karışması ayrıştırması (Tablo 2/3/4 + Results-metin — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Reflü-hastalığı → onaylı-COVID (ham) | negatif %90,91 / pozitif %9,09, p=0,141 | Tablo 3 + §para0012 |
| Reflü-hastalığı → şüpheli-COVID (ham) | negatif %75,44 / pozitif %24,56, p=0,266 | Tablo 3 + §para0012 |
| Reflü-hastalığı → şüpheli-COVID (ayarlı OR) | OR 1,905 (0,850–4,270), p=0,117 | Tablo 4 |
| Yüksek-risk obezite (BMI>35) → onaylı-COVID (ham) | negatif %71,43 / pozitif %28,57, p=0,059 | Tablo 3 + §para0010 |
| Yüksek-risk obezite → şüpheli-COVID (ham) | negatif %55,17 / pozitif %44,83, p=0,004 | Tablo 3 + §para0010 |
| Yüksek-risk obezite → şüpheli-COVID (ayarlı OR) | OR 4,005 (1,449–11,069), p=0,007 | Tablo 4 + §para0015 |
| Obezite–reflü ilişkisi | p=0,560 (ilişki yok — bu örneklemde) | §para0010 |
| Kronik-hastalık (herhangi) → onaylı/şüpheli | p=1,000 / p=0,891 | Tablo 2 alt-panel |
| Yaş → şüpheli-COVID (ayarlı OR) | OR 0,959 (0,939–0,980), p<0,001 | Tablo 4 + §para0015 |
| Temas-maruziyeti → şüpheli-COVID (ayarlı OR) | OR 3,038 (1,352–6,827), p=0,007 | Tablo 4 + §para0015 |
| Nazal-steroid → şüpheli-COVID (ayarlı OR) | OR 3,529 (1,352–9,211), p=0,010 | Tablo 4 + §para0015 |

- **Dağılım ölçüsü:** ort ± SD (yaş, doz, süre, semptom-süre/şiddet) + satır/sütun-% + Fisher-p + OR + %95 CI + Hosmer-Lemeshow p ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz BMI/kilo dağılımı YOK — obezite yalnızca ikili-eşik (BMI>35, %9,45); mutlak kilo-deltası bu çalışmada ÖLÇÜLMEDİ (sınır V3'te)
- **Doz–yanıt (K4):** famotidin 20–80 mg/gün aralığı + 14,28 ± 14,16 ay süre var ama doz-basamaklı Fig/Tab YOK; Kendall-tau-b doz/süre-korelasyonu NS (p>0,05) — monotonluk değerlendirilemez
- **Zaman seyri:** tek-kesit; ara-nokta yok
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar OR/CI verdi; ham-farkın havuz-SD ile d'si uydurulmadı)
- **Dropout / kayıp veri:** davet-yanıt %9,23 (düşük-yanıt); ayarlı-modelde 38/307 (%12,4) eksik-veri dışı (n=269); ITT/per-protocol kavramı uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig YOK (Tablo-çalışması); ranitidin/simetidin alt-grup n'leri Tablo 2'de dışlandı (25 + 1); PPI-doz bilgisi raporlanmadı (§para0013-sonu)

### V5. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Rasmussen 1993 (PMID 8388286 / PMC1677486): `fullTextXML` HTTP-500 (tarama-PDF); T329 taslağındaki −0,2 kg / p=0,78 / %95 CI −2,0–+1,5 abstract-sayısı bu kayda ALINMADI.
- Støa-Birketvedt 1993 (PMID 8388285 / PMC1677481): `fullTextXML` HTTP-500; +7,3 kg PRO-sayısı bu kayda ALINMADI.
- Poyurovsky 2004 (PMID 15163444): paywall; +0,14 kg fark abstract-sayısı ALINMADI.
- Abernethy 1984 (PMID 6364798): paywall; PK-null abstract-sayısı ALINMADI.
- Walan 1985 (PMID 2861650): paywall; 3-yıl-null izlenimi ALINMADI.
- Barak 2002 (PMID 12119661): D0-derleme, kapalı; 4-mekanizma iskeleti veri-DEĞİL (V4'ün yöntem-atası olarak anıldı, sayı taşınmadı).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) Klinik-doz famotidin (33,54 ± 10,86 mg/gün, 14,28 ± 14,16 ay) bu örneklemde sistemik-sonlanımla İLİŞKİSİZDİR: ham p=0,717/0,876 + ayarlı OR 0,735 (0,307–1,759) p=0,489 + doz/süre-korelasyonu NS + semptom-süre/şiddet NS (p=0,316/0,316). PPI-kolu da aynı-yönde nulldur (omeprazol ayarlı OR 0,829 p=0,671; pantoprazol OR 0,605 p=0,399) — H2RA'ya-özgü-olmayan genel asit-baskılama-null örüntüsüdür.
  - (V4) Endikasyon-kanalı ayrıştırılabilir formdadır: reflü-hastalığının kendisi nulldur (ham p=0,141/0,266; ayarlı OR 1,905 p=0,117) + ilaç-tabakalı 5-kol nulldur (p=0,227/0,159) + obezite (BMI>35) reflüden BAĞIMSIZ güçlüdür (ayarlı OR 4,005 p=0,007; obezite–reflü p=0,560). Yani "H2RA-kullananlar daha hasta/obez görünüyor" okuması, bu tablolarda ilaç-etkisine DEĞİL obezite-arka-planına ayrışır — VA-160'ın ihtiyaç-duyduğu tabakalama + ayarlama yönteminin çalışan-örneğidir.
  - (V1) Maruziyet E1-köprüsü kuruludur: doz klinik-aralıktadır (oran ≈1); süre kroniktir (14 ay) — T329'un "doz-bilinmiyor" borcunun bu-kayıt-içi karşılığı kapanır (bu-kayıt-içi; kilo-sonlanımına taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Bu çalışma KİLO-sonlanımı taşımaz — famotidin-null'unu "famotidin kilo-yapmaz" diye OKUMA. Sonlanım COVID'dir; kilo yalnızca ikili-kovaryettir (BMI>35). Kilo-deltası, baz-kilo, BMI-süreklisi YOK.
  - Ayarlı OR 0,735'in CI'sı geniştir (0,307–1,759) — "koruyucu-eğilim" OKUNAMAZ; güç-sınırlı null'dur (n=269, yanıt %9,23). Yokluk-kanıtı DEĞİLDİR.
  - PPI-null'u H2RA-null'unu "doğrular" DEĞİLDİR — iki ayrı-nulldur; özgüllük-lehine/ aleyhine mekanik-hüküm taşımaz.
  - Obezite OR 4,005 "obezite COVID-yapar" DEMEK DEĞİLDİR (şüpheli-sonlanım öz-bildirim-ağırlıklı; onaylı-kolda p=0,059 sınırda; kesit-tasarım yön-kuramaz — K7).
  - Reflü OR 1,905 (p=0,117) "reflü etkisizdir" DEMEK DEĞİLDİR (güç-sınırlı; CI 0,850–4,270 iki-yönü de dışlamaz).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesit-anket; maruziyet-manipülasyonu yok; zaman-önceliği kurulamaz; ayarlı-OR'lar konfounder-kontrolü taşır ama nedensellik kurmaz. H2RA-kilo sorusuna katkısı "farmakolojik-null + endikasyon-ayrıştırma-yöntemi" düzeyindedir.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kesit) ; ayrıştırıcı veri yok — ancak V4'teki çift-null (reflü-null + ilaç-tabaka-null) ile obezite-güçlülüğünün BİRLİKTELİĞİ, endikasyon-karışması şüphesini bu-örneklemde ZAYIFLATIR, kilo-sorusuna TAŞINAMAZ.
- **İnsana çeviri mesafesi:** doğrudan insan + klinik-doz + kronik-süre (E1) — farmakolojik-mesafe KISA; ancak sonlanım-mesafesi BÜYÜK (COVID ≠ kilo); popülasyon-mesafesi ORTA (KBB-havuzu, %63,93 kadın, yanıt %9,23).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "Oral 20–40 mg/gün famotidin ve/veya yüksek-doz PPI SARS-CoV-2'ye karşı profilaksi sağlamaz ve enfeksiyon-riskini artırmaz; daha-fazla araştırma gereklidir. Gözlenen doz (34 mg) profilaksi-için-yetersiz-olabilir; IV-yol daha-etkili-olabilir; terapötik-rol dışlanmadı. Genç-yaş + obezite + nazal-steroid şüpheli-COVID'i öngörür; obezite reflü-hastalığıyla bu-çalışmada ilişkili-değildi."
- **Veriyle uyumlu mu:** evet (Tablo 3/4 sayılarıyla birebir: famotidin p=0,717/0,876 + ayarlı OR 0,735 p=0,489; PPI p=0,283/0,676 + ayarlı OR'lar NS; obezite ayarlı OR 4,005 p=0,007; reflü ayarlı OR 1,905 p=0,117; doz 33,54 mg/gün Results-metin) · **Fark nerede:** "IV-daha-etkili-olabilir / doz-yetersiz-olabilir" mekanik-spekülasyonu Tablo-dışıdır (ölçülmedi); "terapötik-rol" bu-tasarımda test-edilmedi.

## ENDİKASYON ELE ALIŞI (VA-160 zorunlu notu)

- Çalışmanın endikasyonu = asit-reflü (LPR ve/veya GERD) yönetimi; **kilo-diyet/obezite-endikasyonu yok, reflü-dışı kilo-stratifikasyonu yok.**
- GERD/obezite örtüşmesi bu kayıtta TEST-EDİLDİ: obezite–reflü ilişkisi p=0,560 (yok) + reflü-hastalığı ayarlı-null (OR 1,905 p=0,117) + ilaç-tabakalı 5-kol null (p=0,227/0,159) + obezite ayarlı-güçlü (OR 4,005 p=0,007). Barak-2002'nin 4-mekanizma iskeleti (obezite→GERD) bu-tabloda KİLİTLENEMEZ (kesit + öz-bildirim + kilo-süreklisi-yok), ancak V4 bu iskeletin nasıl TEST-EDİLECEĞİNİ gösterir: endikasyon-tabakası + ilaç-kolu + obezite-kovaryetli ayarlı-model + PPI-negatif-kontrol — T329'un borç-bıraktığı yöntemin Fig-düzeyli çalışan-örneğidir.
- PPI negatif kontrolü VAR (omeprazol/pantoprazol null) — H2RA'ya-özgüllük iddiası bu-kayıtta test-edildi ve iki-kol-da null bulundu (özgüllük-lehine-değil, genel-null-lehine).
- T243 omurgası yeniden okunmadı; H02 kartı yeniden okunmadı (oturum kısıtı).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** kesit-anket (neden-sonuç kurulamaz); öz-bildirim maruziyet (ilaç/doz/süre) + öz-bildirim semptom (şüpheli-sonlanım); yanıt-oranı %9,23 (seçim-yanlılığı); ranitidin/simetidin dışlandı (genelleme famotidin+PPI ile sınırlı); PPI-dozu raporlanmadı; kilo/BMI-süreklisi yok (eşik BMI>35); test-yapılan yalnızca %43,32 (onaylı-kol güç-sınırlı).
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi yok (Tablo 3'te 20+ Fisher-testi); şüpheli-sonlanım tanımı veriden-sonra-değil ama semptom-eşiği (≥3) dış-kaynaklı (Lan-2020); ayarlı-modelde 38 eksik-veri (%12,4); onaylı-kolda olay-azlığı (8 pozitif/133 testli — Tablo 3 %6,02'den türetim); CI'lar geniş (famotidin 0,307–1,759; reflü 0,850–4,270).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** beyan §'ta çıkar-çatışması-bildirimi okunmadı (fullTextXML'te fon-cümlesi çekilmedi — borç); kamu-üniversite hastanesi örneklemi.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); famotidin-COVID-null yönü 2020-21 literatüründe karışık (Freedberg/Mather-terapötik vs Balouch-profilaktik-null — sonlanım-farklı, doğrudan-tekrar-değil).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "klinik-doz kronik famotidinin sistemik-sonlanımda güçlü-etkisi" formunu bu-örneklemde tutmaz + V4 "reflü-endikasyonu tek-başına sahte-ilişki üretir" formunun test-yolunu gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "H2RA kilo-yapmaz/yaptırmaz" (kilo-sonlanımı YOK); "endikasyon-karışması VA-160'ta kapatıldı" (bu-örneklem KBB-havuzu + öz-bildirim + kesit — prospektif kilo-kohortuna taşınamaz); "1993-BMJ-çifti çözüldü" (iki-taraf-da Fig-borcu; abstract-sayıları bu-kayda alınmadı); "PPI-H2RA-eşdeğerdir" (iki-null eşitlik DEĞİLDİR)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Rasmussen 1993 tam-metin (kilo n/ort/SD + körleme-tablosu; ILL/OCR borcu) · Støa-Birketvedt 1993 tam-metin (grup-n + VAS-tablosu; ILL/OCR borcu) · Poyurovsky 2004 tam-metin (BMI/iştah/metabolik-panel; paywall borcu) · Walan 1985 tam-metin (3-yıl n/ort/SD; kütüphane borcu) · Barak 2002 tam-metin (atlf-tabloları; kütüphane borcu) · Freedberg 2020 (PMID 32446698) + Mather 2020 (PMID 32852338) — famotidin-terapötik-kolu (bu-kayıt-dışı, profilaktik-null ile karıştırılmamalı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) endikasyon-düzeltmeli prospektif H2RA-kilo kohortu (reçete-öncesi BMI + GERD-şiddeti + diyet/aktivite-kovaryetli; famotidin/simetidin-ayrımlı; PPI-karşılaştırmalı; 1–5 yıl BMI/weight-deltası + DXA-alt-çalışması — VA-160'ın açık-borcu sürer)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(famotidine%20OR%20cimetidine%20OR%20%22H2%20blocker%22)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)&format=json&pageSize=1&resultType=core
# hitCount=5 (2026-11-06) · ilk-sıra 33516648 (Balouch 2021, bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(cimetidine%20OR%20famotidine)%20AND%20TITLE_ABS:(obesity%20OR%20BMI%20OR%20weight)%20AND%20TITLE_ABS:(indication%20OR%20confounding%20OR%20GERD)&format=json&pageSize=1&resultType=core
# hitCount=9 (2026-11-06) · T329-dalgasiyla AYNI (9 isabet; mekanizma-iskeleti 12119661 Barak-D0)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A33516648&format=json&resultType=core
# hitCount=1 (2026-11-06) · Balouch, DOI 10.1016/j.jvoice.2021.01.007, PMCID PMC7817459, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7817459/fullTextXML
# Balouch tam-metin (bu turda okundu)
# Tablo 1: n=307, 52.63±17.03, E/K %36.07/%63.93, reflü %55.70, famotidin %46.78, PPI %73.68, BMI>35 %9.45
# Tablo 2: 5-kol onaylı p=0.227 / şüpheli p=0.159 (yaş p=0.635); kronik-hastalık p=1.000/p=0.891
# Tablo 3: famotidin p=0.717/p=0.876; H2-bloker p=1.000/p=1.000; PPI p=0.283/p=0.676; reflü p=0.141/p=0.266; obezite p=0.059/p=0.004
# Tablo 4 (n=269, HL p=0.665): famotidin OR 0.735 (0.307-1.759) p=0.489; omeprazol OR 0.829 p=0.671; pantoprazol OR 0.605 p=0.399; reflü OR 1.905 p=0.117; obezite OR 4.005 (1.449-11.069) p=0.007
# Metin: famotidin 33.54±10.86 mg/gün (20-80) × 14.28±14.16 ay; doz/süre-korelasyon p>0.05; semptom-süre p=0.316, şiddet p=0.316; obezite-reflü p=0.560

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1677486/fullTextXML
# Rasmussen 1993 · bu turda HTTP-500 (tarama-PDF; T329-borcu sürer; abstract-sayısı ALINMADI)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC1677481/fullTextXML
# Støa-Birketvedt 1993 · bu turda HTTP-500 (tarama-PDF; T329-borcu sürer; abstract-sayısı ALINMADI)
```

(End of file — T406 VA-160 K5, 2026-11-06)
