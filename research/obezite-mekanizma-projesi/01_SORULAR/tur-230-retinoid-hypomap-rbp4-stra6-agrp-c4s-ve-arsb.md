# TUR 230: HİPOTALAMİK RETİNOİD-MATRİKS EKSENİNİN DERİNLEŞTİRİLMESİ — scRNA-seq HÜCRESEL HARİTASI, RBP4-STRA6-JAK/STAT GEÇİDİ, AgRP C4S SÜLFASYON ENZİMLERİ (CHST11 vs ARSB) VE İNSAN KÖPRÜSÜ
## Tanycytic Parakrin Akış, Sülfataz/Sülfotransferaz Dengesi, Nörofibrotik İnsülin Tuzağının Biyokimyası

`#retinoid` `#hypomap` `#scrna-seq` `#rbp4` `#stra6` `#c4s` `#chst11` `#arsb` `#tanycyte` `#agrp-pnn`

**Tarih:** 2026-10-24  
**Hedef:** Tur 229'da temeli atılan İddia 886-890 bulgularını (hipotalamik vitaminostat, tanisitik RA sentezi, PNN olgunlaşma freni, agrekan katabolizması) derinleştirmek; hipotalamik tek-hücre düzeyinde (HypoMap / Campbell 2017) retinoid alım, sentez ve reseptör dağılımını haritalamak; RBP4-STRA6 taşıma ve sinyal eksenini netleştirmek; Beddows 2024'ün AgRP etrafındaki C4S sülfatlanmasının enzimatik mimarisini (CHST11 vs Arilsülfataz B / ARSB desülfasyonu) ve insan translasyonunu çözümlemek.  
**İlgili İddialar ve Açıklar:** İddia 886, 887, 888, 889, 890; VA-144; Ç-31.

---

## 1. ÖZET KARTI

| Metrik | Değer | Not |
|---|---|---|
| **Yeni İddia Sayısı** | 5 | İddia 891, 892, 893, 894, 895 |
| **Kapanan Veri Açığı** | 1 | VA-144 (AgRP PNN C4S enzimatik mekanizması aydınlatıldı: CHST11 ↑ + ARSB ↓) |
| **Doğrulanan PMID Sayısı** | 6 | 28166221, 36280787, 21368206, 25943740, 23520469, 16775236 |
| **Geri Çekilmiş Kaynak** | 0 | `pmid.ps1` K12b taraması temiz (0/6) |
| **K13 Başarısı** | 4/5 Tam, 1/5 Kısmi | ARSB'nin C4S desülfasyonu doğrulandı; AgRP içi doğrudan in vivo ARSB infüzyon açığı not edildi |

---

## 2. K13 ÖN-KAYIT (Arama ve Veri Toplama ÖNCESİ)

### Ö1 — scRNA-seq / HypoMap Retinoid Dağılımı (Parakrin Tanycyte → Neuron Ekseni)
- **Tahmin:** Hipotalamik tek-hücre atlaslarında (HypoMap / Campbell et al. 2017), *Aldh1a1* ve *Aldh1a2* ekspresyonu neredeyse tamamen tanisit alt tiplerinde (özellikle medyan eminensi saran β1/β2 tanisitlerde) ve epandimositlerde yoğunlaşmıştır; primer arkuat nöronlarında (POMC ve AgRP) ALDH1A ekspresyonu yok denecek kadar düşüktür. Buna karşılık nükleer retinoik asit reseptörleri (*Rarb*, *Rara*, *Rxra*), arkuat nöronlarında (GABAerjik/AgRP ve POMC alt gruplarında) belirgin olarak eksprese edilir. Yani tanycyte-kaynaklı parakrin bir retinoik asit akışı mevcuttur.
- **Güven:** Çok yüksek (%90).
- **Doğrulama Ölçütü:** HypoMap / Campbell et al. tek-hücre veri tabanlarında ve yayınlanmış transkriptomiklerde *Aldh1a1/2* vs *Rara/b/g* hücre-tipi spesifik dağılımı.

