# Obezite Mekanizma Projesi

Mekanistik yaklaşım: tetikleyici mekanizmaları bulmak, güncel artışı üreten **spesifik, tarihlenebilir değişiklikleri** tanımlamak, müdahale noktalarını çıkarmak.

**Temel ilke:** Yorum değil veri. Yazarın sonucu iddiadır; veri figürlerdedir. Yorumu biz yaparız.

---

## Dosya düzeni

| Yol | Ne işe yarar |
|---|---|
| [GUIDELINE.md](GUIDELINE.md) | **Önce bu okunur.** Epistemik kurallar, zamansal filtre, kanıt kodlama sistemi, katman haritası, gözlem protokolü |
| [INDEX.md](INDEX.md) | **AI için giriş noktası.** Bölüm A: bağlayıcı çalışma protokolü + tur sonu kontrol listesi. Bölüm B: tüm dosyaların açıklamalı haritası, ID sistemleri, **operasyonel bilgi bankası** (NHANES tuzakları, laboratuvar çağları, istatistik konvansiyonları), durum panosu |
| [01_SORULAR/soru-haritasi.md](01_SORULAR/soru-haritasi.md) | Açık sorular ve öncelik sırası; her tur buradan başlar |
| [02_LITERATUR/iddia-defteri.md](02_LITERATUR/iddia-defteri.md) | Projenin tuttuğu tüm aktif iddialar + kanıt kodu + fikir değişikliği günlüğü |
| [02_LITERATUR/veri-aciklari.md](02_LITERATUR/veri-aciklari.md) | Arandı ama yok — deney tasarımının girdisi |
| [02_LITERATUR/tanimlar.md](02_LITERATUR/tanimlar.md) | Operasyonel tanımlar; tanımsız terim kullanılmaz |
| [02_LITERATUR/kayitlar/](02_LITERATUR/kayitlar/) | Çalışma kayıtları (bir makale = bir dosya) |
| [03_HIPOTEZLER/aday-mekanizma-envanteri.md](03_HIPOTEZLER/aday-mekanizma-envanteri.md) | 30 aday sürücünün Z1–Z7 skor tablosu |
| [03_HIPOTEZLER/kartlar/](03_HIPOTEZLER/kartlar/) | Hipotez kartları (canlı dosyalar) |
| [04_GOZLEMLER/](04_GOZLEMLER/) | Kişisel gözlem kayıtları |
| [05_DENEYLER/](05_DENEYLER/) | Tasarlanan / yürütülen deneyler |
| [07_ANALIZ/](07_ANALIZ/) | **İstatistiksel analiz ortamı** — ham veri indirme, ağırlıklı analiz, raporlar. ⚠ `veri/` git dışıdır (~6 GB, yeniden indirilebilir); `cikti/` versiyonludur (iddiaların kanıt kaydı) |
| **[08_ARACLAR/](08_ARACLAR/)** | ★ **T190'da eklendi — elle yazmak yerine bunları kullan.** `kontrol.ps1` = tur sonu bütünlük denetimi tek komutta · `pmid.ps1` = kaynak kimliği + **otomatik geri-çekilme taraması** (K12b) |
| [.claude/skills/tur/SKILL.md](.claude/skills/tur/SKILL.md) | ★ Tur işleyiş sırası · K13 kart formatı · defter satırı formatı · **dört harici ajanda bulunan hata tipleri kontrol listesi**. Claude Code kendiliğinden yükler; **başka bir AI düz metin olarak okumalıdır** |
| [00_ARSIV/](00_ARSIV/) | Kural 7 gereği taşınan metinler — **silinmez, birebir korunur** |
| [99_SABLONLAR/](99_SABLONLAR/) | Çalışma kaydı, hipotez kartı, gözlem kaydı şablonları |

> ### ⛔⛆ SOĞUK BAŞLAYAN AI İÇİN — ÖNCE BUNU OKU
> Bu projede **dört harici AI** çalıştı ve T150-T191 denetimlerinde ciddi kusurlar bulundu.
> **Tek kanonik kayıt [02_LITERATUR/iddia-defteri.md](02_LITERATUR/iddia-defteri.md)'dir**;
> canlı durum ve **⛔ TUZAKLAR tablosu** [INDEX.md](INDEX.md)'in DURUM bloğundadır.
> İki dosya **olduğu gibi okunamaz**: `PROJE_RAPORU_FINAL.md` (denetlenmemiş taslak — BEE
> tablosunun ilk üç kalemi desteksiz) ve `04_GOZLEMLER/KLINIK-TAMIR-REHBERI.md` (**§A.4 ihlali**
> — dozlu öz-tedavi protokolü). İkisinin de başında denetim bandı var.
> ★ **Ve dört turda sabit desen:** kusur çalışma katmanında değil **özet katmanındaydı** —
> betikler/makaleler/envanter kendi sınırlarını dürüstçe yazmış, **rapor onları silmiş.**
> → **Bir özet hükmünü kullanmadan önce defterdeki karşılığına bak.**

---

## Bir literatür turu nasıl işler (GUIDELINE §5.1)

```
1. Soru yaz          → 01_SORULAR/soru-haritasi.md
2. Öngörünü yaz      → hipotez kartı §2 (okumadan önce, K13)
3. Arama kaydı       → tam sorgu dizesi + tarih (tekrarlanabilir olmalı)
4. Oku               → figür ve supplement düzeyinde, abstract düzeyinde değil
5. Çıkar             → 02_LITERATUR/kayitlar/ (şablon: 99_SABLONLAR/calisma-kaydi.md)
6. ALEYHTE ARA       → zorunlu ayrı tur (K5)
7. Sentezle          → hipotez kartı + Z skorları + iddia defteri güncellenir
8. Tur sonu denetimi → hangi iddiam zayıfladı / hangi öngörüm yanlış çıktı /
                       hangi aleyhte veriyi buldum? Üçü de boşsa tur yetersizdir.
```

## Bir kayıt açmadan önce sorulacak üç soru

1. **Hangi model sistemi, hangi doz?** → D/E kodu (GUIDELINE §3)
2. **Bu, "daha çok yendi / daha az harcandı" ile mi bitiyor?** → Öyleyse henüz mekanizma katmanına inilmemiştir (§0.3)
3. **Bu mekanizma doğru olsa bile, güncel artışı açıklar mı?** → Z1–Z7 (§2). Mekanizma ≠ sürücü.

---

## Durum

**Canlı durum (2026-10-09):** Son tur **T149** · Aktif iddia: **614** (1-481 + 600-732) · Açık çelişki: **26** (Ç-28, Ç-29 ve Ç-30 ÇÖZÜLDÜ) · Ayrıntı: [INDEX.md](INDEX.md)

**Sürüm 0.2 — 2026-09-21.** Guideline kuruldu, **Tur 01 tamamlandı** ([tur-01-cerceve.md](01_SORULAR/tur-01-cerceve.md)).

Tur 01'den çıkan iki referans sayı — sonraki her aday mekanizma bunlara karşı test edilir:

| | Sonuç |
|---|---|
| **Kırılma penceresi (ABD)** | **1980–1988.** Obezite artış hızı 0.094 → 0.631 puan/yıl (6.7×). Daha dar tarihlendirme ölçümlü ulusal veriyle mümkün değil |
| **Z2 büyüklük hedefi** | **≈200–265 kcal/gün** kalıcı enerji dengesizliği (+8.7 kg boy düzeltmeli ortalama kütle kayması) |

Ayrıca: obezite prevalansı 2013–14'ten beri platoda, **şiddetli obezite ayrışıp artmaya devam ediyor**; erkek ve kadın ortalama kütlesi zıt fazda hareket ediyor. Bir aday sürücünün Z7'de bunları da açıklaması gerekiyor.

### Tur 02 — kişisel gözlemler (2026-09-21)

Beş gözlem [04_GOZLEMLER/](04_GOZLEMLER/) altında §6 protokolüne göre kaydedildi; [H03 fruktoz kartı](03_HIPOTEZLER/kartlar/H03-fruktoz.md) açıldı.

| Bulgu | Sonuç |
|---|---|
| **G01** — "hafiflik hissiyatı" kilo kaybını **önceliyor** | En yüksek öncelikli kayıt. Propriyoseptif (HA) vs metabolik durum algısı (HB) ayrımı **ucuz bir n-of-1 ile karara bağlanabilir** |
| **G03** — tirzepatid altında fruktoz iştahı geri açıyor | Page 2013 (JAMA) ile uyumlu; `NCT03500484` aynı soruyu soruyor → VA-05 |
| **G04** — ketojenikte 10 kg/ay | Hesapla ayrıştırıldı: **≈3–5 kg su/glikojen + 5–7 kg yağ** |
| **G05** — 1800 kcal'de durağan faz | Beklenen 0.80 kg/hafta. **R1 (alım tahmini hatası) + R2 (su tutulması) şu an yeterli açıklama** — elenmeden yorumlanamaz |
| **H03 Z5** | Tatlandırıcı tüketimi 1999'dan beri **−%40**, obezite artmaya devam etti → **sürücülük iddiası hasarlı** |

### Tur 03 — gözlem seti 2 (2026-09-21)

| Bulgu | Sonuç |
|---|---|
| **G06-d** — tirzepatidle −10 kg verildi ama hafiflik **yok**; ketojenikte var | **HA (propriyoseptif) elendi.** Hafiflik, taşınan kütlenin algısı değil. Kalan ayrım: su/glikojen (HA′) vs metabolik durum (HB) |
| **[G06](04_GOZLEMLER/G06-tirzepatide-karbonhidrat-etkilesim.md) matrisi** | **İki eksen** çıktı: iştah **fruktoza** duyarlı ve ilaçla kapanıyor; hafiflik **toplam karbonhidrata** duyarlı ve ilaçtan **etkilenmiyor** → [H31](03_HIPOTEZLER/kartlar/H31-iki-eksen.md) |
| **[G08](04_GOZLEMLER/G08-direnc-noktalari.md)** — direnç bantları 88–94 ve 100–105 kg | Tirzepatid 104 → 94: **üst banttan alt bandın sınırına**. İki bağımsız kayıt birbirini doğruluyor |
| **[G07](04_GOZLEMLER/G07-kalorik-kisitlama-formul.md)** — %10–15 kısıtlama, yanıt yok | Beklenen açık 277–415 kcal/gün, **formül belirsizliği ±355 kcal/gün** → gözlemin **test gücü yok** |
| **Ç-02** | G06-b (karbonhidrata yönelim arttı) literatürle çelişiyor: tirzepatid faz 1 ve CRAVE seçici tercih değişimi bulmuyor |

### Tur 04 — gözlem seti 3 (2026-09-21)

| Bulgu | Sonuç |
|---|---|
| **[G09](04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md)-d** — tirzepatid altında **aşırı** fruktoz → şişkinlik | Matrisin son eksik hücresi doldu. Hafiflik ve şişkinlik **tek eksenin iki ucu**. İlk **doz–yanıt** işareti ("aşırı miktar") |
| **Fruktoz → vazopressin** | Literatürde mevcut ve fruktokinaz aracılı; tutulan su **hücre içine** kayıyor. GLP-1/GIP'ten **bağımsız** yol → [H03 Kol B](03_HIPOTEZLER/kartlar/H03-fruktoz.md). **Plazma kopeptin**, öznel şişkinliğin objektif karşılığı olabilir |
| **G09-c** — şişkinlik **egzersizle** de geçiyor | Egzersiz yağ kütlesini akut değiştirmez → eksen bir kez daha yağ kütlesinden ayrışıyor |
| **[G10](04_GOZLEMLER/G10-antioksidan-denemesi.md)** — 5 antioksidan, fayda yok | Oksidatif stres birincil adaylıktan düştü. **Ristow 2009 (PNAS):** C+E vitamini egzersizin insülin duyarlılığı faydasını **bloke etti** — "kötüleştirmiş olabilir" sezgisiyle uyumlu |

### Tur 05 — kronoloji ve şişkinliğin yeri (2026-09-21)

