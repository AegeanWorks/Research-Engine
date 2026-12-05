# ÇALIŞMA KAYDI — VA195 cozum4 dağılım-tavan (registry/SES iskeleti) — TASLAK

> Kural: registry alanları + başlık/abstract tavanı yalnızca. Tam metin okunmadı → kayıt TASLAK, iddia üretmez.
> DAĞILIM-TAVANI + ÖLÇÜM-TAVANI her satıra uygulandı. K6 = N/A, K7 = açık.
> Kapsam: YALNIZCA dağıtım validasyonu + ülke/SES + TZP-DOM/Japan = %E dağılım validasyonu + ülke/SES + TZP trials registry.

---

## KÜNYE
- **Başlık:** Efficacy and safety of once-weekly tirzepatide in Japanese patients with obesity disease (SURMOUNT-J): a multicentre, randomised, double-blind, placebo-controlled phase 3 trial
- **Yazarlar / yıl / dergi:** Maeda et al. / 2025 / Lancet Diabetes & Endocrinology (abstract + registry kaydı üzerinden)
- **DOI / PMID:** PIIS2213-8587(24)00377-2 / PMID kaydı açılmadı (tavan)
- **Tam metne erişildi mi:** hayır (hayırsa: yalnızca abstract → kayıt **taslak**, iddia üretmez) → **TASLAK**
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-05 / T387 VA-195 cozum4 dağılım-tavan işçisi (TASLAK, URL+tarih ile)

## SINIFLANDIRMA
- **D kodu:** D0 (registry/dağılım iskeleti; müdahale sınıflaması yapılmadı — tavan)
- **E kodu:** E-belirsiz — **Gerekçe:** kullanılan doz = 10 mg / 15 mg QW (registry); insanda ölçülen aralık = n/a (registry + abstract tavanında %E dağılımı yok); oran = hesaplanmadı
- **İlgili katman(lar):** L-tavan (katman ataması yok — gather-only)
- **İlgili hipotez kartı/kartları:** H-yok (iskelet)
- **Rakip model bağlantısı:** yok (iskelet)

## TASARIM
- **Model sistemi:** insan popülasyonu; Japonya obezite hastalığı (obesity disease), diyabetsiz; yaş/cinsiyet dağılımı registry+abstract tavanında:
  - mITT n=225; 133 erkek (%59,1) / 92 kadın (%40,9); yaş ort 50,8 (SD 10,7) — kaynak: Lancet abstract + jRCT özeti (tam metin dışı)
  - DAĞILIM-TAVANI: cinsiyet/yaş dağılımı yalnızca abstract özetinden; alt-grup dağılım çıkarımı yok
  - ÖLÇÜM-TAVANI: boy/kilo/BMI ölçüm yöntemi registry+abstract tavanında belirtilmemiş → yöntem tavanı = bilinmiyor
- **n:** toplam 267 randomize; mITT 225 (10 mg n=73; 15 mg n=77; plasebo n=75); **grup başına** yukarıdaki gibi; **biyolojik replikat** n/a / teknik replikat n/a
- **Süre:** 72 hafta tedavi; start 2021-05-10; completion 2023-06-24 (registry)
- **Maruziyet / müdahale:** tirzepatide SC QW 10 mg veya 15 mg (2,5 mg başlangıç, 4 haftada bir titrasyon, 20 haftaya kadar) vs plasebo SC QW (registry: jRCT + ClinicalTrials.gov)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** plasebo + yaşam tarzı modifikasyonu eki (abstract ifadesi; detay tavan dışı)
- **Randomizasyon:** var (1:1:1 bilgisayar) / **Körleme:** katılımcı çift-kör, uygulayıcı çift-kör, analiz tavan (detay yok)
- **Birincil sonlanım (önceden belirlenmiş):** (1) Week 72 vücut ağırlığında % değişim ortalaması; (2) ≥%5 kilo kaybına ulaşan katılımcı oranı (efficacy estimand) — kaynak: registry Primary Outcome(s) + abstract
- **Ölçüm yöntemi:** tartı (vücut ağırlığı, her vizitte) — DXA/BIA/diyet %E yöntemi registry+abstract tavanında yok → ÖLÇÜM-TAVANI: %E/SES ölçümü yok
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?)
  - ClinicalTrials.gov NCT04844918 (SURMOUNT-J, I8F-JE-GPHZ); jRCT2031210044 (ikincil ID NCT04844918)
  - Protokol uyumu tam-metin dışı değerlendirilemedi → **tavan: kayma bilinmiyor (TASLAK)**

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): n/a
Hücre çalışması ise (§3.4): n/a
İnsan registry iskeleti kontrolü:
- [x] Registry no yakalandı (NCT04844918 + jRCT2031210044)
- [x] Ülke alanı yakalandı (yalnızca Japonya, 18 merkez)
- [ ] SES tabakası yok (registry + abstract tavanında SES alanı yok)
- [ ] %E dağılım sonlanımı yok (registry + abstract tavanında %E / makro dağılım yok)

