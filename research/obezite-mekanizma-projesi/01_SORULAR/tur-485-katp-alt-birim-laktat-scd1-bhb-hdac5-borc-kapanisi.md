# Tur 485 — `besleme-devresi-modeli-ve-hedef-noktalari.md` 5 Açık Moleküler Borcun Kapanışı: POMC/AgRP `K-ATP` (`Kir6.2/SUR1` & `Lac-Phe`), Tanisit Laktat → POMC Ateşlemesi (`468`), `BHB → HDAC5` (`469` / Ç-26), Hipotalamik `SCD1` (`461`) ve Diyetsel `4-HNE` (`456`)

**Tarih:** 2026-11-07
**İddia aralığı:** `1905–1908` (ve `456, 461, 468, 469` güncellemeleri)
**Kapsam:** [`03_HIPOTEZLER/besleme-devresi-modeli-ve-hedef-noktalari.md`](../03_HIPOTEZLER/besleme-devresi-modeli-ve-hedef-noktalari.md) içinde uzun süredir açık bekleyen 5 moleküler borcun birincil literatür ve `08_ARACLAR/pmid.ps1` (15/15 doğrulandı, 0 geri çekilmiş) ile kapatılması.

---

## §1. K13 Ön-Kayıtlı Öngörüler ve Test Sonuçları

| # | K13 Ön-Kayıtlı Öngörü (`scratch/k13-t485.md`) | Sonuç | Birincil Kanıt |
|---|---|---|---|
| **Ö1** *(en çok yanlış çıkması beklenen)* | POMC ve AgRP nöronları alt-birim düzeyinde aynı kanonik `Kir6.2` (`Kcnj11`) + `SUR1` (`Abcc8`) kanalını paylaşır; seçici adresleme ancak kanal alt-birimiyle değil, yukarı-akış hücre-özgül regülatörlerle sağlanabilir. | **TUTTU (alt-birim ortak + yukarı-akış seçici adresleme bulundu)** | Ortak `Kir6.2/SUR1`: Parton 2007 (`PMID 17728716`), Könner 2007 (`PMID 17550779`), Hashiguchi 2017 (`PMID 28877214`). Seçici regülatörler: **Lac-Phe → AgRP K-ATP açılması** (Liu 2025 *Nat Metab* `PMID 40957996`) ve **WNK1/WNK4 → POMC Kir6.2 yıkımı** (Chung 2018 `PMID 29392534`). |
| **Ö2** | İddia `468`'deki *"tanisit laktat arzı → POMC depolarizasyonu/ateşlemesi"* borcu Lhomme 2021, Órdenes 2021 ve Elizondo-Vega grubu çalışmalarıyla doğrudan gösterilmiştir. | **TUTTU** | Lhomme 2021 *JCI* (`PMID 34324439`), Órdenes 2021 *Sci Rep* (`PMID 34737351`: `4-CIN`-duyarlı MCT hücre-içi metabolizma + `PTX`-duyarlı `HCAR1`), Coca 2025 (`PMID 40032881`), López 2026 *PNAS* (`PMID 41945430`). |
| **Ö3** | İddia `461`'deki doğrudan hipotalamik/POMC-özgül `SCD1 → mTORC1` manipülasyonu literatürde hâlâ boşluktur. | **TUTTU (nöronal boşluk doğrulandı + karaciğer→keton→AgRP ekseni bulundu)** | Doğrudan nöronal `SCD1-KO → mTORC1` deneyi 0; ancak Jia 2026 *JBC* (`PMID 42665093`) hepatik `SCD1` aşırı-ifadesinin `PPARα` ve keton cismi sinyali üzerinden hipotalamik `AgRP`'yi baskıladığını gösterdi. |
| **Ö4** | İddia `469`'daki `BHB → HDAC5 inhibisyonu` (Ç-26) sınıf seçiciliğiyle çözülür: BHB Class I (`HDAC1/2/3`) spesifiktir, Class IIa `HDAC5` ise hipotalamusta koruyucudur. | **TUTTU (Ç-26 kapandı)** | Shimazu 2013 *Science* (`PMID 23223453`: BHB Class I `HDAC1/2/3` spesifik inhibitör); Kabra 2016 *Nat Commun* (`PMID 26923837`) ve Contreras 2024 *Mol Metab* (`PMID 39304061`): hipotalamik Class IIa `HDAC5` leptin–`STAT3 Lys685`/`Pomc` ve `STAT5b–TH` sempatik nafile döngüler için zorunlu koruyucu. |
| **Ö5** | İddia `456`'daki oral/diyetsel okside yağ (`4-HNE`) verilerek doğrudan arkuat POMC nöron sayımı yapılan birincil deney hâlâ yoktur. | **TUTTU** | Yamashima 2024 *Nutrients* (`PMID 39683565`): i.p. `5 mg/hafta × 24 hafta` 4-HNE enjeksiyonu ve 8 ay HFD birincil deneydir; diyetsel kızartma yağı → POMC ölümü halkası derleme çıkarımı olarak kalmaktadır. |