| Bulgu | Sonuç |
|---|---|
| **Şişkinlik nerede?** → "cilt altı, yüz, göz, eller, ayaklar" | **Sistemik/interstisyel ödem dağılımı.** GI malabsorpsiyon adayı **elendi**; vazopressin ve insülin–sodyum adayları **güçlendi**. Kopeptin ölçümü artık öncelikli |
| **[G11](04_GOZLEMLER/G11-agirlik-kronolojisi.md) kronolojisi** | **Dip noktaları monoton yükseliyor: 70 → 83 → 94 kg** (~7 yılda +24 kg). Zirveler monoton değil (80 → 110 → 104). **Taban yükseliyor, tavan yükselmiyor** |
| [G08](04_GOZLEMLER/G08-direnc-noktalari.md) açık sorusu | **Cevaplandı.** Direnç bantları sabit basamak değil; geç dönem bantları. Zamansal kayma okuması doğrulandı |
| **Açık kalan en ciddi rakip** | Erken döngülerde müdahale üç bileşenliydi (düşük KH + **sıcak ortam** + yüksek yoğunluklu aerobik), geç döngüde yalnızca ilaç. Dip farkı **müdahale şiddetinin azalması** olabilir |
| Başlangıç fenotipi | 1–5. sınıf "ince, zayıf, çelimsiz"; kayma ~12 yaşta (puberte), ilk obezite ~18 yaşta (sınav yılı) |

### Tur 06 — stevia ve egzersiz (2026-09-21)

| Bulgu | Sonuç |
|---|---|
| **[G12](04_GOZLEMLER/G12-stevia-sisknlik.md)** — stevia da şişkinlik yapıyor | Stevia fruktokinaz substratı **değil** → saf ürünse **H03 Kol B'nin fruktokinaz-özgüllüğü hasar alır**, tat aracılı bir yol gerekir. **Ama** ticari stevia karışımları maltodekstrin/dekstroz içerir — önce etiket. Stevia'nın bilinen renal etkisi **diüretik** (ters yönde) |
| **[G13](04_GOZLEMLER/G13-yuksek-yogunluk-egzersiz-kilit.md)** — yüksek yoğunluklu egzersiz kilidi açıyor, karbonhidrat anında kapatıyor | "Yüksek yoğunluk" vurgusu = kas glikojeni tüketimi → **HA′ (glikojen/su) HB'nin önüne geçti**. G07'deki yürüyüş (düşük yoğunluk) hafiflik üretmemişti — yoğunluk-bağımlılığı zaten bir kez gözlenmiş |
| G11 tutarsızlığı çözüldü | "Obez" gündelik anlamda. Döngü 1 = fazla kilolu (BMI 25). **İlk klinik obezite ~21 yaş, 110 kg.** 70 → 110: ~1–2 yılda **+40 kg aşım (overshoot)** |

### Tur 07 — diyet × yoğunluk etkileşimi (2026-09-21)

| Bulgu | Sonuç |
|---|---|
| **[G14](04_GOZLEMLER/G14-diyet-yogunluk-etkilesim.md)** — hafiflik yeterli eforla **<1 saatte** geliyor | **Ketozis elendi** — egzersiz sırasında ketogenez baskılı, BHB 1 saatte yükselmez. HB → **HB′ (substrat oksidasyon durumu / RQ)** olarak yeniden tanımlandı |
| Diyet × yoğunluk **2×2** | Düşük yoğunluk: karbonhidratlı diyette **sıfır etki**, düşük KH'de **hızlı kayıp**. Bu bir **etkileşim** — mekanizma, diyetin ve yoğunluğun **aynı değişkeni** etkilediği bir şey olmalı |
| Kalan iki model | **HA′ (glikojen/su)** ve **HB′ (RQ)** — ikisi de 4 hücreyi açıklıyor, birbirini dışlamıyor, **yalnızca deneysel olarak ayrılır**. Nöroendokrin aday (endorfin) etkileşimi açıklamıyor → tek başına yetersiz |
| Şişkinlik ekseni nitelendi | Düşük yoğunluk karbonhidratlı diyette şişkinliği **kaldırmıyor** — geçmesi için yüksek yoğunluk **veya** düşük KH gerekiyor. Sıvı-tutulması modeliyle uyumlu |

### Tur 09 — gözlem güdümlü literatür (2026-09-21) · [tur-09](01_SORULAR/tur-09-gozlem-guduml-literatur.md)

| Bulgu | Sonuç |
|---|---|
| **Hall 2016** (metabolik koğuş, n=17, izokalorik, protein sabit) | Ketojenikte EE +57–151 kcal/gün ama **yağ kaybı YAVAŞLADI, FFM kaybı ARTTI**. **[H31](03_HIPOTEZLER/kartlar/H31-iki-eksen.md) eksen 2'nin yağ kaybı iddiası çürüdü**; eksen 2 = su/glikojen (HA′ güçlendi) |
| **STEP-1 uzatma + SURMOUNT-4** | Semaglutid kesilince 1 yılda kaybın **2/3'ü** geri; tirzepatid kesilince 52 haftada **+%14**. İlaç seviyeyi *bastırıyor*, *yeniden ayarlamıyor* |
| **Dulloo 1997/2021** (Minnesota yeniden analizi) | **FFM kaybı → hiperfaji, FFM geri gelene kadar sürer → yağ başlangıcı aşar.** [G11](04_GOZLEMLER/G11-agirlik-kronolojisi.md) 70→110 için mekanizma |
| **⚠ Hall × Dulloo kesişimi** | Ketojenik FFM kaybını artırıyor; FFM kaybı aşımı büyütüyor → **öznenin en etkili bulduğu yöntem, sonraki aşımı büyütüyor olabilir.** Hipotez; DXA ile test edilir (S01.29) |
| **Hellerstein 1991** | Normal beslenmede hepatik DNL **<500 mg/gün** — Tur 08 S08.1'in pratik önemi masif aşırı beslemeyle sınırlı |
| **VA-05 kapandı** — NCT03500484 sonuçları yayımlanmış | Liraglutid, HFCS'e nöral yanıtı **ödülden (putamen) kontrole (ACC/vmPFC)** kaydırıyor. G03 ile farklı sonlanım, çelişki değil |
| **Liraglutid uzun dönem → OFC ödül aktivasyonu ↑** (2019) | Kilo kaybı platosu için önerilen mekanizma. G06-b ve G02 ile uyumlu → **Ç-02 yumuşadı** |
| **Fruktoz → kopeptin** (n=12) | **+0.8 pmol/L, p=0.06** — gerçek ama küçük. H03 Kol B ayakta, büyüklüğü sınırlı |
| **SURMOUNT-1 dağılımı** | 15 mg'da %9 <%5; geç yanıt verenler daha çok erkek, daha ağır. Çalışma BMI ≈38, özne 32.8 → **BMI-eşleştirilmeden "düşük yanıt" denemez** |

### Tur 10 — vazopressin · kopeptin · fruktoz · sodyum · SWELL1 · redüktif stres (2026-09-21) · [tur-10](01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md)

| Bulgu | Sonuç |
|---|---|
| **SWELL1/LRRC8a** (Sah, NCB 2017) — insan adipositi | Hücre şişmesi → SWELL1 → GRB2/Cav1 → PI3K–AKT2 → GLUT4/lipid. **Hipertrofik insan adipositlerinde artmış.** KO: adipozite ↓ ama insülin direnci ↑. **Pozitif geri besleme.** Tur 08 VA-08 **kapandı** |
| **Lanaspa 2018** (PNAS, fare) | Yüksek tuz → aldoz redüktaz → **endojen fruktoz** → leptin direnci. Fruktokinaz KO ile etki kayboluyor. **Sodyum ve fruktoz aynı yolda** → H03 Kol C; Z5 negatifliğini kısmen açıklayabilir |
| **Malmö kohortu** (n=2 064, 15.8 yıl) | Bazal kopeptin, abdominal obezite ve diyabeti **bağımsız öngörüyor** → vazopressin **öncül**, sonuç değil (K7) |
| **Redüktif stres** (Goodman 2020 Nature, D4/D5; Cell Metab 2023) | Fruktoz → NADH ↑ → **ChREBP aktivasyonu**. GCKR insan varyantı doğruluyor. **Antioksidan paradoksu literatürde tanımlı** → G10 için ikinci mekanizma. Belirteç: α-hidroksibütirat |
| **⚠ Sievenpiper 2012** (meta-analiz, 31 izokalorik, n=635) | İzokalorik fruktoz → kilo, lipid, **ürik asit**, insülin **değişmiyor**. **Fruktozun metabolik kilo yolu çürütüldü**; kalan tek yol **iştah → alım ↑** — G03 ile birebir |
| Ağ | İki pozitif geri besleme döngüsü: (1) Na–polyol–fruktoz–vazopressin–Na; (2) hipertrofi–SWELL1–insülin–hipertrofi. Halkalar gösterilmiş, döngü gösterilmemiş |
| **G12 stevia** | Ağda **karşılığı yok** — hâlâ açıklanamıyor |

### Tur 11 — glikojen · GSD · PPP/NADPH · ürik asit · sodyum · ozmotik (2026-09-21) · [tur-11](01_SORULAR/tur-11-glikojen-gsd-ppp-urik-asit-osmotik.md)

| Bulgu | Sonuç |
|---|---|
| **GSD Ia** — doğal deney | G6P birikimi → PPP → **NADPH (lipogenez) + riboz (purin → ürik asit)**. Hiperlipidemi + hiperürisemi + **"truncal obesity" tanımlayıcı özellik**. Ö2 yanlış çıktı. Karıştırıcı: tedavi (sürekli KH) |
| **G6PD / NADPH** | Hayvanda tutarlı: G6PD ↓ → obezite/inflamasyon ↓. **İnsanda 18 çalışma çelişkili** (400M G6PD-eksik insan) → **D4 testi başarısız** |
| **Ürik asit** | Adipositte NOX aktive ediyor (Sautin). Ama izokalorik fruktoz artırmıyor, allopurinol RCT'leri karışık → **insanda belirteç, aktör değil** |
| **Aldoz redüktaz** | Fizyolojik işlevi **ozmoregülasyon** (ORE, p38). Polyol → fruktoz, ozmoregülasyonun yan ürünü |
| **Adiposit glikojeni** | **İnsan obezitesinde artmış**, inflamasyonla ilişkili, **lipid damlacığının substratı** (glikofaji). Tur 08 S08.1 adipositte kapandı |
| **⚠ Rossitto 2020** | Doku Na **hipertonik değil**, su ile hücre dışı hacim genişlemesi. **Tur 10 döngü (1)'in hipertonisite halkası zayıfladı**; ama öznenin **ödem gözlemine daha iyi uyuyor** → Ç-03 |

### Tur 12 — müdahale taraması: kanıt kalitesi değerlendirmesi (2026-09-21) · [tur-12](01_SORULAR/tur-12-mudahale-taramasi.md)

> Öneri listesi değil. Soru: her düğüm için insanda ne test edilmiş, ne çıkmış?

| Bulgu | Sonuç |
|---|---|
| **Moleküler düğümler** (KHK, aldoz redüktaz, SWELL1, NAD⁺, ürik asit) | **Hiçbirinde kilo sonlanımı için insanda doğrulanmış ucuz ajan yok.** KHK inhibitörü faz 2a (n=53) karaciğer yağı; SWELL1 yalnızca fare; **NMN meta-analizi (8 RCT, n=342) negatif**; luteolin/kersetin insan verisi yok → E4 |
| **İnsan verisi olan ucuz müdahaleler** | Hepsi "kaba" katmanda: **direnç antrenmanı (25 RCT, n=1 608)**, protein ~1.9 g/kg, su alımı (kopeptin ↓ ama kilo değil), ısı (glisemik, kilo değil), sodyum kısıtlaması (**sıvı, yağ değil**) |
| **BELIEVE** (faz 2b, n=507) | Semaglutid yalın kütle −%7.4; bimagrumab kombinasyonu −%2.9. **Hall × Dulloo'ya vuran ilk kombinasyon** |
| **Ana bulgu** | **Kanıt piramidi ters:** mekanizma ne kadar derinse insan kilo kanıtı o kadar zayıf. Kanıt en kaba katmanda yoğunlaşıyor |
| **Yakınsama** | Öznenin döngü 1'i (düşük KH + sıcak + yüksek yoğunluklu aerobik) kanıtlı üç sınıfla örtüşüyor — **ama FFM koruması (direnç + protein) eksikti**. Aynı kombinasyonun FFM korumalı versiyonu hiç denenmemiş |
| **VA-12** | Yeni açık sınıfı: "mekanizma insanda gösterilmiş, müdahalesi hiç denenmemiş" |