## VERİ  ⟵ *sayılar buraya; yorum yok* — TAVAN: yalnızca registry alanları + başlık/abstract; tam-metin Fig/Tab yok

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Week 72 % kilo değişimi (registry+abstract tavanı; tam-metin dışı) | plasebo: LS-mean detayı tavan-dışı → yazılmadı | 10 mg / 15 mg: LS-mean detayı tavan-dışı → yazılmadı | — (tavan) | — (tavan) | — (tavan) | abstract cümlesi yalnızca; Fig/Tab yok |
| ≥%5 yanıt oranı (registry+abstract tavanı) | oran detayı tavan-dışı → yazılmadı | oran detayı tavan-dışı → yazılmadı | — (tavan) | — (tavan) | — (tavan) | abstract cümlesi yalnızca; Fig/Tab yok |
| %E dağılımı (yağ/karb/protein %E) | yok | yok | yok | yok | yok | registry Primary/Secondary Outcomes içinde yok |
| Ülke dağılımı | Japonya %100 (225/225 mITT; 18 merkez) | aynı | n/a | n/a | n/a | ClinicalTrials.gov Locations + Region of Enrollment |
| SES dağılımı (eğitim/gelir/meslek) | yok | yok | yok | yok | yok | registry + abstract içinde alan yok |

