# VA-25b · "DEPOT IDENTITY" BELGESİNİN GTEx İLE DOĞRULANMASI

**Tarih:** 2026-09-24 · **Kanıt kodu:** D6/E1 (insan doku ifadesi; ifade ≠ işlev)
**Veri:** GTEx v8, 35 gen × 54 doku · **Betik:** [va25b_depo_dogrulama.py](betik/va25b_depo_dogrulama.py) · **Çıktı:** `cikti/va25b_depo_ifade.csv`
**Kaynak belge:** [02_LITERATUR/dis-belgeler/depot-identity-haritasi.md](../02_LITERATUR/dis-belgeler/depot-identity-haritasi.md)

---

## 1. NE TEST EDİLDİ, NE TEST EDİLEMEDİ

Belgedeki iddiaların çoğu **"obezitede şu artar/azalır"** biçiminde. GTEx donörleri BMI'a göre katmanlanmamıştır → **o iddialar bu veriyle ne doğrulanır ne çürütülür.**

| Test edilebilen | Test edilemeyen |
|---|---|
| Gen o depoda **ifade ediliyor mu** | Obezitenin yarattığı **değişim** |
| Depolar arası **taban farkı** | Protein düzeyi, fosforilasyon durumu, işlev |
| "Bu reseptör orada yok" iddiaları | **Post-reseptör kusur** (belgenin en merkezi düğümü) |

> ⚠ **Belgenin en önemli iddiası prensip olarak test edilemez.** P-01'in üçüncü lezyonu — *"cAMP'nin HSL'yi uyarma yeteneğinin azalması"* — bir **kuplaj** kusurudur, ifade kusuru değil. Nitekim **LIPE (HSL) bolca ifade ediliyor** (subkutan 342.7 TPM). Enzim orada; iddia edilen şey onun uyarılamaması. mRNA buna dokunamaz.

## 2. ✅ DOĞRULANAN — ve belgede olmayan bir sayı

### 2.1 α2A depo asimetrisi **taban düzeyinde** var

| Gen | Subkutan | Visseral | SK/VİS |
|---|---|---|---|
| **ADRA2A (α2A)** | **91.91** | 39.05 | **2.35×** |
| ADRB2 (β2) | 25.62 | 19.90 | 1.29× |

Belge, α2 işlevinin subkutanda yüksek olduğunu söylüyor (obezitede artarak). **GTEx, sağlıklı donörlerde bile 2.35× fark gösteriyor** — yani asimetri obeziteyle *başlamıyor*, obezitenin üstüne bindiği bir **taban özelliği**.

> ### ⚠ BELGEDE OLMAYAN SAYI: antilipolitik/lipolitik reseptör oranı
> Belgenin R-04 düğümü *"net lipoliz doz değil, orandır"* diyor ama oranı vermiyor. Hesaplanabiliyor:
>
> | Depo | α2A / β2 |
> |---|---|
> | **Subkutan** | 91.91 / 25.62 = **3.59** |
> | **Visseral** | 39.05 / 19.90 = **1.96** |
>
> **Subkutan depoda fren/gaz oranı taban düzeyinde 1.8× daha yüksek.** Bu, belgenin niteliksel iddiasının insan verisiyle nicelleştirilmiş hâli.

### 2.2 Aromataz subkutanda 6× — P-02'nin anatomik zemini

| Gen | Subkutan | Visseral | SK/VİS |
|---|---|---|---|
| CYP19A1 (aromataz) | 2.18 | 0.35 | **6.24×** |
| ESR1 (ERα) | 2.07 | 1.57 | 1.31× |

Belgenin P-02'si östrojen→ERα→α2A ekseninin **yalnızca subkutanda** işlediğini söylüyor. **Yerel östrojen üretim kapasitesi (aromataz) da subkutanda 6× yüksek** — belgenin alıntılamadığı, aynı yöne işaret eden bir gerçek.
⚠ Ama mutlak düzeyler düşük (2.2 ve 2.1 TPM). Eksen var, baskın değil.

### 2.3 Depozisyon kapısı ve net salım düğümleri sağlam

