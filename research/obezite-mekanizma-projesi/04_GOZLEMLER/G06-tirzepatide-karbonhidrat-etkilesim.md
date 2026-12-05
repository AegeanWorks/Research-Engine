# G06 — TİRZEPATİD × KARBONHİDRAT/FRUKTOZ ETKİLEŞİM SETİ

**Kayıt tarihi:** 2026-09-21 · **Özne:** n=1 ([G00](G00-ozne-profili.md))
**Durum:** test edilmemiş öngörü, **yüksek ayırt edicilik** · **Rol:** hipotez üretici + [G01](G01-hafiflik-sinyali.md)'in HA'sını eleyen
**Öncelik: EN YÜKSEK — bu set, projedeki en ayırt edici gözlem yapısı**

---

## 1. GÖZLEMLER — ham haliyle

| # | Gözlem |
|---|---|
| **a** | "Tirzepatide kullanımı esnasında fruktoz olmayan ya da içermeyen karbonhidrat tüketimim kapanan iştah mekanizmasını ortadan kaldırmamakta." |
| **b** | "Tirzepatide tedavisi esnasında karbonhidrat tüketimine karşı yönelimim arttı." |
| **c** | "Tirzepatide kullanmaksızın fruktoz içermeyen karbonhidrat tüketimi olduğunda dahi vücudumda hafiflik hissiyatının **hızlıca** kaybolduğunu gözlemlemekteydim. Kilo alımını baskılamak adına düşük karbonhidratlı diyetlere riayet etmem gerekmekteydi." |
| **d** | "Tirzepatide kullanımı esnasında ketojenik diyetteki kadar hafiflik hissiyatı görmedim." |
| **e** | "Tirzepatide tedavisine geçtiğimde şişkin hissetmeksizin karbonhidrat tüketebilmeye başladım." |

## 2. ETKİLEŞİM MATRİSİ — setin asıl değeri

Bu beş gözlem, [G03](G03-tirzepatide-fruktoz-istah.md) ve [G04](G04-ketojenik-hizli-kayip.md) ile birlikte bir **2×2 tasarım** oluşturuyor. Özne bunu kendiliğinden, farkında olmadan kurmuş:

| Koşul | **İştah** | **Hafiflik hissiyatı** | Kaynak |
|---|---|---|---|
| İlaçsız · çok düşük karbonhidrat (ketojenik) | — | **VAR** (belirgin) | G04, G01 |
| İlaçsız · fruktozsuz karbonhidrat | — | **hızla KAYBOLUR** | **G06-c** |
| İlaçsız · yüksek fruktoz + %10–15 kısıtlama | — | **YOK** (ve kilo kaybı yok) | [G07](G07-kalorik-kisitlama-formul.md) |
| Tirzepatid · fruktozsuz karbonhidrat | **kapalı KALIR** | ketojenikteki kadar **değil** | **G06-a, G06-d** |
| Tirzepatid · fruktozlu gıda | **AÇILIR** | ? *(eksik hücre)* | G03 |

### Matristen çıkan yapı: **iki ayrı eksen**

| Eksen | Neye duyarlı | Tirzepatid etkisi |
|---|---|---|
| **1 — İştah / tokluk** | **Fruktoza özgü.** Fruktozsuz karbonhidrat iştah baskılanmasını bozmuyor (G06-a), fruktozlu gıda bozuyor (G03) | Güçlü etki, **ama fruktoz bunu aşabiliyor** |
| **2 — "Hafiflik" / kütle kaybı** | **Toplam karbonhidrata duyarlı.** Fruktoz olsun olmasın, karbonhidrat girdiğinde hafiflik hızla kayboluyor (G06-c) | **Etkisiz.** İlaç 10 kg verdirdiği hâlde hafiflik üretmiyor (G06-d) |

> **Bu ayrım, setin en değerli çıktısıdır.** İki eksen farklı girdilere duyarlı ve farklı farmakolojiye yanıt veriyor. Eğer doğruysa, "iştahı kapatmak" ile "kütle kaybını açmak" **aynı şey değildir** — ve tirzepatid yalnızca birincisini yapıyor.
>
> Bu, [G02](G02-tirzepatide-yaniti.md)'deki sınırlı yanıtı da açıklayabilir: ilaç ekseni 1'i açtı, ekseni 2'yi açmadı; kayıp 94 kg'da, bilinen bir direnç noktasında durdu ([G08](G08-direnc-noktalari.md)).

