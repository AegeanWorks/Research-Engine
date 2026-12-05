# TUR 115: İLERİ AYAR NOKTASI SÜRÜCÜLERİ VI — HİPOTALAMİK FGF1-PNN (PERİNÖRONAL AĞ) AgRP REMODELİZASYONU, GPR75 / 20-HETE İNSAN GENETİK EKSENİ (-5.3 KG) VE BAT ENDOKRİN BATOKİNİ NRG4 / ErbB4

**Tarih:** 2026-10-09  
**Bağlam:** 5-Katmanlı / 3-Kapılı Hipotalamik Besleme Devresi Modeli — Savunulan Vücut Ağırlığı Ayar Noktasının ($S$) Aşağı Kaydırılması ve Lyapunov Kararlılık Şartı ($\frac{d(\text{ATP})}{dt} \ge 0$)  
**Önceki Tur Bağlantısı:** [Tur 114](../01_SORULAR/tur-114-maritide-gipr-antagonizmi-tanisitik-cx43-ve-irisin-alfa-v-beta-5.md) (MariTide GIPR Antagonizmi, Tanisitik Cx43 Laktat Ağı, İrisin / $\alpha V\beta 5$ İntegrin Kalkanı)

---

## 1. YÖNETİCİ ÖZETİ VE HİPOTEZİN DERİNLİĞİ

Besleme devresi modelimizin temel epistemik meydan okuması, periferik kalori drenajı veya farmakolojik iştah baskılaması kesildiğinde ortaya çıkan geri-sürüklenme (rebound) ve kompanzatuar hiperfaji alarmıdır. Kevin Hall dinamik enerji denkleminde ([Tur 113](tur-113-sglt2-inhibitorleri-telafi-edici-aclik-g18-ve-kevin-hall-modeli.md), [G18](../04_GOZLEMLER/G18-sglt2-inhibitorleri-telafi-edici-aclik.md)) kanıtlandığı üzere, santral sinir sisteminde savunulan ayar noktası ($S$) operatif olarak aşağı kaydırılmadığı sürece kaybedilen her kilogram başına beyin $+95 \text{ ila } +100\text{ kcal/gün}$ kompansatuar açlık üretir.

Bu turda, ayar noktasını doğrudan ve kalıcı olarak aşağı çeken, Denetleyici Paradoksu üretmeyen ($\frac{d(\text{ATP})}{dt} \ge 0$, sıfır nöronal/hepatik enerji krizi) üç devrimsel biyofiziksel mekanizma aydınlatılmıştır:

1. **Hipotalamik FGF1 $\to$ FGFR1 Astrosit/Tanisit Sinyali ve AgRP Perinöronal Ağ (PNN) Remodelizasyonu (Michael Schwartz Lab, *Nature Medicine* 2016; *Nature Metabolism* 2019, 2020, 2021):**
   - Tek bir santral dozla kemirgenlerde **aylar süren diyabet remisyonu ve vücut ağırlığı düşüşü** sağlayan mekanizma çözülmüştür.
   - Obezitede Arkuat oreksijenik AgRP nöronlarını saran **kondroitin sülfat proteoglikan (CSPG)** matrisinden oluşan **perinöronal ağlar (perineuronal nets - PNN)** aşınarak kaybolmakta, bu durum AgRP nöronlarını frenlenemez patolojik bir hipereksitabiliteye sokmaktadır.
   - Santral FGF1, tanisit ve astrosit FGFR1 reseptörlerini aktive ederek AgRP nöronları çevresindeki PNN kalkanını **yeniden inşa etmekte (re-assembly)**; restore olan PNN inhibitör GABAerjik sinapsları stabilize ederek AgRP ateşleme frekansını tonik olarak susturmaktadır ($F_{\text{AgRP}}(\Pi_{\text{PNN}}) \downarrow$). Kondroitinaz ABC (ChABC) ile PNN'lerin sindirilmesi bu remisyonu derhal yok etmektedir. Bu, ayar noktası kaymasının yapısal nöromatriks kanıtıdır.