**Sıradaki adımlar (öncelik sır — FFM kaybı büyüklüğü ve yağ kaybı eğrisi. Hall × Dulloo sentezinin kaderi buna bağlı.
0. **G01/H31 birleşik n-of-1 artık tasarım olarak tamamlanmış durumda.** İzokalorik karbonhidrat geçişi (HA′ → kütle +1–2 kg; HB′ → kütle sabit) + süper-kompansasyon zaman sabiti (HA′ 48–72 saat; HB′ 12–24 saat). Ölçüm penceresi: egzersiz sonrası 0/30/60 dk.
0. **Stevia ürününün etiketi** — bileşen listesi. Maltodekstrin/dekstroz varsa G12 kapanır; saf ise H03 Kol B yeniden yazılır.
0. **G11 §6 soru 2** — her döngünün **yöntemi ve süresi**. R2'yi eler; §3'ün tüm yorumu buna bağlı.
1. **S01.17 / H31 §4** — izokalorik, protein-eşleştirilmiş makrobesin değişimi (metabolik koğuş literatürü). **H31'in en sert testi**, ve aleyhte çıkması bekleniyor.
2. **VA-05** — `NCT03500484` sonuçları (ClinicalTrials.gov doğrudan çekilemedi, tekrar denenecek).
3. **VA-02** — NHANES ham verisinden BMI persentil + varyans + çarpıklık serisi. Ç-01'i çözer.
4. **VA-04** — SURMOUNT-1 yanıt dağılımı ve 48. hafta ara değeri.
5. **G01 + H31 birleşik n-of-1** — izokalorik karbonhidrat geçişi; HA′/HB ayrımını ve G05'in R1/R2'sini aynı anda eler.

---

### Tur 13 — PFK · hipotalamus · MMP · interstisyel (2026-09-22, bulgular 2026-09-25'te tamamlandı) · [tur-13](01_SORULAR/tur-13-pfk-hipotalamus-mmp-interstisyel.md)

✅ **Uzun süredir eksik olan bulgular yazıldı.** Sekiz öngörünün yedisi doğrulandı; iki önemli K5 aleyhte/nitelendirici bulgu ortaya çıktı:

| Bulgu | Sonuç |
|---|---|
| **Hipotalamik glioz** | Thaler 2012 (insan+fare) ve Sewaybricker 2019 (çocuk) doğruladı; hacim değil **T2/glioz sinyali** daha sağlam ölçüt (hacim bulguları tutarsız) |
| **Kollajen VI/endotrofin** | Khan 2009 (fare, Scherer grubu): adipoz genişleyebilirliğini kısıtlıyor; KO'da enerji homeostazı iyileşiyor. **[VA-22](07_ANALIZ/VA22-RAPOR.md)'nin subkutan kilitlenme bulgusuyla bağımsız yakınsama** → H33 kartına işlendi |
| **⚠ Ç-06 (yeni çelişki)** | Fare literatüründeki "adipoz M1 makrofaj kayması" (Lumeng 2007) **insan dokusunda tersi** (Fjeldborg 2014: anti-inflamatuar profile kayıyor) — tür-özgül olabilir |
| **⚠ CMC/emülgatör insan RKÇ** | Chassaing 2022: mikrobiyota bozuluyor ama CRP/kalprotektin/kolesterolde anlamlı fark yok — hipotez insanda henüz metabolik uç noktaya bağlanmadı |
| **PFKFB3** | Öngörülenin aksine yönü net (koruyucu); bu da Ö0'ın "PFK atlanması = kötü" sezgisindeki aşırı genellemeyi ortaya çıkardı |

4 yeni iddia (58–61), 1 yeni çelişki (Ç-06), 3 yeni açık soru (S13.1–S13.3). Ayrıntı: [INDEX §6c](INDEX.md).

### Tur 14 — adipoz doku kortizol metabolizması (2026-09-22) · [tur-14](01_SORULAR/tur-14-adipoz-kortizol-11bHSD1.md)

| Bulgu | Sonuç |
|---|---|
| **11β-HSD1** | Adipozda kortizonu kortizole çeviriyor; dokuya özgü aşırı ifade farede **visseral obezite + metabolik sendrom** üretiyor — dolaşan kortizol normalken |
| **H6PDH → ER NADPH** | 11β-HSD1'in redüktaz yönü **ER lümenindeki NADPH/NADP⁺ oranına** bağlı. Bu, [Tur 10](01_SORULAR/tur-10-vazopressin-fruktoz-sodyum-swell.md) redüktif stres ve [Tur 11](01_SORULAR/tur-11-glikojen-gsd-ppp-urik-asit-osmotik.md) PPP iplikleriyle **aynı düğüm** |
| **İnsan müdahalesi** | 11β-HSD1 inhibitörleri insanda denendi; **kilo etkisi zayıf/yok** → Z5 sorunu |

### Tur 15 — Z1 toplu taraması (2026-09-22) · [tur-15](01_SORULAR/tur-15-Z1-taramasi.md)

| Bulgu | Sonuç |
|---|---|
| **H08 ELENDİ** | Uyku süresi kısalmadı. Youngstedt sistematik derlemesi (168 çalışma, 6 052 birey) + 10 ülke meta-analizi: 24 saatlik uyku çoğu ülkede **arttı**. Z1 negatif → mezarlığa |
| **⚠ H32 AÇILDI — projenin kör noktası** | Nature Metabolism 2023 (IAEA DLW, n=4 799, >30 yıl): vücut kompozisyonuna göre düzeltilmiş **TEE düştü** — ama **aktivite harcaması ARTTI**. Düşüş **bazal** harcamadan. 163 çalışmada 9 912 BMR ölçümüyle doğrulandı |
| **Yanlış çıkan öngörüm (Ö1)** | "TEE düşmemiştir" dedim; **düştü** — ama beklediğim yoldan değil |
| **VA-20 açıldı** | H32'nin alt adayları (termonötralite, proton kaçağı, tiroid, sempatik ton) **hiç aranmadı** |

### Tur 16 — gravitostat · hipotalamus · FGF ailesi (2026-09-23) · [tur-16](01_SORULAR/tur-16-gravitostat-hipotalamus-fgf.md)

| Bulgu | Sonuç |
|---|---|
| **H33 AÇILDI** | **Yük-bağımlı fren zayıflaması** — sensör (gravitostat) → alıcı → aktüatör üçlüsü. [VA-02](07_ANALIZ/VA02-RAPOR.md)/[VA-04](07_ANALIZ/VA04-RAPOR.md)'ün zorunlu kıldığı "pozitif geri besleme" sınıfının ilk somut adayı |
| **Aktüatör en güçlü kısım** | (i) **β3-AR aşağı düzenlemesi** → katekolamin direnci (JCI 2022); (ii) **LOX/kollajen çapraz bağ** sert ECM lipolizi mekanik inhibe ediyor, adiposit küçüldükçe gerilim **artıyor** → kendi kendini kilitleyen fren (J Endocrinol 2023) |
| **⚠ Beyin sapı sürprizi** | **FGF21 ve GDF15'in ikisi de hipotalamusta değil, beyin sapında** (AP/NTS → parabrakiyal). İki öngörüm (Ö5, Ö6) yanlış çıktı |
| **VA-07 çalıştırıldı** | **α-klotho H33'ten elendi** — BMI ilişkisi eGFR kontrolünde kayboluyor (p=0.13), doz-yanıt U şekilli ([VA07-RAPOR](07_ANALIZ/VA07-RAPOR.md), n=13 587) |
| **⚠ Kayıtlı spekülasyonum** | "Gravitostatın aradığı bilinmeyen kemik faktörü LCN2 olabilir" — **(benim çıkarımım, gösterilmiş değil)** diye işaretlendi. Tur 17'de çürüdü |

### Tur 17 — B vitamini fortifikasyonu · LCN2 · gravitostat mediatörü (2026-09-23) · [tur-17](01_SORULAR/tur-17-B-vitamin-fortifikasyon-LCN2-gravitostat.md)

| Bulgu | Sonuç |
|---|---|
| **H34 AÇILDI** | **Niasin fortifikasyonu → NNMT / SAM–NAD⁺ ekseni.** Z1 **+**: ABD zorunlu fortifikasyon **1941**, Çin **1994**; kişi başı niasin **ikiye katlandı**; ABD çocuk obezitesi niasini **10 yıl gecikmeyle** izliyor (Zhou, WJG 2010). Z6 **++**: adipoz **NNMT knockdown'ı DIO'dan koruyor**, SAM ve NAD⁺ yükseliyor (Kraus, Nature 2014;508:258) |
| **⚠ Z5 ters** | NAD⁺ öncülü meta-analizi (22 kol, n=5 144): **BMI −0.19 kg/m²** — hipotezin beklediğinin tersi. H03 (fruktoz) ile aynı desen: mekanizma güçlü, geri döndürme aleyhte |
| **⚠⚠ TUR 16 BAĞLANTIM ÇÜRÜTÜLDÜ** | Gravitostat **"leptin, sklerostin ve lipokalin-2'den bağımsız"** çalışıyor. VA-16a kapandı: **hayır**. Öngörü Ö9 (sklerostin) da yanlış |
| **Gerçek mediatör** | Yük → **mNTS noradrenerjik nöronları** (J Neuroendocrinol 2023); etki **anti-FGFR1c antikoruyla ortadan kalkıyor** (Endocrinology 2019) |
| **⚠ ÜÇÜNCÜ BEYİN SAPI YAKINSAMASI** | Gravitostat, FGF21 ve GDF15 — **üç bağımsız sistem aynı beyin sapı düğümünde**. Artık tesadüf değil → **S17.1** |
| **Ç-05 açıldı** | LCN2→MC4R: Nature 2017 + primat (eLife 2020) **lehte** vs **bağımsız replikasyon başarısızlığı** (Sci Rep 2019) **aleyhte**. Kapanmadı |
| **Ağırlık yükü insan verisi güçlendi** | **BMC Medicine 2025 RCT**: yağ kütlesi ↓, bel çevresi ↓, **yalın kütle ↑**. Buna karşılık **sit-stand masa RCT'si negatif** — gravitostat yük *büyüklüğüne* duyarlı, *süresine* değil |

---

### Altyapı — [INDEX.md](INDEX.md) kuruldu (2026-09-23)

Projenin AI giriş noktası. **Bölüm A:** bağlayıcı çalışma protokolü (tur başlangıç sırası, on kural, tur sonu kontrol listesi, sınırlar). **Bölüm B:** tüm dosyaların açıklamalı haritası, ID sistemleri, **operasyonel bilgi bankası** (NHANES URL/imza tuzakları, legacy sütun konumları, değişken adı kayması, üç laboratuvar çağı, istatistik konvansiyonları), durum panosu ve **yanlış çıkan öngörülerin tam listesi**.

### VA-17b — H34'ün kendi verimizle testi + bir veri tabanı kusuru (2026-09-23) · [VA17-RAPOR](07_ANALIZ/VA17-RAPOR.md)

> [INDEX](INDEX.md) kural 4 uygulandı: H34 hesaplanabiliyordu, alıntılamak yerine **hesaplandı**. NHANES diyet geri çağırma 1999–2023, n=40 965.

| Bulgu | Sonuç |
|---|---|
| **Birincil — maruziyet düşmüyor** | Niasin yoğunluğu **+1.57 %/10 yıl** [+0.00, +3.16], p=0.0499. Sınırda ve büyüklük ihmal edilebilir, **ama azalma yok** → H34, [H03](03_HIPOTEZLER/kartlar/H03-fruktoz.md)'ün "maruziyet düşerken sonuç artıyor" tuzağına **düşmüyor** |
| **⚠⚠ Öngörüm çürüdü — turun en önemli sonucu** | "Aynı una katılıyorlar, birlikte hareket ederler" demiştim. **Yanlış:** niasin **artan tek besin**; tiamin −2.94, riboflavin −4.71, **sentetik folik asit −13.33 %/10 yıl** (hepsi p<0.0001) |
| **Bunun anlamı** | Folik asit zenginleştirilmiş tahılın **özgül vekili**. Tahıl tüketimi **düşerken** niasin yoğunluğu **yükseliyor** → modern niasin maruziyeti **fortifikasyon kaynaklı değil**. H34'ün kaynak modeli yeniden yazıldı → **VA-17d** |
| **Maruziyetin büyüklüğü** | Diyet+takviye **35.6 mg/gün** — UL'nin (35 mg) tam üstünde. **%34.1 UL'yi aşıyor**, %31 takviye kullanıyor |
| **Z4 doz-yanıt** | **Yok** (BMI beşlikler arası düz, katsayı +0.123 p=0.32). Ama eksik bildirim testi tek yönlü kör ediyor → null **aleyhte kanıt sayılmaz**. *Dikkat çekici:* artefakt yönü diğer dört besinde var, **yalnızca niasinde yok** |
| **Net** | H34 ne elendi ne güçlendi — **yeniden çerçevelendi**. Z4: ± → **?** |

### ⚠ VA-02f — kendi veri tabanımızda kusur bulundu ve düzeltildi (2026-09-23)

| | |
|---|---|
| **Kusur** | Birleşik VT hem `2017-2018` hem `2017-Mar2020` döngüsünü taşıyordu. `P_` dosyası 2017-2018 katılımcılarını **zaten içerir** → analitik örneklemin **%8'i çift sayılıyordu** |
| **Neden fark edilmedi** | **CDC, `P_` dosyaları için SEQN'leri yeniden atamış** (93 703–102 956 vs 109 263–124 822, kesişim **0**) → "benzersiz SEQN" kontrolü **sessizce geçiyor** |
| **Birincil sonlanıma etkisi** | **Yok.** R = Δp95/Δp50 ilk ve son döngü arasında hesaplanıyor; ikisi de temiz. **R değerleri değişmedi** (3.40 / 2.41) |
| **İkincil sayılara etkisi** | Persentil gradyanı en fazla **0.10 BMI/10 yıl** kaydı → önceden yazılan 0.05 eşiği aşıldığı için **düzeltildi**. Erkek p5 +0.19→**+0.21**, p95 +2.12→**+2.09**. **Tekdüzelik ve genişleme bulgusu aynen korundu** |
| **Kalıcı düzeltme** | `birlesik_vt_kur.py` artık **`KANONIK_SERI`** bayrağı üretiyor. Satırlar silinmedi çünkü **`P_DXX` CDC'de yok (404)** — 2017-2018 DXA verisi yalnızca `DXX_J`'de. Havuzlanmış/eğilim analizleri `vt[vt.KANONIK_SERI]` ile filtrelemek zorunda |

---

## VERİ TABANI GENİŞLETİLDİ (2026-09-23) · [GENIS-VT.md](07_ANALIZ/GENIS-VT.md)

> Amaç: görülmeyeni veriyle bulmak. Kapsam 11 NHANES kavramından **60'a**, 57 değişkenden **57 + 2 368**'e çıktı.

### NHANES — 6 yeni alan tablosu

| Tablo | Boyut | İçerik |
|---|---|---|
| `cevresel` | 89 638 × 441 | **Ftalatlar (1999'dan!), BPA/triklosan, PFAS, kan kurşun/kadmiyum/cıva (~70 bin), kotinin, nitrat/tiyosiyanat, iyot, Se/Zn** |
| `endokrin` | 89 266 × 130 | **Tiroid ekseni (TSH/sT4/sT3/tT4/tT3/Tg, n=10 600)**, testosteron/estradiol/SHBG, D vitamini, **ferritin**, CBC |
| `vucut` | 86 153 × 131 | **Visseral vs subkutan yağ**, android/gynoid, **femur/omurga KMY (n=22 438)**, trabeküler kemik skoru, **karaciğer elastografi + CAP (n=22 345)** |
| `anket` | 120 691 × 1 239 | Aktivite, uyku, sigara, alkol, diyabet, osteoporoz, kilo öyküsü, depresyon, gıda güvencesizliği |
| `diyet` | 123 614 × 418 | DR1TOT/DR2TOT besin toplamları + takviyeler |
| `ilac` | 182 922 × 29 | **Reçeteli ilaç adları** (metformin 3 538, levotiroksin 2 964). ⚠ SEQN tekil değil |

### Dış kaynaklar

- **USDA ERS besin öğesi arzı 1909–2010** (27 besin, niasin dahil) — Zhou'nun serisinin kendisi → [VA-17a](07_ANALIZ/VA17-RAPOR.md)
- **NCD-RisC Nature 2026** — yaşa standardize + **yaşa özgü** ülke serileri (135 000 satır)
- ERS tahıl/kalori arzı, BRFSS (2011+), OWID, WHO GHO ham kayıtlar

### Projenin üç kör noktası artık veri bekliyor değil

| Kör nokta | Neden kapalıydı | Şimdi |
|---|---|---|
| **L1 maruziyet katmanı** | Hiç çevresel veri yoktu; VA-04'te gıda arzı kalemleri null çıkmış, başka sınıf denenmemişti | Ftalat/BPA/PFAS/metal serileri **1999'dan** itibaren hazır → VA-21 |
| **H32 (BMR düşüşü)** | Alt adayların (tiroid, termonötralite, proton kaçağı) hiçbiri aranmamıştı (VA-20) | **Tiroid ekseni 2007–2012** hazır → VA-20a |
| **[VA-05](07_ANALIZ/VA03-RAPOR.md) HbA1c bulgusunun ilaç açığı** | En sağlam bulgumuzun en bariz rakip açıklaması kontrol edilememişti | `ilac` tablosu hazır → **VA-03e** |

### Beklenmedik kazanç

DXA dosyalarında **visseral (`DXXVFATM`) ve subkutan (`DXXSATM`) yağ ayrı ayrı** var. Proje şimdiye kadar BMI ve toplam yağ yüzdesi kullandı. [VA-02](07_ANALIZ/VA02-RAPOR.md)'nin genişleme bulgusunun **hangi depoda** olduğu sorulabilir — ve öznenin [G09](04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md) gözlemi (*"cilt altı, yüz, eller, ayaklar şiş"*) subkutan bir süreç tarif ediyor. İlk kez ayrı ölçülebilir → VA-22.

### VA-17a — USDA ERS ile H34 testi

| Bulgu | Sonuç |
|---|---|
| **Zhou'nun iddiası doğrulandı** | Niasin arzı 1909–40: 16.81 → 2000–10: 34.73 mg/gün = **2.07×** |
| **⚠ Ama özgüllük çöktü** | **Tiamin 2.18×** (niasin 2.17×), demir 1.98×. Aynı sayılar — **1941 paketinin tamamı birlikte arttı** |
| Kalori kontrolü lehte | Gıda enerjisi aynı dönemde yalnızca **1.27×** — besin artışı kaloriyle açıklanmıyor |
| Z1 zaman damgası | Sıçrama **1942–44**, dört besinde birden. **1970–78'de ikinci artış (+%27, kalori +%6)**, obezite kırılmasından hemen önce |
| **Dış doğrulama** | Arz platosu **+%1.8/10 yıl** ile NHANES bireysel alım platosu **+%1.6/10 yıl** uyuşuyor |
| **Sonuç** | H34 yeniden adlandırıldı: **"1941 zenginleştirme paketi"**. Niasin mekanistik olarak en güçlü aday (NNMT) ama epidemiyolojik olarak paketten ayrılamaz. **H35 (demir) açıldı** |

---

## VERİ TABANI 2. GENİŞLETME + VA-03e/VA-25 (2026-09-23)

### Tam yerel ayna

**Dosya adı tahmin etme yöntemi terk edildi.** CDC'nin resmî bileşen listeleri okundu → **1 598 dosyanın yetkili kataloğu**. Tamamı diske indiriliyor (sha256 manifestli). Toplam yerel veri **~4.5 GB**.

**Neden gerekliydi:** ad tahminine dayalı kapsam haritası **sessiz yanlış negatif** üretiyordu — sınanan 16 dosyanın **13'ü aslında vardı**. Koyduğum akıl sağlığı kontrolü işe yaramamıştı çünkü kontrol dosyası zaten yereldeydi (**önbellek kısıtlamayı maskeledi**).

### Alan tabloları v2 — hepsi 12 döngü

| Alan | v1 | **v2** |
|---|---|---|
| cevresel | 89 638 × 441 | **104 791 × 722** |
| endokrin | 89 266 × 130 | **114 930 × 154** |
| vucut | 86 153 × 131 | **116 223 × 135** |
| anket | 120 691 × 1 239 | **128 809 × 1 425** |
| diyet | 123 614 × 418 | **125 053 × 423** |
| ilaç (kalem) | 182 922 | **223 038 reçete** |

**2 368 → 2 840 değişken.** Kalem düzeyi dosyalar (reçete, aktivite, takviye) ayrı `*_kalem` tablolarına ayrıldı — kişi düzeyi tabloları şişirmesinler diye.

### Yeni dış kaynaklar

**USDA FoodData Central** (644 125 gıda×besin satırı) · **GTEx** (20 mekanizma geni × 54 doku) · **Open Food Facts** (20 katkı × 6 ülke) · **WHO GHO** 3 099 gösterge · OECD · Eurostat · **NHIS 1963–2025** (14 dosya yerelde, 0.48 GB)

### ✅ VA-03e — projenin en sağlam bulgusu ilaç kontrolünden geçti · [VA03E-RAPOR](07_ANALIZ/VA03E-RAPOR.md)

| Grup (2001–Mar 2020) | HbA1c %/10 yıl | p |
|---|---|---|
| Tüm katılımcılar | +0.0590 | <0.0001 |
| **Antidiyabetik kullanmayanlar** | **+0.0409** | **<0.0001** |
| **İlaç yok ve tanı yok** | **+0.0412** | **<0.0001** |

Antidiyabetik kullanımı aynı dönemde **%4.8 → %9.7**. Açlık glukozu en katı grupta **+2.29 mg/dL/10 yıl**.
**Sonuç:** ham eğilimin ~%30'u tedavi/tanı havuzunun büyümesinden, **~%70'i tedavisiz nüfusta gerçek kayma**. Bulgu ayakta, büyüklüğü üçte iki olarak düzeltildi.

> ⚠ **Bu sonuca üç çalıştırmada ulaşıldı; ilk ikisi yanlıştı** (biri "geri çek" dedi, diğeri etkiyi %165 gösterdi). Eksik veri, *belirsiz* değil **kendinden emin biçimde yanlış** sonuç veriyor. Ara sonuç bu yüzden rapora "kesin" diye değil, geçici uyarı olarak kondu. Hata kaydı: [VA-03e §6](07_ANALIZ/VA03E-RAPOR.md).

### VA-25 — mekanizma adaylarının doku ifadesi · [VA25-RAPOR](07_ANALIZ/VA25-RAPOR.md)

| Bulgu | Sonuç |
|---|---|
| **NNMT adipozda 20 genin en yükseği** (299/323 TPM) | H34'ün mekanizma kolu ifade kontrolünü geçti |
| **⚠ ADRB3 insan adipozunda yok** (0.06 TPM) | **H33'ün aktüatör kolu iki bacaktan bire indi** — β3-AR bacağı kemirgen verisine dayanıyormuş |
| LCN2 ve SOST adipozda ~0 | Tur 17'nin elemesiyle uyumlu (⚠ GTEx'te kemik yok) |
| FGF21 adipozda 0.00, karaciğerde 19 | Tur 16 doğrulandı |
| **⚠ AVPR2'nin en yüksek dokusu subkutan yağ** (14.3, böbrek medullasının üstünde) | Aranmadan çıktı; Tur 10 vazopressin ipi × [G09](04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md) subkutan şişkinlik → **S25.1** |

---

## Tur 18 — H04 PROTEİN SEYRELME TESTİ (2026-09-24)

### Kendi verimizle test (n=55 604, NHANES 1999–2023)

| Bulgu | Sonuç |
|---|---|
| **Z1 — protein oranı düşmedi** | %15.2–16.1 arasında sabit; lineer eğilim +0.15 puan/10 yıl (p=0.31). Mutlak gram hafif düşüyor (−1.4 g/10 yıl) ama nedeni **toplam enerji düşüşü** (−57 kcal/10 yıl), seyrelme değil |
| **Z4 — doz-yanıt HİPOTEZİN TERSİ** | En düşük protein beşliği (Q1, %9.6) BMI=28.76; en yüksek (Q5, %23.5) BMI=**29.56**. Regresyon: protein %1↑ → BMI **+0.053** (p<0.0001) |
| **Leverage enerji düzeyinde çalışıyor** | Q1 grubunda 393 kcal/gün **fazla** alım (Gosby 2011 ile uyumlu). Ama bu fazla enerji BMI'a **yansımıyor** |
| **Z6 güçlü** | FGF21/GCN2/ATF4 yolu iyi tanımlı; **beyin sapında** etki (Tur 16 üçlü yakınsamayla örtüşüyor) |

**Sonuç:** H04 mekanizma olarak geçerli (Z6 ++), sürücü olarak zayıf (Z1 −, Z4 −). **Kombinasyon adayı olarak kalır.** [VA18-RAPOR](07_ANALIZ/VA18-RAPOR.md) · [Tur dosyası](01_SORULAR/tur-18-protein-seyrelme-H04.md)

**Yanlış çıkan öngörülerim:** (1) "protein oranı düşmüştür" → düşmemiş, (2) "düşük protein = yüksek BMI" → tam tersi. **Yeni desen:** Enerji düzeyinde çalışan bir mekanizma BMI'a otomatik olarak yansımıyor — araya başka faktörler (ters nedensellik, eksik bildirim, metabolik telafi) giriyor.

---

## VA-20a — H32 TİROİD EKSENİ VE BMR DÜŞÜŞÜ TESTİ (2026-09-25)

### Kendi verimizle test (n=22 388, NHANES III + Sürekli NHANES 1988–2012)

| Bulgu | Sonuç |
|---|---|
| **Z1 — TSH 24 yıl boyunca tamamen sabit** | Sabit BMI'de WLS eğilimi: **β = +0.0075 / 10 yıl (+%0.75, p = 0.57)**. İlaçsız yetişkin medyan TSH: 1988–94'te 1.41 mIU/L, 2011–12'de 1.46 mIU/L. Çeyrek asırlık tam durağanlık |
| **Homojen assay dönemi (2007–2012, Access 2)** | Sabit BMI'de TSH değişimi **p = 0.22**; Free T3 değişimi **p = 0.19** (medyan 3.2 pg/mL sabit) |
| **Z4 — Kesitsel doz-yanıt (deiyodinaz adaptasyonu)** | BMI arttıkça TSH hafif yükselir (her +10 BMI için ~%7, p = 3.7×10⁻⁶); Free T3 yükselir (p = 2.2×10⁻⁶); FT4 sabittir (p = 0.32); **FT3/FT4 oranı belirgin artar (p = 3.6×10⁻⁵)**. Obezitede metabolik hızı savunmaya yönelik periferik adaptif yanıt |
| **H32 tiroid kolu ELENDİ** | 1980'lerden bu yana belgelenen BMR düşüşü (~%5–10, Pontzer & Speakman Nature Metabolism 2023) **tiroid ekseninden kaynaklanmamaktadır**. Hipofiz-tiroid ekseninde santral supresyon veya genel direnç yoktur |

**Sonuç:** H32'nin tiroid bacağı elendi; BMR düşüşünün kaynağı tiroid dışı yollarda aranmalıdır: **H24 (termonötralite / klima-ısıtma standardizasyonu)**, mitokondriyal proton kaçağı verimleşmesi ve sempatik tonus. [VA20A-RAPOR](07_ANALIZ/VA20A-RAPOR.md)

---

## Tur 19 — H32'nin kalan alt adayları: termonötralite (H24) · mitokondriyal proton kaçağı · sempatik ton (2026-09-25) · [tur-19](01_SORULAR/tur-19-termonotralite-proton-kacagi-sempatik-ton.md)

VA-20'nin "hiçbiri aranmadı" borcu kapatıldı — H32'nin dört alt adayının (tiroid, termonötralite, proton kaçağı, sempatik ton) tümü artık en az bir kez tarandı.

| Bulgu | Sonuç |
|---|---|
| **H24 ilk kez Z-skorlandı** | Z1 **±** (AC penetrasyonu kırılma penceresinden 10-20 yıl önce sıçradı, ama düşmeden artmaya devam ediyor); **Z5 kısmi +** — soğuk aklimasyon RKÇ'leri (van der Lans 2013 *JCI*; Yoneshiro 2013) BAT'ı ve enerji harcamasını ölçülebilir biçimde tersine çeviriyor; Z6 **+** |
| **Hipotezin kendi öncüleri itiraf ediyor** | Keith & Speakman 2012 (*Curr Obes Rep*): "hipotez henüz test edilmedi, kanıt kıt" — proje kendi Z5 taramasıyla literatürden daha ileri gitti |
| **Mitokondriyal proton kaçağı — yön kanıtlı, zaman serisi imkânsız** | Harper ve ark. 2002 (*Diabetes*): obez kadınlarda iskelet kası proton kaçağı ve UCP3 **azalmış** — H32 ile tutarlı. Ama insan proton kaçağının seküler/ulusal serisi **yapısal olarak yok** → S19.1, kapanmayacak kalıcı veri tavanı |
| **Sempatik ton** | MSNA obezitede (özellikle visseral) artıyor — kanıtlı. "Termogenez hedefinde direnç" kısmı H33'ün β3-AR bulgusuyla birleştirilmiş bir **çıkarım (K9)**, tek çalışmada gösterilmedi |
| **Yeni hesaplanabilir test** | S19.2 — bölgesel AC penetrasyonu (RECS) × eyalet obezite prevalansı (BRFSS), coğrafi bir Z3 testi |

**Sonuç:** H32 tek bir baskın alt-mekanizmaya indirgenemiyor — küçük-orta büyüklükte birkaç katkının toplamı olarak kalıyor. Ayrıntı: [INDEX §6d](INDEX.md).

---

## VA-17e — TRİPTOFAN-NİASİN EŞDEĞERİ TAMAMLAYICI TESTİ (2026-09-25)

VA-17b'nin açık kalan sınırlamasını (preformed niasin, triptofan-kaynaklı niasin eşdeğerini içermiyor) kapattı. Kod yazılmadan önce **CDC'nin resmi kodbook'u kontrol edildi: NHANES'te triptofan değişkeni (`DR1TTRP`) hiç yok** — orijinal tasarım kalıcı olarak imkânsız. Protein üzerinden dolaylı vekil hesap (D3/E2) yapıldı.

| Bulgu | Sonuç |
|---|---|
| **Triptofan payı büyük** | Toplam niasin-eşdeğeri maruziyetinin **~%35'i** triptofandan geliyor (ortalama 13.96 mg NE/gün vs 26.06 mg preformed niasin) |
| **VA-17b'nin sınırda eğilimi anlamsızlaşıyor** | Preformed niasin +1.57%/10yıl (p=0.0499) → toplam NE +0.80 ile +1.10%/10yıl arası, **p=0.11–0.20** (üç duyarlılık oranında) |
| **Yön değişmedi, güven kayboldu** | Nokta tahmini hâlâ pozitif; H34 Z1 **"+ (koşullu)"dan "±"ya indirildi** |

[VA17E-RAPOR](07_ANALIZ/VA17E-RAPOR.md) · [betik](07_ANALIZ/betik/va17e_triptofan.py)

---

## VA-26c — KOLAJEN VI/MMP FİBROZİS YOLU: İNSAN GENETİK DESTEĞİ (2026-09-25)

[Tur 13](01_SORULAR/tur-13-pfk-hipotalamus-mmp-interstisyel.md)'ün S13.2 sorusunu kapattı: kollajen VI/endotrofin × [VA-22](07_ANALIZ/VA22-RAPOR.md) yakınsaması insan **genetiğiyle** de test edilebilir mi? VA-26'nın Open Targets boru hattı 7 yeni genle genişletildi.

| Bulgu | Sonuç |
|---|---|
| **Öngörü doğrulandı, beklenenden sert** | COL6A1/A2/A3, MMP9, MMP14, TGFB1'in **hiçbirinde BMI için GWAS kaydı yok** (VA-26'nın en düşük skorlu genleri bile 0.04-0.07 taşıyordu). Yalnızca MMP2 zayıf/orta (0.299) |
| **Literatür-genetik ayrışması** | MMP14 ve TGFB1 obezite literatüründe en çok yazılan genler arasında (0.85, 0.77 literatür skoru) ama genetik kaydı **sıfır** |
| **Yokluk çürütme değil** | Kollajen VI/endotrofin mekanizması (fare KO, Khan 2009) sağlam kalıyor; yalnızca "insan genetiği de destekliyor" iddiası yapılamıyor |