## 3. G06-d — G01'in HA'sını eliyor

[G01](G01-hafiflik-sinyali.md)'de iki rakip vardı:

- **HA (propriyoseptif):** Hafiflik, daha az kütle taşımanın algısıdır.
- **HB (metabolik durum algısı):** Hafiflik, organizmanın yakıt durumunu algılamasıdır.

**G06-d belirleyici:** Özne tirzepatidle **gerçekten 10 kg kaybetti** ([G02](G02-tirzepatide-yaniti.md)) ve buna rağmen ketojenikteki hafifliği yaşamadı.

> **Eğer hafiflik yalnızca daha az kütle taşımak olsaydı, −10 kg'lık gerçek bir kayıp sırasında da ortaya çıkması gerekirdi. Çıkmadı.**
> → **HA (dar anlamda, yağ kütlesi kaybının algısı) elendi.**

**Ancak elenmeyen bir ara seçenek var:**

| Kalan aday | İddia | Neden hâlâ ayakta |
|---|---|---|
| **HA′ — su/glikojen kütlesi algısı** | Hafiflik, karbonhidrat kısıtlamasında kaybedilen 3–5 kg su+glikojenin algısıdır ([G04](G04-ketojenik-hizli-kayip.md) hesabı) | Tirzepatid altında karbonhidrat yenmeye devam ediyor (G06-b) → glikojen dolu → su kaybı yok → hafiflik yok. **G06-d ile tam uyumlu** |
| **HB — metabolik durum (ketozis / yağ oksidasyonu)** | Hafiflik, ketozis veya yüksek yağ oksidasyon durumunun algısıdır | Aynı koşullarda aynı öngörüyü veriyor |

