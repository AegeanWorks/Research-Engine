# VA-165 K5 — MATERNAL-KİLO-NULL-KARŞITI + GEBELİK-KİLO-ALIMI-AYRIMI (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T410 VA-165 K5):** Tek görev — maternal-kilo-null-karşıtı + gebelik-kilo-alımı-ayrımı Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Tablo 1–2 + Fig 1–2 atıflarından (PMC11420072 fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Doğrudan maternal-kilo Fig-kanıtı bu turda Maslin 2024'tür (açık erişim, interpregnancy-BMI-değişimi + 2.-gebelik-GWG + kardeş-obezite + LGA aynı-Tablo-2'de). Bu turun en güçlü Fig-düzeyli null + GWG-ayrıştırma kanıtı Tablo 2 full-sample üç-kategori null + GWG-aşırı zayıf-pozitif + kardeş-baskın merdivendir. Kilo-deltası ham-kg DEĞİLDİR — BMI-kategori + aOR-merdivenidir; sınır V5'te kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Tablo 1/2 + Fig 1 + Results-metin; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T410 VA-165 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2009–2026
- **S_K5a (maternal-kilo-null avı):** `TITLE_ABS:(interpregnancy) AND TITLE_ABS:(offspring OR obesity)` → **hitCount 107** (2026-11-06, `resultType=core`, `pageSize=5`; ilk-sıra: Maslin 2024 PMID 38872055 / PMCID PMC11420072 — bu kaydın Fig-kaynağı)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(interpregnancy)%20AND%20TITLE_ABS:(offspring%20OR%20obesity)&format=json&pageSize=5&resultType=core`
- **S_K5b (gebelik-kilo-alımı / GDM-ayrımı avı):** `TITLE_ABS:("gestational diabetes" OR GDM) AND TITLE_ABS:(offspring OR childhood) AND TITLE_ABS:(Mendelian OR sibling OR paternal)` → **hitCount 106** (2026-11-06, `resultType=core`, `pageSize=5`; 2. sıra: Nguyen 2026 PMID 42116159 / PMCID PMC13330051 — GDM-MR-null yöntem-atası, sayı TAŞINMADI)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(%22gestational%20diabetes%22%20OR%20GDM)%20AND%20TITLE_ABS:(offspring%20OR%20childhood)%20AND%20TITLE_ABS:(Mendelian%20OR%20sibling%20OR%20paternal)&format=json&pageSize=5&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:38872055 → 1 (Maslin 2024, `inPMC=Y`, `isOpenAccess=Y`, `hasSuppl=Y`) · EXT_ID:42116159 → 1 (Nguyen 2026, `inPMC=Y`, `isOpenAccess=Y`) · EXT_ID:42335027 → 1 (Bond 2026, `inPMC=Y`, `isOpenAccess=Y`)
- **Tam-metin erişimi:** `PMC11420072/fullTextXML` OKUNDU (bu tur, Tablo 1–2 + Fig 1 + Results-metin §; sayıların tamamı buradan) · `PMC13330051/fullTextXML` + `PMC13289933/fullTextXML` bu turda yeniden-OKUNMADI (Nguyen/Bond Fig-borcu değil — V5-köprüde yalnızca yöntem-atası olarak anıldı, sayı taşınmadı)
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Interpregnancy maternal weight change is not associated with offspring weight and obesity at age 2 years
- **Yazarlar / yıl / dergi:** Maslin K, Ameye L, Vancoppenolle D, Rochtus A, Van Uytsel H, Shawe J, Devlieger R, Bogaerts A / 2024 / International Journal of Obesity 48(10):1402–1413
- **DOI / PMID:** 10.1038/s41366-024-01554-y / 38872055 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC11420072, `isOpenAccess=Y`, `hasSuppl=Y`, `hasData=Y`)
- **Tam metne erişildi mi:** evet (PMC11420072 fullTextXML; Results + Tablo 1–2 + Fig 1 okundu; Fig 2 BMI-geçiş atfı metinden; sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** hayır (Europe PMC: `hasSuppl=Y`; Supplementary file 1 tek-değişkenli ham-OR açılmadı — yalnızca ana-metin + Tablo 2 atıflarıyla alındı; ham-merdiven bu kayıtta kapalı)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T410 VA-165 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D3 (insan, rutin-kayıt-linkage kohort + anne-içi interpregnancy-karşılaştırması, sibling-adjacent ardışık-gebelik + çok-değişkenli lojistik; Flandre SPE + Opgroeien linkage)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = interpregnancy-BMI-değişimi kategorik (<−1 kayıp / −1–0.99 stabil ref / 1–2.99 orta-artış / ≥3 belirgin-artış, kg/m²) ; insanda ölçülen aralık = aynı (Flandre 2009–2018 ilk-iki-canlı-doğum, prekonsepsiyon öz-bildirim + doğumhane ölçümü) ; oran ≈ 1 kat (gözlemsel)
- **İlgili katman(lar):** L1 (organizma-düzeyi fenotip: 2y-aşırı-kilo/obezite, IOTF-BMI-z + ≥eşik birleşik) + L9 (gelişimsel pencere: gebelik-1-prekonsepsiyon → gebelik-2-prekonsepsiyon → 2y)
- **İlgili hipotez kartı/kartları:** VA-165 (maternal-kilo zaman-kapısı; kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** M-DEV (test edilen: gebelikler-arası maternal-kilo-artışı → yavru-adiposite programlaması) + M-OBS (yöntem: kardeş-obezite + LGA + SES-karıştırma kontrolü)

## TASARIM

- **Model sistemi:** insan popülasyonu; Flandre rutin-linkage (SPE-perinatal + Opgroeien/Kind-en-Gezin çocuk-verisi); 2009–2018 ilk + ikinci-canlı-doğumlar; ikinci-çocukta %51+ erkek (Tablo 1)
- **n:** toplam 33.172 anne (ilk-iki-doğum); interpregnancy-değişim: kayıp <−1 = 4.849 (%14,6), stabil −1–0.99 = 17.478 (%52,7), orta-artış 1–2.99 = 8.024 (%24,1), belirgin-artış ≥3 = 2.821 (%8,5) ; 2y-sonlanım: sağlıklı %91,6 (30.383), zayıf %0,6 (210), aşırı-kilo %7,0 (2.312), obez %0,8 (267) ; **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet gebelik-1-prekonsepsiyon → gebelik-2-prekonsepsiyon (interpregnancy-aralık: <1y / 1–1,9 ref / 2–2,9 / ≥3y) → sonlanım ikinci-çocuk 2y
- **Maruziyet / müdahale:** interpregnancy-BMI-değişimi (prekonsepsiyon-kilo öz-bildirim + doğumhane-ölçümü; BMI = kg/boy²); referans stabil (−1–0.99); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** stabil-BMI grubu = AÇIK referans (tüm-modellerde ref) + maternal-BMI-kategori tabakalaması (sağlıklı 22.441 / aşırı-kilo 6.576 / obez 2.675); diyet kontrolü yok
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (rutin-ölçümler)
- **Birincil sonlanım (önceden belirlenmiş):** ikinci-çocuk 2y-aşırı-kilo/obezite-birleşik (IOTF-BMI-z eşiği; lojistik-regresyon; Methods'ta tanımlı)
- **Ölçüm yöntemi:** çocuk boy-kilo (Opgroeien-rutin) → BMI → IOTF-z + ≥eşik birleşik-sonlanım
- **Kayıt (registry) no ve protokol uyumu:** (K9) gözlemsel-linkage; ön-kayıt yok; logit-model (stabil-ref) tüm-örneklem + maternal-BMI-tabakalı; kovaryatlar: maternal-yaş/köken, interpregnancy-aralık, 2.-gebelik-GWG-kategorisi, 2.-çocuk-doğum-ağırlık-kategorisi, yoksulluk, emzirme

### Tasarım kontrol listesi

Hayvan çalışması değil; hücre çalışması değil. (İnsan linkage-kohort + anne-içi karşılaştırma — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Tablo/Fig/Results-metin; abstracttan sayı YOK*

**Kademe tanımı (bu kayıt):** ham = Supplementary file 1 tek-değişkenli (bu kayıtta kapalı) + Tablo 1 tanımsal-dağılımlar; kademe-3 = çok-değişkenli lojistik (Tablo 2, tüm-kovaryat + tabakalı). Paternal-negatif-kontrol YOK (maternal-köken + kardeş-ikamesi var).

### V1. Tanımlayıcılar + baz-ölçek (Tablo 1 + Results-metin + Fig 1 — Fig-düzeyi)

| Sonlanım | Sayı (ort ± dağılım / %) | Kaynak |
|---|---|---|
| Analitik kohort (Fig 1 akış-sonu) | 33.172 anne (ilk-iki-doğum, 2009–2018) | Results-metin + Fig 1 |
| Interpregnancy-değişim dağılımı | kayıp 4.849 (%14,6) / stabil 17.478 (%52,7) / orta-artış 8.024 (%24,1) / belirgin-artış 2.821 (%8,5) | Tablo 1 + Results-metin |
| 2y-sonlanım dağılımı | sağlıklı 30.383 (%91,6) / zayıf 210 (%0,6) / aşırı-kilo 2.312 (%7,0) / obez 267 (%0,8) | Tablo 1 + Results-metin |
| Baz birleşik-prevalans | 2.579/33.172 = %7,8 (aşırı-kilo + obez) | Tablo 1'den türetim |
| Maternal-BMI-tabaka n'leri | sağlıklı 22.441 / aşırı-kilo 6.576 / obez 2.675 (toplam 31.692; zayıf-kategori tabakalama-dışı) | Tablo 2 başlığı |

### V2. Maternal-kilo-null — interpregnancy-değişim → 2y (Tablo 2 — Fig-düzeyi; **en-güçlü-null ★**)

| Karşılaştırma (stabil ref) | aOR (kademe-3, full-sample) | %95 CI | Kaynak |
|---|---|---|---|
| Kayıp <−1 kg/m² | 1,11 | 0,98–1,25 (null) | Tablo 2 |
| ★ **Orta-artış 1–2,99 kg/m²** | **1,01** | **0,91–1,12 (null, en-dar)** | **Tablo 2** |
| Belirgin-artış ≥3 kg/m² | 1,13 | 0,98–1,31 (null) | Tablo 2 |
| Belirgin-artış, sağlıklı-BMI-annede | 1,18 | 0,96–1,45 (null) | Tablo 2 |
| Belirgin-artış, aşırı-kilo-annede | 0,96 | 0,73–1,26 (null) | Tablo 2 |
| Belirgin-artış, obez-annede | 1,16 | 0,80–1,69 (null) | Tablo 2 |

### V3. Gebelik-kilo-alımı-ayrımı — 2.-gebelik-GWG aynı-modelde (Tablo 2 — Fig-düzeyi)

| Karşılaştırma (adequate ref) | aOR (kademe-3) | %95 CI | Kaynak |
|---|---|---|---|
| Inadequate GWG | 0,92 | 0,83–1,03 (null) | Tablo 2 |
| Adequate GWG | Ref | — | Tablo 2 |
| Excessive GWG | 1,15 | 1,04–1,28 (zayıf-pozitif, p=0,005) | Tablo 2 + Results-metin |
| Excessive GWG, sağlıklı-BMI-tabakası | 1,16 | 1,01–1,32 | Tablo 2 |
| Excessive GWG, aşırı-kilo-tabakası | 1,19 | 0,98–1,44 (null) | Tablo 2 |
| Excessive GWG, obez-tabakası | 1,06 | 0,80–1,41 (null) | Tablo 2 |

### V4. Aile-kümelenme ayrıştırması — kardeş + LGA + maternal-BMI aynı-modelde (Tablo 2 — Fig-düzeyi)

| Test | aOR (kademe-3) | %95 CI | Kaynak |
|---|---|---|---|
| Birinci-çocuk obez → ikinci-çocuk (kardeş-sağlıklı ref) | 7,20 | 5,49–9,45 | Tablo 2 |
| Birinci-çocuk aşırı-kilo → ikinci-çocuk | 3,89 | 3,46–4,37 | Tablo 2 |
| Kardeş-obez etkisi, sağlıklı-BMI-annede | 9,50 | 6,51–13,88 | Tablo 2 |
| LGA → 2y (AGA ref) | 2,13 | 1,92–2,37 | Tablo 2 |
| Maternal-obezite (gebelik-1-başı, sağlıklı ref) | 1,33 | 1,16–1,53 | Tablo 2 |
| Maternal-aşırı-kilo (gebelik-1-başı) | 1,19 | 1,07–1,32 | Tablo 2 |
| Maternal-zayıf | 0,60 | 0,45–0,79 | Tablo 2 |
| Interpregnancy-aralık <1y (1–1,9y ref) | 1,17 | 1,05–1,30 | Tablo 2 |
| Afrika-köken (Avrupa ref) | 1,90 | 1,59–2,26 | Tablo 2 |

### V5. Fig-borcu (tam-metinsiz / bu-turda-yeniden-okunmadı — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Bond 2026 (PMID 42335027 / PMC13289933): ebeveyn-BMI → 8y-BMI paternal-simetri + MCoTS genetik-pay sayıları BU kayda TAŞINMADI (açık-erişim ama bu turun Fig-kaynağı Maslin; Bond yöntem-atası olarak anıldı).
- Nguyen 2026 (PMID 42116159 / PMC13330051): GDM → 8–10y-BMI MR-null sayıları BU kayda TAŞINMADI (açık-erişim ama bu turun Fig-kaynağı Maslin; S_K5b 2. isabeti).
- Richmond 2017 (PMID 28118352 / PMC5261553): 32-SNP MR-IV + pooled-null sayıları BU kayda TAŞINMADI (peer-kayıt va165-k5b-2017-richmond-mr-null; yeniden-okuma-yok).
- Lawlor 2008 (PMID 18336062 / PMC2265763): FTO-IV offspring-ayarlı-null sayıları BU kayda TAŞINMADI (peer-kayıt va165-k5b-2008-lawlor-fto-paternal; yeniden-okuma-yok).
- Davey Smith 2007 paternal-simetri + Fleten 2012 kardeş-sönüm + Richmond 2017 MR-taslakları: tam-metinsiz TASLAK peer-kayıtlar (sayı ALINMADI).

- **Dağılım ölçüsü:** aOR %95 CI (çok-değişkenli lojistik, stabil/adequate/AGA/sağlıklı-ref) + n/N prevalanslar (Tablo 1) ← *SEM değil; çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 2y-birleşik-prevalans %7,8; LGA-etkisi +3,3-puan ham-fark üzerinden aOR 2,13'e oturur (metin); kardeş-obez 7,20 en-büyük-mutlak-sinyal; interpregnancy-null üç-kategoride de baz-oranın ±1 puan bandında hareketsizdir
- **Doz–yanıt (K4):** 4-seviye kategorik interpregnancy-merdiveni kademe-3'te monoton DEĞİL (1,11 → 1,0 → 1,01 → 1,13, tüm-CI 1'i kapsar); tabakalarda da DÜZ; GWG-merdiveni inadequate-null → adequate-ref → excessive-zayıf-pozitif (0,92 → 1,0 → 1,15) — interpregnancy-DÜZ iken GWG-eğrisi hafif-yükselir (ayrım)
- **Zaman seyri:** tek-sonlanım (2y); interpregnancy-pencere + <1y-aralık-ayrı-etkisi (1,17); Fig 2 BMI-kategori-geçişleri (sağlıklı-annede %11,6 üst-kategoriye-kayma, metin-atfı)
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar OR/CI verdi; ham-farkın havuz-SD ile d'si uydurulmadı); relatif-büyüklük merdiveni: kardeş-obez 7,20 ≫ LGA 2,13 > maternal-obez 1,33 > GWG-aşırı 1,15 > interpregnancy 1,01–1,13-null
- **Dropout / kayıp veri:** ilk-iki-doğumu-olmayanlar + 2y-ölçümü-olmayanlar analitik-dışı (Fig 1 akışı); maternal-eğitim modele-alınmadı (kovaryat-notu); veri-lisanslı (kamuya-kapalı), tekrar kısıtlı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 eleme-kademeleri (sayı Results-metin); Fig 2 BMI-kategori-geçiş barları (sağlıklı-annede %11,6 üst-kategoriye-kayma, sayısal tablo ana-metin alıntısı); Suppl-1 ham-OR merdiveni bu kayıtta kapalı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2+V3) Aynı-annede gebelikler-arası BMI-değişimi 2y-obezitede kademe-3'te tamamen-nulldur (üç-kategori + üç-BMI-tabakası, tüm-CI 1'i kapsar; en-dar null 1,01 [0,91–1,12]); buna-karşılık AYNI-modelde 2.-gebelik-aşırı-GWG zayıf-pozitiftir (1,15 [1,04–1,28]). Ayrım nettir: interpregnancy-DÜZ iken gebelik-içi-GWG hafif-yükselir — iki maruziyet aynı-kilo-sinyali DEĞİLDİR.
  - (V4) Sinyal anne-içi-değişimde DEĞİL, aile-içi-kümelenmededir: birinci-çocuk-obezitesi 7,20 [5,49–9,45] + LGA 2,13 [1,92–2,37] + maternal-obezite 1,33 [1,16–1,53] aynı-modelde bağımsız-anlamlı. GWG-aşırı-pozitifi (1,15) kardeş-obezin yanında ~50-kat-küçük odds-ölçeğindedir (6,20 puanlık aşırı-risk vs 0,15 puanlık GWG-katkısı mertebesi).
  - (V1) Maruziyet E1-köprüsü kuruludur (oran ≈1; klinik BMI-aralığı) — doz-bilinmiyor borcu bu-kayıt-içi kapanır (bu-kayıt-içi; geç-çocukluk-BMI'ya taşınamaz).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - "Interpregnancy-kilo-kontrolü 2y-obeziteyi etkilemez-kanıtlandı" göstermez — sonlanım 2y-erken (yazar-limiti: %7,8 prevalans, geç-çocuklukta etki-belirebilir); öz-bildirim-prekonsepsiyon-kilo + GDM-belirsizliği + emzirme-ölçüm-kabası artık-karıştırma bırakır.
  - "GWG-aşırı 1,15 nedenseldir" göstermez — kesitsel-kovaryat-ayarlı OR'dur; LGA-aracılığı + doğum-ağırlığı-yolu ayrışmadı; tabakalarda sağlıklı-dışı nulldur (0,98–1,44 / 0,80–1,41).
  - "Maternal-BMI etkisizdir" göstermez — maternal-obezite 1,33 [1,16–1,53] aynı-modelde anlamlıdır; null olan ANNE-İÇİ-DEĞİŞİM'dir (seviye-değil).
  - Kardeş-obez 7,20 "kardeş obeziteye-neden-olur" DEMEK DEĞİLDİR (paylaşılan-genetik + ev-çevresi + LGA-yolu taşıyıcısıdır — Bond-MCoTS yönüyle okunur, sayı taşınmadı).
- **Nedensellik etiketi (K6):** KORELE → ANNE-İÇİ-NULL · **Gerekçe:** interpregnancy-merdiveni kademe-3'te DÜZ-null iken kardeş-obez + LGA + maternal-obez aynı-modelde anlamlı → gözlenen-topham-ilişki paylaşılan-ailesel (genetik + ev-çevresi + LGA-yolu) karıştırıcıya indirgenir; GWG-aşırı-pozitifi küçük ve tabaka-kırılgandır
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet sonlanımdan-önce; ayrıştırıcı veri yok; <1y-aralık-etkisi ayrı-yol)
- **İnsana çeviri mesafesi:** doğrudan insan; evren Flandre-rutin (2009–18) → ölçüm-kalitesi-rutin-bağımlı; 2y-sonlanımı geç-obeziteye genellenemez (yazar-limiti)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** [Abstract KULLANILMADI.] Discussion tam-metinden: "Multivaryat-analizde interpregnancy-BMI-değişiminin ikinci-çocuk-aşırı-kilo/obezitesiyle bağımsız-ilişkisine dair istatistiksel-kanıt YOK (hipotezin-aksine); en-güçlü-bağımsız-faktörler kardeş-obezitesi + LGA; aile-müdahaleleri + LGA-risk-yönetimi önerilir; interpregnancy-pencere yine-de kritik-fırsat-penceresi."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar null + pozitifleri aynı-Tablo-2'de raporluyor; 2y-erken-sonlanım + önceki-literatürle-farkı açıkça tartışıyor

## GEÇİCİ NOTLAR (taslak işlik; hüküm değildir)

- GWG-ayrımı bu kayıtta TEST-EDİLDİ: interpregnancy-DÜZ-null (1,01–1,13) + GWG-aşırı-zayıf-pozitif (1,15) + kardeş-baskın (7,20) + LGA (2,13) dörtlüsü aynı-Tablo-2'dedir — VA-165'in ihtiyaç-duyduğu tabakalama + ayarlı-model + aile-kontrol üçlüsünün çalışan-örneğidir.
- Paternal negatif-kontrol YOK (bu-kayıt); karşılığı Bond-MCoTS + Lawlor-FTO + Richmond-MR üçlüsündedir (sayı taşınmadı, V5-borcu).
- GDM-ayrımı bu-kayıtta TEST-EDİLEMEDİ (GDM-tanısı modelde-belirsiz); karşılığı Nguyen-MR-null + Dieguez-GRS-ayrışımıdır (sayı taşınmadı, V5-borcu).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** prekonsepsiyon-kilo öz-bildirim; GDM-tanısı/şiddeti modelde-belirsiz; 2y-erken-sonlanım (geç-etki kaçabilir); emzirme-kaba-kategori; veri-lisanslı-tekrar-kısıtlı
- **İstatistik sorunları:** Suppl-1 ham-OR merdiveni kapalı (ham→kademe-3 sönüm-eğrisi bu kayıtta tanımsal-oranlarla); birleşik-sonlanım (aşırı-kilo + obez) şiddet-gradyanı gizler; çoklu-tabaka karşılaştırması düzeltmesiz
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** KM ERASMUS; LA/HVU Novo-Nordisk-Pharma hibe (Ref 2023/12, yazar-beyanlı)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıtta aranmadı (K5-tek-kayıt kuralı); yön-uyumu V5 yöntem-atalarında (Bond paternal-simetri + Nguyen GDM-MR-null + Richmond pooled-MR-null + Lawlor FTO-ayarlı-null — sayılar taşınmadı, peer-kayıtlarda)

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Gebelikler-arası maternal-kilo-artışı 2y-obeziteyi nedensel-artırır; kilo-kontrolü 2y-obeziteyi düşürür" iddiası — (i) kademe-3 üç-kategori null (1,11 [0,98–1,25] + 1,01 [0,91–1,12] + 1,13 [0,98–1,31], Tablo 2), (ii) üç-BMI-tabakasında da null (1,10–1,18 / 0,87–1,04 / 0,96–1,16), (iii) aynı-modelde kardeş-obez 7,20 [5,49–9,45] + LGA 2,13 [1,92–2,37] baskın + GWG-aşırı bile yalnızca 1,15 [1,04–1,28] — anne-içi-değişim sinyali aile-kümelenmesinin yanında sönüktür. [K5-adversarial: bu "zayıflatma", maternal-driver-değil hükmü için LEHTE aleyhte-veridir — alan boş bırakılmadı.]
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "Maternal-BMI etkisizdir" (maternal-obez 1,33 aynı-modelde anlamlı; null olan SEVİYE-değil DEĞİŞİM'dir); "GWG kontrolü 2y-obeziteyi çözer" (GWG-aşırı 1,15 küçük + tabaka-kırılgan + LGA-aracılığı ayrışmadı); "interpregnancy-etki geç-çocuklukta da yoktur" (sonlanım 2y-erken; 4–8y tekrarı gerekir); "aile-karışması kapatıldı" (paternal-kontrol + genetik-ayrışım bu-kayıtta YOK — Bond/Nguyen/Richmond/Lawlor'a taşınamaz)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metin erişilirse) Ziauddeen 2022 Int-J-Obes (güney-İngiltere interpregnancy-kohortu, yazar-ref 22) · Cnattingius "kısır-döngü" LGA-serisi (yazar-ref 36) · Bond 2026 MoBa-MCoTS tam-metin (PMCID PMC13289933, paternal-simetri + %79/%94 genetik-pay Fig-karşılaştırması) · Nguyen 2026 MR tam-metin (PMCID PMC13330051, GDM→BMI Fig 3 karşılaştırması)
- **Açtığı veri açığı:** Suppl-1 ham-OR + geç-çocukluk (4–8y) interpregnancy-tekrarı + paternal-BMI'lı + GDM-ayarlı üçlü-kohort gerekli — VA-165'in açık-borcu sürer

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(interpregnancy)%20AND%20TITLE_ABS:(offspring%20OR%20obesity)&format=json&pageSize=5&resultType=core
# hitCount=107 (2026-11-06) · ilk-sıra 38872055 (Maslin 2024, bu kaydın Fig-kaynağı)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(%22gestational%20diabetes%22%20OR%20GDM)%20AND%20TITLE_ABS:(offspring%20OR%20childhood)%20AND%20TITLE_ABS:(Mendelian%20OR%20sibling%20OR%20paternal)&format=json&pageSize=5&resultType=core
# hitCount=106 (2026-11-06) · 2. sıra 42116159 (Nguyen 2026, yöntem-atası, sayı TAŞINMADI)

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID%3A38872055&format=json&resultType=core
# hitCount=1 (2026-11-06) · Maslin, DOI 10.1038/s41366-024-01554-y, PMCID PMC11420072, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11420072/fullTextXML
# Maslin tam-metin (bu turda okundu)
# Tablo 1: n=33.172; stabil 17.478 (%52,7) / orta 8.024 (%24,1) / belirgin 2.821 (%8,5) / kayıp 4.849 (%14,6); 2y sağlıklı %91,6 / aşırı-kilo %7,0 / obez %0,8
# Tablo 2: kayıp 1.11 (0.98-1.25) / orta 1.01 (0.91-1.12) / belirgin 1.13 (0.98-1.31); GWG-aşırı 1.15 (1.04-1.28); kardeş-obez 7.20 (5.49-9.45); kardeş-aşırı 3.89 (3.46-4.37); LGA 2.13 (1.92-2.37); maternal-obez 1.33 (1.16-1.53)
# Fig 1: eleme-akışı (569.914 → 33.172); Fig 2: BMI-kategori-geçişleri
```

(End of file — T410 VA-165 K5, 2026-11-06)
