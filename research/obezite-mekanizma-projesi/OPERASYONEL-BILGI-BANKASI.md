# ⚙ OPERASYONEL BİLGİ BANKASI — pahalıya öğrenilmiş teknik gerçekler

**Ayrıldığı tarih:** 2026-10-09 · **Kaynak:** `INDEX.md` §4 (satır 420-548)
**Yetki:** [PROTOKOL-BAGLAM.md](PROTOKOL-BAGLAM.md) §5.3 · **Katman: K1**

> ⛔ **KURAL 7: silinmedi, yer değiştirdi** (129 satır / 16.5 KB).
> ⚠⚠ **NHANES / betik / veri işine girmeden ÖNCE bu dosyayı aç.** Buradaki her satır, bir
> ajanın saatini yemiş bir tuzaktır.
>
> ★ **Tamamlayıcı:** grep desenleri, PowerShell 5.1 tuzakları, büyük dosya okuma ve
> **künye doğrulama (Europe PMC)** reçeteleri → **[PROTOKOL-BAGLAM.md §4](PROTOKOL-BAGLAM.md)**.
>
> **Yeni operasyonel gerçek öğrenildiğinde buraya yazılır** (INDEX §A.2).

## 4. ⚙ OPERASYONEL BİLGİ BANKASI

> **Bu bölümün varlık sebebi:** Aşağıdaki gerçeklerin her biri **hata yaparak** öğrenildi. Yeniden keşfetmek pahalı.

### 4.1 NHANES indirme — bilinmesi zorunlu

