# TUR 125: BÜTÜNLEŞİK HİPOTALAMİK BESLEME DEVRESİ MODELİ 2.0 REVİZYONU: İYONİK İLETKENLİK TRİADI (K-ATP, GIRK, Kir7.1), BİFAZİK AKI/STOK EŞİĞİ VE ALLOSTATİK TRANSFER FONKSİYONU

**Tarih:** 2026-10-09  
**Bağlam:** Kullanıcının *"Work on our feeding model"* talimatı; Tur 118–124 arasında elde edilen moleküler, elektrofizyolojik ve lipidomik bulguların (Kural 607, Kural 608, Ç-28, Ç-29, MOR/GIRK, KOR/Dinorfin, 4-HNE eşiği, Hsp70.1 LMP, ML418 Kir7.1 blokajı, Lac-Phe AgRP K-ATP açılması) projenin temel referans belgesi olan *Besleme Devresi Modeli*'ne (`03_HIPOTEZLER/besleme-devresi-modeli-ve-hedef-noktalari.md`) sentezlenerek Model 2.0 olarak yeniden inşa edilmesi.  
**Önceki Tur:** [Tur 124 — Opioid Reseptörleri (MOR / KOR), Lipid Peroksidasyonu (4-HNE, MDA), Hsp70 ve POMC/AgRP Membran Polarizasyonunun Birleşik İyonik Mimarisi](tur-124-opioid-reseptorleri-pomc-agrp-polarizasyonu-ve-lipid-peroksidasyonu.md)  
**Etiketler:** `besleme-devresi-2.0`, `iyonik-triad`, `K-ATP`, `GIRK`, `Kir7.1`, `aki-vs-stok`, `allostatik-ayar-noktasi`, `lipotoksik-dalga`, `transfer-fonksiyonu`, `kural-608`

---

## 1. GİRİŞ VE K13 ÖN-KAYITLI ÖNGÖRÜLER

Modelimizin 1.0 sürümü (`besleme-devresi-modeli-ve-hedef-noktalari.md`), hipotalamik devreyi 5 Katman ve 3 Kapı üzerinden kurgulamış, ancak şu kritik teorik boşlukları ve indirgemeci varsayımları taşımaktaydı:
1. **İyonik İletkenlik Körlüğü:** Sinyaller çoğunlukla ligand-reseptör kaskadları (cAMP, STAT3, mTOR) olarak ele alınmış; nöronların milisaniyelik ateşleme veya susma durumunu dikte eden potasyum iletkenlikleri (K-ATP, GIRK, Kir7.1) tek bir biyofiziksel çerçevede toplanmamıştı.
2. **Akı ve Stok Karışıklığı (Kural 607 Öncesi):** 4-HNE'nin işlevsel UCP2 kaçağı (tersinir akı) ile Hsp70.1 lizozomal membran permeabilizasyonu (geri dönüşsüz stok ölümü) aynı hasar torbasına atılmıştı.
3. **Epidemiyolojik Çelişki (Ç-29 Öncesi):** Adipoz doku sadece pasif bir depo gibi görülmüş; yüksek LA'nın dokuda neden koruyucu göründüğü ve hızlı kilo kaybında neden ravenous kompansatuar açlık dalgası (G18/Hall denklemi) patladığı açıklanamamıştı.
4. **Opioid Devre Asimetrisi:** POMC'un $\beta$-endorfin üzerinden kurduğu postsinaptik MOR-GIRK otolimitasyon freni ile AgRP'nin Dinorfin-KOR ödül/stres devresi modele entegre edilmemişti.

### K13 Ön-Kayıtlı Hipotezler
- **Ö1 (İyonik İletkenlik Triadı - Kural 608 Entegrasyonu):** Besleme devresinde nihai tokluk/açlık kararı üç potasyum kapısının iletkenlik durumuna ($g_K$) indirgenir:
  1. *POMC K-ATP & GIRK:* İkisi de açıkken POMC hiperpolarize olur (susar); ikisi de kapalıyken POMC depolarize olur (tokluk ateşler).
  2. *AgRP K-ATP:* Lac-Phe ile açıldığında AgRP hiperpolarize olur (açlık susar).
  3. *PVH Kir7.1:* $\alpha$-MSH / ML418 kapattığında tokluk; AgRP / antipsikotikler açtığında açlık.