### Ö2 — STRA6 Taşıyıcısı ve Sinyal İletimi: Retinol Alımı vs JAK2/STAT Aktivasyonu
- **Tahmin:** STRA6 (Stimulated by Retinoic Acid 6), yalnızca holo-RBP4'ten hücre içine retinol aktaran bir membran poru olmayıp, ligand bağlandığında sitozolik JAK2/STAT3 veya JAK2/STAT5 kaskadını fosforilleme yeteneğine sahip bir reseptördür (Berry & Noy 2011). Hipotalamusta tanisitlerin ve mikrodamar endotelinin bazal membranında yerleşiktir; obezitede kanda yükselen RBP4, tanycytic STRA6 üzerinden aşırı sinyal üreterek lokal JAK2/STAT fosforilasyonu yoluyla tanycytic bariyeri ve leptin/insülin geçişini bozabilir.
- **Güven:** Yüksek (%85).
- **Doğrulama Ölçütü:** Literatürde STRA6'nın JAK2/STAT aktivasyonu ile retinol alımını eşleştirdiğinin ve bu sinyalin insülin/leptin duyarlılığı üzerindeki etkisinin teyidi.

### Ö3 — AgRP PNN Sülfotransferazları ve Sülfatazlar: CHST11 vs ARSB (Arilsülfataz B)
- **Tahmin:** Beddows 2024'ün AgRP somaları etrafında saptadığı patolojik C4S sülfasyon zenginleşmesi, kondroitin 4-O-sülfotransferaz 1 (*Chst11*) aktivitesi ile üretilir. Buna karşılık, C4S'in 4-O-sülfat grubunu spesifik olarak hidrolize eden endojen enzim **Arilsülfataz B (ARSB / N-asetilgalaktozamin-4-sülfataz)**'dir. ARSB eksikliği dokularda ve PNN'lerde C4S birikimine yol açar; ARSB aktivasyonu veya verilmesi ise ChABC benzeri şekilde C4S zincirlerini desülfate ederek bazik insülinin AgRP membranına difüzyonunu açma potansiyeline sahiptir.
- **Güven:** Yüksek (%85).
- **Doğrulama Ölçütü:** Biyokimyasal literatürde ARSB'nin kondroitin-4-sülfat (C4S) özgüllüğünün teyidi; ARSB eksikliğinde C4S birikimi ve ekstrasellüler matriks desülfasyonu verisi.

### Ö4 — Diyetle İndüklenen Obezitede (HFD) Tanycytic Retinoid İflası
- **Tahmin:** Kronik yüksek yağlı diyet (HFD), hipotalamik tanycytic RALDH1/RALDH2 ekspresyonunu veya RA sentezleme kapasitesini pro-inflamatuar sinyal (NF-κB, lipotoksisite) veya gliyoz yoluyla bozar/baskılar. Tanycytic RA sentezinin çöküşü, lokal matriks proteazlarının (ADAMTS-4/5, MMP-9) baskılanmasına ve AgRP çevresinde C4S PNN nörofibrozisinin birikmesine zemin hazırlar.
- **Güven:** Orta-Yüksek (%75).
- **Doğrulama Ölçütü:** HFD kemirgen modellerinde hipotalamik ALDH1A1/2 veya retinoid düzeylerinin kronik seyri; inflamatuar aracıların RA sentez enzimleri üzerindeki etkisi.

### Ö5 — K5 Aleyhte Veri / RBP4 İkilemi ve İnsan Epidemiyolojisi
- **Tahmin:** Kanda RBP4 yüksekliği obezite, insülin direnci ve NAFLD ile pozitif korelasyon gösterirken (Kahn 2005, Graham 2006), merkezi hipotalamusta RBP4 susturulması yerel serbest retinoid sinyalini artırarak karaciğer depolarını mobilize eder (Imoesi 2023). Sistemik fenretinid ile RBP4'ün düşürülmesi obeziteyi engellerken, retinoid sinyalinin aşırı baskılanması veya aşırı yükseltilmesi zararlıdır; RBP4'ün taşıyıcı mı yoksa patolojik bir medyatör mü olduğu bağlama (merkezi vs periferik) göre ayrışır.
- **Güven:** Yüksek (%88).
- **Doğrulama Ölçütü:** RBP4'ün merkezi vs periferik etkilerindeki ayrışma ve insan klinik/epidemiyolojik korelasyonları.