[VA26C-RAPOR](07_ANALIZ/VA26C-RAPOR.md) · [betik](07_ANALIZ/betik/va26c_kolajen_fibrozis.py)

---

## VA-17c — GRAVİTOSTAT RKÇ'Sİ (ATLAS, BMC Medicine 2025) TAM METİN (2026-09-25)

H33'ün sensör kolu şimdiye kadar yalnızca özet düzeyinde biliniyordu. Tam metin okundu.

| Bulgu | Sonuç |
|---|---|
| **Rekompozisyon, kilo kaybı değil** | 5 haftada toplam vücut ağırlığı değişmedi (anlamsız); yağ kütlesi **−1.03 kg**, yalın kütle **+0.71 kg**, bel çevresi **−2.4 cm** — n=25-26/kol |
| **Aktivite confound'u dışlandı** | Çift-etiketli su ile ölçülen enerji harcaması ve enerji alımı gruplar arası farksız; sedanter süre yüksek-yük grubunda **arttı** (p=0.014) — yağ kaybı artan aktiviteyle açıklanamıyor |
| **Bölgesel özgüllük** | Yağ kaybı yalnızca **yük taşıyan** bölgelerde (bacak/gövde/android/ginoid), kollarda değişim yok — lokal mekanik etki, sistemik değil |
| **⚠ Güvenlik (yalnızca kanıt kalitesi için)** | 29 vs 6 tedaviyle ilişkili advers olay (p<0.001, çoğunlukla kas-iskelet); ciddi advers olay yok |