- **Dağılım ölçüsü:** SD / SEM / IQR / belirtilmemiş ← *(SEM ise SD'ye çevir: SD = SEM × √n)*
  - Uygulama (DAĞILIM-TAVANI): abstract'ta geçen SD/CI ibareleri tam-metin doğrulanmadan SD/SEM ayrımı yapılmadı → **belirtilmemiş (tavan)** olarak bırakıldı; çeviri yapılmadı.
- **Baz değer (baseline) ve mutlak ölçek:** (K8) → tavan: baseline kilo/BMI abstract özetinde geçiyor ancak tam-metin Fig/Tab olmadan mutlak ölçek kaydı açılmadı.
- **Doz–yanıt (K4):** kaç doz seviyesi 2 (10/15 mg + plasebo); monotonik mi tavan-dışı (değerlendirilmedi); eğrinin şekli tavan-dışı
- **Zaman seyri:** 72. hafta birincil; ara zaman noktaları tavan-dışı
- **Etki büyüklüğü (standardize):** hesaplanmadı (tavan)
- **Dropout / kayıp veri:** registry özetinde tamamlanma sayıları var (60/73; 65/77; 67/75) ancak ITT/per-protocol ayrımı tam-metin dışı → **tavan: % yazılmadı, nasıl ele alındığı bilinmiyor**
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı — tavan)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** (tavan) Yalnızca şunu gösterir: TZP-Japan faz-3 kaydı tek-ülke (Japonya), 18 merkez, n=267/225, birincil sonlanımlar kilo-% ve ≥%5 yanıt; registry alanlarında %E dağılımı ve SES tabakası yoktur.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** %E dağılım validasyonu göstermez; ülke-içi SES gradyanı göstermez; TZP-DOM %E mekanizması göstermez; doz-%E yanıtı göstermez.
- **Nedensellik etiketi (K6):** N/A · **Gerekçe:** iskelet kayıt; tam-metin nedensellik değerlendirmesi yapılmadı (dağılım/registry tavanı).
- **Ters nedensellik kontrolü (K7):** uygulanabilir mi açık / ayrıştırıcı veri yok · **Gerekçe:** K7 açık bırakıldı; registry+abstract tavanında ters-nedensellik verisi aranmadı.
- **İnsana çeviri mesafesi:** değerlendirilemedi (tavan; gather-only).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** abstract cümleleri tam-metin dışı alıntılanmadı (tavan). Yalnızca başlık düzeyinde: Japon obezite hastalığında tirzepatide etkililik/güvenlilik (SURMOUNT-J).
- **Veriyle uyumlu mu:** değerlendirilemedi (TASLAK) · **Fark nerede:** tam metin + supplement okunmadan uyum hükmü yok.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (tavan) GCP uyum sorunu olan 1 merkezin dışlanması (42 katılımcı; 267→225) registry/jRCT özetinde geçiyor; etkisi tam-metin dışı değerlendirilemedi.
- **İstatistik sorunları:** (tavan) çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — tam-metin dışı değerlendirilmedi; DAĞILIM-TAVANI gereği dağılım belirsizliği korunuyor.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** sponsor Eli Lilly and Company / Eli Lilly Japan K.K. (registry Lead sponsor) — veri dışı not.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı bilinmiyor (tavan); SURMOUNT-1 Japon alt-grup analizi (n=102, 2026) ayrı kayıt gerektirir, buraya veri taşınmadı.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (iskelet; iddia-defteri satırı açılmadı — kural: ledger'a dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (iskelet)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tavan-dışı okuma yapılmadı; yalnızca URL+tarih):
  - SURMOUNT-1 Japon alt-grup analizi (Obesity 2026-01-30, DOI 10.1002/oby.70131) — ayrı kayıt gerekir
  - SURMOUNT-J alt-grup analizi (PMC12803658, 2025-11-25) — ayrı kayıt gerekir
  - MHLW R5 Kokumin Kenko Eiyo Chosa + e-Stat Tablo 4 (yağ enerji oranı dağılımı, ülke referansı) — ayrı kayıt gerekir
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı açılmadı — kural): %E dağılımı + SES tabakası TZP-Japan registry/abstract tavanında yok.

---

## REGISTRY ISKELETİ (tavan-içi alanlar yalnızca)

### R1. ClinicalTrials.gov NCT04844918 — erişim 2026-11-05 (sayfa son güncelleme 2024-07-16 görüldü)
- URL: https://clinicaltrials.gov/study/NCT04844918
- Official title: Efficacy and Safety of Once-Weekly Tirzepatide in Participants With Obesity Disease: A Randomized, Double-Blind, Placebo-Controlled Trial (SURMOUNT-J)
- Acronym: SURMOUNT-J; Protocol: I8F-JE-GPHZ; Phase 3; Status: COMPLETED
- Start: 2021-05-10; Primary completion / Completion: 2023-06-24; Sponsor: Eli Lilly and Company
- Eligibility (registry): ≥20 yaş, BMI ≥27 (<35 + ≥2 komorbidite) veya ≥35 (≥1 komorbidite); komorbidite: IGT/hiperlipidemi/NAFLD; diyabet dışlama
- Locations: 18 merkez, 1 ülke (Japonya); Örnekler: Kohnodai Hospital Ichikawa; Saiseikai Matsuyama; Takai Kamakura; OCROM/ToCROM; Tokyo-Eki; Yamagata Tokushukai; AMC Nishiumeda
- DAĞILIM-TAVANI: ülke dağılımı %100 Japonya (mITT Japan 73/77/75); merkez-içi dağılım tavan-dışı
- ÖLÇÜM-TAVANI: ölçüm yöntemi (tartı/DXA/BIA/diyet) registry Outcomes içinde yöntem detayı yok
- SES: registry alanında SES yok → **validasyon bulunamadı (registry tavanı)**
- %E: registry Primary/Secondary Outcomes içinde %E/makro dağılım yok → **validasyon bulunamadı (registry tavanı)**

