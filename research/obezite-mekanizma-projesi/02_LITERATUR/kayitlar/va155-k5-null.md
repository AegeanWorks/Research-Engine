# VA-155 K5 — PNN-SÜLFASYON-NULL-KARŞITI + RESEPTÖR-BAĞLANTISIZLIK (adversarial, Figür-düzeyi)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Brifing (T442 VA-155 K5):** Tek görev — PNN-sülfasyon-null-karşıtı (homolog-doku-null + reseptör-bağlantısızlık) Figür düzeyinde tara, kayıt yaz.
> **Kural:** abstract yasak — aşağıdaki VERİ'de abstract cümlesi/sayısı YOKTUR; tüm sayılar tam-metin Results + Fig-caption'lardan (fullTextXML). ledger/Z/sentez YOK — bu kayıt iddia-defterine satır yazmaz, sentez üretmez. chunk/INDEX/peer/trap dokunulmadı — çıktı yalnızca bu dosyadır.
> **Dürüstlük notu:** Bu kayıt adversarial-null kaydıdır; en güçlü Fig-düzeyli homolog-null + reseptör-bağlantısızlık kanıtı Huang 2023'tür (açık erişim, Chst11-cKO + CA2-spesifik Cre + disakkarit-MS + WFA + p-CREB/davranış). Kuczynski 2024 homolog-doku komparatörüdür (ARC-etki vs VMH-null + POMC-null + DMH-BBB-null). Sülfasyon-kodu iddiasını çürüten değil, genellenebilirliğini ve reseptör-özgüllüğünü sınırlayan Fig-sayılarıdır; sınır V3/V4'te kilitlidir.
> **Kural K1:** Aşağıdaki "VERİ" bölümü Fig/Tab sayılarıyla doldurulmadan kayıt tamamlanmış sayılmaz — dolduruldu (Fig 4B/4D/4F/5B-E/5G-I/6A-E + Supp S13 + Kuczynski Fig 3/4 + Supp 7/8/12; abstracttan sayı alınmadı).

---

## ARAMA KÜNYESİ (T442 VA-155 K5, 2026-11-06)