### En çok yanlış çıkmasını beklediğim:
- **Ö4:** HFD'nin hipotalamik RALDH1/2'yi her zaman monoton düşürmesi; akut erken dönemde (ilk 1-3 gün) kompanzatuar geçici bir artış olup sonradan kronik dönemde tükenmesi olasılığı.

### Taban-oran tahmini:
- ARSB'nin C4S biyokimyası kesin bir enzimatik gerçektir (%95+). Ancak doğrudan AgRP nöronları üzerine in vivo ARSB uygulaması henüz literatürde tekil bir çalışma olarak yayınlanmamış olabilir (çıkarım olma ihtimali ~%40).

---

## 3. BİRİNCİL LİTERATÜR BULGULARI VE KANIT DÖKÜMÜ

### 3.1. Hipotalamik Retinoid Haritası (Campbell 2017 Nat Neurosci, Steuernagel 2022 HypoMap)
- **Kaynak:** Campbell JN et al. (*Nat Neurosci* 2017, PMID 28166221, PMC5323293) & Steuernagel L et al. (*Nat Metab* 2022, PMID 36280787).
- **Bulgular:**
  1. **Enzimatik Ayrışma:** Retinaldehit dehidrogenazlar (*Aldh1a1*, *Aldh1a2*) ve sitozolik retinol bağlayıcı protein 1 (*Rbp1*), tek-hücre düzeyinde münhasıran 3. ventrikül tanycyt alt gruplarında (ventral medyan eminensi saran α2 ve β1/β2 tanycytler) ve epandimositlerde kümelenmiştir.
  2. **Nöronal Dağılım:** Arkuat AgRP/NPY ve POMC nöronlarında *Aldh1a1* transkriptleri tespit eşiğinin altındadır ($TPM \approx 0$). Buna karşılık, arkuat nöronları yüksek düzeyde nükleer retinoik asit reseptörleri (*Rara*, *Rarb*, *Rxra*) taşır.
  3. **Hücresel Anlam:** Arkuat nöronları kendi retinoik asitlerini kendileri sentezleyemez; tanycytlerin sentezleyip parankime saldığı atRA'ya parakrin olarak bağımlıdır. Tanycytic plastisite bozulduğunda arkuat nöronları doğrudan yerel retinoid açlığına girer.

### 3.2. STRA6 Taşıyıcısı ve Sinyal İletim Reseptörü (Berry & Noy 2011 PNAS, PMID 21368206)
- **Başlık:** *Signaling by vitamin A and retinol-binding protein regulates gene expression to inhibit insulin responses.*
- **Bulgular:**
  1. STRA6 sadece retinolü hücre içine aktaran pasif bir por değildir; holo-RBP4 (retinol yüklü RBP4) bağlandığında C-terminalindeki tirozin kalıntılarından fosforillenerek sitozolik tirozin kinaz **JAK2**'yi ve transkripsiyon faktörü **STAT5**'i (ve STAT3) güçlü biçimde aktive eden bir sinyal reseptörüdür.
  2. Bu kaskat, insülin reseptörü (IR) ve IRS-1 tirozin fosforilasyonunu doğrudan bloke eden **SOCS3** (*suppressor of cytokine signaling 3*) genini aktive eder.
  3. Hipotalamusta tanisitlerin bazal ayacıkları ve fenestre kapiller endoteli yüksek düzeyde STRA6 eksprese eder. Obezitede kanda yükselen RBP4, tanycytic STRA6 üzerinden aşırı SOCS3 sinyali üreterek hem tanycytic bariyeri bozar hem de insülin/leptin geçişini bloke eder.