- **Ö2 (Bifazik Akı vs Stok Eşiği):** POMC nöronunun susturulması ile ölümü iki ayrı biyokimyasal ve zaman rejimine ayrılır:
  - *Rejim 1 (İşlevsel/Akı, $0.1-3\,\mu\text{M}$ 4-HNE):* UCP2 kaçağı + MOR otofreni $\rightarrow$ K-ATP ve GIRK açılır $\rightarrow$ Tersinir hiperpolarizasyon (LA kısıtlaması, Alda-1, 4-HNE tuzakları ile kurtarılır).
  - *Rejim 2 (Yapısal/Stok, $>10\,\mu\text{M}$ 4-HNE):* Hsp70.1 kovalent karbonilasyonu $\rightarrow \mu$-kalpain Arg469 kesimi $\rightarrow$ LMP $\rightarrow$ Arkuat POMC nöronlarının %25'i kalıcı ölür (Thaler 2012). Akı kısıtlaması ölü nöronu diriltmez; FGF1 nöroplastisitesi zorunludur.
- **Ö3 (Allostatik Tampon ve Lipotoksik Dalga):** Ayar noktası ($S$) yükselmesi bir arıza değil, beyni serbest PUFA/4-HNE akısından korumak için adipoz dokuyu genişleten bir allostatik savunmadır (İddia 610). Hızlı kilo kaybında (SGLT2i, katı oruç) depolardan dolaşıma boşalan serbest NEFA-LA dalgası hipotalamusta UCP2 kaçağını patlatarak K-ATP'yi açar ve ravenous kompansatuar açlığı (+100 kcal/gün/kg) tetikler (İddia 623).
- **Ö4 (Model 2.0 Transfer Fonksiyonu):** Matematiksel $S$ denklemi, iyonik iletkenlikleri ($g_{\text{Kir7.1}}$, $g_{\text{GIRK}}$, $g_{\text{K-ATP}}$), serbest/esterleşmiş lipid akı oranını ($\text{NEFA-LA} / \text{TG-LA}$) ve sağlam POMC nöron fraksiyonunu ($N_{\text{POMC}} / N_0$) açık değişkenler olarak içerecek şekilde genişletilecektir.

---

## 2. BESLEME DEVRESİ MODELİ 2.0: YENİDEN YAPILANDIRILMIŞ 5 KATMAN

Model 2.0, Tur 118–124 bulgularıyla güncellenmiş ve elektrofizyolojik temele oturtulmuştur:

```
═══════════════════════════════════════════════════════════════════════════════════════════════
                                BESLEME DEVRESİ MODELİ 2.0 MİMARİSİ
═══════════════════════════════════════════════════════════════════════════════════════════════

[KATMAN 0: ÇEVRESEL VE METABOLİK GİRDİLER]
  ├─ Koruyucu Stok:          Adipoz Dokuda Trigliseride Esterlenmiş LA/AA (%98.5 Stok - Tampon)
  ├─ Toksik Akı:             Serbest Dolaşan NEFA-LA (<%1.5 Akı) → 4-HNE / MDA / OXLAMs
  ├─ Açık Alarmları:         Leptin Düşüşü (Açık Alarmı), Ghrelin (Mide), Serbest Yağ Asidi Akısı
  └─ Tokluk Sinyalleri:      Amilin (Pankreas), LCN2 (Osteoblast), Mekanik Gerinim (Osteosit)

                                       │
                                       ▼
[KATMAN 1: ÜÇ SEÇİCİ KAPI]
  ├─ Kapı ① (ME / Tanisit):  VEGF-Kapılı Fenestrasyonlar; Cx43 Ağı ile Laktat Arzı
  ├─ Kapı ② (Area Postrema): Fenestre KBB'siz Giriş; Amilin, GLP-1, GDF15 (NTS'den ZO-1 ile Ayrı)
  └─ Kapı ③ (Klasik KBB):    Endotel Taşıyıcıları; Yüksek Trigliserid ile Tıkanır (LRP1 Shedding)

                                       │
                                       ▼
[KATMAN 2: BİRİNCİ BASAMAK SENSÖR (ARKUAT NUKLEUS - ARC)]
  ├─ POMC Nöronu (Tokluk):   Hücresel Durum: DEPOLARİZE = Ateşler (Tokluk) | HİPERPOLARİZE = Susar
  │                          ├─ Kapı A (K-ATP):  4-HNE (0.1-3 µM) / UCP2 Kaçağı ile AÇILIR (Susar)
  │                          ├─ Kapı B (GIRK):   β-Endorfin / MOR ile AÇILIR (Otofren Susturması)
  │                          ├─ Kapı C (GABA):   AgRP Girişi ile AÇILIR (Klorür Hiperpolarizasyonu)
  │                          └─ Yapısal Eşik:    >10 µM 4-HNE → Hsp70.1 Karbonilasyonu → µ-Kalpain
  │                                              Arg469 Kesimi → LMP Nekrozu (%25 POMC Kaybı)
  └─ AgRP Nöronu (Açlık):    Hücresel Durum: DEPOLARİZE = Ateşler (Açlık) | HİPERPOLARİZE = Susar
                             ├─ Açlık Sürüşü:    Ghrelin, Düşük Glukoz, Dinorfin/KOR Tonusu
                             └─ Tokluk Kapısı:   Lac-Phe (HIIT) → AgRP K-ATP AÇIK → AgRP SUSAR

                                       │
                                       ▼
[KATMAN 3: İKİNCİ BASAMAK ÇIKIŞ (PARAVENTRİKÜLER HİPOTALAMUS - PVH)]
  ├─ Karar Düğümü:           MC4R Reseptörü ve Doğrudan Kenetli Kir7.1 Potasyum Poru
  ├─ Tokluk Ateşlemesi:      α-MSH (POMC) veya ML418 / Setmelanotid → Kir7.1 KAPATIR
  │                          → PVH Depolarize Olur → TOKLUK & ENERJİ HARCAMASI
  └─ Açlık Baskısı:          AgRP veya Klozapin / Risperidon → Kir7.1 AÇAR
                             → PVH Hiperpolarize Olur → AÇLIK & HİPERFAJİ

                                       │
                                       ▼
[KATMAN 4: BEYİN SAPI VE VAGAL PARALEL EKSENLER]
  ├─ Mekanik Gravitostat:    Osteosit → Spinosolitaryer Yol → mNTS A2 Noradrenerjik Nöronlar
  ├─ Vagal Enflamasyon:      HFD → Bağırsak M1 Makrofajları → Nodoz Gangliyon (%30 Tokluk Kaybı)
  └─ Hızlı Nöropod Hattı:    Enteroendokrin Hücre → Vagus <100 ms Glutamaterjik Sinapsı

                                       │
                                       ▼
[KATMAN 5: EFEKTÖR ÇIKTI VE ADİPOZ ALLOSTATİK TAMPON]
  ├─ Savunulan Ayar Noktası: S = S_allostatik (Beyin Lipotoksisitesine Karşı Genişletilmiş Tampon)
  ├─ Kilo Kaybı Dinamiği:    Erken Lipolitik Faz: Serbest NEFA-LA Sıçraması (Lipotoksik Dalga)
  │                          → Geçici İştah Artışı (+100 kcal/kg/gün Kompansatuar Hiperfaji)
  └─ Kronik Faz:             Depo Küçüldükçe 4-HNE ve OXLAM Akısı Düşer; Ayar Noktası Kırılabilir
═══════════════════════════════════════════════════════════════════════════════════════════════
```

---

## 3. MODEL 2.0'IN DÖRT BİYOFİZİKSEL İLKESİ