---

## §2. Borç 1 (`besleme-devresi-modeli-ve-hedef-noktalari.md` §3.2 → İddia `1905`): POMC vs AgRP `K-ATP` Alt-Birim Simetrisi ve `Lac-Phe` / `WNK1–WNK4` Seçici Adresleme Çözümü

1. **Alt-birim simetrisi (`Kir6.2/Kcnj11` + `SUR1/Abcc8`):**
   - **Parton LE ve ark. *Nature* 2007 (`PMID 17728716`):** Glukozla uyarılan (GE) POMC nöronlarında ATP-aracılı K-ATP kapanmasını bozan mutant `Kir6.2` (`Kcnj11`) alt-biriminin ekspresyonu POMC glukoz algısını ve sistemik glukoz toleransını bozar.
   - **Könner AC ve ark. *Cell Metab* 2007 (`PMID 17550779`):** AgRP nöronlarında insülin reseptörü aktivasyonu `PI3K` üzerinden `Kir6.2/SUR1` (tolbutamid-duyarlı) K-ATP kanallarını açarak AgRP'yi hiperpolarize eder ve hepatik glukoz üretimini (`G6Pase`/IL-6) baskılar.
   - **Hashiguchi H ve ark. *PLoS One* 2017 (`PMID 28877214`):** İmmünohistokimya ve elektrofizyoloji ile hipotalamik NPY/AgRP ve arkuat nöronlarda `SUR1` ve `Kir6.2` ko-lokalizasyonu doğrulandı.
   - **Sonuç:** Doğrudan kanal alt-birimi düzeyinde (`Kir6.2/SUR1`) diazoksit veya sülfonilüreler POMC'u AgRP'den **ayıramaz**.
2. **Yukarı-akış hücre-özgül adresleme (`Lac-Phe` ve `WNK1–WNK4`):**
   - **Liu H, Li VL ve ark. *Nat Metab* 2025 (`PMID 40957996`):** Laktat-türevi egzersiz metaboliti *N*-laktoil-fenilalanin (**Lac-Phe**), **AgRP nöronlarındaki K-ATP kanalını doğrudan aktive ederek (açarak)** AgRP nöronlarını inhibe eder, PVH anoreksijenik nöronlarını dolaylı aktive eder ve hipofaji üretir.
   - **Chung WY ve ark. *Mol Cell Biochem* 2018 (`PMID 29392534`):** POMC nöronlarında `WNK1` aşırı-ifadesi `WNK4` aracılığıyla **`Kir6.2` protein yıkımını** artırarak POMC uyarılabilirliğini yükseltir ve gıda alımını azaltır.
   - **K5 Sınırı (`PMID 39809576`, Li 2025 *Function*):** Pan-nöronal koşullu `Kir6.2` silinmesi bazal sistemik glukoz homeostazını tek başına bozmazken pankreatik beta-hücre `Kir6.2` silinmesi bozar; nöronal K-ATP etkisi bazal durumdan ziyade metabolik/hormonal yükleme (`Lac-Phe`, insülin, HFD) altında belirgindir.

---

## §3. Borç 2 (İddia `468` → İddia `1906`): Tanisit/Astrosit Laktat Arzı → POMC Depolarizasyonu ve Ateşlemesi