> **HA′ ile HB hâlâ ayrılmadı** — ikisi de "karbonhidrat yokluğu" ile birlikte gider. Ama ikisi de **kütle miktarının kendisinden bağımsız**; ortak sonuç: **hafiflik, ne kadar kütle taşıdığının değil, hangi yakıt durumunda olunduğunun göstergesi.** Bu, G01'in ana iddiasını doğrular yönde.
>
> **Ayırt edici test (G01 §8'e eklendi):** Ketojenik durumda, **izokalorik** olarak karbonhidrat eklenir. Hafiflik kaybolurken kütle 1–2 kg **artıyorsa** → HA′. Kütle değişmeden hafiflik kayboluyorsa → HB. Kan BHB eş zamanlı ölçülür.

## 4. G06-b — literatürle ÇELİŞİYOR

**Özne:** "Tirzepatide tedavisi esnasında karbonhidrat tüketimine karşı yönelimim arttı."

**Literatür:**
- **Tirzepatid faz 1, 6 hafta, randomize** (Nature Medicine 2025): *"No selective changes in food preferences were detected, as food intake reductions were similar across macronutrients."* **D1/E1** (abstract düzeyi)
- **CRAVE çalışması** (semaglutid/tirzepatid, 24 hafta, prospektif gözlemsel): toplam enerji alımı düştü, **makrobesinlerde paralel azalma** — seçici kayma yok. **D3/E1**

> **Çelişki Ç-02 olarak kaydedildi.** Üç olası ayrım:
> 1. **Heterojenite:** Ortalama etki sıfır olabilir ama bireyler zıt yönlerde kayıyor olabilir. Çalışmalar **ortalama** bildiriyor; dağılım bildirmiyor.
> 2. **Süre:** Faz 1 çalışması 6 hafta, CRAVE 24 hafta; özne ~48 hafta. Geç dönem kayması ölçülmemiş olabilir.
> 3. **Ölçüm düzeyi:** Özne **yönelim/istek** (wanting) bildiriyor; çalışmalar **alım** (intake) ölçüyor. İkisi ayrışabilir — istek artarken alım düşebilir (ilaç alımı zaten kısıtlıyor).
>
> **Ayrım 3 en olası ve en ilginç olanıdır**: GLP-1/GIP agonizmi altında "isteme" ile "yeme"nin ayrışması, ölçülmemiş bir şey olabilir. → S01.13

## 5. G06-e — ters yönde, açıklanmamış

**Özne:** Tirzepatidle "şişkin hissetmeksizin" karbonhidrat tüketebiliyor.

Bu **beklenenin tersi**: GLP-1 agonizmi mide boşalmasını yavaşlatır, bu şişkinliği **artırmalıydı**. Olası okuma: öznenin "şişkinlik"i gastrointestinal değil, **su tutulması/ödem** hissi olabilir. Karbonhidrat → insülin → renal sodyum ve su tutulması. Tirzepatid insülin duyarlılığını iyileştirerek bu yanıtı azaltmış olabilir.

Eğer bu doğruysa, **HA′ (su/glikojen) hipotezi için ek destek** olur: özne su durumundaki değişimlere duyarlı biçimde farkında.

→ **SORULACAK:** "Şişkinlik" karın bölgesinde mi (GI), yoksa yaygın/el-ayak/yüz (ödem) mi?

## 6. EKSİK HÜCRELER — doldurulması matrisi tamamlar

| # | Eksik | Neden önemli |
|---|---|---|
| 1 | **Tirzepatid + fruktozlu gıda → hafiflik ne oluyor?** | Matrisin tek boş hücresi. İki eksenin gerçekten bağımsız olup olmadığını gösterir |
| 2 | **İlaçsız + fruktozsuz karbonhidrat → iştah ne oluyor?** | Ekseni 1'in fruktoza özgülüğünü ilaçsız koşulda doğrular |
| 3 | G06-c'deki **"hızlıca" ne kadar?** (saat mi, gün mü) | HA′ (glikojen dolumu: 24–48 saat) ile HB (ketozisten çıkış: saatler) ayrımını yapar |
| 4 | G06-c'deki karbonhidrat **miktarı/eşiği** var mı? | Doz–yanıt (K4). Az miktar da kaybettiriyor mu, eşik mi var? |

## 7. FALSİFİKASYON ŞARTI

> Eşleştirilmiş koşullarda (aynı kalori, aynı enjeksiyon-günü konumu) fruktozsuz karbonhidrat da iştah baskılanmasını **fruktozla aynı ölçüde** bozuyorsa → eksen 1'in fruktoza özgülüğü düşer, [H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md) öngörü 2 çürür.
> Ketojenik durumda **izokalorik** karbonhidrat eklendiğinde hafiflik **kaybolmuyorsa** → eksen 2'nin karbonhidrata duyarlılığı düşer, başka bir değişken (toplam enerji?) aranır.

## 8. ROL ATAMASI (§6.1)

- [x] **Hipotez üretici** → S01.13, S01.14; yeni kart [H31](../03_HIPOTEZLER/kartlar/H31-iki-eksen.md)
- [x] **Evrensel iddia çürütücü** — **sınırlı:** G06-b, "GLP-1/GIP agonizmi makrobesin tercihini seçici olarak değiştirmez" ifadesinin **evrensel** formunu sorgular. Ortalama iddiayı çürütmez (§6.2)
- [x] **Zaman sabiti sezgisi** → G06-c'deki "hızlıca", eksen 2'nin zaman sabitinin **saatler–günler** ölçeğinde olduğunu söylüyor. Bu, eksen 1'den (öğün ölçeği) ve kütle değişiminden (haftalar) farklı

## 9. EPİDEMİYOLOJİK DOĞRULAMA: İKİ EKSENİN BİYOKİMYASAL VE EGZERSİZ KANITI (VA-41, VA-42)

Öznenin keşfettiği "İki Eksen" (Eksen 1: İştah/Tokluk vs Eksen 2: Hafiflik/Şişkinlik/Doku Gerginliği) ayrımı, büyük ölçekli NHANES analizlerinde kesin biyolojik karşılıklarını buldu:

1. **Eksen 2'nin Biyokimyası: ENaC, Ürik Asit ve GGT Sürprizi (VA-41):**
   * Düşük karbonhidrat/ketojenik diyetlerde keton cisimcikleri böbrek tübüler URAT1 taşıyıcısında ürik asitle yarışır ve kanda ürik asit tutulumuna yol açar (VLC/Keto: $5.99\text{ mg/dL}$ vs standart $5.30\text{ mg/dL}, p = 9.42 \times 10^{-22}$). Aynı zamanda karaciğer mikrozomal stresi ve GGT $\%39.7$ artar ($39.05\text{ U/L}$ vs $27.95\text{ U/L}, p = 7.48 \times 10^{-11}$).
   * Karbonhidrat tüketildiğinde ise insülin uyarısıyla böbrek toplayıcı kanallarında ENaC (Epitelyal Sodyum Kanalı) hiperaktive olur; saatler içinde litrelerce su ve sodyum tutulur. Bu nedenle özne, tirzepatid iştahını kapatsa dahi karbonhidrat aldığında "hafifliğin hızla kaybolduğunu" hissetmektedir.
2. **Eksen 2'nin Kilidi: Egzersiz Yoğunluğu Eşiği (VA-42):**
   * Özne neden karbonhidrat yedikten sonra yürüyüşle hafifleyemedi de yüksek yoğunluklu egzersizle (<1 saatte) kilidi açabildi ([G13](G13-yuksek-yogunluk-egzersiz-kilit.md), [G14](G14-diyet-yogunluk-etkilesim.md))?
   * **NHANES Kanıtı ($n = 14.484$):**
     * Orta yoğunluklu fiziksel aktivite (yürüyüş), DXA yağ yüzdesi ($\beta = -0.122\%, p = 0.118$) ve yağsız kütle ($p = 0.071$) üzerinde **tamamen etkisiz (NULL)** kalmıştır.
     * Yüksek yoğunluklu egzersiz ise DXA yağını $-\%1.394$ ($p < 10^{-57}$), bel çevresini $-1.628\text{ cm}$ ($11.5\times$ daha güçlü), Bedogni Yağlı Karaciğer İndeksini $-10.10$ puan ($3.4\times$ daha güçlü) düşürür.
   * Yürüyüş kas glikojenini ve sitozolik NADH birikimini tüketmez; hücresel redüktif stresi boşaltmak bir **eşik olayıdır**. Bu nedenle Eksen 2 kilidi ancak yüksek yoğunluklu glikojen tüketimiyle açılabilmektedir.

## 10. BAĞLI KAYITLAR

[G01](G01-hafiflik-sinyali.md) · [G02](G02-tirzepatide-yaniti.md) · [G03](G03-tirzepatide-fruktoz-istah.md) · [G04](G04-ketojenik-hizli-kayip.md) · [G07](G07-kalorik-kisitlama-formul.md) · [G08](G08-direnc-noktalari.md) · [G13](G13-yuksek-yogunluk-egzersiz-kilit.md) · [G14](G14-diyet-yogunluk-etkilesim.md) · [H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md) · [H31](../03_HIPOTEZLER/kartlar/H31-iki-eksen.md) · [VA-41](../../07_ANALIZ/VA41-RAPOR.md) · [VA-42](../../07_ANALIZ/VA42-RAPOR.md)

## 11. DEĞİŞİKLİK GÜNLÜĞÜ

| Tarih | Ne değişti |
|---|---|
| 2026-09-21 | Kayıt açıldı; etkileşim matrisi kuruldu; **G01'in HA'sı elendi**; iki-eksen yapısı çıkarıldı; Ç-02 kaydedildi |
| 2026-10-03 | VA-41 ve VA-42 verileriyle İki Eksenin biyokimyasal (ENaC/URAT1/GGT) ve egzersiz eşiği (yürüyüş NULL vs HIIT $-\%1.39$ DXA yağı) temeli entegre edildi. |
| 2026-11-07 | **T482 (`İddia 1893–1896`) ile `G06-a` ve `G06-b` mekanik karşılığı eklendi:** Beutler, Mazzone & Knight (*eLife* 2020, `PMID 32720646`) HFD obezitesinin AgRP nöronlarında bağırsak yağ/CCK yanıtını köreltirken **karbonhidrat (glukoz) yanıtını koruduğunu**, **kilo kaybının ise AgRP'nin dış duyusal ipuçlarına (koku/görüntü) tepkisini geri getirirken bağırsak yağ/CCK duyarlılığını kurtaramadığını** kanıtladı. Bu bulgu, kilo kaybı/tirzepatid sırasında beynin neden AgRP'yi susturabilen tek sağlam besin kanalı olan **glukoza/karbonhidrata yöneldiğini (`G06-b`)** ve fruktozsuz karbonhidratın (glukoz → SGLT1 → vagus + astrosit IR/GLUT1 → POMC, `PMID 32322067, 35027761, 27518562`) neden iştahı bozmadığını (`G06-a`) doğrudan açıklar. |