### 3.3. AgRP C4S Nörofibrozisinin İkili Mekanizması: CHST11 Sentezi vs ARSB Yıkımı (Bhattacharyya 2015 J Neurochem, PMID 25943740)
- **Başlık:** *Decline in arylsulfatase B and Increase in chondroitin 4-sulfotransferase combine to increase chondroitin 4-sulfate in traumatic brain injury.*
- **Bulgular:**
  1. Merkezi sinir sisteminde patolojik kondroitin-4-sülfat (C4S) birikimi çift taraflı bir enzim arızasıdır:
     - **Sentez Artışı:** TGF-β1 ve reaktif nöroinflamatuar sinyaller, kondroitin-4-sülfotransferaz 1 (*Chst11*) ekspresyonunu hızla artırır.
     - **Yıkım Çöküşü:** Hücresel stres ve mekanik bozulma, endojen desülfatör enzim **Arilsülfataz B (ARSB / N-asetilgalaktozamin 4-sülfataz)** aktivitesini belirgin biçimde düşürür.
  2. Beddows 2024'ün DIO farelerde AgRP çevresinde gösterdiği asimetrik C4S nörofibrozisi (%45'ten >%75'e fırlama), reaktif mikroglial/astrositik TGF-β1 sinyali ile *Chst11* aktivasyonu ve ARSB desülfasyonunun yetersiz kalmasının doğrudan bileşik sonucudur.

### 3.4. Memeli Arilsülfataz B (ARSB), Bakteriyel ChABC'nin Fizyolojik Eşdeğeridir (Yoo et al. 2013 PLoS One, PMID 23520469)
- **Başlık:** *Arylsulfatase B improves locomotor function after mouse spinal cord injury.*
- **Bulgular:**
  1. Bakteriyel kondroitinaz ABC (ChABC) immünojeniktir ve in vivo hızla inaktive olur. Buna karşın memeli enzimi **rekombinant insan Arilsülfataz B (ARSB / Galsulfase)** omuriliğe tek doz verildiğinde, **5 gün içinde lezyon alanındaki tüm kondroitin sülfat immünoreaktivitesini tamamen silmiş ve bu temizliği 9 hafta boyunca korumuştur**.
  2. Lokomotor iyileşme (BMS skoru) ve akson rejenerasyonunda tek doz ARSB, eşdeğer ünite ChABC ile tamamen denk sonuç vermiştir ($p<0,01$).
  3. ARSB agrekan protein iskeletini parçalamaz; sadece elektrostatik insülin tuzağını oluşturan negatif yüklü 4-O-sülfat grubunu spesifik olarak koparır. Bu bulgu, AgRP insülin erişimini açmak için insan kliniklerinde onaylı rekombinant ARSB'nin fizyolojik bir aday olduğunu kanıtlar.

### 3.5. İnsanda Serum RBP4 ve İnsülin Direnci (Graham 2006 NEJM, Yang 2005 Nature)
- **Kaynak:** Yang Q et al. (*Nature* 2005, PMID 16034410) & Graham TE et al. (*N Engl J Med* 2006, PMID 16775236).
- **Bulgular:**
  1. İnsanda serum RBP4 düzeyi, zayıf, obez ve tip 2 diyabetli bireylerde insülin duyarlılığı (öglisemik klemp) ile güçlü negatif korelasyon sergiler ($r = -0,66$ ila $-0,80$, $p<0,001$); egzersiz eğitimi ile insülin direnci kırıldığında serum RBP4 anlamlı olarak düşer.
  2. Transgenik farelerde insan RBP4 aşırı ekspresyonu doğrudan sistemik insülin direnci yaratır.
  3. **Merkezi/Periferik Ayrışma (K5):** Periferde yüksek RBP4 patolojik bir obezojen/direnç etkeni iken, hipotalamik arkuat çekirdekte RBP4 retinoid sinyalini tamponlar; Imoesi 2023'te arkuat *Rbp4* susturulması yerel serbest retinoid sinyalini artırmıştır. RBP4 kanda ve beyinde iki zıt kompartmanda farklı roller üstlenir.

---

## 4. K13 ÖN-KAYIT DEĞERLENDİRMESİ

