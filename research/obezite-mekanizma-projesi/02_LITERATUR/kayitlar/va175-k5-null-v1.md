# VA-175 K5 — AD36-KİLO-NULL/PARADOKS (adversarial, Figür-düzeyi): ZHOU-2018 ÇİN-HAN KORUMASI

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T469 VA-175 K5 adversarial):** Tek görev — Ad-36-obezite ilişkisine KARŞI null/paradoksal kanıt topla; Ad-36-lehine kanıt toplamak YASAK. Bu kayıt yalnızca aleyhte/null-paradoks veri içerir, lehte sayı taşınmaz.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1 + Tablo 2.1/2.2 + Tablo 3 + Tablo 4 + Tablo 5 + Results/Discussion-metin; abstracttan sayı alınmadı, tam-metin PMC6435506 fullTextXML).
> **Dürüstlük notu:** Bu dosya TEK Fig-kaynağı içerir (Zhou 2018 Çin-Han kesiti, PMID 29907627 / PMCID PMC6435506, açık erişim, ELISA-serostatus + Çin-erişkin-BMI≥28 + lipid/glukoz/ürik-asit-paneli + lojistik-regresyon). Doğrudan kilo-sonlanımlı Ad36 prospektif-RKÇ Fig-kanıtı YOKTUR (etik-dışı). Bu kaydın en güçlü Fig-düzeyli kilo-null/paradoks kanıtı Tablo 1 seropozitivite-ters-gradyanı (obez %42.86 vs non-obez %51.43, p=0.051 NS) + Tablo 2.2 BMI-null (p=0.53) + Tablo 3 yaş/cinsiyet-ayarlı KORUYUCU OR 0.69 (p=0.03) + Tablo 4 erkek-özgül koruma + Tablo 5 metabolik-yük-null dörtlüsüdür. T259-mirası 19 PMID + Brito/LaVoy/Tokman/Arroyo/Sanches/Gutierrez + Goossens-SNA/PCR + Lin/Voss/Sabin/Park bu kayda sayı TAŞINMADI (duplikat-koruması).
> **YASAK-PMID kontrolü:** Bu kaydın PMID'i (29907627) T259-mirası 19 PMID içinde YOKTUR; `va175-ad36-seroprevalans.md` sorgu-iz listesinde yalnızca PMID-dizisi olarak geçer, VERİ tablosu yoktur → YENİ-kayıt hükmü korunur.

---