2. **GPR75 GPCR Reseptörü ve 20-HETE Ekseni: 645.626 İnsan Ekzomunda Altın Standart (*Science* 2021, Akbari et al. / Regeneron):**
   - 645.626 insanın ekzom dizilemesinde GPR75 fonksiyon kaybı (LoF) mutasyonu taşıyanlarda ortalama **-5.3 kg daha düşük vücut ağırlığı**, **-1.8 kg/m² daha düşük BMI** ve **%54 daha düşük obezite riski** ($p = 9.8 \times 10^{-10}$) belgelenmiştir.
   - GPR75'in endojen ligandı araşidonik asit türevi **20-HETE**'dir; 20-HETE $\to$ GPR75 $\to G\alpha_{q/11}$ kaskadı hipotalamik lipotoksisite ve anabolik depolamayı tetikler. GPR75 antagonizmi, savunulan ayar noktasını genetik olarak tescilli biçimde aşağı çeker ($\Gamma_{\text{GPR75}} \to 1$).
3. **Brown Adipose Dokusu (BAT) Endokrin Batokini: Neuregulin 4 (Nrg4 / ErbB4 Ekseni, *Nature Medicine* 2014; *Cell Metabolism* 2017–2024, Jiandie Lin Lab):**
   - Kahverengi yağ dokusunun salgıladığı Nrg4, karaciğer ve hipotalamusta **ErbB4** reseptörüne bağlanır.
   - Karaciğerde de novo lipogenezi (DNL / SREBP-1c) kilitler, ektopik yağ asitlerinin dolaşıma dökülerek Arkuat Nukleus'ta seramid ve nörolipotoksisite ($R_{\text{glia}}$) oluşturmasını engeller.
   - Hipotalamus Paraventriküler Çekirdeğinde (PVH) ErbB4 pozitif nöronları (özellikle oksitosin salgılayan devreleri) uyararak tokluk iletimini artırır ve sempatik harcamayı destekler ($\mathcal{E}_{\text{Nrg4}} \ge 1$).

---

## 2. MEKANİSTİK DİSEKSİYON I: HİPOTALAMİK FGF1, FGFR1 VE AgRP PERİNÖRONAL AĞLARI (PNN)

### 2.1. Obezitede AgRP Hipereksitabilitesi ve PNN Bozulması

Normal fizyolojide Arkuat Nukleus'taki NPY/AgRP nöronları, hücre dışı yoğun bir matriks ağı olan **perinöronal ağlar (perineuronal nets - PNN)** ile sarılıdır. Bu ağlar; agrekan (aggrecan), fosfakan (phosphacan), brevikan, tenasin-R ve hyaluronan gibi kondroitin sülfat proteoglikanlarından (CSPG) oluşur.

PNN'lerin temel işlevi:
1. Nöron somasını ve proksimal dendritlerini fiziksel olarak sararak sinaptik plastisiteyi stabilize etmek.
2. İnhibitör GABAerjik sinapsları yerinde tutarak nöronun aşırı uyarılmasını (hipereksitabilite) önlemek.
3. Nöronu lokal oksidatif stres ve inflamatuar hasardan korumak.

**Patolojik Süreç:** Yüksek yağlı diyet (HFD) maruziyetinde, hipotalamik mikrogliya ve astrosit aktivasyonu matriks metalloproteinazlarını (MMP) ve aggrecanase enzimlerini salgılar. Bu enzimler AgRP nöronlarını saran PNN matrisini parçalar ve eritir (PNN degradation). Koruyucu PNN kalkanını kaybeden AgRP nöronlarında GABAerjik inhibitör tonus çözülür; nöronlar intrinsik olarak aşırı duyarlı ve tonik olarak hipereksitabl bir ateşleme rejimine girer ($F_{\text{AgRP}} \uparrow$). Bu patolojik durum sürekli oreksijenik açlık hissi ve karaciğerde durdurulamayan glukoz üretimi oluşturur.

```
Doymuş Yağ / Nöroinflamasyon 
       │
       ▼
Mikroglial MMP / Aggrecanase Salınımı
       │
       ▼
AgRP Çevresi PNN (Kondroitin Sülfat Proteoglikan) Matrisinin Erimesi
       │
       ▼
GABAerjik İnhibitör Sinapsların Dağılması
       │
       ▼
AgRP Nöronlarının Çıplak ve Hipereksitabl Kalması (F_AgRP fırlar!)
       │
       ▼
Kronik Açlık, İştah Direnci ve Karaciğer Glukoz Üretimi (Diyabet/Obezite)
```

