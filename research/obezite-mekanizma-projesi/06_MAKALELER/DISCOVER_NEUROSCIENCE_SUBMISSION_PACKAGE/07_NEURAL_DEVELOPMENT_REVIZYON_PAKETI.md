# Neural Development (BMC, 13064) için revizyon paketi

**Hazırlanma:** 2026-10-18 · **Kaynak metin:** `3 - Manuscript.docx` (10 bölüm, 42 kaynak)
**Derginin kapsamı:** *"all areas of nervous system development"* (BMC, ISSN 1749-8104, açık erişim)

---

## ✅ UYGULAMA KAYDI — hepsi `3 - Manuscript.docx`'e işlendi

**Orijinal Sürüm:** Git geçmişinde korunmaktadır (commit 8049e36 öncesi)

| Kalem | Durum |
|---|---|
| Kaynak **31** DOI `-8` → `-y` | ✅ |
| Kaynak **35** gerçek başlık | ✅ |
| Kaynak **13** başlık kırpması | ✅ |
| **Clinical Trial Number: Not applicable.** (Declarations) | ✅ |
| **C1** başlık → *"Developmental Maintenance of the Hypothalamic Energy Setpoint..."* | ✅ |
| **C2** özet gelişimsel çerçeveye göre yeniden yazıldı + anahtar kelimeler | ✅ |
| **C3** §2'ye *"Developmental Identity of the Tanycytic Niche"* alt-bölümü | ✅ |
| **C4** §6'ya PNN = gelişimsel kapanma köprüsü | ✅ |
| **C5** §7'ye post-mitotik kimlik bakımı + bağımsız destek [31] | ✅ |
| **C6** §9'a neonatal insan çapası — yeni **kaynak 43** (Sewaybricker, PMID 38477234) | ✅ |
| **C8** §3a (reductive stress / RET) **çıkarıldı**; §3 başlığı tek eksene indirildi; kaynak 20'nin ilk görünmesi §3b'ye taşındı; §9 sınır 3 yeniden yazıldı | ✅ |
| **P1-P3** §6 kesinlik: varyans (SD 13 / SD 9), diyet ve süre (HFHS, 12 hafta), §9'a küçük molekül seçeneği | ✅ |
| **L1-L3** Şekil 1 legend (b)(c)(d) kırpıldı | ✅ |

**Bütünlük denetimi (son hâl):** zip sağlam · atıf sırası **1-43 kesintisiz, ihlal yok** · kaynakça **43 kayıt, boşluk/mükerrer yok** · metinde anılan↔kaynakçada olan **iki yönlü tam eşleşme** · `Reductive Stress` ve `Reverse Electron Transport` metinde **0 kez**.

**Uzunluk:** gövde 27.594 → **29.432** karakter (**+1.838, +%6,7**), 92 → 94 paragraf, 42 → 43 kaynak.
⚠ **Yani net olarak KISALMADI.** §3a (~900 krk) ve legend kırpması (~900 krk) yer açtı, gelişimsel eklemeler onu tüketti. Daha kısa gerekiyorsa sıradaki adaylar: §5 ile §8 adım 2-3 arasındaki örtüşme, ve §9'un incretin maddesinin uzunluğu.

### ⛔ Uygulanamayan bir kalem ve nedeni

**Alonge (PNN *assembly*) kaynağı §6'da bracket ile anılamadı.** Denendi: kaynak 41↔42 yer değiştirildi, ama doğrulayıcı **atıf sırası ihlali** yakaladı (`...29, 30, **41**, 31, 32...`) — çünkü §6 köprüsü, [31]'in ilk geçtiği paragraftan önce geliyor. Alonge'u §6'da anmanın temiz yolu **12 kaynağı yeniden numaralandırmak**tı; risk/kazanç oranı uygun değildi.
→ **Çözüm:** yer değişimi geri alındı (Pinto=41, Alonge=42) ve köprü cümlesi *"as Section 9 details, hypothalamic net assembly proves necessary for durable metabolic remission"* biçiminde **ileri-işaret**e çevrildi. Atıf §9'da [42] olarak duruyor.

---

## BÖLÜM A — ATIF DOĞRULAMASI (42/42 tamamlandı)

**Yöntem:** her kaynağın DOI'si CrossRef API'sinden çözümlendi ve yazılan künyeyle (başlık benzerliği, yıl, cilt, sayfa) karşılaştırıldı; ardından **iki bağımsız geri çekilme taraması** koşuldu (Europe PMC `pubTypeList` + projenin `08_ARACLAR/pmid.ps1` aracı).

### Sonuç tablosu

| Ölçüm | Sonuç |
|---|---|
| DOI çözümlenen | **41/42** |
| PMID çözümlenen | **42/42** |
| **Geri çekilmiş / erratum / expression of concern** | ⭐ **0 / 42** (iki tarama uyuşuyor) |
| Düzeltilmesi gereken | **3** |
| Benim denetimimin yanlış pozitifi | 2 |

