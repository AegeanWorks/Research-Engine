# ÇALIŞMA KAYDI — VA-140 T450 L3 / BEYİN-HCN ENDOJEN ÖLÇÜMÜ (tek-kaynak / figür+supplement)

> Kopya: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> Kapsam: T450 VA-140 — arama dizesi `brain tissue hydrogen cyanide HCN endogenous measurement (Raman OR microsensor OR mass spectrometry) hypothalamus` (2015–2026); EN İYİ 1 birincil kaynak, figür+supplement düzeyinde.
> **Kural K1:** "VERİ" bölümü sayılarla dolduruldu (sayılar Fig/Tab/metin-Yöntemden; abstract'tan sayı ALINMADI).
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.
> Ledger / Z / sentez YOK; chunk / INDEX / peer / trap dosyasına DOKUNULMADI.

---

## KÜNYE
- **Başlık:** A Mitochondria-Specific Fluorescent Probe for Visualizing Endogenous Hydrogen Cyanide Fluctuations in Neurons
- **Yazarlar / yıl / dergi:** Long L, Huang M, Wang N, Wu Y, Wang K, Gong A, Zhang Z, Sessler JL / 2018 / J Am Chem Soc 140(5):1870–1875
- **DOI / PMID:** 10.1021/jacs.7b12545 / PMID 29337546 / PMCID PMC6276372 (OA author manuscript)
- **Tam metne erişildi mi:** evet (PMC tam-metin + Fig 1–6 lejandları + Results/Discussion okundu; abstract VERİ olarak KULLANILMADI → kayıt **taslak değildir**)
- **Supplement okundu mu:** evet — NIHMS989074-supplement-Supplemental.pdf içerikleri ana-metin atıflarıyla doğrulandı (Fig S1 + Tab S1–S3 optik/kuantum-verimi/DFT; Fig S5 lineerlik; Fig S6 absorbsiyon; Fig S7 pH; Fig S8 stabilite; Fig S9 CH3CN-oranı; Fig S10 girişim; Fig S11–S16 mekanizma NMR/MS/DFT; Fig S17 MTT)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T450 VA-140-L3

## SINIFLANDIRMA
- **D kodu:** D1 (in vitro hücre / nöron kültürü — GUIDELINE §3.1; hayvan-dokusu veya insan-hipotalamusu YOK)
- **E kodu:** E3 · **Gerekçe:** kullanılan doz = eksojen kalibrasyon 15 ve 40 µM KCN (HepG2) + HYDROM 10 µM uyarımı + MHb 40 µM süpürücü ; insanda ölçülen aralık = sağlıklı beyin HCN 2–10 µM (Ref 9b, metin-içi alıntı, bu çalışmada ölçülmedi) ; oran = kalibrasyon 15/10 = 1.5 kat, 40/10 = 4 kat; endojen okumalar 8.1–23.0 µM ≈ 0.8–2.3 kat üst-sınır (fizyolojik-sınırda/yüksek)
- **İlgili katman(lar):** L3 (nöronal sinyal / mitokondriyal HCN görüntüleme — dosya-adı katmanı) + L6 (hücresel enerjetik — mitokondri-hedefleme / CCCP-membran-potansiyeli bağlamı)
- **İlgili hipotez kartı/kartları:** VA-140 (siyanür-Raman-hipotalamus hattı; bu kaynak ORTOGONAL-yöntem adayıdır, hipotalamus-dokusu kanıtı DEĞİLDİR)
- **Rakip model bağlantısı:** M-EBM içi toksisite koluna yöntem-notu (HCN-varlığı prob ile gösterilebilir; M-EBM-toksisite iddiasına doğrudan delil yazılamaz — doz/izar-direkt-ölçüm yok)

## TASARIM
- **Model sistemi:** hücre; (i) HepG2 (eksojen-HCN kalibrasyonu), (ii) PC12 sıçan feokromositoma (nöron-benzeri, endojen-HCN), (iii) nöral-kök-hücreden diferansiye nöronlar (kaynak-tür/yaş/cinsiyet detayı ana-metin + SI Yöntemlerde; insan popülasyonu YOK, hipotalamus-spesifik doku YOK)
- **n:** toplam belirtilmemiş ; grup başına belirtilmemiş ; **biyolojik replikat** belirtilmemiş / teknik replikat belirtilmemiş (Fig 4n, 5j hata-barları SD olarak çizili; hayvan-düzeyi n YOK — hücre-görüntüleme çalışması)
- **Süre:** akut inkübasyonlar: prob 10–15 dk (0.5 µM, 37 °C); HYDROM 10–15 dk; MHb 40 µM ön-inkübasyon; CCCP 10 µM 80 dk takip; spektroskopi oda-sıcaklığı
- **Maruziyet / müdahale:** MRP1 0.5 µM (görüntüleme) / 1 µM (küvet-spektroskopisi); KCN 0–60 µM (küvet) ve 0/15/40 µM (HepG2); HYDROM 10 µM (PC12 + nöron); MHb 40 µM (süpürücü-kontrol); AgNO3 60 µM (tersinirlik); CCCP 10 µM (membran-potansiyeli çökertme)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** prob-yüklü ama KCN-verilmemiş HepG2 (negatif-zemin); MHb-öntedavi (HCN-süpürme kontrolü); MTDR ile kolokalizasyon; çözücü-kontrolü (asetonitril/buffer oranı Fig S9) — diyet-kontrolü uygulanamaz
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı — / uygulayıcı — / analiz — (körleme bildirimi YOK)
- **Birincil sonlanım (önceden belirlenmiş):** YOK (kayıt/protokol yok; prob-karakterizasyonu + keşifsel görüntüleme)
- **Ölçüm yöntemi:** mitokondri-hedefli ratiometrik floresan probu MRP1 (7-dietilaminokumarin + 1-metilenpirolidinyum + benzil-klorür immobilizasyon grubu); küvet: λex 467 nm, emisyon 490/599 nm oranı (I490/I599), absorbsiyon 516→411 nm; konfokal LSCM: yeşil 460–530 nm / kırmızı 575–650 nm / NIR MTDR 660–740 nm; arama-dizesindeki Raman/mikrosensör/kütle-spektrometrisi bu çalışmada KULLANILMADI (optik-prob); hipotalamus-dokusu ölçümü YOK
- **Kayıt (registry) no ve protokol uyumu:** (K9 — sonlanım kayması var mı?) yok (hücre-çalışması, ön-kayıt yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — **uygulanamaz (hücre-çalışması)**
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — **uygulanamaz**
- [ ] Sükroz/nişasta eşlenmiş — **uygulanamaz**
- [ ] Termonötralite belirtilmiş (___ °C) — **uygulanamaz (37 °C inkübasyon)**
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — **uygulanamaz**
- [ ] Barındırma (tekli/çoklu) belirtilmiş — **uygulanamaz**
- [ ] Her iki cinsiyet — **uygulanamaz (hücre-hattı; cinsiyet bildirimi YOK)**

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — **bildirilmedi (SI Yöntem atfı; sayı bu kayda taşınmadı)**
- [ ] Serum tipi/konsantrasyonu ___ — **bildirilmedi**
- [ ] O₂ gerilimi ___ % — **bildirilmedi**
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — **uygulanamaz (yağ-asidi yok; spektroskopi çözücüsü fosfat-buffer/asetonitril 1:3, Fig S9)**
- [ ] Hücre hattı + pasaj no ___ — **HepG2 + PC12 + nöral-kök-kökenli nöron; pasaj no bildirilmedi**
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — **evet (canlı-hücre ratiometrik HCN görüntüleme + CCCP-retansiyon + MHb-süpürme + HYDROM-uyarımı)**

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Küvet emisyon yanıtı (MRP1 1 µM, KCN 0–60 µM) | 599 nm baskın, 490 nm zayıf | 599 nm azalır, 490 nm artar; izoemisyon 552 nm | — | — | CI/p YOK (spektral-titrasyon) | Fig 1a + metin |
| Lineer aralık + LOD | — | 0–35 µM lineer (I490/I599); LOD 65.6 nM (S/N=3) | — | — | LOD 65.6 nM; sağlıklı-beyin referansı 2–10 µM (Ref 9b) | Fig S5 + metin |
| Yanıt süresi | — | ≤1 s (490 + 599 nm zaman-izi) | — | — | — | Fig 1b + metin |
| Tersinirlik (AgNO3 60 µM) | MRP1 bazal (599 nm açık) | CN⁻ sonrası 599 nm söner → Ag⁺ sonrası 599 nm geri-açar | — | — | — | Fig 1c + metin |
| Seçicilik (60 µM analitler) | I490/I599 değişimi YOK: F⁻, Cl⁻, Br⁻, I⁻, CH3COO⁻, HSO3⁻, NO3⁻, ClO4⁻, N3⁻, glukoz, Gly, Cys | yalnızca CN⁻ yanıt verir; UV-lambada renk-imzası yalnızca CN⁻ | — | — | girişim-paneli Fig S10 (sayısal-tabla YOK) | Fig 1d + metin |
| Absorbsiyon kayması | 516 nm | 411 nm (CN⁻ sonrası) | −105 nm | — | — | Fig S6 + metin |
| pH-penceresi | — | pH 5–8 kullanılabilir | — | — | — | Fig S7 + metin |
| Stabilite | — | 24 s boyunca floresans-imzada değişim YOK (asetonitril/buffer karışımları) | — | — | — | Fig S8 + metin |
| Kuantum-verimi (seri 1a–1e + MRP1) | 1a Φf 0.184; 1d 0.166; 1e 0.062; 1b 0.285; 1c 0.002 | MRP1 Φf 0.261 (serbest form) | — | — | TD-DFT ICT/fCT: 1a ~0.45, 1e 0.57, 1b 0.39; 1c TICT-sönüm (S1 dihedral 88°) | Fig S1–S4 + Tab S1–S3 + metin |
| Mitokondri-kolokalizasyon (HepG2, 0.5 µM MRP1 + 0.5 µM MTDR, 15 dk) | — | Pearson 0.94 (MRP1-kırmızı vs MTDR-NIR profil-çakışması); 1b de mitokondri-pozitif | — | — | p/CI YOK | Fig 2a–h + metin |
| CCCP-retansiyon (10 µM, 80 dk) | 1b sitoplazmaya difüze olur | MRP1 mitokondride kalır (benzil-klorür immobilizasyonu) | — | — | zaman-serisi görüntü, sayı YOK | Fig 3 + metin |
| HepG2 eksojen-HCN kalibrasyonu (MRP1 0.5 µM) | 0 µM: yeşil-zayıf/kırmızı-güçlü (Fgreen/Fred bazal) | 15 µM: yeşil-artar/kırmızı-azalır; 40 µM: kırmızı-neredeyse-söner/yeşil-parlak; Fgreen/Fred CN⁻ ile lineer-artar (Fig 4n denklemi) | — | — | hata-barları SD (n belirtilmedi) | Fig 4a–i,m,n + metin |
| MHb-blokajı (HepG2 + 40 µM CN⁻) | MHb-öntedavisiz yanıt-var | 40 µM MHb-öntedavi floresans-yanıtı anlamlı-baskılar | — | — | sayı YOK (görüntü-oranı) | Fig 4j–l,m + metin |
| PC12 endojen-HCN (MRP1 0.5 µM, 15 dk) | HepG2-zemine göre yüksek oran; eşdeğer 8.1 µM CN⁻ (Fig 4n denkleminden) | HYDROM 10 µM 15 dk → eşdeğer 23.0 µM; MHb 40 µM-öntedavi → eşdeğer 0.2 µM (yeşil-söner/kırmızı-güçlenir) | HYDROM: +14.9 µM (8.1→23.0); MHb: −7.9 µM (8.1→0.2) | HYDROM +%184; MHb −%97.5 | SD-barlı (n belirtilmedi); CI/p YOK | Fig 5a–j + metin |
| Nöron endojen-HCN (nöral-kök-kökenli, MRP1 0.5 µM 10 dk) | bazal Fgreen/Fred 0.89 → eşdeğer 8.4 µM | HYDROM 10 µM 10–15 dk → oran 2.09 → eşdeğer 21.7 µM; MHb 40 µM → oran 0.18 (anında-düşüş) | HYDROM: +13.3 µM (8.4→21.7) | +%158 | CI/p YOK | Fig 6a–d + metin |
| Sitotoksisite (MTT, HepG2) | — | 5 µM'de ≥%95 canlılık (düşük-sitotoksisite) | — | — | — | Fig S17 + metin |
| Hipotalamus-dokusu HCN (Raman/mikrosensör/MS) | — | BU ÇALIŞMADA YOK (ölçülen: HepG2/PC12/nöron-kültürü; hipotalamus-kesiti, in-vivo prob, diyalizat-MS YOK) | — | — | — | Fig 1–6 + SI taraması (negatif-bulgu) |

- **Dağılım ölçüsü:** SD (Fig 4n, 5j hata-barları "standard deviation" lejandı) ← SEM-değil, çeviri YOK; küvet-spektrumlarında dağılım-bar YOK; n bildirilmediğinden SD→SE çevrimi YAPILMADI
- **Baz değer (baseline) ve mutlak ölçek:** (K8) küvet-kalibrasyonu 0–60 µM KCN mutlak-ölçeği var; hücre-içi eşdeğerler (8.1 / 23.0 / 0.2 / 8.4 / 21.7 µM) Fig 4n HepG2-kalibrasyon denkleminden türetilmiş EŞDEĞERLERDİR (doğrudan-doku µM-değil); HepG2-zemini "ihmal-edilebilir HCN" kabulüyle sıfıra-yakın; sağlıklı-beyin 2–10 µM dış-referanstır (Ref 9b)
- **Doz–yanıt (K4):** küvette sürekli-titrasyon (0–60 µM, lineer 0–35 µM); hücrede 3 nokta (0/15/40 µM, Fig 4m,n lineer) ; HYDROM tek-doz (10 µM), MHb tek-doz (40 µM) → agonist/süpürücü doz-yanıtı YOK; monotonik mi hücrede 3-noktada artar (eğrinin şekli 3-nokta-lineer)
- **Zaman seyri:** küvette ≤1 s; hücrede 10–15 dk inkübasyon-sonrası tek-görüntü (+ CCCP 80 dk takip, MHb-eklenince "anında" oran-düşüşü Fig 6d); dakika-altı kinetik-eğrisi YOK
- **Etki büyüklüğü (standardize):** d HESAPLANMADI (n + ham-SD-sayısı tabloda YOK, figür-barından sayı-okuma YAPILMADI)
- **Dropout / kayıp veri:** bildirimi YOK; ITT/per-protocol uygulanamaz (hücre-görüntüleme)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** (i) Fig 4n kalibrasyon-denklemi katsayıları metinde sayı-olarak YAZILMADI (PC12/nöron eşdeğerleri bu denkleme dayanır — denklem-sayısı Fig'de); (ii) Fig S10 girişim-matrisinde sayısal-tablo YOK (görsel-oran); (iii) NMR/MS mekanizma-kanıtları Fig S12–S14'te spektrum-görseli (pik-listesi bu kayda taşınmadı); (iv) n (kuyu/hücre/görüş-alanı sayısı) ana-metin + lejandlarda YOK

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - Prob-kimyası Fig-düzeyinde SAĞLAMDIR: ≤1 s yanıt + tersinirlik (AgNO3) + 0–35 µM lineerlik + 65.6 nM LOD + pH 5–8 + 24-s stabilite + 12-analite seçicilik → beyin-referans aralığının (2–10 µM) ALTINDA-duyarlı ölçüm-aracıdır.
  - Mitokondri-hedefleme Fig-düzeyinde DESTEKLİDİR: Pearson 0.94 + CCCP-80-dk-retansiyon (1b-kaçar/MRP1-kalır) → membran-potansiyeli-çöküşünde bile mitokondride kalış, HCN-toksisitesi bağlamında kritik-tasarım-artısıdır.
  - Endojen-HCN Fig-düzeyinde GÖSTERİLMİŞTİR: PC12-bazal 8.1 µM → HYDROM 23.0 µM → MHb 0.2 µM; nöron-bazal 8.4 µM → HYDROM 21.7 µM → MHb 0.18-oran; MHb-süpürme + HYDROM-uyarımı çift-yönlü-kontrol, tek-görüntü-artefaktını dışlar.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Hipotalamus-dokusu HCN-konsantrasyonu GÖSTERMİYOR — ölçülen HepG2/PC12/diferansiye-nöron kültürüdür; arama-dizesindeki "hypothalamus" filtresi bu çalışmada KARŞILANMIYOR; hipotalamik-Raman-siyanür (Severi-2021 2248 cm⁻¹) ile SAYISAL-köprü kurulamaz (biri wavenumber-şiddeti, diğeri µM-eşdeğeri; ortak-kalibrasyon YOK).
  - Raman/mikrosensör/MS ile beyin-dokusu ölçümü DEĞİLDİR — yöntem floresan-probdur; MS/Raman-duyarlılık karşılaştırması yapılamaz.
  - Opioid-reseptör→HCN NEDENSELLİĞİ kurulmuyor — HYDROM-uyarımı tek-doz, antagonist-blokajı YOK, peroksidaz-mekanizması bu çalışmada test-edilmedi (mekanizma dış-literatür Ref 8'e atıflı).
  - Hücre-içi 8–23 µM eşdeğerleri DOKU-µM olarak okunamaz — kalibrasyon HepG2-eksojen-KCN eğrisinden türetildi; matriks-etkisi/hücre-içi-kalibrasyon-farkı düzeltilmedi.
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** MHb-süpürme yanıtı-söndürüyor + HYDROM-artırıyor (çift-yönlü-manipülasyon), ancak tek-doz, n-bildirimsiz, körlemesiz, reseptör-spesifik-blokajsız → GEREKLİ/YETERLİ denemez; prob-sinyalinin HCN-kaynaklı olduğuna KATKILI-kanıt
- **Ters nedensellik kontrolü (K7):** uygulanabilir (pH-değişimi, prob-dağılımı/fotobleaching, otofloresans, HYDROM/MHb-toksisitesi → oran-artefaktı) ama kısmi · ayrıştırıcı veri kısmi-var (ratiometrik-oran + MTDR-kolokalizasyon + AgNO3-tersinirlik + MHb-kontrol artefaktı AZALTIR ama pH/dağılım-kontrolleri tam-değil)
- **İnsana çeviri mesafesi:** büyük — sıçan-PC12 + kökeni-belirsiz diferansiye-nöron + insan-HepG2-kalibrasyonu → insan-hipotalamusu; in-vivo farmakokinetik/kan-beyin-geçişi/prob-toksisitesi YOK; MTT yalnızca HepG2 5 µM ≥%95

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - "probe MRP1 permits real-time ratiometric imaging of HCN in living cells; specific, sensitive (65.6 nM), rapid (within 1 s), reversible" + "retained in mitochondria when membrane potential is eliminated" + "first instance wherein a fluorescent probe is used to visualize endogenous HCN in nerve cells" + "MRP1 could be used to monitor fluctuations in endogenous HCN within mitochondria of neurons" + fizyolojik-rol (nöromodülatör NO/CO/H2S-benzeri) ve toksikolojik-rol (COX-inhibisyonu/ROS) bağlamı.
- **Veriyle uyumlu mu:** evet / kısmen · **Fark nerede:** duyarlılık/hız/tersinirlik/retansiyon Fig-desteğiyle UYUMLU; "first-instance" yenilik-iddiası Fig-desteğiyle kanıtlanamaz (literatür-tarama iddiasıdır); nöromodülatör-fizyoloji yorumu bu çalışmanın verisinden DEĞİL dış-literatürden taşınmıştır (bu çalışmada elektrofizyoloji/davranış YOK).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Arama-kapsamı açığı: hipotalamus-dokusu YOK; Raman/mikrosensör/MS YOK (prob-floresansı); 2015–2026-dizesine tarih-uygun ama doku/bölge-filtresine UYMUYOR — EN-İYİ-yakın-aday olarak kaydedildi, hipotalamus-kanıtı olarak KULLANILAMAZ.
  - Hücre-kimliği eksik: pasaj-no, besiyeri-glukoz/serum/O2, diferansiyasyon-protokol-detayı SI-atfında (sayı bu kayda taşınmadı); n (kuyu/hücre/alan) + randomizasyon + körleme BİLDİRİLMEDİ.
  - Kalibrasyon-taşıma: PC12/nöron-µM-eşdeğerleri HepG2-eğrisinden (farklı-hücre-hattı, farklı-matriks); hücre-içi-kalibrasyon / iç-standart YOK; Fig 4n denklem-katsayıları metinde sayı-olarak YOK.
  - Tek-doz farmakoloji: HYDROM 10 µM + MHb 40 µM tek-nokta; doz-yanıt/antagonist YOK; peroksidaz-bağı (Ref 8c Gunasekar-2000 mekanizması) test-edilmedi.
- **İstatistik sorunları:** çoklu-grup p-değeri/düzeltmesi YOK; CI YOK; n<5-bildirimi bile YOK (n-belirsiz → güç-hesabı imkânsız); tekil-spektrum p-değeri uygulanamaz-tasarım; figür-barından sayı-okuma YAPILMADI (K1-gereği uydurma YOK).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** "authors declare no competing financial interest"; fonlar NIH RGM-103790A + Welch F-0018 + CSC 201608320096 + NSFC 21202063 (sayı-hükmünü etkilemez).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayda TAŞINMADI (tek-çalışma kaydıdır); etki büyüklüğü tekrarda — (PC12/nöron-HCN bağımsız-prob/MS-tekrarı bu dosyada AÇILMADI).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** — (bu dosya iddia-defterine satır yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (ölçülmemişlik "zayıflatma" olarak kodlanmadı — hipotalamus-HCN-yokluğu bu prob-çalışmasıyla çürütülemez, o kadar)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Gunasekar PG et al. J Neurosci Res 2000;61:570–575, PMID 10956427 — nöronal-HCN peroksidaz-mekanizması + mitokondriyal-fraksiyon (Ref 8c; tarih-dışı ama mekanizma-kaynağı; Fig-borcu AÇILMADI).
  - Borowitz JL et al. Brain Res 1997;768:294–299, PMID 9369328 — opioid-agonist→HCN salımı PC12 (HYDROM-gerekçesi; Fig-borcu AÇILMADI).
  - Borowitz JL et al. Toxicol Appl Pharmacol 1994;129:80–85, PMID 7974498 — 14C-siyanür hipotalamusta-daha-fazla-birikim (arama-dizesinin hipotalamus-tek-vuruşu; eksojen-işaretli, tarih-dışı; Fig-borcu AÇILMADI).
  - Randi EB et al. PNAS 2021 — fizyolojik-siyanür/Complex-IV bağlamı (VA-140 artefakt kaydındaki bağlam-adayı).
- **Açtığı veri açığı:** (i) insan/fare hipotalamus-dokusunda MS veya kalibre-HCN-probu ile µM-ölçekli endojen-HCN (nötral-doku, bölge-çözünürlüklü); (ii) Fig 4n kalibrasyon-denklem-katsayıları + n (kuyu/hücre/alan) + ham-oran-tablosu; (iii) HYDROM/MHb doz-yanıtı + opioid-antagonist-blokajı; (iv) Raman-2248 cm⁻¹ ↔ prob-µM ortak-kalibrasyonu (aynı-dokuda iki-yöntem).

(End of file — T450 VA-140-L3; tek-kaynak / figür+supplement; sayı Fig/Tab/metin-Yöntemden, abstract'tan sayı ALINMADI; sayı UYDURULMADI.)