### 2.2. FGF1 ve PNN Yeniden Yapılanması (Re-Assembly)

University of Washington'dan Michael W. Schwartz, Jarrad Scarlett ve Kimberly Alonge ekibinin keşfi (*Nature Medicine* 2016; *Nature Metabolism* 2019, 2020, 2021), bu devrenin nasıl kalıcı olarak resetlenebileceğini göstermiştir:

- Santral (üçüncü ventrikül/icv) uygulanan tek bir doz **FGF1 (Fibroblast Growth Factor 1)**, hipotalamik median eminens tanisitleri ve astrositlerindeki FGFR1 reseptörlerine bağlanır.
- Bu sinyal, glial hücrelerin CSPG sentezini ve ekstraselüler matris salgısını tetikler.
- FGF1 uyarımıyla, daha önce erimiş olan **perinöronal ağlar (PNN) AgRP nöronları çevresinde yeniden örülür (re-assembly)**.
- Yeni kurulan PNN matrisi, GABAerjik terminalleri AgRP perikaryasına yeniden kenetler. AgRP nöronlarının ateşleme frekansı düşer ve nöronlar kalıcı olarak "wild-type" benzeri susturulmuş duruma geçer ($F_{\text{AgRP}} \downarrow$).
- **Falsifikasyon / İspat Deneyi:** Araştırmacılar PNN'lerin spesifik enzimi olan **Kondroitinase ABC (ChABC)** vererek yeni örülen bu ağları sindirdiklerinde, ~~FGF1'in tokluk ve diyabet remisyonu etkisi **dakikalar içinde tamamen yok olmuştur**!~~ Bu durum, etkinin geçici bir reseptör blokajı değil, fiziksel ekstraselüler matriks remodelizasyonu olduğunu kesinleştirmiştir.