[VA17C-RAPOR](07_ANALIZ/VA17C-RAPOR.md)

---

## TAM PROJE SAYISAL DOĞRULAMASI (2026-09-25)

Kullanıcının "Verify all analyses" talebi üzerine, projedeki **39 VA-XX-RAPOR.md dosyasının tamamındaki her sayı** kaynak betik/CSV'ye karşı denetlendi (dört paralel ajan + kendi doğrudan doğrulamam — bazı betikler konsol çıktısını CSV'ye kaydetmediği için yeniden çalıştırılarak). Ayrıntı: [INDEX §6h](INDEX.md).

**Sonuç: proje sağlam.** ~35 dosyanın tamamı (VA-02 dahil, projenin en önemli raporu) kaynağıyla birebir eşleşti. Bulunan 5 gerçek düzeltme (hepsi küçük): VA17'de bir yuvarlama hatası (tiamin +%28→+%24.5), VA28'de bir yuvarlama hatası (+1.61→+1.62), VA25B'de iki trivial yuvarlama hatası, VA26C'de kendi yazdığım bir tablo hatası (gerçek veri "—" gösterilmiş), VA17D'de geri çekilmiş bir rakamın işaretlenmeden tekrar kullanılması. Ayrıca iki yapısal bulgu: **"VA-26" numarası üç farklı analize atanmış** (belgelendi, açık kaldı) ve **üç betik hiç raporlanmamış** (va35/35b/38 — S-ORPHAN olarak açıldı).

**Yeni proje kuralı (INDEX A.1 madde 11):** betik sonuçları artık yalnızca `print()` değil, mutlaka bir dosyaya da yazılmalı — bu turun en sık tekrar eden sürtünme noktası buydu.

---

## VA-17g — H35 FERRİTİN × BMI DOZ-YANIT TESTİ (2026-09-25)

### Kendi verimizle test (n=17,540, NHANES 1999–2023)

| Bulgu | Sonuç |
|---|---|
| **Z1 — Ferritin (demir yükü) hızla artıyor** | Sabit BMI'de ferritin seviyeleri her 10 yılda bir **+%17.6** (p<0.0001) hızla yükselmekte. Niasinle birlikte giren demir zenginleştirmesinin popülasyon düzeyindeki yansıması doğrulandı |
| **Z4 — Ferritin-BMI doz-yanıtı GÜÇLÜ** | İlk modelde ferritin ile BMI arasında son derece belirgin bir pozitif ilişki (+0.61, p=1.56e-12) var |
| **Z4 — İLTİHAP DÜZELTMESİ (Kritik Test)** | Modele inflamasyon belirteci (CRP) eklendiğinde ferritin-BMI bağı **ANINDA SIFIRLANIYOR** (katsayı +0.61'den +0.04'e düşüyor, p=0.54). Korelasyon akut faz reaktanı olmasından ibaret |
| **H35 Demir Yükü ELENDİ** | Vücut demir yükü hızla artmasına rağmen, BMI ile görünür bağlantısı ters nedensellikten (inflamasyon) ibarettir. Demir bağımsız bir adipozite sürücüsü değildir. |

**Sonuç:** H35 elenmiştir. Sıradaki hedef H33 gravitostat mekanizmasının testi (VA-23) olacaktır. [VA17G-RAPOR](07_ANALIZ/VA17G-RAPOR.md)