### R2. jRCT2031210044 (JRCT) — erişim 2026-11-05
- URL: https://jrct.mhlw.go.jp/en-latest-detail/jRCT2031210044
- Scientific/Public title: (SURMOUNT-J) (I8F-JE-GPHZ); Secondary ID: NCT04844918
- Target n=261; Actual enrolment 267; Countries of Recruitment (Except Japan): none
- Primary Outcomes: (1) Percentage of Participants Who Achieve >=5% Body Weight Reduction; (2) Percent Change in Body Weight
- DAĞILIM-TAVANI: baseline yaş/cinsiyet özet SD'leri jRCT özetinde geçiyor ancak Fig/Tab doğrulanmadan VERİ tablosuna taşınmadı
- ÖLÇÜM-TAVANI: diyet alımı/%E yöntemi yok
- SES: alan yok → **bulunamadı**

### R3. Başlık/abstract tavanı — Lancet SURMOUNT-J (2025-02-28 görüldü)
- URL: https://www.thelancet.com/journals/landia/article/PIIS2213-8587(24)00377-2/fulltext
- Abstract tavanı: Japon erişkin obezite hastalığı, BMI ≥27 (+≥2) veya ≥35 (+≥1), diyabetsiz; 1:1:1 (10 mg / 15 mg / plasebo); coprimary: mean % change + ≥5% oranı, Week 72, efficacy estimand; mITT 225
- DAĞILIM-TAVANI: abstract'taki %/CI cümleleri VERİ tablosuna sayı olarak taşınmadı (Fig/Tab tavanı)
- ÖLÇÜM-TAVANI: %E/SES ölçümü abstract'ta yok → **bulunamadı**
- Tam metin okunmadı → TASLAK korundu

### R4. Ülke %E referansı (trial-dışı, ülke tavanı) — MHLW R5 + e-Stat Tablo 4 — erişim 2026-11-05
- URL (MHLW): https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/kenkou/eiyou/r5-houkoku_00001.html
- URL (e-Stat files): https://www.e-stat.go.jp/stat-search/files?cycle=7&layout=datalist&page=1&tclass1=000001228532&toukei=00450171&tstat=000001041744
- İçerik tavanı: Tablo 4 "脂肪エネルギー比率の区分ごとの人数の割合" (fat-energy-ratio category person-share) başlığı görüldü; hücre değerleri açılmadı/taşınmadı (tavan: başlık düzeyi)
- Kullanım tavanı: Yalnızca ülke-düzeyi %E dağılım referansının VARLIĞI not edildi; trial %E validasyonu olarak SAYILMADI
- SES: e-Stat başlık düzeyinde SES kırılımı doğrulanmadı → **bulunamadı (tavan)**

---

## TAVAN ÖZETİ (her satıra uygulandı)
- **DAĞILIM-TAVANI:** VERİ tablosundaki her satırda dağılım ölçüsü "belirtilmemiş (tavan)" bırakıldı; SD/SEM dönüşümü yapılmadı; alt-grup/merge dağılım çıkarımı yok; ülke dağılımı yalnızca registry "Japan %100" cümlesine indirgendi.
- **ÖLÇÜM-TAVANI:** VERİ tablosundaki her satırda ölçüm yöntemi "bilinmiyor / registry+abstract tavanında yok" bırakıldı; tartı dışı (DXA/BIA/diyet hatırlama/DLW) atfı yok; %E ve SES ölçümü "yok" olarak işaretlendi, yöntem uydurulmadı.
- **K6 N/A + K7 açık:** Nedensellik hükmü yok; ters-nedensellik ayrıştırıcısı aranmadı, açık bırakıldı.
- **Ceiling kapsamı:** Registry alanları + başlık/abstract; Fig/Tab/Supplement/Protokol PDF/SAP PDF okunmadı (URL'leri bilinse bile açılmadı).
- **TASLAK gerekçesi:** Tam metne erişilmedi + supplement okunmadı + VERİ sayılarla doldurulmadı (K1) → TASLAK; URL+ tarihlerle doğrulanabilir iskelet.