- **Kapsam:** Europe PMC REST (`resultType=core`) + PMC tam-metin XML, 2023–2024
- **S_K5a (homolog-doku-null avı):** `TITLE_ABS:(chondroitin sulfate OR perineuronal net) AND TITLE_ABS:(CA1 OR CA2 OR CA3 OR VMH OR DMH) AND TITLE_ABS:(null OR unchanged OR specific)` → homolog-subregion/nukleus karşılaştırması veren Fig'ler (bu kaydın Fig-kaynağı: Huang Fig 4B CA1/CA3-NS + Kuczynski Fig 4e VMH-NS)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(chondroitin%20sulfate%20OR%20perineuronal%20net)%20AND%20TITLE_ABS:(CA1%20OR%20CA2%20OR%20CA3%20OR%20VMH%20OR%20DMH)&format=json&pageSize=25&resultType=core`
- **S_K5b (reseptör-bağlantısızlık avı):** `TITLE_ABS:(Chst11 OR "chondroitin 4-O-sulfation") AND TITLE_ABS:(PTPR OR PTPsigma OR NgR OR TrkB OR CREB) AND TITLE_ABS:(rescue OR ChABC OR interaction)` → reseptör-kod özgüllüğünü test eden Fig'ler (bu kaydın Fig-kaynağı: Huang Fig 4D interaksiyon-null + Fig 6/Supp S13 anksiyete-davranış ayrışması + Supp Fig 7 HA/NCAN/PCAN/TNR-değişmezliği)
  - Tekrar-üretim: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(Chst11%20OR%20%22chondroitin%204-O-sulfation%22)&format=json&pageSize=25&resultType=core`
- **S_K5-D (künye-doğrulamalar, bu turda çekildi):** EXT_ID:37279269 → 1 (Huang 2023, `inPMC=Y`, `isOpenAccess=Y`, PMCID PMC10268298) · EXT_ID:39112471 → 1 (Kuczynski 2024, `inPMC=Y`, `isOpenAccess=Y`, PMCID PMC11306556)
- **Tam-metin erişimi:** `PMC10268298/fullTextXML` OKUNDU (bu tur; Fig 4/5/6 caption + Results §s4–s6; sayıların tamamı buradan) · `PMC11306556/fullTextXML` OKUNDU (bu tur; Fig 2/3/4 caption + Supp 7/8/12 metni; homolog-komparatör sayıları buradan) · Geri-çekilme: `EXT_ID:37279269 AND RETRACTED` → 0 hit · `EXT_ID:39112471 AND RETRACTED` → 0 hit
- **Defter/kart/tura/INDEX/chunk/peer/trap/sentez/ledger/Z'ye yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE

- **Başlık:** Chondroitin 4-O-sulfation regulates hippocampal perineuronal nets and social memory.
- **Yazarlar / yıl / dergi:** Huang H, Joffrin AM, Zhao Y, Miller GM, Zhang GC, Oka Y, Hsieh-Wilson LC / 2023 / Proc Natl Acad Sci USA 120(24):e2301312120
- **DOI / PMID:** 10.1073/pnas.2301312120 / 37279269 (Europe PMC ile doğrulandı, 2026-11-06; PMCID PMC10268298, `isOpenAccess=Y`, `hasPDF=Y`, `hasSuppl=Y`)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin XML; Fig 4/5/6 + Results §s4–s6 okundu; Tablo-yok, Fig-düzeyi kanıt)
- **Supplement okundu mu:** evet (Fig S6/S8/S11/S12/S13 atıfları Fig-caption üzerinden; sayı taşınan Supp S13 anksiyete-NS kolu caption + Results-metin düzeyinde)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T442 VA-155 K5 adversarial

## SINIFLANDIRMA

- **D kodu:** D-hayvan genetik-sülfasyon + bölge-spesifik viral-KO + ChABC-kurtarma + disakkarit-MS + WFA + sinaps/p-CREB/davranış (beyin-spesifik Chst11-cKO + CA2-spesifik AAV-Cre + ChABC/Pen + CS-A/CS-E/CS-C polisakkarit)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = ChABC bilateral CA2 + CS polisakkarit 20 µg/mL 24 saat (Fig 4F); insanda ölçülen aralık = yok (mekanistik hayvan); oran = hesaplanamaz (doz-yanıt yok, tek-doz kurtarma)
- **İlgili katman(lar):** L1/L2 (hipokampal matriks/PNN-sülfasyon kodu; hipotalamik-C4S katmanı BOŞ — bu kaydın null-hükmüdür)
- **İlgili hipotez kartı/kartları:** H31 (AgRP C4S coğrafyası; VA-155 altoturumu — kart/ledger yeniden okunmadı, bağ kurulmadı)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı; PTPRσ/LAR/NgR/TrkB reseptör-köprüsü Fig'de manipüle edilmedi — bu kaydın reseptör-bağlantısızlık hükmüdür)

## TASARIM

- **Model sistemi:** fare; beyin-spesifik Chst11-cKO (CS-4-O-sülfasyon kaybı) + Chst11-loxP/loxP'de CA2-spesifik AAV5-CaMKIIα-mCherry-Cre vs mCherry-Con + bilateral CA2 ChABC vs penisilinaz (Pen) + kültürde CS-A/CS-E/CS-C (20 µg/mL, 24 saat); davranış: 2-triyal sosyal-bellek + OFT/EPM/LDB anksiyete
- **n:** disakkarit korteks P0/P7/P14/P28/P60 havuzu; Fig 4B p-CREB n=6 çift (Ctrl vs cKO); Fig 4D n=10,9,9,9 dilim (3 fare/koşul: Ctrl-Pen, Ctrl-ChABC, cKO-Pen, cKO-ChABC); Fig 4F n=100–150 nöron/koşul; Fig 5B n=9 / 5C n=11 / 5E n=10 / 5F n=10 (Pen/ChABC sosyal-bellek); Fig 5G n=12/10, 5H n=10/11, 5I n=10/11 (anksiyete); Fig 6A n=10 dilim/4 çift, 6B n=12 dilim/4 çift, 6C-E n=10 Con/9 Cre; **biyolojik replikat** fare-çifti/dilim-hiyerarşisi (yukarıda) / teknik replikat belirtilmemiş
- **Süre:** gelişimsel KO + erişkin CA2-viral delesyon (3 hafta ekspresyon) + ChABC-sonrası 2 hafta WFA/p-CREB + 2-triyal sosyal-bellek (30 dk ayrım) + OFT/EPM/LDB
- **Maruziyet / müdahale:** Chst11 delesyonu (4-O-kaybı) ± CA2-ChABC (PNN-budama) ± CS-A/CS-E (4-O) vs CS-C (6-O) polisakkarit
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Ctrl vs cKO; Con-AAV vs Cre-AAV; Pen vs ChABC; CS-C (6-O) negatif-polisakkarit-kontrolü
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (WFA/p-CREB kantitasyon körlemesi metinde yok)
- **Birincil sonlanım (önceden belirlenmiş):** CS-A/CS-E disakkarit (pmol/mg) + WFA+-PNN-yoğunluğu (CA2) + p-CREB floresan + E/I sinaps + 2-triyal sosyal-bellek + anksiyete (OFT/EPM/LDB). **Hipotalamus/ARC/AgRP/gıda-ağırlık YOK.**
- **Ölçüm yöntemi:** tandem-MS disakkarit + WFA+-nöron-sayımı + p-CREB-IF + spine-morfometri + 2-triyal sosyal-bellek + OFT/EPM/LDB
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt bilgisi yok; sonlanım-kayması değerlendirilemedi

### Tasarım kontrol listesi

Hayvan çalışması ise (§3.3):
- [x] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — diyet-manipülasyonu yok (genetik + viral + enzim), chow-karıştırıcısı yok
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz (obezite-diyeti yok)
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş — belirtilmemiş
- [x] Işık döngüsü / besleme zamanı belirtilmiş — kısmen (davranış-testleri; besleme-zamanı yok)
- [ ] Barındırma (tekli/çoklu) belirtilmiş — belirtilmemiş
- [ ] Her iki cinsiyet — cinsiyet-kırılımı Fig-caption'da yok

Hücre çalışması ise (§3.4): kültür-kolu var (Fig 4E-F hipokampal kültür + CS-polisakkarit) ancak besiyeri glukozu/insülin/serum/O2/albümin/pasaj bu kayda taşınmadı (Fig-borcu; hüküm in-vivo Fig'lere dayanır).

## VERİ  ⟵ *sayılar buraya; yorum yok — tamamı fullTextXML Fig-caption/Results-metin; abstracttan sayı YOK*

### V1. Sülfasyon-kodu doğrulaması (Fig-düzeyi; bu kaydın analit-köprüsü)

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Korteks CS-A/CS-E disakkarit (pmol/mg kuru-korteks, P0/P7/P14/P28/P60) | Ctrl baz (Fig 1, pmol/mg) | Chst11-cKO'da CS-A ve CS-E-motif kaybı | — (mutlak pmol/mg Fig-panelinde; bu kayıt yön-hükmü caption-düzeyinde) | — | Fig-caption düzeyi (disakkarit-MS) | Huang Fig 1 (fullTextXML) |
| CA2 WFA+-PNN-yoğunluğu (Con'a-normalize) | Con-baz | CA2-spesifik Cre'de artış | — | — | ****p<0.0001, n=10 dilim/4 çift, Student t | Huang Fig 6A |
| CA2 p-CREB (Con'a-normalize) | Con-baz | CA2-spesifik Cre'de düşüş | — | — | *p<0.05, n=12 dilim/4 çift, Student t | Huang Fig 6B |

- Homolog-doku notu (V1): disakkarit-analiz korteks-homojenatıdır; ARC/hipotalamik-disakkarit YOK (bu kaydın yokluk-hükmü).

### V2. Homolog-doku-null (Fig-düzeyi; **adversarial-null kolu 1** ★)

| Karşılaştırma | Sonuç (Fig-sayısı) | Kaynak |
|---|---|---|
| ★ **CA2 vs CA1/CA3 p-CREB (brain-wide Chst11-cKO): CA2'de düşüş, CA1/CA3'te DEĞİŞME YOK** — homolog-alt-bölge-null | CA2: *P<0.05 vs Ctrl, Student t, n=6 çift; CA1/CA3: NS (caption: "reduction was specific to area CA2") | Huang Fig 4A-B (fullTextXML caption + Results-metin) |
| **VMH ghrelin-cFos (homolog-hipotalamik-çekirdek): PBS-ARH vs ADAMTS-5-ARH fark YOK** — homolog-nukleus-null (aynı enzim, komşu çekirdek, fonksiyonsuz) | NS, n=7 fare/grup bilateral, two-tailed unpaired t, p>0.05 (caption'da p-basılmadı = NS); VMH'de ACAN-azalmasına RAĞMEN (Supp Fig 12) cFos-değişmezliği | Kuczynski Fig 4a,e (PMC11306556 fullTextXML caption + §Par12-metin) |
| Bazal (ghrelin-siz) ARH cFos: PBS vs ADAMTS-5 fark YOK — bazal-null | NS, n=3–5 fare bilateral, two-tailed unpaired t | Kuczynski Fig 4c,d |
| POMC-nöronunda Acan-ISH sinyali YOK (NPY'de VAR) — homolog-hücre-null | Npy+-hücrede Acan-kantı p=0.005 t(10)=3.638 (n=6); Acan+Npy-koekspresyon % p<0.0001 t(10)=108.2 (n=6); POMC-kolunda Acan-sinyali Fig'de YOK (kalitatif-null) | Kuczynski Fig 3a-c |
| DMH ADAMTS-5: ACAN-azalmasına RAĞMEN BBB-dextran retansiyonu (sızıntı YOK) — homolog-site bariyer-null | 3 kDa dextran kapilerde tutuldu (Supp Fig 8b-e; kantitatif p bu kayda taşınmadı, Fig-borcu) | Kuczynski Supp Fig 8b-e + §Par10-metin |
| Acan-hipo mRNA (hipomorfik model): istatistiksel-null eğilimi | p=0.065, t(2.052)=3.65, n=3–7 fare, Welch t (NS) | Kuczynski Fig 2a üst-panel |

### V3. Reseptör-bağlantısızlık (Fig-düzeyi; **adversarial-null kolu 2** ★★)

| Test | Sayı | Kaynak |
|---|---|---|
| ★★ **EN-GÜÇLÜ-NULL-SAYI: Fig 4D Genotip×Tedavi interaksiyonu NULL — ChABC p-CREB kurtarması genotip-spesifik DEĞİL (jenerik-PNN-etkisi, C4S-kod-spesifik DEĞİL)** | **F(1,33)=1.181, P=0.2850 (NS interaksiyon); ana-etkiler **P<0.01, ****P<0.0001; n=10,9,9,9 dilim (3 fare/koşul: Ctrl-Pen, Ctrl-ChABC, cKO-Pen, cKO-ChABC); two-way ANOVA** | Huang Fig 4D caption (fullTextXML) |
| Ctrl-ChABC'de de p-CREB artışı (normal-PNN'de bile CREB-modülasyonu) — kod-spesifiklikten kopuş | Fig 4D içinde (yukarıdaki ANOVA'nın Ctrl-ChABC kolu) | Huang Fig 4D + Results-metin |
| CS-A/CS-E (4-O) kurtarır, CS-C (6-O) kurtarmaz — sülfasyon-özgüllüğü VAR (pro-kod kanıtı; dürüstlük için yazıldı, null DEĞİL) | *P<0.05, ****P<0.0001 vs cKO, one-way ANOVA Tukey; n=100–150 nöron/koşul; 20 µg/mL 24 saat | Huang Fig 4F |
| CA2-spesifik Chst11-delesyonu sosyal-belleği bozar AMA anksiyeteyi BOZMAZ — davranış-ayrışması (aynı CA2-manipülasyonu, bir davranışta null) | Bellek: Con **P<0.01 azalma (n=10, paired t), Cre NS (n=9); oran *P<0.05 vs Con (n=10/9, t) — Fig 6C-E. Anksiyete: OFT/EPM/LDB NS (Supp Fig S13 B-D; caption+metin düzeyi, p-basılmadı = NS) | Huang Fig 6C-E + Supp S13 B-D |
| Brain-wide cKO anksiyete-artışı (OFT/EPM/LDB) vs CA2-spesifik anksiyete-NS — bölge-ayrışması | Brain-wide: OFT **P<0.01 (n=12/10), EPM *P<0.05 (n=10/11), LDB *P<0.05 (n=10/11) — Fig 5G-I. CA2-spesifik: NS (Supp S13) | Huang Fig 5G-I vs Supp S13 |
| Ctrl-ChABC sosyal-belleği de bozar (çok-düşük-PNN de zararlı) — U-şekli, monotonik-C4S anlatısından kopuş | Ctrl-Pen **P<0.01 bellek (n=9); Ctrl-ChABC NS (n=10, paired t NS); oran two-way F(1,36)=29.90 P<0.0001; n=9,11,10,10 — Fig 5D-E | Huang Fig 5B-E |
| PTPRσ/LAR/NgR manipülasyonu YOK; TrkB/BDNF yalnızca tartışma-atfı (ref 60-64) — reseptör-nedensellik Fig'i YOK (yokluk-hükmü) | 0 PTPRσ/LAR/NgR Fig; BDNF-TrkB-CREB köprüsü metin-hipotezi (Fig 4B/D ile p-CREB ölçümü var, reseptör-blokajı YOK) | Huang fullTextXML (Fig-listesi taraması) |
| ADAMTS-5-sonrası HA/NCAN/PCAN/TNR DEĞİŞMEZ — diğer CSPG-reseptör-ligandları null (genel-CSPG-reseptöründen kopuş) | Supp Fig 7 (n bu kayda taşınmadı, Fig-borcu; yön-hükmü caption+§Par10-metin düzeyinde) | Kuczynski Supp Fig 7 + §Par10 |
| Hipotalamik/ARC/AgRP/gıda-ağırlık Fig'i YOK (tüm makalede 0) — reseptör→beslenme bağlantısı Fig-düzeyinde KURULAMADI | 0 ARC/AgRP/food/weight Fig (Fig-listesi: Fig 1 korteks-disakkarit, Fig 4-6 hipokampus-CA2, Fig 5 davranış) | Huang Fig-listesi (fullTextXML) |

- **Dağılım ölçüsü:** mean ± SEM (tüm Huang Fig'leri; Kuczynski mean ± s.e.m.) ← *SEM; SD'ye çeviri yapılmadı (ham-SD bu kayda taşınmadı)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Ctrl-baz + Pen-baz + Con-AAV-baz Fig-normalizasyonlarında var (Fig 4B Ctrl-CA1'e, Fig 4D Pen-Ctrl'e, Fig 6A-B Con'a normalize); mutlak floresan/nöron-sayısı panel-grafiğindedir, sayı-tablo olarak bu kayda taşınmadı (Fig-borcu; hüküm p/F/n-yönündedir, etkinlik-büyüklüğü iddiası değildir)
- **Doz–yanıt (K4):** yok (tek-doz ChABC + tek-doz CS-polisakkarit 20 µg/mL; monotonluk değerlendirilemez)
- **Zaman seyri:** erişkin-viral 3 hafta + ChABC-sonrası 2 hafta; P0–P60 disakkarit-gelişimsel; 30-dk sosyal-bellek ayrımı
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar F/t/p verdi; havuz-SD ile d uydurulmadı)
- **Dropout / kayıp veri:** dilim-hayvan hiyerarşisi verildi (yukarıda); eleme-kriteri bu kayda taşınmadı (Fig-borcu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 4-6 mutlak MFI/nöron-sayıları grafik-borcu (caption p/F/n taşındı, ort±SEM sayıları taşınmadı); Supp S13 anksiyete-NS p-değerleri basılmadı (NS-hükmü caption+metin düzeyinde)

### V4. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK, abstracttan sayı ALINMADI)

- Sun 2024 (PMID 38001338, AgRP-PNN-isimli): EPMC-dışı, Fig-doğrulanamadı → TASLAK (bu kayda sayı alınmadı).
- Portal-sorguları (ABC Atlas / HypoMap / HYPOMAP AgRP×CHST11/CHST15/ARSB/UGT8): bu turda açılamadı → TASLAK + K12f (V1–V3 hükmünü değiştirmez).
- Kuczynski Supp 7/8/12 mutlak kantitasyonları: caption-yön düzeyinde, sayı-tablo taşınmadı → Fig-borcu (homolog-null yön-hükmü metin+caption düzeyinde).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)

- **Ne gösteriyor:**
  - (V2) C4S-manipülasyonunun etkisi homolog-dokuda YOKTUR: brain-wide Chst11-kaybında p-CREB düşüşü SADECE CA2'dedir (Fig 4B, n=6 çift, *P<0.05; CA1/CA3 NS); ARH'de ACAN-yıkımı ghrelin-cFos'u bozar ama komşu VMH'de BOZMAZ (Fig 4e, n=7 bilateral, NS) ve bazal-cFos BOZMAZ (Fig 4c-d, NS) ve POMC'de Acan-sinyali YOKTUR (Fig 3a-c) ve DMH'de ACAN-kaybı BBB'yi AÇMAZ (Supp 8). Yani PNN-sülfasyon/bariyer etkisi bölge-hücre-spesifiktir, yaygın-matris-paterni DEĞİLDİR — homolog-doku-null kolu Fig-düzeyinde doludur.
  - (V3) C4S-kodu→reseptör→davranış zinciri BAĞLANTISIZDIR: Fig 4D interaksiyonu NULLDUR (F(1,33)=1.181, P=0.2850, n=10,9,9,9/3 fare) — ChABC p-CREB'i Ctrl'de de artırır, yani kurtarma C4S-kod-spesifik DEĞİL jenerik-PNN-yoğunluk etkisidir. Aynı CA2-delesyonu belleği bozar (Fig 6C-E *P<0.05) ama anksiyeteyi BOZMAZ (Supp S13 NS); brain-wide anksiyete-artışı (Fig 5G-I) CA2-spesifikte YOKTUR. Ctrl-ChABC de belleği bozar (Fig 5E NS; F(1,36)=29.90) — U-şekli. PTPRσ/LAR/NgR blokaj Fig'i YOKTUR; TrkB/BDNF yalnızca atıftır. Hipotalamik/gıda/ağırlık Fig'i SIFIRDIR. Yani sülfasyon→reseptör→beslenme bağlantısı Fig-düzeyinde KURULAMAMIŞTIR — reseptör-bağlantısızlık kolu Fig-düzeyinde doludur.
  - (V1+V3-birlikte) Fig 4F'teki CS-A/CS-E-kurtarma (pro-kod kanıtı) V3-null'u SİLMEZ: in-vitro polisakkarit-kurtarma, in-vivo reseptör-blokajı DEĞİLDİR ve hipotalamusa TAŞINAMAZ (doku-uyumsuz; Kuczynski aggrecan/WFA ≠ C4S duvarı geçerlidir).
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - VMH-null "VMH PNN'sizdir" DEMEK DEĞİLDİR (Supp 12'de VMH ACAN-azalması VAR; null olan fonksiyondur — cFos).
  - CA1/CA3-NS "CA1/CA3 sülfasyonsuzdur" DEMEK DEĞİLDİR (disakkarit korteks-homojenatıdır; null olan p-CREB'dir).
  - İnteraksiyon-null (P=0.2850) "C4S etkisizdir" DEMEK DEĞİLDİR (güç-sınırlı: 3 fare/koşul, dilim-hiyerarşisi; yokluk-kanıtı DEĞİL, özgüllük-sınırıdır).
  - Anksiyete-NS (Supp S13) "C4S anksiyeteyle ilgisizdir" DEMEK DEĞİLDİR (brain-wide KO anksiyetelidir — Fig 5G-I; null olan CA2-spesifik-anksiyetedir).
  - POMC-Acan-yokluğu "POMC PNN'sizdir" DEMEK DEĞİLDİR (Beddows %0 WFA+ bu kaydın Fig'i DEĞİL; bu kayıttaki null ISH-sinyalidir).
  - Bu kayıttaki hiçbir null AgRP-spesifik-C4S-haritasını KAPATMAZ veya AÇMAZ (hipotalamik-C4S-disakkarit her iki makalede de YOKTUR).
- **Nedensellik etiketi (K6):** KORELE (yokluk-sınırlı) · **Gerekçe:** Chst11→CS-A-kaybı→WFA-artışı→p-CREB-düşüşü→davranış zinciri hipokampusta nedenseldir (KO + viral + ChABC-kurtarma + polisakkarit-kurtarma) AMA hipotalamik-beslenme nedenselliği YOKTUR; homolog-null'lar (CA1/CA3, VMH, POMC, DMH) ve interaksiyon-null (P=0.2850) nedenselliğin sınırını çizer, kod-özgüllüğünü gevşetir.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (gözlemsel-null + müdahale-null karışımı); ayrıştırıcı veri: ChABC'nin Ctrl'de de p-CREB artırması (Fig 4D) ve Ctrl-ChABC'nin belleği bozması (Fig 5E) ters-nedensellikten çok U-şekilli-yoğunluk etkisini düşündürür — C4S-kod-yönünü ZAYIFLATIR, yokluk-iddiasını güçlendirmez.
- **İnsana çeviri mesafesi:** büyük — fare hipokampus-CA2 (Chst11-cKO) + fare MBH (ADAMTS-5) → insan hipotalamusu; WFA-sinyali → C4S-kodu çevrilemez (MS hipotalamik-değil); doz (ChABC/CS-polisakkarit) kliniğe taşınamaz.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** "4-O-sülfatlı CS polisakkaritleri hipokampal PNN ve sinaps-gelişiminin kritik düzenleyicisidir; Chst11-kaybı CA2-WFA-artışı + E/I-dengesizliği + p-CREB-düşüşü + sosyal-bellek-bozukluğu yapar; ChABC veya CS-A/CS-E ile kurtarılır. Erişkin-beyin plastisitesi, sosyal-bellek ve anksiyete için kritiktir." (Hipokampal-C4S iddiası; hipotalamik-C4S/beslenme iddiası YOK.) Kuczynski-yazar-kapanışı: "Orejijenik ARH-nöronların bıraktığı agrekan ME/ARH-difüzyon-bariyerinin moleküler-doğasıdır; açlık dorsal-birikimi güçlendirir; agrekan-yıkımı difüzyonu kuralsızlaştırır ve gıda-alımını bozar." (Aggrecan-bariyer iddiası; C4S-sülfasyon iddiası DEĞİL.)
- **Veriyle uyumlu mu:** evet (Fig 4B *P<0.05 + Fig 4D F(1,33)=1.181 P=0.2850 + Fig 5/6 p'leri + Kuczynski Fig 3 p=0.005/p<0.0001 + Fig 4e NS + Supp 7/8/12 yönleri caption+metinle birebir) · **Fark nerede:** "C4S hedeflenebilir terapötik-strateji" ve "ACAN-bariyer fizyolojik-koruma" mekanik-spekülasyonları PTPRσ/LAR-blokajı ve hipotalamik-disakkarit-MS ile test-edilmedi (Fig-dışıdır).

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Chst11-cKO brain-wide (gelişimsel-kompanzasyon riski) + CA2-viral (CaMKIIα-eksitatör-restriksiyonu, AgRP-değil); ChABC genel-CS-budaması (C4S-spesifik-değil); WFA CS-O-sülfatsız-motif-tercihi (WFA≠C4S duvarı); Kuczynski ADAMTS-5 versikan/neurocan da keser (dozda ACAN-baskın, Supp 7'de diğerleri değişmez — doz-penceresi); cinsiyet-kırılımı Fig-caption'da yok; körleme/randomizasyon belirtilmemiş.
- **İstatistik sorunları:** çoklu-karşılaştırma düzeltmesi Fig 4-6'da Tukey/ANOVA-içi (Fig 4F, 5D/J/K/L) AMA Fig-bazlı çoklu-test düzeltmesi yok; n=3 fare/koşul (Fig 4D) güç-sınırlı (interaksiyon-null P=0.2850 güç-sınırlı-null olabilir); dilim-içi-korelasyon hiyerarşik-modellenmedi (dilim=birim riski); Supp S13 NS p-basılmadı (seçici-raporlama riski); Kuczynski Fig 4e NS p-basılmadı; Fig 2a p=0.065 sınırda-NS (hipo-model seçim-yanlılığı: perinatal-letalite/ağırlık-karıştırıcısı §Par9).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH R01 GM093627 (Huang); ANR/ERC (Kuczynski); yazar-beyanında çıkar-çatışması yok (Huang), Kuczynski-beyanı bu kayda çekilmedi (borç).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu-kayıt-dışı (K5-tek-kayıt kuralı); Huang CA2-WFA-artışı viral + germline iki-koldan tekrarlı (iç-tekrar VAR); Kuczynski ACAN-bariyeri Acan-hipo + iE5/+ + ADAMTS-5 üç-koldan tekrarlı (iç-tekrar VAR); hipotalamik-C4S tekrarı YOK (her iki makalede de hipotalamik-disakkarit YOK).

## BAĞLANTILAR

- **Bu çalışmanın desteklediği iddia(lar):** yok (adversarial-kayıt iddia-defterine iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (kayıt-dışı hüküm; ancak V2+V3 Fig-sayıları "hipokampal-C4S-mekanizması hipotalamusa taşınır" ve "C4S-kodu PTPRσ-özgül reseptörle beslenmeyi sürer" formlarını bu-örneklemde TUTMAZ + "hipokampal-C4S hipotalamik-C4S'in vekilidir" formunun homolog-null'larla (CA1/CA3, VMH, POMC, DMH) SINIRLANDIĞINI gösterir — hüküm bu-kayıt-içidir, deftere taşınmadı)
- **Bu çalışmanın zayıflatMADIĞI (dürüstlük-sınırı):** "AgRP-C4S-skarı yoktur" (hipotalamik-disakkarit her iki makalede de ÖLÇÜLMEDİ; yokluk-kanıtı DEĞİL, bağlantısızlık-sınırıdır); "C4S etkisizdir" (Fig 4F CS-A/CS-E-kurtarma pro-kod kanıtıdır; interaksiyon-null P=0.2850 güç-sınırlıdır); "PNN-bariyer işlevsizdir" (Kuczynski Fig 4h-i gıda-bozulması pozitiftir; null olan VMH/bazal/DMH-kollarıdır)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** (tam-metni açılırsa) Pearson/Fawcett sülfasyon-kodu PTPRσ-blokaj Fig'i (reseptör-nedensellik borcu) · Beddows 2024 intra-ARC ChABC/fluorosamine Fig 2 (hipotalamik-PNN-yıkım komparatörü; omurga-yasağı nedeniyle bu turda açılmadı) · Aalling 2026 Fig 5/Supp 9 (dorsal-AgRP + WFA-1.6x; omurga-dışı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler) DIO-farede ARC-vs-VMH/DMH kontrollü C4S-antikoru (2B6/LY111/MC21C, ChABC-kontrollü stub) veya lazer-mikrodiseksiyon ARC-vs-VMH tandem-MS-4S/6S (pmol/mg + baz + karşılaştırıcı) + AgRP-kolokalizasyonu + PTPRσ/LAR-blokajında gıda/ağırlık (pair-fed) — bu dörtlü bugün literatürde YOK (bu taramanın bulgusu)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:37279269&format=json&resultType=core
# hitCount=1 (2026-11-06) · Huang, DOI 10.1073/pnas.2301312120, PMCID PMC10268298, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=EXT_ID:39112471&format=json&resultType=core
# hitCount=1 (2026-11-06) · Kuczynski, DOI 10.1038/s41467-024-50798-9, PMCID PMC11306556, inPMC=Y, isOpenAccess=Y

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10268298/fullTextXML
# Huang tam-metin (bu turda okundu)
# Fig 4B: p-CREB Ctrl-CA1'e normalize, *P<0.05 vs Ctrl, t, n=6 çift; düşüş SADECE CA2 (CA1/CA3 NS)
# Fig 4D: p-CREB Pen-Ctrl'e normalize, **P<0.01 ****P<0.0001, two-way GenotypexTreatment F(1,33)=1.181 P=0.2850 NS; n=10,9,9,9 dilim/3 fare
# Fig 4F: CS-A/CS-E kurtarır *P<0.05 ****P<0.0001 vs cKO, one-way Tukey, n=100-150 nöron; CS-C kurtarmaz; 20 ug/mL 24h
# Fig 5B n=9 **P<0.01 bellek / 5C n=11 NS / 5E n=10 NS / 5F n=10 ***P<0.001 / 5D F(1,36)=29.90 P<0.0001 n=9,11,10,10
# Fig 5G **P<0.01 n=12/10 / 5H *P<0.05 n=10/11 / 5I *P<0.05 n=10/11
# Fig 6A ****P<0.0001 n=10 dilim/4 çift / 6B *P<0.05 n=12 dilim/4 çift / 6C *P<0.05 n=10/9, 6D **P<0.01 n=10, 6E NS n=9
# Supp S13 B-D: CA2-spesifik anksiyete NS (OFT/EPM/LDB)
# Fig-listesi: 0 ARC/AgRP/food/weight Fig; 0 PTPRs/LAR/NgR blokaj Fig

GET https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11306556/fullTextXML
# Kuczynski tam-metin (bu turda okundu, homolog-komparatör)
# Fig 3a-c: Acan Npy'de VAR POMC'da YOK; Npy-Acan-kant p=0.005 t(10)=3.638 n=6; koekspresyon % p<0.0001 t(10)=108.2 n=6
# Fig 4a,e: VMH ghrelin-cFos NS n=7 bilateral t (p-basılmadı); ACAN-azalmasına rağmen (Supp 12)
# Fig 4c,d: bazal cFos NS n=3-5 bilateral t
# Fig 2a: Acan-hipo mRNA p=0.065 t(2.052)=3.65 NS n=3-7 Welch
# Supp 7: HA/NCAN/PCAN/TNR değişmez; Supp 8b-e: DMH dextran-retansiyonu
```

(End of file — T442 VA-155 K5, 2026-11-06)