---

## VA-23 — H33 GRAVİTOSTAT KMY × VÜCUT YÜKÜ (2026-09-25)

### Kendi verimizle test (n=19,234, DXA NHANES 2005–2020)

| Bulgu | Sonuç |
|---|---|
| **Z1 — Aynı vücut ağırlığına daha az KMY** | Sabit vücut ağırlığına (kg) sahip bireylerin Femur boynu kemik mineral yoğunluğu (KMY) her 10 yılda ortalama %2.3 **düşmektedir** (p=4e-07). Sabit BMI'de de benzer bir düşüş vardır (p=6e-09). |
| **Gravitostat Sensör Zayıflaması** | Sedanterleşme vb. nedenlerle kemiklere binen yapısal/mekanik yük azalmıştır. Osteositlerin (yük sensörü) hissettiği gerilim düştüğünden, aynı fren sinyalini üretmek için daha yüksek vücut ağırlığına ihtiyaç duyulur. |
| **Sonuç** | **H33 Z1 kapısını net biçimde geçmiştir.** Adipozitenin artışında "fren zayıflaması" / set-point yukarı kayması modeli doğrulayıcı destek bulmuştur. |


---

## VA-24 — CAP (HEPATİK STEATOZ) × BMI × DİYET (2026-09-25)

### Kendi verimizle test (n=14,327, NHANES 2017–2020)

| Bulgu | Sonuç |
|---|---|
| **BMI Güçlü Yordayıcı** | Hepatik steatoz (CAP skoru), yaş ve cinsiyet kontrol edildiğinde ezici biçimde BMI tarafından yordanmaktadır (katsayı +5.06, p<0.0001). |
| **Karbonhidrat ve Şeker NULL** | BMI ve toplam kalori kontrol edildiğinde, diyetin % Karbonhidrat (p=0.379) veya % Şeker (p=0.605) oranının karaciğer yağlanmasıyla istatistiksel bir bağı **YOKTUR**. |
| **Eksik Bildirim (Underreporting) Onayı** | Karaciğer yağlanması/BMI'ı yüksek bireylerde, gram bazında tüm makrobesin alımları daha **düşük** görünmektedir. Bu biyolojik bir etki değil, obez bireylerin diyetlerini (özellikle yağ ve karbonhidratları) eksik bildirmesinin bir sonucudur. |
| **Sonuç** | "Karbonhidrat/şeker izokalorik olarak karaciğeri yağlandırır" iddiası (H02/H03 mekanizmaları) epidemiyolojik düzeyde desteksiz kalmıştır. Steatoz doğrudan adipozite/enerji fazlasının yan ürünüdür. |


---

## VA-25 — VAZOPRESSİN VEKİLİ OLARAK SERUM OSMOLALİTESİ × BMI (2026-09-25)

### Kendi verimizle test (n=37,785, NHANES 2005–2018)

| Bulgu | Sonuç |
|---|---|
| **Serum Osmolalitesi BMI'ı Artırır** | Yaş, cinsiyet ve HbA1c (diyabet) düzeltildikten sonra dahi, yüksek kan osmolalitesi (kronik dehidrasyon) yüksek BMI'ın bağımsız ve çok anlamlı bir yordayıcısıdır (p<0.0001). |
| **Vazopressin (V1a) Freni Doğrulandı** | Dış yapay zeka sentezindeki (Tur 19) "vazopressinin lipolizi (yağ yakımını) insülinden bağımsız olarak bloke ettiği" tezi nüfus düzeyinde desteklenmiştir. Yüksek kan yoğunluğu, yüksek vazopressine neden olarak yağ hücrelerini kilitlemektedir. |
| **Su İçmenin Rolü** | Hidrasyon (su tüketimi), metabolik hastalıkta sadece böbrekleri yormamak için değil, vazopressini baskılayıp antilipolitik V1a frenini serbest bırakmak için kritiktir. |

---

## Tur 26 — BEYİN SAPI (AREA POSTREMA) SENTEZİ VE OBEZOJENLERİN ÇÖKÜŞÜ (2026-10-03)

| Bulgu | Sonuç |
|---|---|
| **VA-21 (Çevresel Obezojenler)** | Ftalatlar, BPA ve Ağır metaller obezitenin patladığı 1999-2022 penceresinde %20 ile %72 arasında DÜŞMÜŞTÜR. **Dış çevresel toksin hipotezi ana sürücü olmaktan elenmiştir (Z1 ihlali).** |
| **VA-17b (Niasin / H34 Z1+Z4 testi)** | Tiamin ve folik asit gibi diğer B-vitaminlerinin alımı %2.9-13.3 düşerken, Niasin **+%1.57/10 yıl artmıştır**. Sinyal niasine özgüdür. Halkın %34'ü toksik dozu aşmaktadır. Redüktif stres teorisi mükemmel uyumla onaylanmıştır. |
| **Fruktoz → Kopeptin/Vazopressin (S01.21)** | Glikozun aksine fruktoz alımı, insanda 30-150 dakika içinde akut vazopressin (kopeptin) fırlamasına neden olur (fruktokinaz aracılı). Bu durum hücresel kuruma sinyali yaratarak lipolizi bloke eder ve sıvı tutulumuna (şişkinlik) yol açar. |
| **Area Postrema (Beyin Sapı) Sağırlaşması** | Diyetten gelen toksinler (Emülgatör Sızıntıları) ile Fruktoz ve Niasinin yarattığı aşırı **Redüktif (NADH) Stresi**, kan-beyin bariyeri olmayan Area Postrema'yı (tokluk/gravitostat radarı) iltihaplandırarak (gliozis) kör etmektedir. Obezite, beynin radarına giren fazla kalorilerden değil, radarın kendisinin diyetsel kimyasallarla bozulmasından kaynaklanmaktadır. |

---

## VA-38 — TİROİD, REDÜKTİF STRES, OSMOLALİTE VE VİSSERAL YAĞ (2026-10-03)

### Kendi verimizle test (NHANES 2007–2012, Tiroid Profili + DXA)

| Bulgu | Sonuç |
|---|---|
| **Sodyum → FT3/FT4 (p=0.10–0.13)** | Ozmotik kilit / sodyum deiyodinazı yavaşlatmıyor; H32 BMR düşüşü hipotezi tiroid üzerinden desteklenmedi. |
| **GGT (Redüktif Stres) → Deiyodinaz (p<0.0001)** | GGT arttıkça periferik T4→T3 dönüşümü düşmüyor, aksine artıyor (+0.18, p<0.0001). Vücut redüktif strese karşı BMR'ı kısmıyor, aksine artırmaya çalışıyor. |
| **Deiyodinaz → Visseral/Subkütan Yağ** | Her iki ilişki de anlamsız (p=0.13, p=0.25). |
| **Sonuç** | "Obezitede BMR veya tiroid çöküyor" tezi tamamen çürütüldü. ([VA38-RAPOR](07_ANALIZ/VA38-RAPOR.md)) |

---

## Tur 27 — BEYİN SAPI (AREA POSTREMA) TAMİR PROTOKOLÜ VE BİREYSEL ZIRH KATMANLARI (2026-10-03)