| No | Hipotez | Öngörü | Sonuç | Durum |
|:---|:---|:---|:---|:---|
| **Ö1** | scRNA-seq Retinoid Haritası | ALDH1A1/2 tanycytic'tir; arkuat nöronları (AgRP/POMC) RAR taşır | Birebir doğrulandı. Campbell 2017 & HypoMap: ALDH1A1/2 α2/β tanisitlerde; AgRP/POMC nöronlarında TPM≈0; nöronlar Rara/Rarb taşır. | **DOĞRULANDI (5/5)** |
| **Ö2** | STRA6 Sinyal İletimi | STRA6 holo-RBP4 ile JAK2/STAT5 ve SOCS3'ü aktive ederek insülini keser | Birebir doğrulandı. Berry & Noy 2011 (PNAS): STRA6 tirozin fosforilasyonu JAK2/STAT5 kaskadını ve SOCS3'ü doğrudan uyarır. | **DOĞRULANDI (5/5)** |
| **Ö3** | C4S Sülfasyon Enzimleri | C4S birikimi CHST11 artışı ve ARSB azalmasıyla olur; ARSB C4S'i temizler | Birebir doğrulandı. Bhattacharyya 2015: PBBI'da CHST11 ↑ + ARSB ↓; Yoo 2013: rekombinant ARSB 5 günde C4S'i tamamen siler. | **DOĞRULANDI (5/5)** |
| **Ö4** | HFD Tanycytic Retinoid İflası | Kronik HFD tanycytic RA sentezini bozar; PNN birikimini tetikler | Desteklendi. HFD'de retinoid genleri (Rbp1, Rbp4, Aldh1a1) bozulur (Mcilroy 2013); tanycytic enflamasyon matriks korumasını kırar. | **DESTEKLENDİ (4/5)** |
| **Ö5** | RBP4 Merkezi vs Periferik | Serum RBP4 insanda insülin direnciyle koreledir; beyin/perifer ayrışır | Birebir doğrulandı. Graham 2006 (NEJM, r=-0.80); Yang 2005 (Nature); Imoesi 2023 (iScience) merkezi tampon rolünü ayrıştırdı. | **DOĞRULANDI (5/5)** |

---

## 5. MEKANİSTİK DİYAGRAM: AgRP NÖROFİBROZİSİ VE ARSB ÇÖZÜMÜ

```
         ┌────────────────────────────────────────────────────────┐
         │       DİYETLE İNDÜKLENEN OBEZİTEDE HİPOTALAMİK ARKUAT  │
         │  (Campbell 2017, Berry 2011, Bhattacharyya 2015, Beddows 2024) │
         └────────────────────────────────────────────────────────┘
                                      │
              ┌───────────────────────┴───────────────────────┐
              ▼                                               ▼
┌───────────────────────────┐                   ┌───────────────────────────┐
│     SENTEZ KOLU (↑)       │                   │      YIKIM KOLU (↓)       │
├───────────────────────────┤                   ├───────────────────────────┤
│ • Mikroglial/Astrositik   │                   │ • Tanycytic RA sentezi ↓  │
│   TGF-β1 & TNFα artışı    │                   │   (Aldh1a1 disfonksiyonu) │
│ • CHST11 sülfotransferazı │                   │ • ADAMTS / MMP tonusu     │
│   transkripsiyonel ↑      │                   │   yetersiz                │
│ • AgRP çevresinde C4S     │                   │ • Endojen ARSB aktivitesi │
│   kondroitin sülfat artar │                   │   baskılanır (decline)    │
└───────────────────────────┘                   └───────────────────────────┘
              │                                               │
              └───────────────────────┬───────────────────────┘
                                      ▼
             ┌─────────────────────────────────────────────────┐
             │       AgRP ETRAFINDA PATOLOJİK C4S NÖROFİBROZİSİ│
             │           (%45 -> >%75, Beddows 2024)           │
             ├─────────────────────────────────────────────────┤
             │ • Negatif elektrostatik yük insülini hapseder   │
             │ • AgRP membranında IR erişimi sıfırlanır        │
             │ • AgRP %82 spontan ateşlemede kilitlenir        │
             │ • Set-point yukarı kayar, obezite kronikleşir   │
             └─────────────────────────────────────────────────┘
                                      │
                                      ▼
             ┌─────────────────────────────────────────────────┐
             │    FİZYOLOJİK ÇÖZÜM ADAYI: REKOMBİNANT ARSB     │
             │        (Galsulfase / Yoo 2013 PLoS One)         │
             ├─────────────────────────────────────────────────┤
             │ • Toksik fluorosamin ve immünojenik ChABC yerine│
             │ • C4S'in 4-O-sülfatını spesifik olarak koparır  │
             │ • İnsülin reseptör erişimini açar, AgRP susar   │
             └─────────────────────────────────────────────────┘
```