| Konu | Gerçek |
|---|---|
| **Doğru URL kalıbı** | `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{yil}/DataFiles/{dosya}.xpt` |
| **⚠ Yanlış kalıp** | `/Nchs/Nhanes/{yil}/{DOSYA}.XPT` → **HTTP 200 döner ama ~20 KB hata sayfasıdır.** Sessizce bozuk veri üretir |
| **Koruma** | `MIN_BAYT = 50_000` — bundan küçük her yanıt hatadır ([nhanes.py:46](07_ANALIZ/betik/nhanes.py#L46)) |
| **⚠ HEAD güvenilmez** | `Content-Length: 20` döndürür (gzip). Dosya varlığı **streaming GET + XPT imza kontrolü** ile sınanır: ilk baytlar `HEADER RECORD*******LIBRARY HEADER RECORD` olmalı. `Accept-Encoding: identity` gerekli |
| **Dosya adlandırma** | `{onek}{temel}{ek}` — 1999-2000'de **sonek yok**; 2001'den itibaren `_B`, `_C`, … ; **2017-Mar2020 birleşik döngüsü `P_` ÖNEKİ alır** (`P_DEMO`), sonek almaz |
| **Kodlama** | DEMO değişken etiketlerinde geçersiz bayt (0x92) var. Çözüm: `(None, "latin1", "cp1252")` sırayla denenir |
| **⚠⚠ SEQN YENİDEN ATANMASI** | CDC, `P_` (2017–Mar 2020) dosyaları için **SEQN'leri yeniden atamıştır**: 2017-2018 → 93 703–102 956, 2017-Mar2020 → **109 263–124 822**, kesişim **0**. `P_` dosyası 2017-2018 katılımcılarını **zaten içerir**, ama farklı ID'lerle. Sonuç: **"benzersiz SEQN" kontrolü çift sayımı YAKALAYAMAZ** (analitik örneklemin ~%8'i). → Birleşik VT'de **`KANONIK_SERI` bayrağı** var; havuzlanmış/eğilim analizi `vt[vt.KANONIK_SERI]` ile filtreler. Bulunuş: [VA-02f](07_ANALIZ/betik/va02f_mukerrer_kontrol.py) |
| **`P_DXX` YOK** | CDC'de 404. 2017-2018 DXA verisi **yalnızca `DXX_J`'de**. Bu yüzden çakışan döngünün satırları silinemez, yalnızca bayraklanır |
| **CDC PDF'leri** | `Invoke-WebRequest` `/nchs/data/...` PDF'lerinde **403** verir. Çözüm: WebFetch ile indir (ikiliyi kaydeder), sonra `pypdf` ile yerelde ayrıştır. `pdftoppm` bu makinede yok |
| **⚠⚠⚠ DOSYA ADI TAHMİN ETME — CDC'NİN LİSTESİNİ OKU** | **En pahalı ders.** CDC paralel/hızlı istekleri **sessizce reddediyor** ve bu **yanlış negatif** üretir. 16 iş parçacığında 63 kavramın 45'i "yok" göründü. **4 iş parçacığına indirince bile sınanan 16 dosyanın 13'ü hâlâ yanlış negatifti.** Üstelik koyduğum akıl sağlığı kontrolü **işe yaramadı: kontrol dosyası (`DR1TOT`) zaten yereldeydi, yani ÖNBELLEK KISITLAMAYI MASKELEDİ.** → **Çözüm: ad tahmin etme.** [nhanes_katalog.py](07_ANALIZ/betik/nhanes_katalog.py) CDC'nin 5 bileşen listeleme sayfasını okuyup **1 598 dosyanın yetkili listesini** çıkarır (`cikti/nhanes_resmi_katalog.csv`). Dosya varlığı sorusu bu katalogdan cevaplanır, ağdan değil |
| **Akıl sağlığı kontrolü kuralı** | Bir keşfin doğruluğunu sınayan kontrol dosyası **yerelde bulunmayan** bir dosya olmalı — yoksa önbellek testi geçersiz kılar |

### 4.2 Eski (legacy) NHANES sabit genişlikli dosyalar

Konumlar **1-indeksli ve kapsayıcı** (SAS tarzı). Hepsi doğrulanmış:

| Anket | Dosya | Kritik sütunlar |
|---|---|---|
| NHANES I | tape 4111 | `SEQN 1-5 · SEX 104 · AGE 144-145 · W_ALL65 176-181 · STRATA 194-195 · PSU 196-198 · KG100 260-264 · CM10 266-269` |
| NHANES II | tape 5301 | `SEQN 1-5 · EXAMSTAT 36 · **SEX 55** · AGE 190-191 · WT_FINAL 282-287 · STRATA 324-325 · PSU 326 · KG100 412-416 · CM10 418-421` |
| NHANES III | adult / exam / lab.dat | adult: `SEQN 1-5 · HSSEX 15 · HSAGEIR 18-19 · SDPPSU6 43 · SDPSTRA6 44-45 · WTPFEX6 61-69` · exam: `BMPBMI 1524-1527` · lab: `GHP 1861-1864 · G1P 1866-1870 · I1P 1918-1923 · UAP 1749-1752 · CRP 1667-1671` |

> **⚠ NHANES II cinsiyet tuzağı:** Kodlamada **255. konum "Q4 SEX" diye etiketli ama YANLIŞ** — %81 erkek verir. Doğrusu **55**. Doğrulama yöntemi: cinsiyete göre boy (174.6 vs 161.1 cm) ve ağırlık (77.8 vs 66.4 kg) Tur 01 referans değerleriyle eşleşmeli.

### 4.3 Değişken adı kayması (döngüden döngüye)

| Kavram | Tuzak |
|---|---|
| **HDL** | Üç ad: `LBDHDL` (1999–2002) · **`LBXHDD` (2003–2004)** · `LBDHDD` (2005+). Tek ad ararsan 2003–04 sessizce kaybolur |
| **Trigliserit** | 2021–2023'te **`LBXTLG`** |
| **İnsülin** | Dosyası `GLU`'dan `INS`'e taşındı |
| **CRP** | NHANES III mg/dL → **×10** ile mg/L'ye çevrilir |
| **DXA** | 1999–2006 dosyaları **5 imputasyonlu yığın**; yalnızca **`_MULT_ == 1`** alınır, yoksa n beş katına çıkar |
| **α-klotho** | Sütun **`SSKLOTH`** (`LBXKL` değil). SSKL dosyalarında **ayrı ağırlık yok** → MEC ağırlığı kullanılır (sınırlama olarak raporlanır) |
| **Diyet dosyası** | **`DRXTOT`** (1999–2002) → **`DR1TOT`** (2003+). Besinler de yeniden adlandı: `DRXTNIAC`→`DR1TNIAC`, `DRXTKCAL`→`DR1TKCAL`, `DRXTVB1`→`DR1TVB1` |
| **⚠ Diyet ağırlığı** | **`WTDRD1`** (MEC ağırlığı **DEĞİL**); 2017-Mar2020'de **`WTDRD1PP`**. 3.2 yıllık olduğu için 2 yıllık tabana getirmek üzere **/1.6** ölçeklenir |
| **⚠ Geri çağırma durumu** | **1999-2000'de bu değişken HİÇ YOK**; 2001-02 `DRDDRSTZ`; 2003+ `DR1DRSTZ`. `DURUM == 1` doğrudan uygulanırsa **1999-2000 sessizce tamamen silinir** (VA-17b'de bir kez oldu) |
| **`DR1TFA` vs `DR1TFOLA`** | **`DR1TFA` = sentetik folik asit** — neredeyse tamamen fortifikasyon+takviye kaynaklı → **zenginleştirilmiş tahıl tüketiminin özgül vekili**. `DR1TFOLA` = toplam folat (doğal dahil). İkisi karıştırılmaz |
| **Uyku süresi** | `SLD010H` (2007–2014) → **`SLD012`** (2015+). Tek ad ararsan seri 2014'te biter |
| **⚠ `ilac` tablosu** | `RXQ_RX` **reçete başına bir satır** verir (kişi başı ort. 1.86). BMI'a birleştirmeden önce **SEQN düzeyinde özetlenmeli**, yoksa çok ilaç kullananlar örneklemde çoğalır ve ağırlıklı tahminler bozulur |
| **⚠⚠ İlaç ADI sütunu** | **`RXD240B`** (1999–2006) → **`RXDDRUG`** (2007+). Yalnız `RXDDRUG` aranırsa **2001–2006 sessizce "ilaç kullanmıyor" sayılır** — VA-03e'nin ilk çalıştırmasında tam olarak bu oldu (antidiyabetik oranı o döngülerde %0.00 çıktı) |
| **⚠⚠ `RXQ_RX_L` (2021-2023)** | **İlaç adı YAYIMLANMAMIŞ** — dosyada yalnızca 3 sütun (`SEQN`, `RXQ033`, `RXQ050`). O döngü ilaç kontrollü analize **giremez** |
| **⚠⚠ Tabloda HİÇ BULUNMAYAN döngü** | Bir döngü ilaç/anket tablosunda yoksa, o döngüdeki herkes sessizce **"maruz değil"** sayılır ve grup karşılaştırmasını bozar. Dışlama kontrolü **iki durumu birden** kapsamalı: (a) sütun boş, (b) döngü tabloda yok |
| **⚠⚠ KALEM DÜZEYİ DOSYALAR** | `RXQ_RX` (reçete), `PAQIAF` (aktivite), `DSQ1`/`DSQ2` (takviye) **kişi başına çok satır** taşır. Kişi düzeyi tabloya `outer merge` ile girerse satırları **çoğaltır** ve ağırlıklı tahminleri bozar. v1'de PAQIAF, `anket` tablosunda **12 146 kişiyi ikilemişti**. → ayrı `*_kalem.parquet` tablolarında tutulur ([GENIS-VT §1](07_ANALIZ/GENIS-VT.md)) |
| **pandas `string` tipi** | `astype(str)` **`pd.NA`'yı metne çevirmez** (`<NA>` kalır) ve `.eq("")` `False` döner. Yedek sütun mantığı sessizce devre dışı kalır. **`fillna("")` zorunlu** |
| **⚠⚠⚠ `pandas` KENDİSİ ENGELLENMEYE BAŞLADI (2026-09-26)** | Dün (2026-09-25) onlarca kez sorunsuz çalışan `import pandas`, bugün **çıplak `python -c "import pandas"` düzeyinde bile** `ImportError: DLL load failed while importing offsets: Uygulama Denetimi ilkesi bu dosyayı engelledi` veriyor (`pandas._libs.tslibs.conversion`). Bu, daha önce yalnızca `statsmodels.api`'yi etkileyen Windows Uygulama Denetimi kısıtlamasının **pandas'ın kendisine genişlediği** anlamına geliyor — `istatistik.py` gibi bir atlatma **yok**, çünkü proje pandas'sız çalışamaz (her betik `import pandas as pd` ile başlıyor). **Bu makine-taraflı bir engelleme, kod hatası değil** — muhtemelen gece bir Windows Update/AV tanım güncellemesi/zamanlı yeniden tarama pandas'ın DLL'lerini yeniden işaretledi. **Çözüm proje içinden yapılamaz** — kullanıcının/IT yöneticisinin Uygulama Denetimi (WDAC) ilke günlüğünü kontrol edip pandas DLL'lerini (`Roaming\Python\Python314\site-packages\pandas\_libs\...`) istisna listesine eklemesi gerekiyor. Çözülene kadar **hiçbir NHANES betiği çalıştırılamaz** |
| **⚠⚠ `statsmodels.api` ENGELLENİYOR** | 2026-09-24'ten itibaren: `ImportError: DLL load failed while importing _alternative — Uygulama Denetimi ilkesi bu dosyayı engelledi`. Windows Uygulama Denetimi, `tsa.statespace` altındaki bir Cython eklentisini engelliyor; tam API modülü **tüm ağacı** çektiği için yalnızca WLS'e ihtiyaç duyan betikler de çöküyor. → **Çözüm: [istatistik.py](07_ANALIZ/betik/istatistik.py) uyumluluk katmanı.** Betiklerde tek satır: `import istatistik as sm`. `sm.WLS`/`sm.add_constant` aynen çalışır, `cov_type="cluster"` dahil. 14 betik dönüştürüldü |
| **⚠ `KANONIK_SERI` TOPTAN uygulanmamalı** | Kural yalnızca **P_ dosyası aynı değişkeni taşıyorsa** gerekli (çift sayım riski ancak o zaman var). **Ftalat/fenol ölçümleri P_'de YOK** → 2017-2018 o değişkenler için tek kaynaktır; toptan filtre uygulanırsa seri gereksiz yere 2015'te biter ve analit başına ~1 500 kişi kaybedilir. → **Değişken bazında uygula** (`va21_obezojen.py` içindeki `kanonik()` deseni) |
| **`DIQ010`** | 2003-2004 ve 2005-2006'da eksik görünüyorsa sebep dosya yokluğu değil, **kapsam haritasının yanlış negatifidir** (`DIQ_C`, `DIQ_D` CDC katalogunda var) |
| **Alt örneklem ağırlıkları** | Çevresel analitlerin çoğu 1/3 alt örneklemde ölçülür ve **kendi ağırlığını** taşır (`WTSA2YR` vb.). **MEC ağırlığı kullanmak yanlıştır** |
| **İdrar biyobelirteçleri** | **`URXUCR` (idrar kreatinini) ile düzeltilmeli** — seyreltme farkı yoksa sahte ilişki üretir |

### 4.4 ⚠ ÜÇ LABORATUVAR ÇAĞI — seküler analizde en büyük tuzak

| Çağ | Dönem | Not |
|---|---|---|
| I | 1988–1994 (NHANES III) | Ayrı yöntemler |
| II | 1999–2016 | Sürekli NHANES, görece istikrarlı |
| III | **2017+** | **Analizör değişimi** |

**⚠ DXA'nın kendi kalibrasyon basamakları (aynı mantık, 2026-09-25'te bulundu):** NHANES DXA'da **en az iki basamak** var — 2003-04→2005-06 ve 2003-06→2011-18. Kanıt: 2003–06 içinde android yağ % **−23.5/10 yıl**, gynoid % **−21.4/10 yıl** (fizyolojik olarak imkânsız, ve **ikisi birlikte** kayıyor). → **Mutlak DXA bölge yüzdeleri çağlar arası KARŞILAŞTIRILAMAZ.** **Çözüm: ORAN al** — ortak çarpımsal kayma payda ile iptal olur; android/gynoid oranı her iki çağda da düz. Ayrıntı: [VA-22 §3](07_ANALIZ/VA22-RAPOR.md)

**Diyet verisinin kendi kırılması (aynı mantık):** USDA **Automated Multiple-Pass Method (AMPM)** 2002'de devreye girdi. **1999–2002 (DRXTOT) ile 2003+ (DR1TOT) havuzlanmaz.** Diyet seküler analizleri **2003'ten başlatılır**; 1999–2002 ayrı ve betimsel gösterilir.

**Tespit edilen artefakt:** 2017 döngüsünde **Na +1.5 mmol/L ve Cl −3 mmol/L aynı anda ters yönde** değişti — fizyolojik olarak imkânsız, analizör kaynaklı. Çıkarıldı ([VA03-RAPOR](07_ANALIZ/VA03-RAPOR.md)).
**NHANES III → sürekli geçişi İKİNCİ bir analizör basamağıdır.** Sadece HbA1c bundan muaf: 1988'den beri **tek NGSP yöntemi** → bu yüzden §VA-05 projenin en sağlam seküler bulgusu.

> **Kural:** Herhangi bir seküler belirteç trendi, **önce analizör artefaktı olarak** ele alınır. Doğrulama: (a) iç tutarlılık (Na/Cl/ozmolalite), (b) döngü serisinin monotonluğu, (c) yöntem dokümantasyonu. Monoton olmayan sıçrama = assay şüphesi (bkz. [VA07-RAPOR](07_ANALIZ/VA07-RAPOR.md) §4).

### 4.4b Dış açık veri kaynakları — deneyerek bulunmuş erişim kuralları

| Kaynak | Durum ve kural |
|---|---|
| **USDA ERS besin öğesi arzı** | ✅ `https://www.ers.usda.gov/media/5325/nutrient-availability-food-energy-nutrients-and-dietary-components.xls?v=88459` — **`?v=` sürüm damgası ZORUNLU**, onsuz 404. 1909–2010, 27 besin öğesi (niasin dahil). Arşiv; CNPP güncellemiyor |
| **USDA ERS LAFA** | ✅ tahıl `/media/5390/grains.xlsx?v=21856` · kalori `/media/5380/calories.xls?v=43510` |
| **NCD-RisC** | ✅ **`ncdrisc.org` — `www.` KULLANMA**, `www.ncdrisc.org` **HTTP 421** (Misdirected Request) veriyor. İndirme kökü `https://ncdrisc.org/downloads/bmi-2026/adult/`. **Nature 2026** sürümü, yaşa özgü ülke dosyaları dahil |
| **Our World in Data** | ✅ `https://ourworldindata.org/grapher/<slug>.csv?csvType=full` — kararlı. Ama her slug yok (şeker arzı 404) |
| **CDC Socrata** | ✅ `https://data.cdc.gov/resource/<id>.csv?$limit=&$offset=` sayfalı. `hn4x-zwk7` BRFSS obezite/beslenme, `dttw-5yxu` BRFSS prevalans |
| **WHO GHO OData** | ✅ `https://ghoapi.azureedge.net/api/<INDICATOR>` — JSON, büyük (NCD_BMI_MEANC ≈ 71 MB) |
| **FAOSTAT bulk** | ✅ `https://bulks-faostat.fao.org/production/...zip` |
| **GTEx** | ✅ `https://gtexportal.org/api/v2/...` — doğru `gencodeId` gerekir |
| **⚠ BRFSS ham yıllık (1984+)** | ❌ **HTTP 403** — CDC bot engeli. **VA-01'in 1980–88 boşluğu BU YOLLA KAPANMIYOR.** WebFetch denenebilir (PDF'lerde işe yaramıştı) |
| **IHME GBD** | ❌ programla çekilemiyor; `vizhub.healthdata.org` etkileşimli indirme istiyor |
| **⚠⚠ NHIS (1963–2025!)** | ✅ `https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHIS/<yıl>/` — **63 yıllık klasör**. **BRFSS'in aksine engellenmiyor.** ⚠ Arşivler `.zip` uzantılı ama **KENDİ KENDİNE AÇILAN EXE**: ilk baytlar **`MZ`**, `PK` değil. `content[:2]==b"PK"` kontrolü bunları **yanlışlıkla eler** — Python `zipfile` merkezi dizini sonda aradığı için doğrudan açar, **imza kontrolü yapma**. İçlerinde sabit genişlikli `.DAT` var; **1996 ve öncesi için sütun düzeni dosyası yıl klasöründe YOK** |
| **⚠ GTEx** | ✅ ama **`datasetId=gtex_v8` ZORUNLU**. Parametresiz çağrı **HTTP 200 + boş liste** döndürür — hata yok, sessiz boş sonuç. 20 genin 19'u bu yüzden kaybolmuştu |
| **Open Food Facts** | ✅ **`/api/v2/search?...&page_size=1`** → `count` alanı. ⚠ `/additives.json`, `/categories.json` gibi toplama uç noktaları **HTTP 503** veriyor. İstekler arası ≥0.6 s bekle; bazı hücreler yine de boş döner, **tekrar denenmeli** |
| **USDA FoodData Central** | ✅ bulk zip `https://fdc.nal.usda.gov/fdc-datasets/FoodData_Central_sr_legacy_food_csv_2018-04.zip` (dizin listesi 403). API `DEMO_KEY` ile çalışıyor |