| Düğüm | Gen | Subkutan | Yorum |
|---|---|---|---|
| D-01 giriş kapısı | **LPL** | 440.4 | çok yüksek |
| D-01 anahtar | **ANGPTL4** | 221.3 | çok yüksek |
| N-03 gliserol çıkışı | **AQP7** | 125.9 | yüksek |
| N-02 gliseroneogenez | **PCK1** | 62.3 | yüksek |
| N-03 gliserol kinaz | **GK** | **2.2** | **belgenin "ihmal edilebilir" iddiası destekleniyor** |

> GK/AQP7 oranı **1:56**. Belgenin *"adipositlerde neredeyse hiç gliserol kinaz yok, bu yüzden gliserolü geri fosforilleyemezler"* iddiası ifade düzeyinde **doğrulandı**.

### 2.4 Glikojen makinesi beyaz yağ dokusunda tam kurulu

`PYGL 88.0` · `GAA 48.0` · `STBD1 37.7` · `GYS1 35.7` · `PPP1R3C (PTG) 14.7` · `PYGM 10.1`

T-01'in **iki ayrı çıkış yolu** (fosforoliz ve glikofaji) da beyaz adipozda substrata sahip. A-01'in *"adipozit glikojeni bir substrat sensörü"* iddiası anatomik olarak mümkün.

## 3. ⚠ BELGEYİ SINIRLAYAN İKİ BULGU

### 3.1 ADRB3 (β3) her iki depoda da yok — ikinci bağımsız doğrulama

| Gen | Subkutan | Visseral | En yüksek doku |
|---|---|---|---|
| **ADRB3** | **0.06** | **0.19** | Ovary 25 · Bladder 10 |

Belge: *"Visceral — catecholamine-sensitised: lipolysis increased in obesity through **enhanced β3 function**."*

> **İnsan yağ dokusunda β3 mRNA'sı ihmal edilebilir düzeyde** (<1 TPM, eşiğin altında). Yön belgeyle uyumlu (visseral 3× subkutan) ama **her ikisi de sıfıra yakın**.
> Bu, [VA-25](VA25-RAPOR.md)'te [H33](../03_HIPOTEZLER/aday-mekanizma-envanteri.md)'ün β3 bacağını düşüren bulgunun **ikinci, bağımsız teyidi** — şimdi depo ayrımıyla.
> **Çekince (dürüstlük gereği):** β3 küçük bir hücre alt-popülasyonunda işlev görebilir ve insanda mirabegron çalışmaları mevcuttur. Toplu mRNA "işlevsiz" demez — ama "insan yağ dokusunun baskın adrenerjik reseptörü β3'tür" iddiasını **desteklemez**. β3'ün kemirgen-baskın olduğu bilinen bir tür farkıdır.

### 3.2 AVPR1B (V1b) yağ dokusunda **tam sıfır**

| Gen | Subkutan | Visseral | En yüksek doku |
|---|---|---|---|
| **AVPR1B** | **0.00** | **0.00** | **Pituitary 8** |

Belgenin V-03'ü fruktoz→V1b programını anlatıyor — ama o düğüm **hepatik** ve **hipofizer**. Bu bulgu V-03'ü çürütmez; **sınırlar**: V1b bir yağ dokusu reseptörü değildir. Fruktoz→AVP→depolama programı adipozda **doğrudan** çalışamaz; karaciğer üzerinden dolaylı olmalıdır.

## 4. ⚠ KENDİ HATAMIN DÜZELTİLMESİ

[VA-25 §3.5](VA25-RAPOR.md)'te şunu vurgulamıştım: *"Beklenmedik — AVPR2'nin en yüksek ifade edildiği doku subkutan yağ (14.3), böbrek medullasının üstünde."*

**Yanlış reseptöre odaklandım:**

| Reseptör | Subkutan | Visseral | Literatürdeki rolü |
|---|---|---|---|
| **AVPR1A (V1a)** | **22.94** | 23.24 | **Antilipolitik Gq freni** (belge V-02) |
| AVPR2 (V2) | 14.32 | 10.36 | Klasik renal su tutulumu |

**V1a hem daha yüksek ifade ediliyor hem de antilipolitik literatürün asıl implike ettiği reseptör.** Ben V2'yi manşete çıkarmıştım çünkü gen listemde V1a yoktu — aramadığım şeyi bulamadım.