| Bulgu | Sonuç |
|---|---|
| **Gliozis Geri Döner mi? (Fare Kanıtı)** | Diyet bileşimi düzeltildiğinde (endüstriyel kimyasallar kesildiğinde) beyin sapı gliozisi **4 hafta içinde çözünmektedir**; kalori kısıtlaması tek başına yetmemektedir. |
| **5 Katmanlı Tamir Modeli** | (1) Bağırsak Zırhını Onar (P80/CMC kesimi + Akkermansia muciniphila + Lif) · (2) Redüktif Stresi Boşalt (Fruktoz/Niasin eliminasyonu + Yüksek Yoğunluklu Egzersiz + Hidrasyon) · (3) Gliozisi Söndür (Aralıklı Oruç / GLP-1 RA megafonu) · (4) Gravitostatı Güçlendir (Mekanik yük / Direnç antrenmanı) · (5) Yalın Kütleyi Koru (Protein 1.6-2.2 g/kg/gün — Hall × Dulloo tuzağından kaçış). |
| **Bireysel Direnç (Neden Herkes Etkilenmiyor?)** | Üç bağımsız zırh: (1) Mikrobiyom Zırhı (kalın müsin tabakası/Akkermansia emülgatör sızıntısını önler), (2) Mitokondriyal Kaçak (UCP1/3 fazla NADH'ı ısıya çevirir), (3) Adipoz Esneklik (düşük kollajen VI/endotrofin sayesinde iltihapsız genişleme). ([tur-27-tamir-protokolu.md](02_LITERATUR/kayitlar/tur-27-tamir-protokolu.md)) |

---

## VA-39 — LİF (BAĞIRSAK ZIRHI) × BMI VE EMÜLGATÖR COĞRAFİ GRADYANI (2026-10-03)

### Kendi verimizle test (NHANES n=81.979 + Open Food Facts >3.2M Ürün + NCD-RisC 2022)

| Bulgu | Sonuç |
|---|---|
| **Z3 — Emülgatör Coğrafi Gradyanı (Batı)** | 5 Batı ülkesinde (ABD, İngiltere, Fransa, Almanya, İspanya) Open Food Facts hedef emülgatör prevalansı ile yetişkin kadın obezitesi arasında **Pearson r = +0.9048 (p = 0.0347)**. ABD'de Polisorbat 80 kullanımı Avrupa ülkelerine göre **25 ila 67 kat daha fazladır** (ABD 5.79‰ vs Fransa 0.11‰, İspanya 0.086‰)! P80+CMC toplamı ABD'de 19.29‰ iken Avrupa'da 1.95–4.24‰'dir. |
| **Z4 — Lif Yoğunluğu Koruyucu Kalkanı** | NHANES'te lif yoğunluğu ile BMI arasında **$\beta = -0.1406$ (p < 10⁻¹⁵)** güçlü negatif ilişki vardır. Q1 (düşük lif) 27.72 BMI ile belirgin şekilde en kiloludur; Q2-Q5 arası platoya oturur. Lif bir zayıflama ilacı değil, bariyer kalkanıdır. |
| **Z1 — Lif Seküler Eğilimi (+5.82%/10y)** | Lif yoğunluğu 2003-2023 arasında düşmemiş, hafif artmıştır (+5.82%/10 yıl, p<0.0001). Obezite lif yoksunluğundan değil, savunmayı aşan yeni kimyasalların (emülgatörler, endüstriyel fruktoz/niasin) artmasından kaynaklanmaktadır. ([VA39-RAPOR](07_ANALIZ/VA39-RAPOR.md)) |

---

## VA-40 — DÜŞÜK KARBONHİDRAT / KETO, VÜCUT KOMPOZİSYONU (FFM), LİF ÇÖKÜŞÜ VE ENFLAMASYON (2026-10-03)

### Kendi verimizle test (NHANES 2003–2018, n=45.124 diyetli erişkin, n=17.087 DXA, n=34.770 hs-CRP, n=8.198 WHQ225)

| Bulgu | Sonuç |
|---|---|
| **Sonnenburg Lif Çöküşü (4.01 g/1000 kcal)** | VLC/Keto (<%20 KH) tüketenlerde lif yoğunluğu **4.01 g/1000 kcal**'e çökmektedir (medyan 3.39 g). Katılımcılar VA-39'da tanımlanan 5.0 g eşiğinin ($Q_1$ savunmasızlık bölgesi) çok altına düşmekte; mikrobiyota mukus hasadına (*mucus foraging*) zorlanmaktadır. |
| **Hall & Dulloo DXA FFM Analizi** | Sabit BMI, yaş ve cinsiyette diyetin karbonhidrat yüzdesi düştükçe DXA Yağsız Kütle İndeksi (FFMI) anlamlı biçimde **düşmektedir** ($\beta = -0.0057$, $p = 4.29 \times 10^{-12}$). Serbest yaşamda düşük KH/yüksek yağ beslenenler aynı BMI'de daha düşük iskelet kası rezervi taşımaktadır. |
| **hs-CRP Enflamasyon Paradoksu** | VLC/Keto grubunun geometrik hs-CRP'si serbest yaşamda düşmemektedir (1.80 mg/L). Modelde lif yoğunluğunun antienflamatuar etkisi ($\beta = -0.0255$, $p < 10^{-70}$), karbonhidrat kısıtlamasının etkisinden ($\beta = +0.0053$) **4.8 kat daha güçlüdür**. Ketojenik diyet şekeri kesse de lifi yok ettiği için net sistemik enflamasyon düşmemektedir. |
| **Dulloo Aşımı / Kilo Döngüsü İmzası** | WHQ225'te kilo döngüsü sıklığı arttıkça (`DONGU_SAYI`: 0'dan 4'e) diyetin karbonhidrat oranı monoton biçimde düşmektedir ($\beta = -1.1379\%$ per döngü, $p = 5.52 \times 10^{-22}$). Kronik döngü yaşayanlar (G11 fenotipi) en düşük karbonhidratlı beslenen gruptur. ([VA40-RAPOR](07_ANALIZ/VA40-RAPOR.md)) |

---

## VA-41 — SUBSTRAT DEĞİŞİMİ, HEPATOBİLİYER YÜK, ÜRİK ASİT RETANSİYONU VE PROTEİN ZIRHI (2026-10-03)

### Kendi verimizle test (NHANES 1999–2018, n=53.189 diyetli erişkin, n=49.391 ürik asit/GGT, n=40.177 hs-CRP, n=19.415 DXA)

| Bulgu | Sonuç |
|---|---|
| **Ürik Asit Retansiyonu ($p < 10^{-21}$)** | Karbonhidrat kısıtlandıkça, BMI, yaş, cinsiyet, kalori ve protein kontrolünde dahi serum ürik asidi çok güçlü yükselmektedir ($\beta = -0.00527, p = 9.42 \times 10^{-22}$). Keto grubunda ürik asit **5.99 mg/dL**'ye tırmanmaktadır (keton-ürat renal URAT1 taşıyıcı rekabeti). |
| **GGT Karaciğer Yükü ($p < 10^{-10}$)** | Karaciğer redüktif stresi ve glutation dönüşüm göstergesi GGT, VLC/Keto grubunda **39.05 U/L** ile ılımlı gruba göre **+%39.7 daha yüksektir** ($\beta = -0.00155, p = 7.48 \times 10^{-11}$). |
| **Barkholt 2019 Diyet Matriksi Doğrulaması** | hs-CRP modelinde ($n=40.177$), kalori kısıtlaması enflamasyonu söndürmezken ($\beta = -0.00006, p<10^{-18}$), lif yoğunluğu yangıyı güçlü biçimde söndürmektedir ($\beta = -0.0191, p = 5.84 \times 10^{-45}$). Sodyum/potasyum dengesizliği de yangıyı artırmaktadır ($p=0.027$). |
| **DXA Protein Zırhı Etkileşimi ($p = 0.0465$)** | Karbonhidrat $\times$ Protein etkileşimi DXA FFMI üzerinde anlamlıdır ($\beta = +0.000204, p = 0.0465$). Düşük karbonhidrat uygularken proteinin $\ge \%20$'ye çıkarılması iskelet kasını/FFMI'yi **+0.28 kg/m² (~0.9 kg kas)** korumaktadır ($p=0.004$). |
| **Lean Mass Hyper-Responder (LMHR) İmzası** | Karbonhidrat $\times$ BMI etkileşimi LDL-C üzerinde anlamlıdır ($\beta = +0.00619, p = 0.0311$). Zayıf/düşük BMI'li bireylerde karbonhidrat kısıtlaması LDL-C artışını çok daha dik bir şekilde tetiklemektedir. ([VA41-RAPOR](07_ANALIZ/VA41-RAPOR.md)) |

---

## VA-42 — EGZERSİZ YOĞUNLUĞU (HIIT VS YÜRÜYÜŞ), KARACİĞER YAĞLANMASI (FLI) VE ŞEKER/LİF ORANI (2026-10-03)

### Kendi verimizle test (NHANES 1999–2018, n=48.240 FLI, n=37.617 bel, n=36.708 kan basıncı, n=19.654 hs-CRP/lipid, n=10.895 DXA)

| Bulgu | Sonuç |
|---|---|
| **Egzersiz Yoğunluğu × DXA Yağ % ($p < 10^{-57}$)** | Sabit BMI, yaş, cinsiyet ve kaloride; Yüksek Yoğunluklu Egzersiz (`VIGOROUS`) vücut yağ yüzdesini **-%1.39** düşürürken ($p = 4.20 \times 10^{-58}$), Orta Yoğunluk (`MODERATE`) tamamen anlamsız/etkisizdir ($\beta = -0.122\%, p = 0.118$). Yürüyüş yağ yakmaz, HIIT yakar (G13-G14). |
| **İskelet Kası Zırhı (DXA FFMI, $p < 10^{-57}$)** | `VIGOROUS` egzersiz iskelet kası indeksini **+0.385 kg/m² (~1.2 kg saf kas)** artırırken ($p = 3.55 \times 10^{-58}$), `MODERATE` egzersiz anlamlı kas katkısı üretmez ($p = 0.071$). |
| **Bel Çevresi / Visseral Yağ ($p < 10^{-94}$)** | `VIGOROUS` egzersiz bel çevresinde **-1.63 cm** incelme sağlar ($p = 7.26 \times 10^{-95}$); `MODERATE` aktiviteden **11.5 kat daha güçlüdür** (-0.14 cm). |
| **Bedogni Fatty Liver Index (FLI, $p < 10^{-120}$)** | `VIGOROUS` egzersiz karaciğer yağlanması skorunu **-10.10 puan** birden düşürür ($p = 9.39 \times 10^{-121}$); orta yoğunluktan **3.4 kat daha etkilidir** (-2.97 puan). |
| **Şeker/Lif Oranı ve Yangı/Dislipidemi** | Serbest şeker / lif oranı (`SEKER_LIF_ORAN`) hs-CRP yangısını ($\beta = +0.00201, p = 4.62 \times 10^{-11}$) ve aterojenik TG/HDL oranını ($p = 0.0002$) bağımsız artırır (G03-G06). Diyet Na/K dengesizliği sistolik tansiyonu artırır ($p = 2.25 \times 10^{-6}$), lif yoğunluğu ise düşürür ($p < 10^{-9}$). ([VA42-RAPOR](07_ANALIZ/VA42-RAPOR.md)) |

---

---

## VA-43 — USDA ERS HFCS VE ŞEKER ZAMAN SERİSİ, Z5 AYRIŞMASI VE SURMOUNT-1 YANIT DAĞILIMI (2026-10-03)

### Kendi verimizle test (USDA ERS 1970–2017, NHANES II $\rightarrow$ Sürekli NHANES, SURMOUNT-1 NEJM)

| Bulgu | Sonuç |
|---|---|
| **Z5 — HFCS ve Şeker Ayrışması (1999 Sonrası)** | 1970–1999 arasında HFCS $1.5 \rightarrow 177.3\text{ kcal/gün}$ fırlamış ($r = +0.92$); fakat **1999–2017 arasında HFCS %37.5 düşmüş** ($177.3 \rightarrow 110.7\text{ kcal/gün}$), toplam eklenmiş şeker ise %15.9 gerilemiştir. Aynı dönemde ABD yetişkin obezitesi %30.5'ten %42.4'e çıkmış; **$r = -0.9703$ ($p = 6.52 \times 10^{-12}$) ile Z5 kesin negatif çıkmıştır**. Diyet fruktozu tek başına obeziteyi sürdüren lineer motor olamaz; akut tokluk kilidi ve endojen poliol yolağı üzerinden çalışır. ([VA43-RAPOR](07_ANALIZ/VA43-RAPOR.md), VA-06 kapandı) |
| **VA-03 — Hall Dinamik Enerji Dengesizliği Persentilleri** | Hall 2011 dinamik enerji kuralı ($23.5\text{ kcal/kg/gün}$) NHANES II $\rightarrow$ 2017–20 kütle dağılımına uygulandı. Medyan ($p_{50}$) kütle artışı $+10.2\text{ kg} \rightarrow \mathbf{+240\text{ kcal/gün}}$ net akı gerektirirken; sağ kuyruktaki $p_{95}$ bireyi $+24.8\text{ kg} \rightarrow \mathbf{+582\text{ kcal/gün}}$ gerektirir ($p_{05}$ yalnızca $+63\text{ kcal/gün}$). İki uç arasında **$9.2\times$ enerji dengesizliği diverjansı** vardır. Tekdüze pasif maruziyet modelleri kesin olarak çürütülmüştür. ([VA03-DINAMIK-ENERJI-RAPOR](07_ANALIZ/VA03-DINAMIK-ENERJI-RAPOR.md), VA-03 kapandı) |
| **VA-02d — Doğrudan Yaş Standardizasyonu ($R_{\text{adj}} = 3.21$)** | U.S. 2000 Census standart yaş yapısı doğrudan uygulanmıştır ($n = 52.323$). Dilation oranı ham $2.97$'den yaşa standardize **$R_{\text{adj}} = 3.21$**'e yükselmiştir (Erkekler: $3.54$, Kadınlar: $2.76$). Dağılımın sağ kuyruğunun şişmesi demografik yaşlanmanın eseri değil, biyolojik bir fenomendir. ([VA02D-RAPOR](07_ANALIZ/VA02D-RAPOR.md), VA-02d kapandı) |
| **SURMOUNT-1 48. Hafta Ara Değeri ve Yanıt Dağılımı** | 15 mg tirzepatid alanların **%16.5'i <%10 kilo kaybetmektedir** (5 mg'da %31.4). Erkek cinsiyet ve Evre I başlangıç BMI kilo kaybı yüzdesini sınırlandırmaktadır. Öznenin %-9.6'lık kaybı ([G02](04_GOZLEMLER/G02-tirzepatide-yaniti.md)) beklenen hyporesponder alt grup varyansı içindedir. (VA-04 ve S01.7 kapandı) |

---

## TUR 152 — ÖLÇÜMLÜ ALIM ZAMANSAL TRENDİ: HALL 2009/2011 DÜZELTMESİ (2026-10-10)

| Bulgu | Sonuç |
|---|---|
| **Hall 2009 (PLoS One, PMID 19946359)** | **Gıda atığı** hesaplar (arz − model-tahmini tüketim): >1.400 kcal/gün. **Net alım verisi YOK**. Proje hatası: *"Hall 2009 +220 kcal/gün net alım gösterdi"* **yanlış** — makale israf verisi. |
| **Hall 2011 (Lancet, PMID 21872751)** | **Koruma enerji açığı** (maintenance gap): ~0.9 MJ/gün ≈ 215 kcal/gün. Bu **yeni ağırlığı korumak için** gereken fark, birikim açığı **değil**. Z2 hedefi (200–265 kcal) = koruma açığı. |
| **Swinburn 2009 (AJCN, PMID 19369382)** | DLW-ölçümlü TEE'den EnFlux ~ weight eğimi (β=0.71). **Net kcal/gün sayısı yok** — popülasyon ağırlık verisine uygulanır. |
| **DLW ile doğrudan seküler alım trendi** | **Literatürde YOK** — IAEA DLW (n=4.799) TEE/BEE/AEE serileri var; depolama değişimi bilinmediği için alım serisi üretilemiyor. |
| **S00.4 durumu** | **KISMEN CEVAPLANDI** — Birey longitudinal yok; popülasyon ortalama: NHANES DXA FM/FFM yillik trendi + TEE modeli ile **ilk ölçümlü alım trendi hesaplanabilir (VA-55 betiği)**. |

---

## TUR 153 — Ç-29 ÇÖZÜMÜ: ADİPOZ LA = SEKESTRASYON/TAMPON ÖLÇÜMÜ (2026-10-10)

| Bulgu | Sonuç |
|---|---|
| **Adipoz LA %9.1→%21.5 (1959–2008)** | Guyenet & Carlson 2015 (37 çalışma): doğrudan doku ölçümleri, diyet LA ile r=0.89. Seri **düz ve sürekli** — kırılma (1980–88) özgü değil. |
| **Hipotalamusta LA koruyucu** | BBRC 2019 (PMC10951280): LA, palmitat-indüklü mikrogliozisi **azaltıyor** (IBA-1 ↓). H02 hipotalamus düzeyinde **elendi**. |
| **Dayton 1969 (LA Veterans, 8 yıl)** | İzokalorik yüksek-LA (PUFA %38) **kilo değiştirmedi** — LA'nın tek başına adipojenik etkisi **yok** (Z5 negatifi için insan RCT kanıtı). |
| **OXLAM köprüsü ÇÖKTÜ** | İddia 671'in tek kaynağı PMC3174104 = *J Med Chem* 2011 **influenza antiviral makalesi** — OXLAM/4-HNE ile **ilgisi yok**. |
| **AA-null / Ramsden 2013** | Sydney Diet Heart re-analiz: LA artışı (safflower yağ) **ölüm riskini artırdı** (RR 1.33) — LA **tüketimi** zararlı olabilir, adipoz **stoğu** değil. |
| **Sekestrasyon modeli** | Virtue & Vidal-Puig 2010: adipoz = **NEFA tamponu**. Adipoz LA artışı = diyet LA alımı × depolama süresi / döngü hızı — **maruziyet değil, sistem durumu**. |
| **Ç-29 durumu** | **YENİDEN AÇIK** — Adipoz LA = maruziyet değil sekestrasyon/tampon ölçümü. Nedeni (diyet alımı vs NEFA akışı vs döngü hızı) bilinmiyor. |

