# ÇALIŞMA KAYDI — VA-170 cozum5 eklemli-PFAS-serum-trendi (tarama kaydı, gather-only)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md`
> Kural: figür+supplement only; abstract asla veri değildir → bu kayıt **TASLAK** (tam Fig açılmadı), iddia üretmez.
> R1-TAVANI + D4/E3-TAVANI: abstract-hüküm YASAK. Ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı.

---

## KÜNYE
- **Başlık:** VA-170 cozum5 — eklemli-PFAS-serum-trendi avı (PFAS serum-trendi + yeni-nesil)
- **Yazarlar / yıl / dergi:** tarama kaydı; tek-çalışma değil — 2026-11-06 / T399
- **DOI / PMID:** yok (tarama kaydı; aday PMID'ler VERİ'de)
- **Tam metne erişildi mi:** hayır (Europe PMC REST `resultType=lite` + `core`-özet düzeyi; Fig/Tab açılmadı) → kayıt **TASLAK**, iddia üretmez
- **Supplement okundu mu:** hayır (Botelho `hasSuppl=Y` + Pan `hasSuppl=Y` REST-meta iz olarak alındı, içerik açılmadı) → **TASLAK + K12f**
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T399-literatür-avı (VA-170 cozum5)

## SINIFLANDIRMA
- **D kodu:** D4 (tarama/güncelleme kaydı; birincil veri üretmez; Fig-doğrulanmamış alıntı tavanı)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = ___ (yok; serum-GM alıntısı) ; insanda ölçülen aralık = ___ (Fig-açılmadan doldurulamaz) ; oran = ___ kat (hesaplanmadı) → K8 karşılanamadı, tavan korunur
- **İlgili katman(lar):** L2 (maruziyet-trendi / serum biyomonitoring)
- **İlgili hipotez kartı/kartları:** H12 (VA-170 PFAS ekseni; kart-bağı omurga kilidiyle — bu turda yeni kart-bağı YOK)
- **Rakip model bağlantısı:** yok (maruziyet-trend kaydı; model testi değil)