### ⛔ Düzeltilmesi gereken 3 kalem

**① Kaynak 31 — DOI'nin son karakteri yanlış, bağlantı 404 veriyor**

| | |
|---|---|
| Yazılan | `10.1038/s41586-024-07922-**8**` → **HTTP 404** |
| Doğrusu | `10.1038/s41586-024-07922-**y**` · **PMID 39294371** |
| Künyenin kalanı | Beddows CA; *Nature* 2024;**633**(8031):**914-922** → ✅ doğru |

⚠ **Bu en kritik kalem:** kaynak 31, §6'nın (Arcuate Neurofibrotic Lock) **tek** dayanağı ve özet + §8 adım 4 + Şekil 1c'deki **">%82 AgRP"**, **"%45/%24 bazal PNN"** ve **"33%'e düşüş"** sayılarının hepsi buradan geliyor. Birçok dergi gönderimde otomatik DOI denetimi koşar.
★ Ayrıca kaynak 31, listede **"et al."yi tek başına kullanan tek kayıt** — diğerleri üç yazar + et al. Biçim birliği için: `Beddows CA, Shi F, Horton AL, et al.`

**② Kaynak 35 — başlık yazarın kendi ifadesiyle yazılmış, makalenin gerçek başlığı değil**

| | |
|---|---|
| Yazılan | *"**Parallel, redundant components of a visceral hunger circuit**"* |
| Gerçek | *"**Parallel, Redundant Circuit Organization for Homeostatic Control of Feeding Behavior**"* |
| DOI, yazar, dergi, yıl, cilt, sayfa | ✅ hepsi doğru (`10.1016/j.cell.2013.11.002`, PMID 24315102) |

⚠ Bu, 31'den **farklı bir hata sınıfı**: kimlik doğru, **başlık hatırlanarak yazılmış**. Hakem bu makaleyi tanıyorsa görür.

**③ Kaynak 13 — başlığa resmî künyede olmayan bir ek var**

| | |
|---|---|
| Yazılan | *"A molecular census of arcuate hypothalamus and median eminence cell types **by single-cell RNA-seq**"* |
| Gerçek | *"A molecular census of arcuate hypothalamus and median eminence cell types"* |

→ Son dört kelime çıkarılmalı. (Düşük önem, ama atıf denetiminde görünür.)

### ✅ Sorun olmayan, denetimin yanlış alarm verdiği 3 kalem

- **Kaynak 16** (*Sci Rep* 6:33606) ve **37** (*Nat Commun* 15:3443): bu dergiler **sayfa aralığı değil makale numarası** kullanır; yazılan biçim **doğru**. Benim sayfa karşılaştırmam bu dergi sınıfında sistematik yanlış pozitif veriyor.
- **Kaynak 20** (Murphy, *Biochem J* 2009;417(1):1-13): CrossRef `issued` alanı **2008** (çevrimiçi erken yayın) veriyor; **basılı sayı 2009** ve literatürdeki yerleşik atıf 2009. Yazılan **doğru**.

---

## BÖLÜM B — DERGİNİN TEKNİK KONTROLÜ (zorunlu, tek satır)

`Declarations` altında, **Ethics Approval** ile **Consent to Participate** arasına:

> **Clinical trial number:** not applicable.

Her iki teknik kontrol maddesi bu tek cümleyle kapanır (Perspective, yeni ampirik çalışma yok).

---

## BÖLÜM C — İÇERİK: NEURAL DEVELOPMENT İÇİN YENİDEN ÇERÇEVELEME

### ★★★ Temel bulgu: gelişimsel içerik zaten metnin içinde, yüzeye çıkmamış

Dergi *"sinir sistemi gelişiminin tüm alanları"* diyor; makale ise erişkin metabolik nörobilim. **Ama makale üç güçlü gelişimsel çapa taşıyor ve hiçbirini kullanmıyor:**

| # | Metinde ne yazıyor | Niçin gelişimsel |
|---|---|---|
| **1** | §2: tanisitler *"specialized **radial glial** cells"*; α-tanisitler **Vimentin, Nestin, Sox2** eksprese ediyor | **Radyal glia** gelişimin kanonik hücre tipi; **Nestin + Sox2** nöral **progenitör** belirteçleri. Metin ARC nişinin bir progenitör popülasyonu barındırdığını **zaten söylüyor** — ama *"nörojenik niş"* demiyor |
| **2** | §6: bazal durumda **AgRP'nin ~%45'i, POMC'nin ~%24'ü** PNN taşıyor; ve kaynak **42**'nin başlığı: *"Hypothalamic perineuronal net **ASSEMBLY** is required for..."* | **PNN kurulumu** kritik pencere kapanmasının yapısal imzasıdır. Makale PNN'i **erişkin patolojisi** olarak ele alıyor ama bir **assembly** makalesine atıf yapıyor |
| **3** | §7: fosforlanmamış pRb *"safeguard[s] the **differentiated, post-mitotic state** of the neuron"*; Ghost POMC = **kimlik** kaybı, hücre kaybı değil | Bu **doğrudan gelişimsel biyoloji dili**: terminal farklılaşmanın **sürdürülmesi**. Ghost POMC, bir **kimlik bakım** arızasıdır |