### 4.4c Yeni bulunan kaynaklar (2026-09-26 araması)

| Kaynak | Durum ve kural | Hangi açık soruyu kapatabilir |
|---|---|---|
| **İnsan/fare beyaz yağ dokusu tek-hücre/çekirdek atlası** (Emont ve ark. 2022, *Nature* 603:926-933; ilişkili 2025 *Nature* obezite/kilo-kaybı remodeling takip çalışması) | ✅ **Tamamen açık** — Human Cell Atlas Data Explorer + Broad Single Cell Portal (`singlecell.broadinstitute.org/single_cell/study/SCP1376`), Seurat nesneleri indirilebilir, **CC BY 4.0** lisanslı, başvuru gerekmiyor | **S13.1** (insan adipoz makrofaj polarizasyonu — Fjeldborg 2014'ün tek-çalışma bulgusunu gerçek tek-hücre veriyle bağımsız test etme) |
| **KNHANES** (Kore Ulusal Sağlık ve Beslenme Taraması) | ✅ Açık — `knhanes.cdc.go.kr`'de SAS/SPSS mikroveri indirilebilir (arayüz ağırlıklı Korece) | **VA-04d** (Kore neden σ **azalan** tek büyük ülke — VA-02'nin R=Δp95/Δp50 yöntemini gerçek Kore mikroverisiyle tekrarlamak, yalnızca WHO/NCD-RisC modellenmiş toplu veriye güvenmek yerine) |
| **CHNS** (Çin Sağlık ve Beslenme Taraması, 1989-2015+) | ✅ Açık, ücretsiz kayıtla — `chns.cpc.unc.edu` | Doğu Asya'da longitudinal (panel) birey-düzeyi veri — VA-04d'nin bir alternatifi/tamamlayıcısı |
| **NHEFS** (NHANES I Epidemiyolojik Takip Çalışması, 1971→1982/86/87/92) | ⚠ **Erişim durumu belirsiz** — CDC (`wwwn.cdc.gov/Nchs/data/nhefs/`) ve ICPSR (çalışma 6861) belgeleme sağlıyor ama doğrudan indirme URL'si bulunamadı; muhtemelen NTIS/ICPSR kayıt süreci gerektiriyor. **Denenmeli, garantili değil** | **VA-06d** (longitudinal doğrulama — Dulloo/kilo döngüsü sorusunu kesitsel değil boylamsal test etmek) |
| **Askeri kayıt/sigorta aktüerya verisi (1980'ler antropometri)** | ❌ Aranmış, tek bir temiz halka açık veri seti bulunamadı — MEPCOM verisi yalnızca 2001-2011'i kapsıyor, 1980'lere uzanmıyor | VA-01 hâlâ kapanmadı — bu yol da tükendi |

**Excel için:** `xlrd` (eski `.xls`) ve `openpyxl` (`.xlsx`) kurulu olmalı — ikisi de sonradan kuruldu.
**⚠ Ham Excel sayfaları parquet'e yazılamaz** (başlık satırları + sayılar aynı sütunda → `ArrowTypeError`). **CSV yazılır**, ayrıştırma analiz betiğinde yapılır.

### 4.5 İstatistik konvansiyonları

| Konu | Uygulama |
|---|---|
| Ağırlıklı yüzdelik | Kümülatif ağırlık **orta nokta interpolasyonu** (Hmisc uyumlu) — `nh.agirlikli_yuzdelik` |
| Ağırlıklı momentler | `nh.agirlikli_moment(x, w, derece)`; 2=varyans, 3=çarpıklık, 4=fazla basıklık |
| Belirsizlik | **Tabaka içinde PSU üzerinden tabakalı bootstrap** — `nh.tabakali_bootstrap_gd` |
| Regresyon | `WLS` + `cov_type="cluster"`, küme = `TABAKA_PSU` |
| eGFR | **CKD-EPI 2021, ırk içermeyen** |
| Dağılım geri kazanımı | Ortalama + birden çok eşik prevalansından **lognormal** uyum. Normal varsayımı **ABD kontrolünde başarısız oldu** (−0.30 vs ham +2.2); lognormal **geçti** (+2.23 vs +2.2) |
| Tekillik | Cinsiyete katmanlı modellerde sabit `KADIN` sütunu düşürülmeli (`SingularMatrixWarning`) |

### 4.6 Ortam tuzakları

- **PowerShell 5.1**: `&&`/`||` yok; ternary yok. `python -c` içinde f-string/regex **parser hatası** verir → **betiği dosyaya yaz, öyle çalıştır**.
- Konsol çıktısında Türkçe karakterler bozuk görünebilir (mojibake) — **dosyalar UTF-8, sorun yalnızca konsolda**.
- Geçici dosyalar için scratchpad kullanılır, proje dizini kirletilmez.

---