## ARAMA KÜNYESİ (T469 VA-175 K5, 2026-11-07)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2010–2026
- **S_K5a (Ad36-null avı):** `TITLE_ABS:"adenovirus 36" AND TITLE_ABS:(null OR "no association") AND PUB_YEAR:[2010 TO 2026]` → **hitCount 40** (2026-11-07, `resultType=core`, `pageSize=25`; ilk-sıra: Brito 2024 PMID 38932286 — konu-uyumlu AMA YASAK/duplikat, bu kaydın Fig-kaynağı DEĞİL)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:%22adenovirus%2036%22%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)%20AND%20PUB_YEAR:%5B2010%20TO%202026%5D&format=json&pageSize=25&resultType=core`
- **S_K5b (seroprevalans-null avı):** `TITLE_ABS:(adenovirus-36 OR Ad-36) AND TITLE_ABS:(seroprevalence) AND TITLE_ABS:(obesity OR BMI) AND PUB_YEAR:[2010 TO 2026]` → **hitCount 10** (2026-11-07; içinde: 40136420 YASAK, 38932214 aday-paradoks, 30659258 YASAK, 29907627 BU-KAYIT, 30496137 YASAK, 24324491 YASAK, 20010727 kapalı-TASLAK)
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:29907627 → 1 (Zhou 2018, `inPMC=Y`, `isOpenAccess=Y`, DOI 10.1042/BSR20180553, PMCID PMC6435506) · EXT_ID:29907627 AND PUB_TYPE:"Retraction" → hitCount 0 (geri-çekme YOK)
- **Tam-metin erişimi:** `PMC6435506/fullTextXML` OKUNDU (bu tur, Tablo 1 + Tablo 2.1/2.2 + Tablo 3 + Tablo 4 + Tablo 5 + Results/Discussion-metin; sayıların tamamı buradan)
- **Defter/ledger/Z/sentez/chunk/INDEX/peer/trap'a yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** The relationship between human adenovirus 36 and obesity in Chinese Han population.
- **Yazarlar / yıl / dergi:** Zhou Y, Pan Q, Wang X, Zhang L, Xiao F, Guo L / 2018 / Bioscience Reports 38(6):BSR20180553
- **DOI / PMID:** 10.1042/BSR20180553 / 29907627 (Europe PMC ile doğrulandı, 2026-11-07; PMCID PMC6435506, `inPMC=Y`, `isOpenAccess=Y`, geri-çekme `hitCount=0`)
- **Tam metne erişildi mi:** evet (PMC6435506 fullTextXML; Tablo 1 + Tablo 2.1/2.2 + Tablo 3 + Tablo 4 + Tablo 5 + §Results + §Discussion okundu; sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** hayır (Europe PMC kaydında supplement bildirilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T469 VA-175 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (insan, kesitsel fizik-muayene kohortu; maruziyet ELISA-serostatus, sonlanım BMI-kategorisi + antropometri + biyokimya-paneli; retrospektif-linkage yok)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = doğal HAdV-36 enfeksiyon öyküsü (ikili serostatus, TSZ Biosciences Human ADV-36 Ab ELISA, duplicate kalitatif) ; insanda ölçülen aralık = aynı toplum-seroprevalans aralığı (overall %49.8; obez %42.86 / non-obez %51.43) ; oran ≈ 1 kat (gözlemsel, müdahale yok)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: BMI + kilo + bel-çevresi + kan-basıncı) + L7 (metabolik: lipid-paneli + glukoz + ürik-asit + karaciğer-paneli + metabolik-anormallik-sayısı)
- **İlgili hipotez kartı/kartları:** VA-175 (Ad-36 → adiposite sürücüsü; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-OBS (gözlemsel kesitsel seropozitivite-obezite testi; driver-öngörüsünün ALEHTE cephesi bu kayıtta test edildi)

## TASARIM

- **Model sistemi:** insan popülasyonu; Beijing-Hastanesi fizik-muayene erişkinleri, Han-etnisitesi, 18–80 yaş; erkek %59.0 (obez-grupta %70.2 erkek-baskın)
- **n:** toplam 824 (non-obez 663 / obez 161) ; erkek 486 / kadın 338 ; **biyolojik replikat** yok (kesit) / teknik replikat: ELISA duplicate
- **Süre:** tek-kesit (örneklem Ocak-2015 → Mayıs-2016; izlem yok; yayın 2018)
- **Maruziyet / müdahale:** doğal HAdV-36 enfeksiyon öyküsü (Human ADV-36 Ab ELISA Kit, TSZ Biosciences, Lexington MA; duplicate kalitatif serostatus); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** seronegatif grup (n=414) AÇIK referans; diyet kontrolü yok; SNA-altın-standart kontrolü YOK (yazar-limiti olarak tartışıldı)
- **Randomizasyon:** yok (gözlemsel kesit) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (ölçüm: Tanita-BC553 tartı + duvar-stadiometresi + Seca-201 çevre-band + Riester-aneroid tansiyon + Cobas-Mira biyokimya + GenWay INS-ELISA + HOMA-formülü)
- **Birincil sonlanım (önceden belirlenmiş):** obezite kategorisi (Çin-erişkin standardı WS/T 428-2013: obez BMI ≥28, non-obez BMI <28) + HAdV-36-seropozitivite → obezite lojistik-regresyonu (ham + yaş/cinsiyet-ayarlı + diyastolik-BP/ürik-asit-ayarlı + cinsiyet-katmanlı) + metabolik-anormallik-sayısı
- **Ölçüm yöntemi:** kilo/boy (ayakkabısız, 0.10 duyar) + BMI-hesabı + bel-çevresi (duplicate-ort) + çift-tansiyon (1-dk-aralı sağ-kol) + açlık venöz-kan/ürin (LDL/TC/HDL/TG/glukoz/GPT/GOT/TBIL/direkt-bilirubin/ALP/GGT/kreatinin/ürik-asit/karbamid) + insülin-ELISA + HOMA + t-testi / Kruskal-Wallis / ki-kare + ikili-lojistik-regresyon (non-normal-kovaryette kentil, backwards-eleme, SAS 9.1.3)
- **Kayıt (registry) no ve protokol uyumu:** (K9) gözlemsel kesit; ön-kayıt yok; örneklem-güç-hesabı verildi (ref-%47/%32.5, α 0.05, güç %80 → grup-başına n=178 gerekli; gerçekleşen 663/161 ile karşılandı); anlamlılık p<0.05 (çoklu-karşılaştırma-düzeltmesiz — sınır V-sınırında); Beijing-Hastanesi Etik-Kurul onayı + yazılı-onam

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan kesit-kohortu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Results/Discussion-metin; abstracttan sayı YOK*

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort | 824 (non-obez 663 / obez 161); erkek 486 / kadın 338; medyan-yaş 46.0 (IQR 37.0–55.0); medyan-BMI 24.6 (IQR 22.5–27.2) | Results-metin + Tablo 1 başlığı |
| Yaş | 47.02±12.92 vs 47.54±12.87, p=0.645 (NS) | Tablo 1 |
| Cinsiyet [E/K] | non-obez %56.26/%43.74 (373/290) vs obez %70.19/%29.81 (113/48), p=0.001 | Tablo 1 |
| Boy | 166.69±7.87 vs 167.98±8.70, p=0.068 (NS) | Tablo 1 |
| Kilo | 65.89±9.98 vs 85.12±9.62, p=0.000 | Tablo 1 |
| BMI | 23.62±2.48 vs 30.11±1.90, p=0.000 | Tablo 1 |
| Bel-çevresi | 82.91±8.52 vs 97.26±7.50, p=0.000 | Tablo 1 |
| Sistolik / diyastolik-KB | 124.95±18.80 vs 133.59±16.50, p=0.000 / 77.40±9.01 vs 83.60±10.71, p=0.000 | Tablo 1 |
| TG | 1.53±1.07 vs 1.95±1.20, p=0.000 | Tablo 1 |
| Total-kolesterol | 4.85±0.90 vs 4.94±0.80, p=0.292 (NS) | Tablo 1 |
| LDL / HDL | 3.01±0.74 vs 3.18±0.65, p=0.000 / 1.29±0.30 vs 1.13±0.23, p=0.000 | Tablo 1 |
| GPT / GOT | 21.29±13.58 vs 30.47±18.60, p=0.000 / 26.65±7.19 vs 29.99±9.20, p=0.000 | Tablo 1 |
| TBIL / direkt-bilirubin | 13.52±5.11 vs 13.21±5.17, p=0.482 (NS) / 4.40±1.72 vs 4.39±1.78, p=0.977 (NS) | Tablo 1 |
| Ürik-asit | 309.05±84.71 vs 363.89±82.05, p=0.000 | Tablo 1 |
| Glukoz (açlık) | 5.32±0.88 vs 5.47±0.83, p=0.048 | Tablo 1 |
| Karbamid | 116.63±144.23 vs 169.22±176.74, p=0.000 | Tablo 1 |
| ELISA kalite | duplicate kalitatif (TSZ Biosciences Human ADV-36 Ab ELISA) | Methods |

### V2. Ad36-kilo-null + ters-gradyan — birincil karşı-kanıt (Tablo 1-seroloji + Tablo 2.1/2.2 + Results-metin — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma | Sayı | %95 CI / p | Kaynak |
|---|---|---|---|
| Seroprevalans-obezite (Tablo 1) | overall %49.8 (410/824); obez %42.86 (69/161) vs non-obez %51.43 (341/663) | p=0.051 (null, ters-gradyan: non-obez-daha-yüksek) | Tablo 1-seroloji-satırı + Results-metin |
| ★ **BMI HAdV-36(+) vs (−), tüm-katılımcı (Tablo 2.2)** | **24.6 (22.5–26.9) vs 24.7 (22.4–27.7), medyan (IQR)** | **p=0.53 (null)** | **Tablo 2.2** |
| BMI (+) vs (−), non-obez-katman (Tablo 2.1) | 23.8 (22.2–25.6) vs 23.7 (21.8–25.4) | p=0.25 (null) | Tablo 2.1 |
| BMI (+) vs (−), obez-katman (Tablo 2.1) | 29.5 (28.4–30.6) vs 29.9 (28.8–31.0) | p=0.12 (null) | Tablo 2.1 |
| Bel-çevresi (+) vs (−), tüm-katılımcı | 85.0 (79.0–91.0) vs 87.0 (79.0–93.0) | p=0.20 (null) | Tablo 2.2 |
| Bel-çevresi (+) vs (−), obez-katman | seropozitif-obez-daha-ince-bel | p=0.03 (paradoks: seropozitif-daha-dar) | Tablo 2.1-metin |
| Kilo (+) vs (−), tüm-katılımcı | 69 (61.5–77.5) vs 67.5 (60.2–78.7) | p=0.16 (null) | Tablo 2.2 |
| Yaş (+) vs (−), tüm-katılımcı | 45.0 (36.0–54.0) vs 47.0 (39.0–57.0) | p=0.04 (seropozitif-daha-genç) | Tablo 2.2 |

### V3. Lipid + glisemi-tam-null (Tablo 2.1/2.2-biyokimya — Fig-düzeyi)

| Sonlanım (+) vs (−), tüm-katılımcı | Sayı, medyan (IQR) | p (tümü NS) | Kaynak |
|---|---|---|---|
| TG | 1.3 (0.9–2.1) vs 1.3 (0.9–1.9) | 0.18 (null) | Tablo 2.2 |
| Total-kolesterol | 4.9 (4.3–5.4) vs 4.8 (4.3–5.4) | 0.94 (null, sıfıra-en-yakın) | Tablo 2.2 |
| LDL-kolesterol | 3.0 (2.6–3.5) vs 3.0 (2.5–3.5) | 0.18 (null) | Tablo 2.2 |
| HDL-kolesterol | 1.2 (1.1–1.4) vs 1.2 (1.1–1.4) | 0.99 (null, sıfıra-en-yakın) | Tablo 2.2 |
| Glukoz (açlık) | 5.2 (4.9–5.6) vs 5.2 (4.9–5.6) | 0.94 (null) | Tablo 2.2 |
| Üç-katmanda BMI/TG/TC/LDL/HDL | obez + non-obez + tüm-katılımcı | tümü p>0.05 (null) | Tablo 2.1-metin + Tablo 2.2 |
| Sistolik / diyastolik-KB (+) vs (−) | 123.5 vs 126.0 / 78.0 vs 78.0 | p=0.02 / p=0.03 (seropozitif-daha-düşük) | Tablo 2.2 |

### V4. Lojistik-paradoks + metabolik-yük-null (Tablo 3 + Tablo 4 + Tablo 5 — Fig-düzeyi)

| Test | Sayı | Kaynak |
|---|---|---|
| Ham OR HAdV-36(+) → obezite (Tablo 3) | OR 0.71, %95 CI 0.50–1.00, p=0.05 (NS-sınır, ters-yön) | Tablo 3 |
| Yaş/cinsiyet-ayarlı OR (Tablo 3) | OR 0.69, %95 CI 0.48–0.97, p=0.03 (KORUYUCU-paradoks) | Tablo 3 |
| Diyastolik-BP/ürik-asit-ayarlı OR (Tablo 3) | OR 0.70, %95 CI 0.48–1.02, p=0.06 (NS) | Tablo 3 |
| Erkek ham / yaş-ayarlı OR (Tablo 4) | 0.61 (0.40–0.93) p=0.02 / 0.59 (0.39–0.91) p=0.02 (erkek-özgül-koruma) | Tablo 4 |
| Erkek +BP/ürik-ayarlı OR (Tablo 4) | 0.66 (0.42–1.04), p=0.07 (NS) | Tablo 4 |
| Kadın ham / yaş-ayarlı OR (Tablo 4) | 0.88 (0.48–1.63) p=0.69 NS / 0.90 (0.48–1.67) p=0.73 NS (kadında-sinyal-YOK) | Tablo 4 |
| Metabolik-anormallik-sayısı 1/2/3/4/5 (Tablo 5) | OR 1.26/1.37/0.98/1.72/0.82; p=0.52/0.39/0.97/0.21/0.84 (5/5 NS) | Tablo 5 |
| Obez-seropozitif-bel-darlığı | obez-katmanda seropozitif-bel-daha-ince, p=0.03 (paradoks) | Tablo 2.1-metin |
| Yazar-Discussion-köprüsü (bu-kayıt-ölçümü DEĞİL) | yazar: Çin-Han sonucu ABD-%30/%11 + Kore-%29/%14 + Hollanda/Belçika-%5.5 paternleriyle UYUŞMUYOR; popülasyon/bölge/assay-farkı uyarısı | Discussion-metin (literatür-bağlamı; bu-kayıt-ölçümü değil) |

- **Dağılım ölçüsü:** ort ± SD (Tablo 1) + medyan (IQR) (Tablo 2.1/2.2) + OR (%95 CI) (Tablo 3/4/5) ← *dönüşüm yapılmadı, yazar-verisi aynen*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) tek-kesit baz: seroprevalans %49.8 (410/824) yüksek-güç-zemini; obezite-oranı %19.5 (161/824, BMI≥28 Çin-kesimi); kohort-BMI medyan 24.6 (IQR 22.5–27.2); mutlak-ölçek yukarıda
- **Doz–yanıt (K4):** serostatus ikili (titre-süreklilik YOK); obezite-ikili (BMI≥28); doz→etki gradyanı YOK; cinsiyet-katmanı MONOTON-DEĞİL (erkek-koruma / kadın-null)
- **Zaman seyri:** tek-kesit; ara-nokta yok; serokonversiyon/antikor-sönmesi izlenmedi (temporalite kurulamaz)
- **Etki büyüklüğü (standardize):** yazar-vermedi, bu kayıt-üretmedi; yön-büyüklük: ham-OR 0.71 sınır-NS + ayarlı-OR 0.69 (anlamlı-ama-kırılgan, ek-ayarda p=0.06'ya-sönüyor); BMI-farkı üç-katmanda-da NS
- **Dropout / kayıp veri:** dışlama-kriterli (ilaç/genetik/hastalık + non-Han + <18/>80); analiz-kayıp-bildirimi yok; seroloji-alt-grup dengesi (414 neg / 410 pos) GÜÇLÜ; ITT/per-protocol uygulanmaz (gözlemsel)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Figür YOK (5 tablo-makale); Tablo 2.1 sayısal-satırların bir kısmı metin-hükmüyle tamamlandı (obez-bel p=0.03 dahil); insülin/HOMA Tab-dışı (Methods'ta formül var, sonuç-tablosu YOK)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) Kilo-null bu-örneklemde ÜÇ koldan tutarlıdır: seroprevalans-obezite p=0.051 NS TERS-gradyan (obez %42.86 < non-obez %51.43) + üç-katmanda BMI-null (p=0.53/0.25/0.12 ★) + kilo-null (p=0.16) + bel-null (p=0.20). Driver-öngörüsünün (seropozitif-daha-ağır) gerektirdiği yön TUTMUYOR, TERSİNE dönüyor.
  - (V3) Lipid + glisemi TAM-nulldur (TG/TC/LDL/HDL/glukoz p=0.18–0.99, total-C p=0.94 + HDL p=0.99 sıfıra-en-yakın) — metabolik-geniş-panel kilo-null ile aynı-yönde sönüyor.
  - (V4) Aynı-örneklemde lojistik-paradoks kilo-null'dan AYRIŞMIYOR, onu TERSİNE-çeviriyor: yaş/cinsiyet-ayarlı OR 0.69 (p=0.03) + erkek-özgül OR 0.59 (p=0.02) + obez-seropozitif-bel-darlığı (p=0.03) + kadın-null (p=0.73) + metabolik-yük 5/5 NS. Tek-mekanizma (adipogenez→obezite) anlatısı bu-tablolarda KİLİTLENEMEZ — beklenen pozitif-ilişki YOK, korumaya-dönük iz VAR.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Ad36 korur" göstermez (ayarlı-OR ek-kovaryette p=0.06'ya sönüyor; kadın-null; kesit-tasarım yön-kuramaz — K7).
  - "Ad36 etkisizdir-kanıtı" göstermez (ELISA-tek, SNA-gold-standard YOK; diyet/aktivite/SES-kovaryeti YOK; enfeksiyon-zamanı + serokonversiyon-körlüğü; yokluk-kanıtı DEĞİLDİR).
  - "Lipid-null metabolik-nötrlük-kanıtıdır" göstermez (tek-kesit + Çin-Han-özgüllüğü + BMI≥28-kesimi; başka-etnisiteye taşınamaz).
  - "Avrupa/ABD-pozitifleri çürütüldü" DEMEK DEĞİLDİR (SNA/ELISA-farkı + yaş/cinsiyet-kompozisyon-farkı + BMI-kesim-farkı ≥28 vs ≥30; aynı-ham-OR tersliği ekolojik-uyarıdır, çürütme-değil).
  - Erkek-özgüllük "cinsiyet-mekanizması-kanıtıdır" DEMEK DEĞİLDİR (alt-grup, düzeltmesiz-çoklu-test, kadın-n küçük-obez-hücresi n=48).
- **Nedensellik etiketi (K6):** KORELE (aleyhte-null/paradoks) · **Gerekçe:** kesit-tasarım; maruziyet-manipülasyonu yok; zaman-önceliği kurulamaz; kilo-lipid-glisemi üçlü-null + lojistik-ters-yön aynı-örneklemde; driver-iddiasının gerektirdiği doz→etki zinciri (seropozitif-daha-ağır + monoton-gradyan + pozitif-OR) bu-tablolarda yok, tersi var
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (kesit; enfeksiyon-zamanı bilinmiyor) ; ayrıştırıcı veri yok — ancak seropozitif-grup-daha-gençliği (p=0.04) + erkek-baskın-obez-kompozisyonu (%70.2), obezitenin enfeksiyon-yatkınlığı/antikor-kalıcılığı kanalını dışlamaz
- **İnsana çeviri mesafesi:** doğrudan insan + aynı-etnisite (Çin-Han, Beijing 18–80y) — popülasyon-mesafe KISA; ancak evren-mesafe ORTA (tek-hastane + fizik-muayene-seçimi + BMI≥28-Çin-kesimi + ELISA-tek + diyet/aktivite/SES-yokluğu); Şili-çocuk/Hispanik-genç/Avrupa-SNA-serilerine çevrilemez (yazar-uyarılı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Tam-metinden: "Çin-Han popülasyonunda HAdV-36-obezite POZİTİF-ilişkisi bulunamadı, aksine yaş/cinsiyet-ayarında KORUYUCU-faktör izlendi (özellikle erkeklerde); meta-analizlerdeki pozitif-ilişki bu-seride GENELLENEMEZ; popülasyon/bölge/assay-farkı + tek-kesit-limiti açıkça yazıldı; nedensellik İDDİA-EDİLMEDİ."
- **Veriyle uyumlu mu:** evet (Tablo 1 p=0.051 ters-gradyan + Tablo 2.2 BMI p=0.53/Tablo 2.1 p=0.25/p=0.12 + Tablo 3 OR-0.69 p=0.03 + Tablo 4 erkek-0.59/kadın-null + Tablo 5 5/5 NS + obez-bel-paradoksu p=0.03 ile birebir) · **Fark nerede:** yok — yazar nedensellik KURMUYOR; SNA-doğrulamasızlık + diyet/egzersiz-yokluğu + tek-merkez + kesit-tasarım açıkça limit olarak yazıldı.

## AD36 / ÇAPRAZ-KESİT ELE ALIŞI (VA-175 zorunlu notu)

- Çalışmanın maruziyeti = doğal HAdV-36 serostatusu (ELISA-tek, SNA-değil); **kilo-diyet/obezite-endikasyonu yok, diyet/aktivite/SES-kovaryeti yok, titre-sürekliliği yok.**
- Çapraz-kesit-tutarsızlığı bu kayıtta ÜÇ koldan TEST-EDİLDİ/KİLİTLENDİ: (i) kilo-null (seroprevalans-ters p=0.051 + üç-katman-BMI-null p=0.53/0.25/0.12 ★ + kilo-null p=0.16 + bel-null p=0.20); (ii) lipid+glisemi-tam-null (TG/TC/LDL/HDL/glukoz p=0.18–0.99) vs lojistik-paradoks ayrışması (ayarlı-OR-0.69 p=0.03 + erkek-0.59 p=0.02 + kadın-null + ek-ayarda-sönme p=0.06) + obez-bel-darlığı (p=0.03) + metabolik-yük-5/5-null; (iii) popülasyon-tersi (Discussion-köprüsü: Çin-Han-ters/null vs ABD/Kore/Çek-pozitif-paterni — ekolojik-uyarı, çürütme-değil).
- SNA-negatif-kontrol YOK (ELISA-tek; yazar-limit) — seroloji-özgüllük iddiası bu-kayıtta TEST-EDİLEMEDİ.

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** kesit-tasarım (nedensellik kurulamaz — yazar-notlu); ELISA-tek (SNA-gold-standard YOK); tek-merkez Beijing-fizik-muayene (seçim-tavanı); diyet/egzersiz/SES/hijyen-kovaryeti YOK; enfeksiyon-zamanı + serokonversiyon/sönme bilgisi YOK.
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi yok (Tablo 2'de ~20 test; KB p=0.02/0.03 + GOT p=0.04 sınır-bölgede); ayarlı-OR ek-kovaryette p=0.06'ya sönüyor (kırılgan); cinsiyet-alt-grup (kadın-obez n=48 güç-sınırlı); non-normal-kovaryette kentil-ikamesi + backwards-eleme (model-seçim-artığı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** tam-metin Funding/Competing-interests bölümü bu-turda çekilmedi; yazar-beyanlı çıkar-çatışması bu-kayıtta doğrulanmadı (borç-değil, tavan-notu).
- **Tekrarlanabilirlik (K10):** bağımsız-tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-uyumu V5-yön-atalarında (Goossens-SNA-null + Brito-ters-gradyan + Finns-BMI-null + Voss-BMI-null — sayılar taşınmadı, peer-kayıtlarda).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3+V4 Fig-sayıları "HAdV-36 Çin-Han-adipositeyi artırır" formunu bu-örneklemde tutmaz + "seropozitif-daha-ağır + monoton-gradyan + pozitif-OR + lipid-bozukluğu" dörtlü-beklentisinin dördünü de tutmadığını gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı):
  - (i) seroprevalans %42.86 (obez) vs %51.43 (non-obez), p=0.051 null ters-gradyan (Tablo 1),
  - (ii) BMI-null üç-katmanda (p=0.53/0.25/0.12) + kilo-null (p=0.16) + bel-null (p=0.20) (Tablo 2.2/2.1),
  - (iii) lipid+glukoz-tam-null (p=0.18–0.99) (Tablo 2.2),
  - (iv) kilo-null'a-rağmen lojistik-ters-yön (ayarlı-OR 0.69 p=0.03 + erkek-0.59 p=0.02 + obez-bel-darlığı p=0.03) + metabolik-yük-5/5-null — driver-bütünlüğü-kırığı (Tablo 3/4/5 + Tablo 2.1).
  - Yukarıdaki dört satır aleyhte-veridir (bu turda lehte-null) ve doludur.
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Ad36 kilo-yapmaz/yaptırmaz" (ELISA-tek + tek-merkez + kesit + diyet/SES-yok; serokonversiyon-körlüğü; yokluk-kanıtı DEĞİLDİR); "çapraz-kesit-tutarsızlığı VA-175'te kapatıldı" (bu-örneklem Beijing-18–80y-Han + BMI≥28-Çin-kesimi + ELISA — SNA-doğrulamalı + diyet/aktivite-ayarlı + multi-merkez prospektif seroinsidans-kohorta taşınamaz); "pozitif-seriler çözüldü" (ABD/Kore/Çek/Türk-pozitifleri V5-borcu — SNA/ELISA-karşılaştırması bu-kayıtta yapılmadı); "erkek-koruması nedenseldir" (alt-grup + kesit + ek-ayarda-sönme — koruma-kliniği DEĞİLDİR)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Goossens 2011 tam-metin (SNA-%5.5 + BMI-NS + 31-PCR Tab; kapalı-erişim borcu) · Berger 2014 JCEM tam-metin (çocuk-adiposite/inflamasyon Tab; PMC4154093) · Cakmakliogullari 2014 tam-metin (Ad5/36-çocuk Tab; kapalı-borç) · Lessan 2020 Arab-tam-metin (PMC7229214 açık — obezite/diyabet Tab/Fig) · Matia-Garcia 2024 tam-metin (PMC11209432 açık — obez-genç-glukoz-paradoksu Tab/Fig)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) SNA-doğrulamalı + titre-sürekli + diyet/aktivite/SES-ayarlı + multi-merkez + tekrarlı-serolojili (seroinsidans) prospektif Çin-Han-kohortu + aynı-popülasyonda erişkin-çocuk-eklemli-seroprevalans-trendi gerekli — VA-175'in açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:%22adenovirus%2036%22%20AND%20TITLE_ABS:(null%20OR%20%22no%20association%22)%20AND%20PUB_YEAR:%5B2010%20TO%202026%5D&format=json&pageSize=25&resultType=core
# hitCount=40 (2026-11-07) · ilk-sıra 38932286 (Brito 2024, YASAK/duplikat — bu kaydın Fig-kaynağı DEĞİL)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(adenovirus-36%20OR%20Ad-36)%20AND%20TITLE_ABS:(seroprevalence)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20PUB_YEAR:%5B2010%20TO%202026%5D&format=json&pageSize=25&resultType=core
# hitCount=10 (2026-11-07) · 29907627 bu-kayıt; 40136420/30659258/30496137/24324491 YASAK; 38932214 aday-paradoks (bu-turda-açılmadı); 20010727 kapalı-TASLAK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A29907627&format=json&resultType=core
# hitCount=1 (2026-11-07) · Zhou, DOI 10.1042/BSR20180553, PMCID PMC6435506, inPMC=Y, isOpenAccess=Y, SRC:MED

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A29907627%20AND%20PUB_TYPE%3A%22Retraction%22&format=json&resultType=core
# hitCount=0 (2026-11-07) · geri-çekme YOK

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6435506/fullTextXML
# Zhou tam-metin (bu turda okundu)
# Tablo 1: n=824 (663/161); obez-%42.86 vs non-obez-%51.43 p=0.051 ters-gradyan; TC p=0.292 NS + boy/TBIL/bilirubin NS
# Tablo 2.2: BMI p=0.53 null ★ + kilo p=0.16 + bel p=0.20 + TG/TC/LDL/HDL/glukoz p=0.18-0.99 tam-null; KB-düşüklüğü p=0.02/0.03
# Tablo 2.1: non-obez-BMI p=0.25 + obez-BMI p=0.12 + obez-bel-darlığı p=0.03 paradoks
# Tablo 3: ham-OR-0.71 p=0.05 NS + ayarlı-OR-0.69 p=0.03 koruma + ek-ayarlı-0.70 p=0.06 NS
# Tablo 4: erkek-0.59 p=0.02 + kadın-0.90 p=0.73 NS
# Tablo 5: metabolik-yük 5/5 NS (p=0.21-0.97)
# Methods: BMI≥28 Çin-WS/T-428-2013 + TSZ-ELISA-duplicate + SAS-lojistik + Etik-Onam
# Discussion: Çin-Han-ters/null vs ABD/Kore/Avrupa-paterni + popülasyon/assay-uyarısı (bu-kayıt-ölçümü-değil, köprü-notu)
```

(End of file — T469 VA-175 K5, 2026-11-07)