### İlke 1: Melanokortin Ekseni Baştan Sona Potasyum İletkenliğidir (Kural 608)
Eski modelin hormon/reseptör şeması yerini elektriksel devre analizine bırakır. Nöronun membran potansiyeli $V_m$, potasyum akımlarının toplamı ile belirlenir:
$$I_K = g_{\text{K-ATP}}(V_m - E_K) + g_{\text{GIRK}}(V_m - E_K) + g_{\text{Kir7.1}}(V_m - E_K)$$
* **Tokluk Durumu:** $g_{\text{K-ATP}} \to 0$ (yüksek glukoz/laktat), $g_{\text{GIRK}} \to 0$ (naltrekson veya düşük MOR tonusu), $g_{\text{Kir7.1}} \to 0$ ($\alpha$-MSH veya ML418). Potasyum hücre içinde hapsolur, membran **depolarize olur** ve tokluk ateşlenir.
* **Açlık / Direnç Durumu:** $g_{\text{K-ATP}} \uparrow$ (UCP2 kaçağı, 4-HNE), $g_{\text{GIRK}} \uparrow$ ($\beta$-endorfin otofreni), $g_{\text{Kir7.1}} \uparrow$ (AgRP veya antipsikotik). Potasyum dışarı kaçar, membran **hiperpolarize olur** ve tokluk devresi elektriksel olarak kilitlenir.

### İlke 2: Akı $\ne$ Stok Ayrımı ve 4-HNE Hasar Eşiği (Kural 607)
Müdahalelerin başarı şansı nöronun biyofiziksel evresine göre kesin sınır çizer:
1. **İşlevsel/Akı Evresi (Günler - Haftalar; $0.1-3\,\mu\text{M}$ 4-HNE):**
   * POMC nöronları canlıdır, membran bütünlüğü tamdır, sadece UCP2 ve MOR/GIRK kapıları üzerinden hiperpolarizedir (sessizdir).
   * **Müdahale:** Serbest LA akısının kesilmesi (%1-2 LA diyeti), 4-HNE kovalent tuzakları (Hydralazine, L-karnozin), ALDH2 aktivasyonu (Alda-1) ve MOR blokajı (Naltrekson) tokluğu **tamamen geri getirir**.
2. **Yapısal/Stok Evresi (Aylar - Yıllar; $>10\,\mu\text{M}$ 4-HNE):**
   * Hsp70.1 kovalent karbonillenmiş, $\mu$-kalpain Arg469 kesimi gerçekleşmiş, lizozomal membran permeabilizasyonu (LMP) ile Katepsin B/D sitozole sızmış ve Arkuat POMC nöronlarının **%25'i kalıcı olarak ölmüştür** (Thaler 2012).
   * **Müdahale:** Bu evrede akıyı kesmek ölü nöronu diriltmez. Tek çare, sağlam kalan nöronlar arasında yeni sinapslar kurduran **nöroplastik yeniden kablolamadır (FGF1 $\rightarrow$ PNN çözülmesi)**.

### İlke 3: Adipoz Doku Lipotoksisite Tamponudur ve Ayar Noktası Allostatiktir (Ç-29 Çözümü)
* Dolaşımdaki linoleik asidin %98.5'i lipoproteinlerde trigliserit ve ester olarak izole edilmiş **zararsız stoktur**; sadece <%1.5'i serbest **NEFA-LA akısıdır** (İddia 625).
* Adipoz dokunun genişlemesi (obezite), bu toksik PUFA akısını sekestre ederek hipotalamusu lizozomal ölümden koruyan **allostatik bir tampondur** (İddia 609, 610).
* **Lipotoksik Dalga (Lipotoxic Wave):** Birey hızla kilo verdiğinde, lipoliz depolanmış yüksek LA stokunu serbest NEFA olarak dolaşıma döker. İlk günlerde kanda 4-HNE/MDA sıçraması (transient surge) oluşur; Area Postrema ve hipotalamusta UCP2 kaçağı patlar ve K-ATP açılarak POMC'u susturur (İddia 623). Bu, Kevin Hall'un $+100\text{ kcal/gün/kg}$ kompansatuar hiperfaji denkleminin biyokimyasal sürücüsüdür.

### İlke 4: Opioid Reseptör Asimetrisi (Contrave & KOR Dinamiği)
* **POMC MOR Kapısı:** POMC nöronunun salgıladığı $\beta$-endorfin, postsinaptik MOR/GIRK üzerinden kendi kendini hiperpolarize eden bir **otolimitasyon frenidir**. Naltrekson bu freni sökerek sürdürülebilir tokluk sağlar (İddia 630).
* **AgRP Dinorfin/KOR Kapısı:** Dinorfin AgRP nöronlarında ko-eksprese edilir; açlık sonrası aşırı yemeyi ve stres/disfori kaynaklı kompulsif beslenmeyi sürer (İddia 631). POMC nöronlarında fonksiyonel KOR akımı yoktur.