### Önerilen tez cümlesi

> Arkuat enerji-denge devresi **radyal glial (tanisit) kökenli bir nişte kurulur** ve iki **gelişimsel bakım aygıtıyla** sabitlenir: **(i) PNN kurulumu**, plastisite penceresini kapatan yapı; **(ii) pRb/E2F1 kapısı**, post-mitotik nöronal kimliği sürdüren denetim noktası. Obezite, bu iki aygıtın **erişkindeki arızasıdır** — PNN'in **aşırı/yeniden kurulumu** ve pRb kapısının **bakım kaybı**. "Set-point savunması" dediğimiz halka, gelişimsel bakım makinesinin ele geçirilmiş hâlidir.

★★ **Bu çerçevenin üç avantajı:**
① Makalenin **mevcut materyalini** kullanıyor — yeni bir makale yazmak gerekmiyor
② **42 kaynağın tamamı** yerinde kalıyor
③ Projenin kendi bulgusu olan **asimetriyi** açıklıyor: set-point **yukarı** kolay taşınıp **aşağı** direnç gösteriyorsa, bunun doğal açıklaması **kritik pencerelerin bir kez kapanmasıdır**

### Yapılacak somut değişiklikler

| # | Değişiklik | Gerekçe |
|---|---|---|
| **C1** | **Başlık** gelişimsel çerçeveye çevrilir. Öneri: *"Developmental Maintenance of the Hypothalamic Energy Setpoint: Radial Glial Sensing, Perineuronal Net Closure, and pRb-Gated POMC Identity"* | Mevcut başlık (*"From Tanycytic Sensing to Arcuate Neurofibrosis"*) kapsamı hiç imlemiyor |
| **C2** | **Özet** yeniden yazılır: ilk cümle devrenin **nasıl kurulduğunu**, son cümle erişkin arızasını anlatır. Mevcut özet doğrudan lipolizle başlıyor | Hakem ilk paragrafta kapsam uyumu arıyor |
| **C3** | §2'ye **tek paragraf** eklenir: *"radyal glial köken ve kalıcı progenitör kapasite"* — Nestin/Sox2 zaten yazılı, yalnız sonucu söylenmiyor | En ucuz kazanç; metin zaten bu olguyu içeriyor |
| **C4** | §6'nın başına **tek paragraf**: *"PNN'ler normalde gelişimsel plastisite pencerelerini kapatır; arkuatta bazal kapsama %45/%24'tür — yani kapanma kısmîdir ve erişkinde yeniden tetiklenebilir"* | §6'yı patolojiden **gelişimsel mekanizmaya** bağlayan köprü; kaynak 42 bunu zaten destekliyor |
| **C5** | §7'ye **iki cümle**: pRb/E2F1'in **post-mitotik kimlik bakımı** olduğu açıkça söylenir; Ghost POMC *"de-differentiation benzeri, tersine çevrilebilir bir kimlik durumu"* diye konumlanır | §7 bu dili **zaten kullanıyor**, yalnız vurgulanmamış |
| **C6** | **İnsan gelişimsel çapası eklenir** — yeni kaynak: Sewaybricker LE ve ark., *Pediatr Obes* 2024, **PMID 38477234**: term **yenidoğanlarda** MBH T2 sinyali, **6. aya DXA ile ölçülen yağ yüzdesi artışını öngörüyor** | ⭐ Dergi için **kritik**: devrenin durumunun **doğumda** ölçülebildiğini ve sonrasını öngördüğünü gösteren tek insan verisi. Bu olmadan makale erişimsel kalıyor |
| **C7** | §9'un sınırlar kısmına bir madde: *"PNN kapanma zamanlaması ve perinatal maruziyetin bu zamanlamayı değiştirip değiştirmediği insanda ölçülmemiştir"* | Dürüst boşluk beyanı; aynı zamanda derginin ilgi alanına açık davet |
| **C8** | ⛔ **§3'ün ilk yarısı (Proposed Reductive Stress / RET) çıkarılır** | Aşağıya bakınız |

### ⛔ C8 — Reductive stress bölümü: artık karar net