İddia `468`'de *"laktat arzının K-ATP/ateşleme durumunu değiştirdiği doğrudan gösterilmedi"* olarak işaretlenen borç 4 bağımsız birincil çalışmayla kapandı:
1. **Lhomme T ve ark. *J Clin Invest* 2021 (`PMID 34324439`):** Arkuat tanisitler glukozu laktata çevirip **Cx43 gap-junction ağı ve MCT1/4** üzerinden doğrudan glukoza-duyarsız POMC nöronlarına iletir ve aksiyon potansiyeli ateşlemesini sürer.
2. **Órdenes P ve ark. *Sci Rep* 2021 (`PMID 34737351`):** Patch-clamp kayıtlarında L-laktat POMC nöronlarını **iki yolla** depolarize eder: (a) bir alt-kümede **`4-CIN` (MCT blokeri) ile bloke edilen hücre-içi laktat metabolizması/ATP üretimi**, (b) `PTX`-duyarlı Gαi/o-bağımlı **`HCAR1` (`3Cl-HBA`) reseptör sinyali**.
3. **López S, Elizondo-Vega R ve ark. *PNAS* 2026 (`PMID 41945430`) & Coca A ve ark. *Sci Rep* 2025 (`PMID 40032881`):** Tanisit-kaynaklı laktat astrositik `HCAR1`'i aktive ederek astrosit `Ca²⁺` artışı, konneksin hemikanal açılması ve glutamat salınımıyla POMC uyarılabilirliğini artırır (`41945430`); arkuat nöronal `MCT2` knockdown'u gıda alımını ve vücut ağırlığını artırır (`40032881`).

---

## §4. Borç 3 & 4 (İddia `469` Ç-26 ve İddia `461` → İddia `1907`): `BHB → Class I HDAC` Seçiciliği vs Koruyucu Class IIa `HDAC5` ve Hepatik vs Hipotalamik `SCD1`

1. **`BHB × HDAC5` (Ç-26'nın Çözümü):**
   - **Shimazu T ve ark. *Science* 2013 (`PMID 23223453`):** D-β-hidroksibütirat (`βOHB`) **Class I HDAC'ların (`HDAC1, HDAC2, HDAC3`, IC50 ~2.4–5.3 mM) spesifik endojen inhibitörüdür**; Class IIa katalitik cebini fizyolojik ketoziste hedeflemez.
   - **Kabra DG ve ark. *Nat Commun* 2016 (`PMID 26923837`) & Contreras RE ve ark. *Mol Metab* 2024 (`PMID 39304061`):** Mediobazal hipotalamusta Class IIa **HDAC5**, `STAT3 Lys685` deasetilasyonu / `Tyr705` fosforilasyonu üzerinden leptin-uyarımlı *Pomc* ifadesini (`26923837`) ve `STAT5b–TH` ekseni üzerinden BAT UCP1 ile kreatin/kalsiyum nafile döngülerini (`39304061`) sürdürür; hipotalamik `HDAC5` kaybı hiperfaji ve obezite üretir.
   - **Hüküm:** BHB'nin koruyucu antioksidan etkisi Class I `HDAC1/2/3 → FOXO3A/MT2/Nrf2` üzerinden işlerken, hipotalamik Class IIa `HDAC5` korunur — **Ç-26 sınıf seçiciliğiyle kapandı**.
2. **`SCD1 × Hipotalamus` (`461` Borcu):**
   - Doğrudan nöronal/POMC-özgül `SCD1 → mTORC1` manipülasyonu literatürde hâlâ **gerçek deneysel boşluktur**; ancak **Jia K ve ark. *J Biol Chem* 2026 (`PMID 42665093`)** **hepatik SCD1** aşırı-ifadesinin `PPARα` aktivasyonu ve keton cismi sinyali üzerinden hipotalamik `AgRP` ifadesini baskılayıp `CART` ifadesini artırarak HFD hiperfajisini önlediğini göstermiştir.

---

## §5. Borç 5 (İddia `456` → İddia `1908`): Diyetsel `4-HNE` Sınır Doğrulaması

- **Yamashima T. *Nutrients* 2024 (`PMID 39683565`):** İddia `456`'da tespit edilen metodolojik sınır (*`5 mg/hafta × 24 hafta` i.p. 4-HNE enjeksiyonu → GPR40 → Ca²⁺ → µ-calpain → karbonillenmiş Hsp70.1 kesimi → arkuat POMC lizozomal dejenerasyonu ve 8 ay HFD → %25 POMC kaybı birincil deneydir; ancak oral/diyetsel kızartma yağı verilerek doğrudan arkuat POMC sayımı ve savunulan ağırlık ölçülen birincil deney yoktur*) 2026'ya kadarki literatürde **gerçek deneysel boşluk olarak teyit edildi**.