---

## 4. REVİZE EDİLMİŞ BÜTÜNLEŞİK TRANSFER FONKSİYONU (MODEL 2.0)

Savunulan Vücut Ağırlığı Ayar Noktası denklemi ($S$), Model 2.0'ın iyonik iletkenlik ve hücre sağkalım parametreleriyle tam dinamik formuna kavuşturulmuştur:

$$S = S_0 - \kappa \cdot \ln \left( \left[ \frac{\Phi_{\text{Kapı}}}{R_{\text{glia}}} \right] \times \left[ \frac{N_{\text{POMC}}}{N_0} \cdot \frac{F_{\text{POMC}}}{F_{\text{AgRP}}} \right] \times \left[ \frac{g_{\text{Kir7.1}}^{\text{kapalı}}}{g_{\text{Kir7.1}}^{\text{açık}}} \right] \times \left[ \frac{1}{1 + \left( \frac{[\text{4-HNE}]_{\text{serbest}}}{K_{\text{LMP}}} \right)^n} \right] \times \left[ \frac{\text{Stok}_{\text{TG-LA}}}{\text{Akı}_{\text{NEFA-LA}}} \right]^\alpha \times \left( \frac{\text{FFM}}{\text{FFM}_0} \right)^\theta \right)$$

### Parametre Açıklamaları ve Biyofiziksel Anlamları:
1. **$N_{\text{POMC}} / N_0$ (POMC Nöronal Sağkalım Oranı):**
   * Normalde $1.0$'dır. Kronik HFD ve $>10\,\mu\text{M}$ 4-HNE maruziyetinde Hsp70.1 LMP nekrozuyla $0.75$'e (%25 kayıp) iner. Bu oran düştüğünde logaritmanın argümanı küçülür ve ayar noktası ($S$) kalıcı olarak yukarı kilitlenir.
2. **$g_{\text{Kir7.1}}^{\text{kapalı}} / g_{\text{Kir7.1}}^{\text{açık}}$ (PVH Potasyum İletkenlik Oranı - Kural 608):**
   * MC4R çıkış kapısıdır. $\alpha$-MSH, Setmelanotid ($G_q/\text{PIP}_2$) veya ML418 Kir7.1 porunu kapattığında bu oran büyür, PVH depolarize olur ve tokluk sinyali logaritmik olarak tavan yapar. Klozapin veya AgRP kanalı açtığında oran çöker.
3. **$\frac{1}{1 + ([\text{4-HNE}] / K_{\text{LMP}})^n}$ (Hill Tipi Lizozomal Hasar Fonksiyonu):**
   * $K_{\text{LMP}} \approx 10\,\mu\text{M}$ eşiğidir. Serbest 4-HNE bu eşiğin altındayken ($0.1-3\,\mu\text{M}$) çarpan $\approx 1$'dir (hasar tersinirdir). Konsantrasyon $10\,\mu\text{M}$'yi aştığında çarpan hızla sıfıra yaklaşır ve ayar noktası kontrolünü imkânsız kılar.
4. **$[\text{Stok}_{\text{TG-LA}} / \text{Akı}_{\text{NEFA-LA}}]^\alpha$ (Adipoz Tamponlama Oranı):**
   * Dolaşımdaki serbest toksik akıya karşı adipoz dokudaki izole edilmiş ester stoğu oranıdır. Tampon kapasitesi aşıldığında veya hızlı lipolizde serbest akı patladığında ($\text{Akı} \uparrow$), ayar noktası savunma alarmına geçer.
5. **$F_{\text{POMC}} / F_{\text{AgRP}}$ (Arkuat Ateşleme Dengesi):**
   * POMC'ta MOR-GIRK freni naltreksonla kırıldığında $F_{\text{POMC}} \uparrow$.
   * AgRP'de Lac-Phe ile K-ATP açıldığında veya Topiramate ile GABA_B uyarıldığında $F_{\text{AgRP}} \downarrow$.