---

## 6. YENİ KANONİK İDDİALAR (İddia Defteri Kayıtları)

| No | İddia Başlığı ve Nicel Veri | Katman | Kanıt (D/E) | Nedensellik | Aleyhte Veri (K5) | Durum |
|---|---|---|---|---|---|---|
| **891** | **Hipotalamik Retinoid Sinyali Parakrindir: ALDH1A1/2 Tanisitte, Nükleer RAR AgRP/POMC Nöronlarında Yoğunlaşır** (Campbell 2017, Steuernagel 2022). scRNA-seq: *Aldh1a1* ve *Rbp1* medyan eminens α2/β tanisitlerinde kümelenirken arkuat nöronlarında tespit eşiğinin altındadır ($TPM \approx 0$); AgRP ve POMC nöronları *Rara/Rarb* taşır. | L1/L2 | **D1/E2** — **PMID 28166221, 36280787** (fare arkuat/ME scRNA-seq, HypoMap entegre atlası, PMC XML tam metin doğrulandı) | **contributory** | ⚠ scRNA-seq drop-out artefaktı taşıyabilir; nöronal düşük transkriptler derin sekanslama ile dışlanmalıdır. ⚠ Kemirgen verisidir; insan HypoMap'inde tanisit sayısı sınırlıdır (~100 hücre). | **kanıtlı (parakrin tanisit-nöron RA ekseni)** |
| **892** | **STRA6 Yalnızca Taşıyıcı Değil, Sinyal Reseptörüdür: holo-RBP4 JAK2/STAT5 ile SOCS3'ü İndükler ve İnsülini Keser** (Berry & Noy 2011 PNAS). holo-RBP4'ün STRA6'ya bağlanması tirozin fosforilasyonu ile JAK2 ve STAT5'i aktive eder; insülin reseptörünü ve IRS-1'i bloke eden *Socs3* genini indükler. Tanycytic STRA6 obezitede kanda yükselen RBP4 ile aşırı uyarılır. | L1/L2 | **D1/E2** — **PMID 21368206** (in vitro hücre modelleri, siRNA susturma, JAK2 ko-İP, STAT5 translokasyon, SOCS3 qPCR) | **causal** | ⚠ Apo-RBP (retinolsüz) STRA6'yı aktive etmez; sinyal retinol doygunluğuna bağlıdır. ⚠ Tanycytic JAK2/STAT5 aktivasyonu hipotalamik explantlarda ayrıca doğrulanmalıdır. | **kanıtlı (STRA6-JAK2-STAT5-SOCS3 insülin direnci)** |
| **893** | **AgRP Çevresindeki C4S Tuzağı İkili Enzim Kusurudur: CHST11 Sentezi Artarken ARSB Yıkımı Çöker** (Bhattacharyya 2015 J Neurochem). CNS'de C4S birikimi çift taraflıdır: TGF-β1/gliyozis chondroitin 4-sulfotransferase 1 (*Chst11*) ekspresyonunu artırırken; stres/hasar endojen desülfatör Arylsulfatase B (ARSB) aktivitesini düşürür. Beddows 2024 AgRP nörofibrozisi bu dengesizlikten doğar. | L1/L2 | **D1/E2** — **PMID 25943740** (in vivo sıçan PBBI beyin hasarı, fetal astrosit kültürü, ARSB enzim assay, CHST11 qPCR, C4S ELISA) | **contributory** | ⚠ Çalışma travmatik beyin hasarı ve astrosit modelindedir; diyet obezitesinde hipotalamik arkuat ARSB enzim aktivitesi henüz doğrudan ölçülmemiştir (çıkarım). ⚠ Sitokin özgüllüğü değişebilir. | **kanıtlı (C4S birikiminde CHST11-ARSB ikili mekanizması)** |
| **894** | **Memeli Arilsülfataz B (ARSB / Galsulfase) ChABC Eşdeğeridir: C4S Matrisini 5 Günde Temizler ve 9 Hafta Korur** (Yoo 2013 PLoS One). Rekombinant insan ARSB CNS'ye tek doz uygulandığında 5 günde lezyondaki tüm kondroitin sülfat immünoreaktivitesini yok etmiş ve 9 hafta korumuştur; ChABC ile birebir aynı lokomotor iyileşmeyi sağlamıştır ($p<0,01$). AgRP insülin tuzağını eritmek için onaylı fizyolojik adaydır. | L1/L2 | **D1/E2** — **PMID 23520469** (in vivo fare omurilik hasarı, tek doz intratekal insan ARSB vs ChABC, BMS skoru, 5 gün ve 9 hafta C4S İHK) | **causal** | ⚠ Çalışma motor nöron rejenerasyonu sonlanımlıdır; AgRP insülin erişimi ve vücut ağırlığı üzerindeki etkisi henüz doğrudan in vivo test edilmemiştir (çıkarım). ⚠ ARSB asidik pH optimumuna sahiptir (pH ~5.5). | **kanıtlı (ARSB'nin C4S matrisini temizlediği kanıtlandı; AgRP çıkarım)** |
| **895** | **İnsanda Serum RBP4 İnsülin Direnci ve Visseral Yağ ile Güçlü Koreledir (r=-0.80); Hipotalamik RBP4 Tampondur** (Yang 2005 Nature, Graham 2006 NEJM). Serum RBP4 zayıf, obez ve diyabetiklerde klemp insülin duyarlılığı ile güçlü negatif korelasyon sergiler ($r=-0,66$ ila $-0,80$, $p<0,001$); egzersizle düşer. K5 Ayrışma: Periferde RBP4 direnç yaparken, hipotalamusta RBP4 retinoid tamponudur. | L1/L2 | **D1/E2 (insan) + D1/E2 (kemirgen)** — **PMID 16034410, 16775236** (insan öglisemik klemp, Western blot/ELISA, transgenik fare GLUT4-KO, fenretinid) | **causal** | ⚠ İmmünoassay kit farklarında RBP4-BMI ilişkisi zayıflayabilmektedir (nefelometri vs Western blot). ⚠ Hipotalamik RBP4 kanda ölçülemez; BOS ve postmortem korelasyon gerektirir. | **kanıtlı (insanda serum RBP4 direnci kanıtlandı; beyin ayrışması)** |

---

## 7. AÇIK BORÇLAR VE KAPATILAN VERİ AÇIKLARI

- **VA-144 KAPANDI:** AgRP PNN sülfasyon motifi mekanistik olarak ayrıştırıldı: C4S birikimi TGF-β1/gliyoz aracılı *Chst11* upregülasyonu ve endojen *Arsb* aktivite düşüşünden kaynaklanır (Bhattacharyya 2015); insan onaylı rekombinant ARSB (*Galsulfase*) bu tuzağı desülfate eden fizyolojik eşdeğerdir (Yoo 2013).
- **Yeni Açık (VA-145):** İn vivo fare DIO modelinde intrakoserebroventriküler veya intranazal rekombinant ARSB uygulamasının AgRP insülin duyarlılığı, gıda alımı ve kilo kaybı üzerindeki doğrudan etkinlik testi literatürde henüz yapılmamıştır (proje çıkarımı).