## TASARIM
- **Model sistemi:** Literatür taraması; Europe PMC REST + web-tamamlayıcı (PubMed/Europe PMC açık-kayıt yoklaması); NHANES-tipi serum PFAS zaman-serisi + aynı-popülasyonda PFAS×adipozite eklemli-analiz arandı.
- **n:** Tarama n = 297 başlık/özet evreni (atanmış dize); ilk-pencere taraması 25 başlık/meta; Fig/Tab düzeyine inen serum-trend omurgası = 3 alıntı (A1, A2, A3 — önceki Fig-kayıtlarından taşınan sayılar, bu turda yeniden Fig-açılmadı → TASLAK-alıntı).
- **Süre / dönem:** Aday dönemler 1999–2000 → 2017–2018 / 2017–Mart 2020 (A1/A2); Taucare ABD-kolu 2003–2018 + Avustralya 2002–2021 (A3).
- **Maruziyet / müdahale:** yok (gözlemsel tarama; legacy-PFAS + yeni-nesil ikame ayrımı Fig-dışı yapılamaz → İKAME-TAVANI).
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok.
- **Randomizasyon:** uygulanamaz · **Körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** (1) Botelho-tipi Fig-trend (PFOA/PFOS düşüş-% + dönem + n) + (2) EKLEMLİ-analiz (aynı-popülasyonda PFAS×adipozite joint-model) var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/meta taraması + adaylarda PMID `EXT_ID` doğrulama + retraction (`PUB_TYPE:"Retraction"`) yoklaması; Fig/Tab dörtlüsü (matriks+yöntem+dönem+n) KONTROLÜ BU TURDA YAPILMADI → TASLAK.
- **Kayıt (registry) no ve protokol uyumu:** VA-170 cozum5; T254 omurgası YENİDEN OKUNMADI (zincir onlara varırsa mevcut iddia-no'ya bağlanır; bu turda yeni iddia yazılmadı).
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan trendlerin yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu.

### Tasarım kontrol listesi
- Hayvan/hücre listesi uygulanamaz (arama kaydı).

## ARAMA KAYDI (dosyada; tekrar-üretilebilir)
- **Atanmış sorgu (verbatim, tek sorgu):**
  `TITLE_ABS:(PFAS OR PFOA OR PFOS) AND TITLE_ABS:(trend OR NHANES OR "serum concentrations") AND TITLE_ABS:(1999 OR 2014 OR 2018)`
- **REST URL (lite, ilk-25 ekran):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(PFAS%20OR%20PFOA%20OR%20PFOS)%20AND%20TITLE_ABS:(trend%20OR%20NHANES%20OR%20%22serum%20concentrations%22)%20AND%20TITLE_ABS:(1999%20OR%202014%20OR%202018)&format=json&pageSize=25&resultType=lite`
- **hitCount:** **297** (2026-11-06, Europe PMC v6.9, `resultType=lite`, `pageSize=1` yoklamasıyla aynı gün doğrulandı; `pageSize=25` çağrısında da `hitCount=297`)
- **İlk-pencere:** 25 başlık/meta (`cursorMark=*`; 297 > 25 → pencere evreni KAPSAMAZ, ilk-25 ekranı)
- **Web-tamamlayıcı:** Europe PMC açık-kayıt yoklaması (Botelho `inEPMC=Y/inPMC=Y/PMC12082571/hasSuppl=Y`; Taucare `inEPMC=N/inPMC=N`; Pan `inEPMC=Y/inPMC=Y/PMC11125848`; Lin 2021 `inEPMC=Y/inPMC=Y/PMC8490287`) + `PUB_TYPE:"Retraction"` yoklaması (Pan → `hitCount=0`, geri-çekme yok). Web-arama (haricî motor) bu turda hız-sınırlı (429) döndü → web-kanıtı REST-açık-kayıt yoklamasıyla sınırlı kaldı, dosyada işaretlendi.
- **EXT_ID doğrulamaları (2026-11-06, `resultType=lite`):**
  - `EXT_ID:39848516` (Botelho 2025) → `hitCount=1`, `inEPMC=Y`, `inPMC=Y`, `hasSuppl=Y`, `citedByCount=91`
  - `EXT_ID:39155039` (Taucare 2024) → `hitCount=1`, `inEPMC=N`, `inPMC=N`, `citedByCount=16`
  - `EXT_ID:38787093` (Pan 2024) → ilk-25 içinde VAR (`PMC11125848`, `hasSuppl=Y`, `citedByCount=18`); `EXT_ID:38787093 AND PUB_TYPE:"Retraction"` → `hitCount=0`
  - `EXT_ID:34333293` (Lin 2021, DPP+NHANES overweight/obese temporal-trend) → `hitCount=1`, `inEPMC=Y`, `inPMC=Y`, `hasSuppl=Y`, `citedByCount=53`

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Atanmış dize (yukarıda) | **297 isabet (hitCount=297)** | Europe PMC REST, 2026-11-06, v6.9, `resultType=lite` |
| İlk-pencere taraması | 25 başlık/meta (evreni kapsamaz) | aynı gün, `resultList.result[0:24]` |
| Fig/Tab düzeyine inen serum-trend omurgası (alıntı, bu turda Fig-açılmadı) | **3** | aşağıda (A1, A2, A3 — TASLAK-alıntı) |
| Aynı-popülasyonda PFAS×adipozite joint-model (aynı Fig/Tab/model) | **0 doğrulanmış (TASLAK aday 1)** | ayrı-satır, eklemli≠ayrı kuralı — joint-count=0 |

### İlk-25 ekran (başlık/meta; Fig-hükmü YOK, TASLAK)
- Sınıf etiketleri: `TREND-OMURGA` = Fig-omurgası alıntısı (A1/A2 bu pencerede); `TREND-AYRI` = temporal-trend/serum-konsantrasyon var, adipozite-joint Fig YOK; `PFAS-AYRI` = PFAS×sonlanım (kesit/karışım/meslek), trend-eğrisiyle birleştirme YOK; `JOINT-ADAY` = başlıkta trend + overweight/obesity birlikte (Fig-doğrulamasız TASLAK aday); `İLGİSİZ` = sorgu-gürültüsü.
- 01 | PMID:42939884 (2026, OA) — serum-PFAS × bilirubin/albumin, NHANES 2011–2018 adolesan/genç-erişkin — `PFAS-AYRI` (kesit; trend Fig YOK)
- 02 | PMID:42250090 (2026) — PFAS × düşük-boy/kilo, 2013–2014 NHANES çocuk — `PFAS-AYRI` (kesit; trend YOK)
- 03 | PMID:42496316 (2026, OA) — metal+PFAS × diyabet — `PFAS-AYRI` (trend YOK)
- 04 | PMID:42685546 (2026) — PFAS × arteriyel-sertlik, NHANES 2011–2018 — `PFAS-AYRI` (trend YOK)
- 05 | PPR:PPR1252069 (2026 preprint) — MIREC çocuk serum-PFAS temporal-trend — `TREND-AYRI` (Kanada-çocuk; adipozite-joint Fig YOK)
- 06 | PMID:42432104 (2026) — Great-Lakes balık-tüketici PFAS biyomonitoring (Botelho ortak-yazarlı) — `TREND-AYRI` (maruziyet-profili; adipozite-joint YOK)
- 07 | PMID:42116293 (2026, OA) — PFAS × hipertansiyon, NHANES 2005–2014 — `PFAS-AYRI` (kesit; trend YOK)
- 08 | PMID:41453585 (2025) — çocuk-duyarlılık NHANES yaş-tabakalı + PFOS fare-modeli — `PFAS-AYRI` (yaş-tabaka trend-eğrisi DEĞİL; joint Fig YOK)
- 09 | PMID:42679735 (2026) — Fransız E3N iki-kuşak PFAS × endokrin-metabolik — `PFAS-AYRI` (trend YOK)
- 10 | PMID:42852034 (2026) — prenatal-PFAS lipidomik × SGA, Atlanta 2014–2020 — `PFAS-AYRI` (trend YOK)
- 11 | PMID:42370611 (2026, OA) — meslek × serum-PFAS, NHANES 2013–2014 — `PFAS-AYRI` (tek-cycle kesit; trend YOK)
- 12 | PMID:41967749 (2026) — PFAS × insidan metabolik-sendrom, SWAN — `PFAS-AYRI` (prospektif asosiasyon; trend YOK)
- 13 | PMID:42675678 (2026, OA) — PFAS × astım, NHANES — `PFAS-AYRI` (kesit; trend YOK)
- 14 | PMC:PMC13648087 (= PMID:42852332, 2026 mektup) — veteran serum-PFAS, NHANES 2003–2018 — `TREND-AYRI` (tek-cümle serum-karşılaştırması; adipozite-joint YOK)
- 15 | PMID:41780409 (2026, OA) — NJ içme-suyu PFAS düzenleme-etkisi — `İLGİSİZ` (çevresel-matris; serum-trend YOK)
- 16 | PMID:41765665 (2026) — PFAS × üreme-ömrü (Çince) — `PFAS-AYRI` (trend YOK)
- 17 | PMID:40293335 (2025) — endüstri/meslek × serum-PFAS, NHANES 2005–2014 — `PFAS-AYRI` (kesit; trend YOK)
- 18 | PMID:38787093 (2024, OA) — **Pan: NHANES 1999–2018 PFOA/PFOS temporal-trend (± komorbidite-altgrup), n=13.887** — `TREND-OMURGA` (A2; Fig-açılmadı → TASLAK-alıntı)
- 19 | PMID:41421189 (2025) — gebelik PFHxS/PFOS × GWG, Healthy Start n=539 — `PFAS-AYRI` (GWG-sonlanımı; seküler-trend YOK)
- 20 | AGR:IND608784659 (= PMID:39848516, 2025) — **Botelho: NHANES 1999–Mart 2020 dört legacy-PFAS serum serisi** — `TREND-OMURGA` (A1; Fig-açılmadı → TASLAK-alıntı)
- 21 | MED:42852332 (2026 mektup-kaydı) — No.14'ün MED-kaydı — `TREND-AYRI` (çift-kayıt; ayrı sayılmaz)
- 22 | PMID:39995619 (2025, OA) — PFAS × gut, NHANES 2007–2018 karışım — `PFAS-AYRI` (kesit; trend YOK)
- 23 | PMID:40907864 (2025) — PFOA/PFOS × karaciğer-hasar, DFTJ + NHANES 2003–2018 — `PFAS-AYRI` (kesit/AOP; trend YOK)
- 24 | PMID:40806648 (2025, OA) — PFAS-karışım × RA, NHANES 2005–2018 — `PFAS-AYRI` (kesit; trend YOK)
- 25 | PMID:41005075 (2025) — PFAS × glukoz/lipid + kafein-modifikasyon, NHANES 2007–2018 — `PFAS-AYRI` (kesit; trend YOK)
- Özet: `TREND-OMURGA`=2/25 (No.18,20); `JOINT-ADAY`=0/25 bu pencerede (Lin 2021 No.34333293 bu pencereye GİRMEDİ — omurga-alıntısı olarak ayrı-satırda tutuldu); `TREND-AYRI`=4/25 (No.05,06,14/21); `PFAS-AYRI`=18/25; `İLGİSİZ`=1/25 (No.15)

**A1 — Botelho-tipi omurga-trend (CDC NHANES referansı) [TASLAK-alıntı + K12f]:**
- **Künye:** Botelho JC ve ark., Environ Res. 2025 Apr;270:120916. **PMID 39848516**, PMCID PMC12082571, DOI 10.1016/j.envres.2025.120916.
- **Doğrulama:** Europe PMC REST `EXT_ID:39848516` → `hitCount=1`, `inEPMC=Y`, `inPMC=Y`, `hasSuppl=Y`, `citedByCount=91`; kayıt statüsü `ppublish`; geri-çekme yoklaması bu turda Pan için yapıldı (0) — Botelho için retraction-izi REST-lite'ta görülmedi.
- **Tasarım/n/dönem (alıntı):** NHANES ≥12 yaş, dokuz cycle 1999–2000 → 2017–Mart 2020; legacy PFAS (PFHxS/PFOS/PFOA/PFNA) serum GM serisi; Table 1 + Fig. S1.
- **K8 (mutlak + baz + dönem) [TASLAK-alıntı + K12f — bu turda Fig-açılmadı, sayılar önceki Fig-kaydından taşınmıştır]:** GM düşüş 1999–2000 → 2017–Mart 2020: **PFOS %87, PFOA %74, PFHxS %52**; PFNA 1999–2000 → 2009–2010 **%130 artış**, ardından 2009–2010 → 2017–Mart 2020 **%63 düşüş**, net 1999–2000 → 2017–Mart 2020 **%16 düşüş**. 2017–Mart 2020'de 12–19 yaş grubunun >%96'sında legacy PFAS ölçülebilir düzeyde. **Aralık: %16–87.**
- **Erişim:** REST özet + açık-kayıt meta erişildi; tam Fig sayıları bu turda AÇILMADI → doğrudan iddia üretmez, alıntıdır.

**A2 — Komorbidite-altgrup trendi (Pan-tipi) [TASLAK-alıntı + K12f]:**
- **Künye:** Pan J ve ark., Toxics. 2024;12(5):314. **PMID 38787093**, PMCID PMC11125848, DOI 10.3390/toxics12050314.
- **Doğrulama:** Bu pencerenin 18. kaydı; `hasSuppl=Y`, `citedByCount=18`; `PUB_TYPE:Retraction` sorgusu → `hitCount=0` (geri-çekme yok).
- **Tasarım/n/dönem (alıntı):** NHANES 1999–2000 → 2017–2018 (dokuz cycle), ≥20 yaş, **n=13.887**; cinsiyet-yaş standardize GM; joinpoint log-lineer regresyon, AAPC + %95 GA; Fig. 1/Fig. 2 + Table 3 + Table S2/S3. **[TASLAK + K12f: bu turda tam-HTML/Fig açılmadı; sayılar önceki Fig-kaydından taşınmıştır]**
- **K8 (mutlak + baz + dönem) [TASLAK-alıntı + K12f]:** Tüm katılımcılarda standardize GM **PFOA 4,5 → 1,4 ng/mL** (AAPC −6,7; %95 GA −9,0/−4,3); **PFOS AAPC −8,8** (%95 GA −10,8/−6,7). Altgrup 1999–2000 → 2017–2018 düşüşleri: PFOA diyabet %68,3 (4,1→1,3), CKD %73,2 (4,1→1,1), hiperlipidemi %69,6 (4,6→1,4), CVD %76,0 (5,0→1,2), kanser %77,8 (5,4→1,2); PFOS diyabet %83,4 (27,1→4,5), CKD %87,1 (26,4→3,4), hiperlipidemi %82,9 (28,6→4,9), CVD %85,6 (29,9→4,3), kanser %84,6 (29,2→4,5). Erkek/sigara-içen/KBH-hiperlipidemi-KVH-kanser gruplarında düzey daha yüksek; PFOA'da diyabet+KBH, PFOS'ta diyabet ve KBH-olmayan grupta daha hızlı düşüş (pairwise).

**A3 — İki-kıta trendi (Taucare-tipi) [TASLAK-alıntı + K12f]:**
- **Künye:** Taucare G ve ark., Environ Res. 2024;262(Pt 1):119777. **PMID 39155039**, DOI 10.1016/j.envres.2024.119777.
- **Doğrulama:** Europe PMC REST `EXT_ID:39155039` → `hitCount=1`, `inEPMC=N`, `inPMC=N`, `citedByCount=16`; bu turda retraction-yoklaması yapılmadı (lite-kayıtta retraction bayrağı yok).
- **Tasarım/n/dönem (alıntı — T254 §2.3 omurga-alıntısı, bu turda Fig-açılmadı):** ABD NHANES 2003–2018 + Avustralya insan-biyomonitoring 2002–2021; PFOS/PFOA/PFHxS **anlamlı azaldı**; PFNA 2009–10'a kadar **arttı**, sonra **azaldı** (Botelho-PFNA-tepesiyle yön-tutarlı).
- **K8:** Bu turda mutlak GM/AAPC Fig-açılmadı → sayı TABLOYA GİRMEZ (K1); yön-alıntısı yukarıdaki cümleyle sınırlıdır.

**EKLEMLİ-satır (ayrı tutulur):**
- Aynı-popülasyonda PFAS×adipozite joint-model (aynı kohortta serum-trend + adipozite sonlanımını birlikte modelleyen analiz): **bu 25'lik pencerede doğrulanmış 0; A1 ve A2'nin yan-yana-konması eklemli sayılmaz.**
- **TASLAK-aday (sayılmadı):** Lin 2021 PMID 34333293 (DPP + NHANES, overweight/obez erişkinlerde PFAS temporal-trend; `inEPMC=Y/inPMC=Y/hasSuppl=Y/citedByCount=53`) — başlıkta trend + overweight/obesity VAR, ancak yıl-tabakalı PFAS-trend × adipozite-joint Fig/supplementi bu turda GÖRÜLMEDİ → EKLEMLİ sayılmaz (bu pencereye de girmedi; omurga-adayı olarak tutuldu).

**ALEYHTE-VERİ (ters-yön / ikame / kesit-pozitif — Fig-açılmadı, TASLAK-iz; K1 gereği VERİ-tablosuna sayı girmez):**
- (i) **Ekolojik-ters-yön (omurga-alıntısı, hükümsüz):** Zhang 2026 (PMID 41927053, T254 §2.3 alıntısı): ABD erişkin obezitesi 1970'ler-sonu ~%15 → 2017–2018'de %42,4 (2021–2023'te %40,3) — serum legacy-PFAS düşerken obezite ARTTI (ekolojik korelasyon DEĞİL kanıt; ters-nedensellik/karıştırıcı açık).
- (ii) **Kesitsel-pozitifler (trend DEĞİL, zararsızlık okuması YASAK):** Bu pencerenin No.22 (PFAS-karışım × gut, NHANES 2007–2018, n=8.494), No.24 (PFAS-karışım × RA, NHANES 2005–2018, n=8.743), No.23 (PFOA/PFOS × karaciğer-enzim/fibroz, DFTJ + NHANES 2003–2018), No.25 (PFAS × HOMA/TyG/LDL, NHANES 2007–2018, n=3.468) — tamamı kesit/karışım; trend-eğrisiyle birleştirme YOK.
- (iii) **İkame-tavanı (legacy-düşüş ≠ toplam-yük-düşüşü):** Botelho A1'de PFHpS ~%78 saptanabilir + 9CLPF %8 saptanabilir (özet-düzeyi alıntı); GenX/HFPO-DA NHANES rutin-panelde yok/geç-girdi (va170-genx kaydı bağlamı) → yeni-nesil serum-trendi + GenX×BMI kohortu bu taramada GÖSTERİLMEDİ.
- (iv) **Komorbidite-ters-yönü:** Pan A2'de komorbiditesi olanlarda düzey daha yüksek + altgrup-hız farkları (pairwise) — hastalık→PFAS (böbrek-atılım, ilaç, sağkalım) ters-yönünü dışlamaz; yazarlar asosiasyon analizi yapmadıklarını belirtir (alıntı).

- **Dağılım ölçüsü:** belirtilmedi (Fig-açılmadı; AAPC %95 GA'ları alıntıdır, SEM/SD çevrimi yapılmadı) ← *(SEM ise SD'ye çevir kuralı bu turda işletilemedi)*
- **Baz değer (baseline) ve mutlak ölçek (K8):** A1/A2 mutlakları yukarıda TASLAK-alıntı olarak verildi; A3 mutlakları YOK (K8 karşılanamadı → D4/E3 tavanı).
- **Doz–yanıt (K4):** yok (kaç doz seviyesi ___ ; monotonik mi ___ — Fig-açılmadan doldurulamaz)
- **Zaman seyri:** etki günü/saati YOK (yıllık NHANES-cycle serisi; Fig-açılmadı)
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok (tarama kaydı; NHANES ağırlıklandırma Fig-açılmadan denetlenemedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A1 Table 1 + Fig. S1, A2 Fig. 1/2 + Table 3/S2/S3, A3 Fig/Tab, Lin 2021 Fig/Tab + supplement — tamamı BORÇ (bu turda açılmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Atanmış dize 2026-11-06'da **297** dönüyor (v6.9, `resultType=lite`); ilk-25'te iki omurga-trend başlık/meta-düzeyinde YER ALIYOR (A1 Botelho 1999–Mart 2020; A2 Pan 1999–2018, n=13.887). Düşüş yönü iki bağımsız NHANES analizinde tutarlı GÖRÜNÜYOR (alıntı-düzeyi; Fig-doğrulanmadı). Taucare A3 iki-kıta yön-tutarlılığı ekliyor (alıntı-düzeyi).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (1) 297 isabeti trend-kanıtı DEĞİLDİR (çoğunluk kesit/karışım/meslek/çevresel-matris; ilk-25'te `PFAS-AYRI`=18/25); (2) A1+A2+A3'ün yan-yana-konması eklemli-analiz DEĞİLDİR; (3) legacy-düşüş (%16–87) toplam-PFAS-yükü düşüşü DEĞİLDİR (PFHpS/9CLPF + GenX-panel-dışılık → İKAME-TAVANI); (4) serum-düşüşü adipozite-etkisi demek DEĞİLDİR (joint-model YOK).
- **Nedensellik etiketi (K6):** Trend için `tanımlayıcı-seri` (alıntı); adipozite etkisi için `hüküm yok` (joint-analiz yokluğunda K6 işletilemez).
- **Ters nedensellik kontrolü (K7):** Trend kaydında uygulanamaz; komorbidite-altgrup farkları (A2) hastalık→PFAS (böbrek-atılım, ilaç, sağkalım) ters-yönünü dışlamaz — ayrıştırıcı Fig YOK.
- **İnsana çeviri mesafesi:** NHANES tekrarlı-kesitsel; tek serum ölçümü uzun-dönem düşük-doz maruziyeti yaklaştırmasıdır; A2 yazarları mesleki/konut-suyu etkisini dışlar (alıntı).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** OKUNMADI (kural: abstract asla veri/iddia kaynağı değildir; bu kayda alınmadı).
- **A1/A2/A3 yazar-cümleleri (önceki kayıtlardan taşınan alıntı, bu turda yeniden okunmadı):** A1: dört legacy PFAS GM'si %16–87 düştü; 2017–Mart 2020'de gençlerde saptanabilirlik sürüyor; NHANES verisi önceliklendirme/izleme için yararlıdır. A2: 1999–2000 → 2017–2018'de PFOA/PFOS düştü; komorbiditesi olanlarda düzey daha yüksek, düşüş-hızı altgruba göre değişiyor; çevresel kimyasalların kronik-hastalık başlangıcındaki rolü vurgulanır (asosiasyon analizi değildir). A3: ABD/Avustralya'da PFOS/PFOA/PFHxS azaldı; PFNA önce arttı sonra azaldı.
- **Veriyle uyumlu mu:** değerlendirilemez (Fig-açılmadı) · **Fark nerede:** Fig/supplement borcu (K12f).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** (1) `TITLE_ABS` başlık+özet arar; tam-metinde geçen serileri kaçırır ve 297 isabetin çoğunluğu kesit-gürültüsüdür — tek-sorgu kuralı gereği ek sorgu açılmadı; (2) Fig/supplement doğrulaması YOK → **TASLAK + K12f** (A1/A2 sayıları önceki Fig-kaydından taşınan alıntıdır, bu turda yeniden çıkarılmadı); (3) ilk-25 pencere evreni kapsamaz (297 > 25) → yokluk-hükmü YOK (Lin-aday pencere-dışı örnektir); (4) web-kanıtı REST-açık-kayıt yoklamasıyla sınırlı (haricî web-arama 429 → tamamlayıcı Fig-açılamadı).
- **İstatistik sorunlar:** `hitCount=297` sorgu-anlık izdir, gün-içi değişebilir; AAPC'ler yaş-cinsiyet standardize GM'e dayanır, karmaşık-örneklem düzeltmesi Fig-açılmadan denetlenemedi; joint-oran 0/25 (pencere-içi) + pencere-dışı TASLAK-aday 1.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** taranmadı (tek arama kaydı).
- **Tekrarlanabilirlik (K10):** Sorgu-dizesi + REST URL + `hitCount=297` + tarih (2026-11-06) + PMID `EXT_ID` doğrulamaları (399? hayır — 39848516 ✓ / 39155039 ✓ / 38787093 ✓ + retraction-0 / 34333293 ✓) verildi; Europe PMC REST ile tekrarlanabilir. Bağımsız tekrar yok.
- **Omurga kilidi:** T254 yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (TASLAK tarama; trend alıntısı iddia üretmez; VA-170 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 39848516 (Botelho 2025, Table 1/Fig. S1 tam GM serisi + PFHpS/9CLPF profili); PMID 38787093 (Pan 2024, Fig. 1/2 + Table 3/S2/S3 tam sayılar, K12f kalkınca doğrula); PMID 39155039 (Taucare 2024, Fig/Tab tam GM/AAPC + Avustralya-ABD karşılaştırma); PMID 34333293 (Lin 2021, DPP+NHANES overweight/obez temporal-trend Fig/Tab + supplement — eklemli-adaylık Fig-kontrolü).
- **Açtığı veri açığı:** VA-170 falsifikatörüne not: serum-trendi VAR-alıntısı (makas: PFOA ~%70–78, PFOS ~%83–87, dönem ~1999–2018/2020; PFNA-tepesi 2009–10); aynı-popülasyonda PFAS×adipozite **eklemli-analiz YOK** (ayrı-satır; bu sorguda doğrulanmış 0/25 + pencere-dışı TASLAK-aday 1). T254 omurgasına dokunulmadı.

---
*Teamsel not: ledger/Z/sentez/iddia-defteri/INDEX/chunk/peer/trap'a dokunulmadı (toplama-only). Omurga va170 kayıtları yeniden okunmadı; yalnızca bu yeni dosya yazıldı. Abstract-hüküm verilmedi (D4/E3 tavanı).*