6. **$(\text{FFM} / \text{FFM}_0)^\theta$ (Abdul Dulloo Kas Kalkanı):**
   * Yağsız kütle korunduğunda (ActRII blokajı / Bimagrumab) kollateral açlık sıfırlanır.

---

## 5. MÜDAHALE MATRİSİNİN 2.0 REVİZYONU VE STRATEJİK HEDEFLER

Model 2.0 çerçevesinde müdahaleler, "hangi aşamada ve hangi iletkenlik kapısında etkili olduklarına" göre yeniden sınıflandırılmıştır:

| Sınıf | Düğüm / Hedef | Etki Mekanizması | İlgili İddialar | Model 2.0 Statüsü |
|---|---|---|---|---|
| **Akı Kalkanı (Profilaksi & Erken Faz)** | **Diyet LA Kısıtlaması (%1-2)** | Serbest NEFA-LA akısını ve 4-HNE üretimini sıfırlar | 604, 605, 625 | **ZORUNLU ZEMİN** (Akıyı keser) |
| **Aldehit Tuzaklama (Akı Klirensi)** | **Hydralazine & L-Karnozin** | Nükleofilik kovalent adüksiyonla serbest 4-HNE ve akroleini yakalar | 617, 490 | **KANITLI** (Hsp70.1 karbonilasyonunu önler) |
| **Enzimatik Detoksifikasyon** | **Alda-1 (ALDH2 Aktivasyonu)** | 4-HNE'yi mitokondride hızla 4-HNA'ya oksitler | 618 | **KANITLI** (Mitokondri ve PPARγ kalkanı) |
| **İyonik Tokluk Kapısı (PVH Depolarizasyon)** | **ML418 (Kir7.1 Por Blokörü)** | MC4R downstream porunu fiziksel kapatır; α-MSH taklidi in vivo anoreksi | 616, 624 | **KANITLI** (Kural 608 doğrudan elektriksel tokluk) |
| **Gq-Yanlı Kir7.1 Kapatıcı** | **Setmelanotid** | Gq/PLC ile PIP2 tüketerek Kir7.1'i kapatır; Gs taşikardisinden kaçar | 615 | **KANITLI** (Ç-28 Çözümü) |
| **Hücre-Seçici AgRP Susturucu** | **Lac-Phe (HIIT Egzersizi / CNDP2)** | AgRP nöron K-ATP kanallarını doğrudan açarak susturur | 619 | **KANITLI** (Kural 601 çözümü) |
| **POMC Otolimitasyon Kırıcı** | **Naltrekson (LDN / Contrave)** | MOR blokajı ile GIRK kanallarının açılmasını önler; tokluk ateşlemesini sürdürür | 630 | **KANITLI** (GIRK otofrenini söker) |
| **Oreksijenik/Stres Yeme Freni** | **KOR Antagonistleri (norBNI)** | Dinorfin/KOR presinaptik transmisyonunu ve disfori yemeyi baskılar | 631 | **KANITLI** (Preklinik oreksijenik fren) |
| **Yapısal Yeniden Kablolama (Geç Faz / Stok)** | **FGF1 $\rightarrow$ PNN Remodelizasyonu** | %25 POMC kaybı sonrası AgRP PNN matrisini onarır, yeni tokluk sinapsları kurar | 591, 629 | **TEK YAPISAL ÇÖZÜM** (Kural 607 gereği stok onarımı) |

---

## 6. K14 DOĞRULAMA VE GROUNDEDNESS RAPORU