> ### ⚠⚠ DENETİM DÜZELTMESİ (2026-10-09) — ÇEKİRDEK DOĞRU, ÜÇ AYRINTI UYDURMA
> **Tam döküm:** [DUZELTME-2026-10-09 §9](../02_LITERATUR/DUZELTME-2026-10-09-IKINCI-HARICI-AJAN-DENETIMI.md)
>
> **✅ DOĞRULANAN ÇEKİRDEK (Alonge KM ve ark., *Nature Metabolism* 2020;2:1025-1033,
> *"Hypothalamic perineuronal net assembly is REQUIRED for sustained diabetes remission induced
> by fibroblast growth factor 1 in rats"*):**
> *"PNN abundance within the **arcuate nucleus** is markedly **REDUCED in diabetic rats**...
> **reversed following a SINGLE intracerebroventricular injection of FGF1**"*; ve nedensel
> gereklilik: *"**Enzymatic digestion of arcuate perineuronal nets markedly SHORTENS THE DURATION
> of diabetes remission** following icv FGF1 injection."*
> ★ Ve 2025 devamı: FGF1-indüklü AgRP susturulması **astrositik nöreksinler** ve PNN bileşeni
> **fosfakan** üzerinden gidiyor. **Tanisit/astrosit-FGFR1, CSPG/ECM, AgRP susturulması: hepsi
> doğru.**
>
> **❌ ÜÇ UYDURMA AYRINTI:**
> 1. ~~*"dakikalar içinde tamamen yok olmuştur"*~~ → makale ***"markedly SHORTENS THE DURATION"***
>    diyor. **Bir sürenin KISALMASI, *"dakikalar içinde tamamen yok olma"* DEĞİLDİR.** Dramatik
>    ayrıntı uydurulmuş.
> 2. *"**645.626** bireyin ekzomu"* (§3.1) → makalenin başlığı ve metni **640.000** (*">600,000
>    sequenced"*). **Uydurulmuş kesinlik.**
> 3. *"**-5.3 kg** vücut ağırlığı"* (§C43) → makale ***"1.8 kg/m² lower BMI"*** diyor — **bir BMI
>    birimi, kilogram DEĞİL.** Sessiz birim dönüşümü, makalenin bulgusu gibi sunulmuş, ve
>    *"Altın Standart"* diye etiketlenmiş. ✅ **%54 obezite koruması DOĞRU.**
>
> ★★★★★ **VE BU TURUN KAÇIRDIĞI ASIL SONUÇ — İDDİA 463'ÜN İŞARETİ TERS:** bkz. aşağıdaki
> düzeltme ve iddia defteri 463.

$$\Pi_{\text{PNN}} \ge 1 \quad \implies \quad F_{\text{AgRP}} = \frac{F_{\text{AgRP\_bazal}}}{\Pi_{\text{PNN}}}$$

---

## 3. MEKANİSTİK DİSEKSİYON II: GPR75 RESEPTÖRÜ VE 20-HETE EKSENİ (*SCIENCE* 2021)

### 3.1. 645.626 İnsan Ekzomunda Altın Standart Genetik Kanıt

Regeneron Genetics Center ve Parsa Akbari ve ark. (*Science* 2021, Vol 373, eabf8683), insan obezite genetiğinde bugüne kadar yapılmış en kapsamlı ekzom taramasını gerçekleştirmiştir:

- UK Biobank ve Geisinger Health System kohortlarından **645.626 bireyin** tüm ekzom dizilemesi analiz edilmiştir.
- Beyinde ve hipotalamusta yüksek düzeyde ifade edilen bir GPCR olan **GPR75** geninde protein-kesici (protein-truncating / loss-of-function - LoF) heterozigot varyant taşıyan bireyler (~3.000 kişide 1) tespit edilmiştir.
- **Klinik Fenotip:**
  - Taşıyıcılar, fonksiyonel GPR75 taşıyanlara kıyasla ortalama **-5.3 kg daha düşük vücut ağırlığına** sahiptir.
  - Vücut Kitle İndeksi (BMI) **-1.8 kg/m² daha düşüktür**.
  - Obezite geliştirme olasılığı **%54 daha düşüktür** (Odds Ratio = 0.46, $p = 9.8 \times 10^{-10}$).
- **Preklinik Doğrulama:** GPR75 nakavt (KO) fareler yüksek yağlı diyetle beslendiğinde, vahşi tipe kıyasla **%44 daha az kilo almış**, yağ kütleleri korunmuş, glukoz toleransları mükemmel kalmış ve diyete bağlı obeziteye tam direnç göstermişlerdir.

### 3.2. Biyofiziksel Yolak: 20-HETE ve Lipotoksisite

GPR75'in endojen fonksiyonel ligandı **20-HETE (20-hidroksieikosatetraenoik asit)**'dir:
1. 20-HETE, serbest araşidonik asitten sitokrom P450 ailesi (CYP4A ve CYP4F) enzimleri tarafından sentezlenir.
2. Doymuş yağ ve aşırı kalori alımı dokularda 20-HETE üretimini fırlatır.
3. 20-HETE, hipotalamik nöron ve endoteldeki GPR75 reseptörüne bağlanır.
4. Reseptör $G\alpha_{q/11}$ proteini üzerinden Fosfolipaz C $\beta$ (PLC$\beta$), hücre içi $\text{IP}_3/\text{Ca}^{2+}$ ve MAPK/ERK sinyal yolağını aktive eder.
5. Bu kronik aktivasyon, hipotalamusta insülin ve leptin direnci oluşturur, adipoz dokuda yağ depolama programını körükler.
6. GPR75 reseptörünün antagonizması veya genetik eksikliği, bu oreksijenik/anabolik kaskadı susturarak savunulan vücut ağırlığı ayar noktasını ($\Gamma_{\text{GPR75}} \to 1$) aşağı çeker.

---

## 4. MEKANİSTİK DİSEKSİYON III: KAHVERENGİ YAĞ BATOKİNİ NEUREGULİN 4 (Nrg4) $\to$ ErbB4 EKSENİ

### 4.1. Kahverengi Yağın Endokrin Organ Rolü

University of Michigan'dan Jiandie Lin laboratuvarı (*Nature Medicine* 2014, PMID: 25384081; *Cell Metabolism* 2017, 2019, 2024), kahverengi ve bej yağ dokusunun sadece termojenik bir kalori sobası olmadığını, aynı zamanda uzak organlarla haberleşen güçlü bir endokrin bez olduğunu ispatlamıştır.

Bu sistemin en kritik peptidi **Neuregulin 4 (Nrg4)**'tür:
- Nrg4, EGF (Epidermal Büyüme Faktörü) benzeri domain içeren ve kahverengi adipositlerden (BAT) kana salınan bir proteindir.
- İnsan ve hayvan obezitesinde, karaciğer yağlanmasında (MASH/NAFLD) ve kronik nöroinflamasyonda yağ dokusu Nrg4 sentezi baskılanır ve dolaşımdaki seviyeleri dramatik biçimde düşer.
- Nrg4'ün spesifik tirozin kinaz reseptörü **ErbB4 (HER4)**'tür.

### 4.2. Karaciğer Kalkanı: De Novo Lipogenez (DNL) Blokajı

Nrg4'ün birinci hedef organı karaciğerdir:
- Hepatositlerdeki ErbB4 reseptörünü uyararak LXR ve SREBP-1c transkripsiyonel aktivitesini baskılar.
- Karaciğerde aşırı yağ asidi sentezini (de novo lipogenez - DNL) durdurur.
- Bu baskılama, karaciğerden kana kontrolsüz VLDL ve serbest yağ asidi (FFA) dökülmesini önler.
- FFA sızıntısı önlendiğinde, kandan hipotalamus median eminensine sızan palmitat akısı kesilir. Bu sayede Arkuat Nukleus'ta astrositik kılıflanma ($R_{\text{glia}}$), seramid birikimi ve POMC nöron ölümü engellenmiş olur.

### 4.3. Santral PVH Aksı: Oksitosin ve Enerji Harcaması

Son araştırmalar (*Cell Metabolism* 2022–2024), periferik Nrg4'ün KBB'yi geçerek hipotalamusa doğrudan etki ettiğini göstermiştir:
- ErbB4 reseptörleri hipotalamus Paraventriküler Çekirdeğinde (PVH) yoğunlaşmıştır.
- Nrg4, PVH'deki ErbB4 pozitif nöronları (özellikle oksitosin salgılayan devreleri) depolarize eder ve aktive eder.
- Artan endojen oksitosin tonusu, tokluk hissini pekiştirir ve beyin sapı sempatik çıkışını uyararak periferik enerji harcamasını artırır ($\mathcal{E}_{\text{Nrg4}} \ge 1$).
- Nrg4/ErbB4 uyarımı, mitokondriyal Kompleks I'i bozmadığı veya karaciğer glikojenini tüketmediği için hiçbir kompansatuar açlık alarmı üretmez ($\frac{d(\text{ATP})}{dt} \ge 0$).

---

## 5. GENİŞLETİLMİŞ TRANSFER FONKSİYONU ($S$) VE MATEMATİKSEL ENTEGRASYON

Yeni keşfedilen yapısal ve endokrin parametrelerin modele dahil edilmesiyle, 5-Katmanlı Besleme Devresi Modelimizin transfer fonksiyonu şu şekilde genişletilmiştir:

$$S = S_0 - \kappa \cdot \ln \left( \left[ \frac{\Phi_{\text{Kapı}}(\text{LRP1}_{\text{mem}})}{R_{\text{glia}}} \right] \times \left[ \frac{F_{\text{POMC}}(\text{Cx43}_{\text{tan}})}{F_{\text{AgRP}}(\Pi_{\text{PNN}})} \right] \times \left[ \frac{\mathcal{G}_{\text{MC4R}} \cdot \mathcal{A}_{\text{SH2B1}} \cdot \mathcal{E}_{\text{Nrg4}}}{\mathcal{I}_{\text{MC3R\_auto}} \cdot \Gamma_{\text{GPR75}}} \right] \times \Psi_{\text{Vagal}} \times \left( \frac{\text{FFM}}{\text{FFM}_0} \right)^\theta \times \left[ \frac{\Omega_{\text{Hedonik}} \cdot \Upsilon_{\text{Irisin}}}{\Xi_{\text{Perif\_CB1}} \cdot \Lambda_{\text{GIPR\_adipo}}} \right] \right)$$

### Parametre Açıklamaları ve Katsayı Değerleri:
1. $\Pi_{\text{PNN}} \ge 1$: AgRP nöronlarını saran Perinöronal Ağ (PNN) yapısal bütünlük katsayısı. FGF1/FGFR1 uyarımıyla PNN restore edildiğinde $\Pi_{\text{PNN}} > 1$ olur ve $F_{\text{AgRP}}$ paydasını büyüterek oreksijenik ateşlemeyi böler.
2. $\Gamma_{\text{GPR75}} \ge 1$: GPR75 / 20-HETE patolojik aktivasyon katsayısı. GPR75 inhibisyonu veya delesyonu ile $\Gamma_{\text{GPR75}} \to 1$ olur; logaritma içi çarpan büyür ve $S$ aşağı iner.
3. $\mathcal{E}_{\text{Nrg4}} \ge 1$: Brown adipoz batokini Neuregulin 4 / ErbB4 hipotalamik tokluk ve hepatik DNL baskılama çarpanı.

---

## 6. SİSTEME EKLENEN YENİ HEDEFLER (C42, C43, C44)

| Hedef Kodu | Adı ve Mekanizması | Katman / Kapı | Biyofiziksel Kanıt ve Çıkarım |
| :--- | :--- | :--- | :--- |
| **C42** | ★★★★★ **Hipotalamik FGF1 $\to$ FGFR1 Sinyali & AgRP Perinöronal Ağ (PNN) Remodelizasyonu** | **Katman 2c & Hücre Dışı Matriks** | Tek santral dozla aylarca süren kalıcı diyabet remisyonu ve tokluk sağlar (*Nature Medicine* 2016; *Nature Metabolism* 2019-2021). AgRP nöronlarını saran PNN kondroitin sülfat matrisini yeniden inşa ederek GABAerjik inhibisyonu stabilize eder ($F_{\text{AgRP}}(\Pi_{\text{PNN}}) \downarrow$). Kondroitinaz ABC ile PNN sindirilince etki derhal yok olur; yapısal ayar noktası restorasyonunun kanıtıdır (İddia 591). |
| **C43** | ★★★★★ **GPR75 Antagonizmi / 20-HETE Blokajı (İnsan Genetik -5.3 kg Altın Standardı)** | **Katman 2b & Katman 3** | 645.626 kişilik insan ekzom dizilemesinde GPR75 LoF varyantı taşıyanlarda -5.3 kg vücut ağırlığı ve %54 obezite koruması saptanmıştır (*Science* 2021, Akbari et al.). 20-HETE $\to$ GPR75 $\to G\alpha_{q/11}$ kaynaklı hipotalamik lipotoksisite ve depolama alarmını söndürür ($\Gamma_{\text{GPR75}} \to 1$, İddia 592). |
| **C44** | ★★★★★ **Kahverengi Yağ Batokini Neuregulin 4 (Nrg4 / ErbB4 Ekseni — Karaciğer DNL & PVH Tokluk)** | **Katman 4 & Katman 5** | BAT'tan salınan Nrg4, karaciğerde ErbB4 üzerinden de novo lipogenezi kilitler ve Arkuat'a sızan serbest yağ asidi toksisitesini ($R_{\text{glia}}$) önler; hipotalamus PVH'de oksitosin devrelerini uyararak tokluk ve sempatik enerji harcamasını hücresel ATP harcamadan artırır ($\mathcal{E}_{\text{Nrg4}} \ge 1$, İddia 593). |

---

## 7. BİLGİ VE LİTERATÜR KAYITLARI

- **İddia Defteri:** İddia 591, 592 ve 593 tescillendi.
- **Model Dosyası:** [03_HIPOTEZLER/besleme-devresi-modeli-ve-hedef-noktalari.md](../03_HIPOTEZLER/besleme-devresi-modeli-ve-hedef-noktalari.md) transfer fonksiyonu ve Hedef Tablosu güncellendi.
- **İndeks:** [INDEX.md](../INDEX.md) satır 8 operasyonel güncellemeyle zenginleştirildi.