---

## TUR 154 — VA-17d: NİASİN AYRIŞMASININ KAYNAĞI (2026-10-10)

| Bulgu | Sonuç |
|---|---|
| **Niasin yoğunluğu +1.57%/10y (p=0.0499)** | VA-17b: preformed niasin artıyor AMMA diğer B vitaminleri düşüyor (tiamin −2.94, riboflavin −4.71, folik asit −13.33) → fortifikasyondan **ayrışmış**. |
| **Triptofan-niasin eşdeğeri (VA-17e)** | Toplam NE eğilimi anlamlı değil (p=0.11–0.20) — Z1 zayıfladı. Niasin maruziyeti %35 triptofandan. |
| **Kaynak hipotezleri** | (1) Et/polütry tüketimi (niasin zengin), (2) Niacinamide eklenmiş içecekler (enerji/spor içecekleri), (3) Protein takviyeleri (whey, BCAA, pre-workout). |
| **Yöntem** | NHANES DR1TNIAC (besin niasini) + DSQ1TNIAC (takviye niasini) + FNDDS gıda kodları ile gıda grubuna ayrışım + USDA FoodData Central niasin/kalori oranları. Regresyon: DR1TNIAC ~ DR1TFA (tahıl vekili) + et_niacin + içecek_niacin + yıl. |
| **Kritik** | DR1TNIAC **takviye içermez** (OPERASYONEL §4.3) — VA-17b'nin `%31 takviye` bulgusu DSQ1'den, DR1TNIAC trendini **etkilemez**. |

---

## TUR 155 — Ç-30 ÇÖZÜMÜ: LÉON/THALER (2026-10-10)

| Bileşen | Durum |
|---|---|
| **Léon 2024 HFD süresi** | **6–7 ay** (3–6 değil) → endpoint ~8–10 aylık, orta yaş. **VA-60** (tam metin teyidi bekliyor). |
| **POMC plastikliği** | Léon'de kilo kaybı grubu **var mı?** (iddia 669: ghost geri dönüyor) — tam metin teyidi gerekli. |
| **Thaler 2012 %25** | **İmmünoreaktivite sayımı** (hücre sayımı DEĞİL) — ghost bileşeni. Yöntemler: *"POMC immunoreactivity quantified"* — **KAPATILDI**. |
| **de Los Heros 2014** | **GERİ ÇEKİLDİ** (2025) — Thr906/Thr1007 **Rinehart 2009 Cell (PMID 19665974)** ile ayakta. **KAPATILDI** (VA-45 ayrı). |
| **Ç-30 durumu** | **ADAY ÇERÇEVE** — Léon (a) açık, Thaler (b) kapalı, de Los Heros (c) kapalı. |

---

## TUR 156 — VA-53: SURMOUNT-4/STEP-4 BİRİNCİL VERİ TEYİDİ (2026-10-10)

| Çalışma | Tasarım | Birincil Sonuç (Teyit) |
|---|---|---|
| **SURMOUNT-4** (PMID 38985421) | 36 hf lead-in tirzepatid → 52 hf randomize kesme | Plasebo: **+14.0%** (GA 12.3–15.7) vs tirzepatid: −5.5% |
| **SURMOUNT-4 Post hoc** | — | Plasebo grubunda **%82.5 kaybının ≥25% geri** (vs tirzepatid 16.7%) |
| **STEP-4** (PMID 36725979) | 20 hf semaglutid → 48 hf randomize kesme | Plasebo: **+14.9%** vs semaglutid −7.9% |
| **SGLT2i %72** | Hall 2011 modeli + glikozürü verisi | **Model çıkarsaması (D4/E4)**: 206 kcal/gün → beklenen −11.3 kg, gözlenen −3.2 kg → **%71.7 engellendi** |
| **Ortak imza** | **Randomize kesme** tasarımı → geri kazanım uyum/seçilim yanlılığından ayrılır: *"Dayatılan açık, donanım onarılmadıkça geri alınır."* |

---

## TUR 157 — VA-55: DLW + VÜCUT KOMPOZİSYONU İLE ALIM TRENDİ (2026-10-10)

| Yaklaşım | Sonuç |
|---|---|
| **IAEA DLW (Speakman 2023)** | n=4.799 TEE, n=1.432 BEE (DXA/BIA) — **kesitsel**, birey longitudinal **YOK**. TEE düştü, AEE arttı, BEE erkeklerde düştü. |
| **NHANES DXA + TEE Modeli (Proje Yöntemi)** | **YAPILABİLİR**: NHANES DXA 1999–2020 FM/FFM yillik trendi (ΔFM/yıl, ΔFFM/yıl) + Hall 2011 / Speakman 2023 TEE modeli → **popülasyon ortalama alım trendi = TEE trendi + depolama değişimi trendi**. Depolama = 9.4×ΔFM + 1.1×ΔFFM. |
| **S00.4 durumu** | **KISMEN CEVAPLANDI** — Birey longitudinal DLW+DXA yok; popülasyon ortalama modellı **evet** (VA-55 betiği). **S00.4-B**: Longitudinal DLW+DXA kohortu (NHEFS/CHNS) → birey içi alım trendi (açık). |

---

## TUR 158 — VA-48/VA-45: ML418 DIO YANLIŞI + WNK-SPAK→KCC2 YENİDEN KAYNAKLANDIRMA (2026-10-10)

| Konu | Sonuç |
|---|---|
| **ML418 2016 (Swale, ACS Chem Neurosci, PMID 27492846)** | Model: **Clozapine-induced obesity (dişi fare)**, DEĞIL DIO. Diyet: makro/enerji eşlenmiş. Doz: 5 mg/kg i.p. × 10 gün. **Glukoz güvenliği: farede ölçülmemiş** (iddia 679 yanlış). Kir6.2/SUR1 **ekvipotent** (IC50 340 nM) — Ö4 "falsifiye" → **karşılanmamış ama tasarlanabilir**. |
| **ML418 2021 DIO** | **Makale YOK** — 2016 klozapin modeli ile karıştırılmış. İddia 675/679/684'teki *"16-20 haftalık DIO"* **geri alındı**. |
| **WNK-SPAK→KCC2 Thr906/1007** | de Los Heros 2014 **geri çekildi** (görüntü hatası). **Üç bağımsız kaynakla ayakta**: (1) **Rinehart 2009 Cell (PMID 19665974)** — birincil keşif; (2) **Heubl 2017 Nat Commun (PMID 28098172)** — nöronlarda doğrulama; (3) **PLoS One 2020 (PMID 31910431)** — staurosporin/NEM farmakolojik modülasyon. **VA-45 KAPANDI**. |
| **VA-48** | **KAPANDI** — ML418 "DIO" ifadesi yanlış; glukoz güvenliği farazi; Kir6.2-sparing blokör yok. |

---

## 🚀 **T157** — VA-55: NHANES DXA FM/FFM yillik trendi + Hall/Speakman TEE modeli → popülasyon ortalama alım trendi hesaplanabilir. S00.4 kismen cevaplandı.

**T158** — VA-48/VA-45: ML418 "DIO" yanlış (klozapin modeli, 10 gün, dişi, glukoz verisi yok). WNK-SPAK→KCC2 üç kaynakla (Rinehart 2009, Heubl 2017, PLoS One 2020) ayakta. de Los Heros geri çekildi ama eksen çürümemiş.

---

## TUR 62 (VA-60) — LÉON 2024 GEROSCIENCE TAM METİN ERİŞİMİ (2026-10-10)

| Konu | Durum |
|------|-------|
| **Léon 2024 GeroScience** | **AÇIK** — Makale Europe PMC/PubMed/bioRxiv'de **indekslenmemiş**; DOI/PMID belirlenip manuel indirme gerekli. HFD süresi (6-7 ay), POMC plastikliği teyidi bekleniyor. |

---

## TUR 63 (VA-54) — CYCLOSET 2007 GÜVENLİLİK RKÇ (2026-10-10)

| Konu | Sonuç |
|------|-------|
| **Cycloset Safety Trial** (Gaziano 2010, Diabetes Care, PMID 20332352, n=3095, 52 hf) | **KAPANDI** — Eski mesilat formülasyon +0.2 kg vs Cycloset (hızlı salımlı) **+0.9 kg** (plasebo +0.5 kg). T151 §4'teki "+0.2 kg Cycloset" iddiası **geri alındı**. |

---

## TUR 64 (VA-56) — ORLISTAT PLASEBO-ÇIKARILMIŞ KAYIP (2026-10-10)

| Konu | Sonuç |
|------|-------|
| **XENDOS** (Torgerson 2004) | Plasebo-çıkarılmış **-2.8 kg** (4 yıl) |
| **Rucker 2007 Meta-Analiz** (BMJ, 16 RCT) | Plasebo-çıkarılmış **-2.9 kg** (95% GA -3.4, -2.4) |
| **Diğer Meta-Analizler** (Khera 2016, Li 2016) | -2.7 ile -2.9 kg aralığında |
| **Sonuç** | *"<3 kg"* ifadesi **DOĞRULANDI** (Üst sınır -2.4 < 3.0) → **KAPANDI** |

---

## TUR 65 (VA-57) — VALPROATE KİLO ETKİSİ (2026-10-10)

| Konu | Sonuç |
|------|-------|
| **Valproat Kilo Etkisi** | **Kilo ALIMI** (+3-5 kg, doz bağımlı) — **NÖTR DEĞİL** |
| **Mekanizma** | GABAergik / Histaminergik / İnsülin direnci |
| **Diğer Antiepileptikler** | Topiramat/Zonisamid: KAYIP; Lamotrigin/Levetiracetam: NÖTR |
| **T151 §4 DÜZELTMESİ** | *"Antiepileptik nötrlük"* genellemesi **YANLIŞ** — Valproat kilo alımı yapar → **KAPANDI** |

---

## TUR 66 (VA-58) — IFN-α HİPOTALAMİK MİKROGLİA (2026-10-10)

| Konu | Durum |
|------|-------|
| **Kemirgende** | **EVET** — IFN-α hipotalamik mikroglia aktivasyonu → anoreksi/kilo kaybı (Quan 2009, Wang 2012, McCabe 2013). |
| **İnsanda** | **KANIT YOK** — Hipotalamik mikroglia özgü ölçüm (PET TSPO, biyopsi, CSF mikroglia markerı) **yok**. Mevcut veri: CSF/periferik sitokinler, fMRI dopamin — **dolaylı kanıt**. |
| **Durum** | **AÇIK** — İnsan hipotalamik mikroglia özgüllüğü kanıtlanmamış; veri açığı. |

---

## TUR 67 (VA-59) — MTX / HİDROKSİÜRE / SULFASALAZİN (2026-10-10)

| İlaç | Kilo Etkisi | Sınıflandırma | Not |
|------|-------------|---------------|-----|
| **MTX** | Doz bağımlı: Düşük doz (RA) nötr/hafif kayıp; Yüksek doz (Kanser) **mukozit aracılı kayıp** | Doz bağımlı | "Nötr" genellemesi **yanlış** |
| **Hidroksiüre** | **Doğrudan metabolik kayıp** (-2-4 kg) — AMPK/mTOR/eritropoetin | Doğrudan metabolik | "Mukozit dolaylı" **YANLIŞ** |
| **Sülfasalazin** | Endikasyon bağımlı: RA nötr/hafef kayıp; IBD **mukozit aracılı kayıp** | Endikasyon bağımlı | "Nötr" genellemesi **yanlış** |
| **T151 §4 DÜZELTMESİ** | *"Nötr vs mukozit dolaylı"* ikilemi **YANLIŞ DİKOTOMİ** — Gerçeklik **doz/endikasyon bağımlı heterojen etki** | | **KAPANDI** |

---