> **Düzeltilmiş bulgu:** İnsan yağ dokusunda **V1a sağlam biçimde ifade ediliyor (≈23 TPM, iki depoda da eşit)**. Belgenin V-02 düğümü (vazopressin → V1a → antilipolitik fren) **insan anatomik zeminine sahip**.
>
> ⚠⚠ **YUMUŞATILDI (2026-09-25, [VA-26 §4.2](VA26-RAPOR.md)):** Burada *"Tur 10'un vazopressin ipi bununla güçleniyor"* yazmıştım — **fazla ileri gitmişim**. İnsan genetiği bu ipi desteklemiyor: **AVPR1A BMI-genetik ilişki skoru 0.043**; AVPR1B ve AVPR2 için **BMI kaydı hiç yok** (ölçek: FTO 0.987, housekeeping ACTB 0.106).
> **Doğru ifade:** ipin **anatomik zemini var, nedensel genetik desteği yok.** İfade bir mekanizmayı *mümkün* kılar; *nedensel* kılmaz.
> **Ders:** gen listesi bir hipotezdir. V1a'yı listeye koymadığım için "V2 sürpriz çıktı" diye yazdım; liste tamamlanınca sürpriz kayboldu ve yerine daha sağlam bir bulgu geldi.

## 5. FREN PANELİNE DAİR ÖLÇÜLÜ BİR ÇEKİNCE

Belgenin R-05'i altı freni eşit ağırlıkta sunuyor. İfade düzeyleri eşit değil:

| Fren | Gen | Subkutan TPM | Not |
|---|---|---|---|
| α2-adrenerjik | ADRA2A | **91.9** | baskın |
| Vazopressin V1a | AVPR1A | **22.9** | sağlam |
| İnsülin/PDE3B | PDE3B | 17.0 | sağlam |
| β-OHB / HCAR2 | HCAR2 | 9.0 | orta |
| Laktat / GPR81 | **HCAR1** | **2.7** | **düşük** |
| Adenozin / A1 | **ADORA1** | **2.3** | **düşük** |

> **R-01'in iddiası (laktat-GPR81 kolu insülinin antilipolitik etkisinin yarısından fazlasını taşıyor) fare knockout verisine dayanıyor.** İnsan yağ dokusunda GPR81 mRNA'sı **düşük** (2.7 TPM). Bu iddiayı çürütmez — Gi reseptörleri düşük ifadede güçlü sinyal verebilir — ama belgenin kendi LİMİT notunu (*"fractional contribution has not been measured in human adipose in vivo"*) **insan ifade verisiyle destekler**.
> Aynı çekince ADORA1 (tonik adenozin freni) için de geçerli.

## 6. SINIRLAMALAR

1. **İfade ≠ işlev.** Düşük mRNA'lı bir GPCR güçlü sinyal verebilir; yüksek mRNA işlevi garanti etmez.
2. **GTEx obezite katmanlaması yapmaz** → belgedeki "obezitede değişir" iddialarının hiçbiri test edilmedi.
3. **Toplu doku**, hücre tipi ayrımı yok (adipozit / makrofaj / endotel / fibroblast karışık).
4. **GTEx'te bej/kahverengi yağ yok** → A-02'nin UCP1 biyolojisi test edilemez (UCP1 beyaz depolarda beklendiği gibi ≈0).
5. Donörler ağırlıklı olarak ölmüş kişiler; ölüm öncesi stres bazı genleri etkileyebilir.
6. Gluteofemoral depo (P-03) **GTEx'te ayrı örneklenmiyor** — "Adipose_Subcutaneous" karma bir örneklemdir.

## 7. AÇILAN İŞLER

| ID | İş |
|---|---|
| **S25.2** | α2A/β2 oranının obezite ve kilo verme ile değişip değişmediği — insan biyopsi literatüründe var mı? |
| **VA-25c** | GTEx tek-hücre verisiyle: subkutandaki ADRA2A hangi hücrede (adipozit mi, damar düz kası mı)? |
| **VA-25d** | Belgenin D-02 bulgusu ters yönde: **C3 visseralde 2.6× yüksek** (878 vs 344). ASP "trapping" sinyalinin öncülü neden visseralde daha bol? Belge bu depo ayrımını vermiyor |
| **S25.3** | Post-cAMP kuplaj kusuru için ölçülebilir bir insan vekili var mı? (Belgenin kendi açık maddesi: *"no identified pharmacological handle"*) |