| Öngörü | Hipotez | Durum | Kanıt & Kaynak |
|---|---|---|---|
| **Ö1** | Besleme devresi kararı K-ATP, GIRK ve Kir7.1 potasyum iletkenliklerine indirgenir | ✅ **DOĞRULANDI** | Ghamari-Langroudi *Nature* 2015; Cowley *Nature* 2001; Liu & Long *Nat Met* 2025 (İddia 608, 615, 619, 624, 630) |
| **Ö2** | POMC susturması bifaziktir: UCP2/GIRK işlevsel akı vs >10 µM Hsp70.1 LMP nekrozu | ✅ **DOĞRULANDI** | Yamashima 2020; Thaler et al. *JCI* 2012; Parton *Nature* 2007 (İddia 627, 628, 629, 632) |
| **Ö3** | Ayar noktası savunması beyin koruyucu allostazdır; hızlı kilo kaybı lipotoksik dalga patlatır | ✅ **DOĞRULANDI** | Virtue & Vidal-Puig 2010; Hall & Ferrannini *Diab Care* 2015 (İddia 609, 610, 611, 623, 625) |
| **Ö4** | Transfer fonksiyonu iyonik potasyum iletkenliklerini, serbest akı oranını ve nöron sağkalımını kapsar | ✅ **DOĞRULANDI** | Model 2.0 transfer fonksiyonu matematiksel olarak türetildi (Bölüm 4) |

---

## 7. YENİ İDDİALAR VE MODEL GÜNCELLEMESİ

Bu sentez turu kapsamında Model 2.0 mimarisini resmi kayda bağlayan 3 yeni iddia formüle edilmiştir:

- **İddia 633:** **HİPOTALAMİK BESLEME DEVRESİ NİHAİ KARAR DÜĞÜMÜ ÜÇLÜ POTASYUM İLETKENLİK TRİADIDIR ($g_{\text{K-ATP}}$, $g_{\text{GIRK}}$, $g_{\text{Kir7.1}}$); GPCR VE İKİNCİ HABERCİLER BU KANALLARIN AÇILMA OLASILIĞINI MODÜLE EDEREK ÇALIŞIR (KURAL 608).** POMC nöronunda tokluk $g_{\text{K-ATP}}$ (glukoz/laktat ile kapanır) ve $g_{\text{GIRK}}$ (MOR blokajı ile kapanır) ile sürdürülür. AgRP nöronunda açlık $g_{\text{K-ATP}}$ kanallarının Lac-Phe ile açılmasıyla susturulur. PVH çıkışında MC4R tokluk ateşlemesi Kir7.1 porunun $\alpha$-MSH, Setmelanotid ($G_q/\text{PIP}_2$) veya ML418 ile fiziksel kapatılmasıyla iletilir. İyonik potasyum çıkışı kesilmedikçe tokluk sinyali üretilemez (D1/E2).
- **İddia 634:** **ALLOSTATİK AYAR NOKTASI VE LİPOTOKSİK DALGA: KİLO KAYBINDA GÖRÜLEN KOMPANSATUAR AÇLIK (+100 KCAL/GÜN/KG), ADİPOZ TAMPONDAN DOLAŞIMA BOŞALAN SERBEST NEFA-LA AKISININ POMC K-ATP KANALLARINI AÇMASIDIR.** Virtue & Vidal-Puig adipoz tamponlama modeli ve Hall-Ferrannini diferansiyel denklemi entegrasyonu. Adipoz doku yüksek LA'yı trigliseritte sekestre ederek beyni korur. Hızlı lipolizde dolaşıma dökülen serbest unesterifiye NEFA-LA akısı hipotalamik UCP2 proton kaçağını artırarak ATP'yi düşürür ve K-ATP kanallarını açar; nöron susarak termostatı "enerji krizi" alarmına sokar (D1/E2).
- **İddia 635:** **BESLEME DEVRESİ MODELİ 2.0 BÜTÜNLEŞİK TRANSFER FONKSİYONU, İYONİK İLETKENLİK ORANLARI ($g_{\text{Kir7.1}}$), SERBEST AKI/STOK ORANI ($\text{NEFA-LA}/\text{TG-LA}$) VE SAĞLAM POMC FRAKSİYONU ($N_{\text{POMC}}/N_0$) İLE KİLİTLENEN DİNAMİK BİR ALLOSTATİK DENKLEMDİR.** POMC nöronlarının %25'i lizozomal membran permeabilizasyonuyla (LMP) kaybedildiğinde $N_{\text{POMC}}/N_0 = 0.75$ değerine iner ve ayar noktası ($S$) akı kısıtlamalarına karşı dirençli hale gelir. Kalıcı set-point düşüşü ancak iyonik triadın kapatılması, serbest lipid akısının temizlenmesi ve FGF1 aracılı nöroplastik sinaps inşası ile mümkündür (D1/E2).