Önceki turda *"halkada yeri yok ve yanlış metabolik fazda"* demiştim. Gelişimsel çerçeveye geçince **üçüncü bir gerekçe** ekleniyor ve karar kesinleşiyor:

| Gerekçe | |
|---|---|
| ① | §8'in altı adımından **hiçbirinde** yer almıyor (§3'ün ikinci yarısı — 4-HNE/UCP2 — adım 5'te var) |
| ② | *"Massive intracellular glucose flux"* ile başlıyor, yani **besin fazlalığı**; makalenin motoru ise **negatif enerji dengesi** → ters faz |
| ③ | ★ **Gelişimsel çerçeveyle hiç ilişkisi yok** — ne radyal glia, ne PNN, ne kimlik bakımı |
| ④ | Tek paragrafta **dört hedge**: *"Proposed"*, *"can force"*, *"in theoretical bioenergetic models"*, *"plausibly terminates"* |

→ **Çıkarılır.** §3 yalnızca *"Oxidative Lipotoxicity and 4-HNE/UCP2 Uncoupling"* olarak kalır ve §8 adım 5'e bağlanır. Kaynak **20** (Murphy) §3b ve §9'un 3. sınırında kullanılmaya devam ettiği için **kaynakçada kalır**.
★ Önceki turda alternatif olarak *"priming adımına dönüştürme"*yi önermiştim; **gelişimsel çerçevede priming işini artık C4/C6 yapıyor** (kısmî PNN kapanması + neonatal sinyal), dolayısıyla §3a'nın yeniden kullanımı **gereksiz**.

### Yoğunlaştırma (önceki turdan devam)

**Şekil 1 açıklaması gövdeyi tekrarlıyor:** legend (b) = §4'ün tamamı · (c) = §6+§7 · (d) = §8'in altı adımı. ~1.900 karakter. Açıklama **şeklin okunması için gerekli olanla** (panel içeriği, kısaltmalar) sınırlanırsa, §3a'nın çıkarılmasından **daha fazla** yer açılır ve gövdeden hiçbir şey kaybedilmez.

---

## BÖLÜM D — PROJEYLE ÇAPRAZ DOĞRULAMA (bağımsız teyit)

Makalenin iki ifadesi, projede **başka kaynaklardan bağımsız olarak** doğrulanmış bulgularla **birebir** örtüşüyor:

| Makale ne diyor | Projede ne doğrulandı |
|---|---|
| §2: *"β-tanisitler Vimentin, RAX, DARPP-32 eksprese eder ama **strictly GFAP-negative**"*; α-tanisitler *"variable GFAP **along dorsal boundaries**"* | ⭐ **İddia 864** (T220): *"ARC ve ME'ye bakan tanisitler vimentin-pozitif ve **GFAP-negatif**"*; GFAP yalnız **dorsal α2 ve bazı α1**'de. **Tam örtüşme** |
| §7: Ghost POMC — *"yapısal olarak korunmuş, apoptoz yok"* | ⭐ **İddia 863** (T220): Berkseth 2014 (**PMID 24914942**, POMC-tau-GFP **muhabir hattı** ile sayım) → *"POMC neuron number **did not differ**"*. **Bağımsız ikinci kaynak** |

★ **Öneri:** Berkseth 2014 **kaynakçaya eklenebilir** — §7'nin *"apoptoz yok"* iddiasını, kaynak 37'den (Léon, aynı Ghost POMC makalesi) **bağımsız** bir çalışmayla destekler ve §9'un *"insan histopatolojisi yok"* sınırını da nüanslandırır.

⚠ **Ve bir uyarı:** §6'nın PNN/insülin kolu **projede hiç denetlenmedi**. Özet, §8 ve Şekil 1c'de kesin sayılar taşıyor (**>%82**, **%45/%24**, **%33**) ve hepsi **tek kaynağa** (31) dayanıyor. Bu sayıları birincil makaleden (PMID 39294371) teyit etmemi isterseniz yapabilirim — en yüksek değerli kalan doğrulama bu.

---

## ÖNCELİK SIRASI

| Sıra | İş | Durum |
|---|---|---|
| 1 | Kaynak **31** DOI düzeltmesi | ⛔ gönderimi bloke edebilir |
| 2 | Kaynak **35** başlık düzeltmesi | ⛔ hakem görür |
| 3 | **Clinical trial** satırı | ⛔ dergi açıkça istedi |
| 4 | Kaynak **13** başlık kırpması | ⚠ |
| 5 | **C1-C2** (başlık + özet) | kapsam uyumu için zorunlu |
| 6 | **C3-C6** (gelişimsel köprüler + neonatal çapa) | içerik uyumu |
| 7 | **C8** (§3a çıkarma) + Şekil 1 legend kırpma | yoğunlaştırma |
| 8 | §6'nın sayılarının birincil teyidi | açık |
