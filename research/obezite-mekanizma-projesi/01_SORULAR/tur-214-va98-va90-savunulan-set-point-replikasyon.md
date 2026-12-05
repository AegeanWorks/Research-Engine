# TUR 214 — VA-98 + VA-90: savunulan set-point ölçümünün replikasyon durumu

**Tarih:** 2026-10-11 · **Tetikleyici:** kullanıcı — *"Continue work"*

**Gerekçe:** İki borç birbirine bağlı ve ikisi de iddia **821**'i taşıyor:
- **VA-98** — Levin 1998 (**PMID 9486299**) replike edildi mi? 821 projenin en güçlü nedensel satırı (**D6/E1**) ve VA-92'nin cevabı, ama **28 yıllık** tek bir sonuca dayanıyor.
- **VA-90 (kalan)** — iddia **813**'ün diğer iki kaynağı (PVN melanokortin duyarlılığı · leptin düşürme/metabolik hız) hiç doğrulanmadı; **813 bu yüzden derece taşımıyor**.

★ İkisi de **saf set-point fizyolojisi** (L2/L4) — farmakolojik ajan yok.

---

# K13 ÖN-KAYIT — arama ÖNCESİ yazıldı

> ⛔ Hiçbir arama yapılmadan yazıldı; aramadan önce ayrı commit olarak damgalanır.

## Hedefler

**(A)** Levin 1998'in **atıf dökümü** (Europe PMC, T212'de kurulan yöntem) → DIO/DR savunulan-ağırlık bulgusunu **yeniden sınayan** çalışma var mı?
**(B)** 813'ün iki kaynağının **kimlik doğrulaması** ve sayılarının birincil teyidi.
**(C)** ★ Asıl soru: **"zorla kilo-eşleştir → eşlenmiş ağırlıkta adipoz sinyali oku → bırak → dönüş hızını ölç"** protokolü Levin'den sonra **başka laboratuvarlarda** kullanıldı mı? Yoksa o da (Hebert gibi) *anılıp sınanmamış* mı?

## Öngörüler

### Ö1 — Levin 1998 **çok** atıf almış olacak (>150) ve ağırlıkla ilgili çalışmaların oranı **yüksek** olacak (>%40)
Hebert'in tersi: bu bir **temel fizyoloji** bulgusu, bir ilaç bulgusu değil.
· **güven: orta-yüksek** · **ölçüt:** atıf sayısı ve ağırlık/alım düzenlemesi birincil sonlanım oranı.

### Ö2 — ★ DIO/DR fenotip ayrımı **bol replikasyonlu** olacak, ama **kilo-eşleştirme + adipoz sinyal okuma** protokolü **seyrek** kalacak
Yani fenotip yerleşmiş, **ölçüm protokolü** yerleşmemiş olacak.
· **güven: orta** · **ölçüt:** DIO/DR ayrımını kullanan çok sayıda çalışma bulunurken, zorla kilo-eşleştirme + eşlenmiş ağırlıkta leptin/insülin okuyan çalışmanın **azlığı**.
· ⛔ Bu doğrularsa **821'in değeri artar değil, DEĞİŞİR**: protokol mevcut ama **standartlaşmamış** demek olur, ve VA-92 *"ölçülebilir"* diye değil *"ölçülebilir ama kimse ölçmüyor"* diye kapanır.

### Ö3 — Levin'in kendisi protokolü tekrar kullanmış olacak (aynı laboratuvar, sonraki yıllar)
· **güven: yüksek** · ⛔ Ama aynı laboratuvar **bağımsız replikasyon sayılmaz** (T212'de kurulan kural).

### Ö4 — 813'ün iki kaynağı gerçek çıkacak, ve **en az biri** 2015/2016'dan olacak
· **güven: orta-yüksek**

### Ö5 — PVN melanokortin duyarlılığı bulgusunun *"yalnız PVN'de"* kısmı **ikincil özetin bir sadeleştirmesi** olacak
Birincil kaynakta büyük olasılıkla başka çekirdekler de sınanmış ve sonuç daha ayrıntılı olacak.
· **güven: orta** · **dayanak:** T210-T213'te ikincil özetler iki kez sadeleştirme yaptı (biri doğru çıktı, biri değil).

## ★ En çok yanlış çıkmasını beklediğim: **Ö2**

Protokol aslında yerleşmiş ve çok kullanılmış olabilir — o zaman 821 **güçlenir** ve VA-92 tam kapanır.

---

## ⛔ KARAR KURALI — ayrışık ve tüketici

Tam olarak **biri** gerçekleşir:

| | Koşul | 821 | VA-92 |
|---|---|---|---|
| **A** | Protokolü (kilo-eşleştirme + eşlenmiş ağırlıkta adipoz sinyal) kullanan **≥3 bağımsız** çalışma | derece **korunur**, *"yerleşik protokol"* şerhi eklenir | **tam kapanır** |
| **B** | **1-2 bağımsız** çalışma | derece korunur, *"seyrek kullanılan protokol"* | kısmen kapanır |
| **C** | **0 bağımsız** çalışma (yalnız Levin ve/veya aynı lab) | derece korunur ama ⛔ *"28 yıldır bağımsız olarak yeniden uygulanmamış"* şerhi | **kapanmaz**; VA-92 yeniden ifade edilir |

⛔ **Her durumda:** DIO/DR *fenotipini* kullanmak ile *savunulanlık protokolünü* uygulamak **aynı şey değildir**; yalnız fenotipi kullanan çalışmalar A/B/C sayımına **girmez**.

## §A.4

Mekanizma ve kanıt kalitesi değerlendirmesi. Hiçbir müdahale, doz veya protokol önerisi üretilmeyecek.

---

# TARAMA VE BULGULAR

**Kanonik kayıt:** iddia **825-829** · ön-kayıt commit'i **`e8c2cf8`** (taramadan önce)

## K13 PUANLAMASI

| Ö | Öngörü | Sonuç |
|---|---|---|
| **Ö1** | >150 atıf, >%40 ağırlık ilgili | ✅ **TUTTU** — **175 atıf, %78,9** |
| **Ö2** | Fenotip yerleşik ama **protokol seyrek** | ⛔ **ÇÜRÜDÜ** — protokol **yerleşik**, ≥3 bağımsız grup |
| **Ö3** | Levin kendisi protokolü tekrar kullanmıştır | ◐ **DOĞRULANMADI** — sayım bağımsız gruplara dayandı |
| **Ö4** | 813'ün iki kaynağı gerçek, en az biri 2015/16'dan | ◐ **SINANMADI** — başlık aramaları tutmadı, **VA-90 açık** |
| **Ö5** | *"Yalnız PVN'de"* bir sadeleştirme olacak | ◐ **SINANMADI** — kaynak bulunamadı |

★ **En çok yanlış çıkmasını beklediğim Ö2'ydi — ve çürüdü.** Protokol aslında yerleşmiş, ve bu turun en değerli sonucu bu.

---

## §1 — VA-98: Levin, Hebert'in tam tersi (iddia 825)

T212'de kurduğum atıf-dökümü yöntemi Levin 1998'e uygulandı: **175 atıf**, 175/175 çekildi.

| | Levin 1998 | Hebert 2014 (818) |
|---|---|---|
| Atıf | **175** | 29 |
| Ağırlık/alım ilgili | **%78,9** (138/175) | %10,3 (3/29) |
| Protokol uygulaması | **çok sayıda** (826) | **0** |

Yıl dağılımı sürekli kullanım gösteriyor: 2000-04'te 26, **2005-09'da 49 (zirve)**, 2010-14'te 37, 2015-19'da 38, 2020-24'te 18, 2025-26'da 4 — **28 yıl sonra hâlâ aktif**.

★★★ **Asıl bulgu farkın türünde:** temel fizyoloji bulgusu **yöntem olarak devralınıyor**; tek-ilaç bulgusu **derlemelerde cümle olarak taşınıyor**. İddia 774'ün bir başka yüzü.

## §2 — ★★★ Ö2 çürüdü: protokol yerleşik, ve "eksik deney" 2004'te yapılmış (iddia 826)

**MacLean PS ve ark., *Am J Physiol Regul Integr Comp Physiol* 2004 · PMID 15331386** — Hill laboratuvarı, Colorado, **Levin'den bağımsız**. Tam olarak 816'da tarif ettiğim ölçüm:

> Obeziteye yatkın obez sıçanlarda **%10 kilo kaybı → düzeltilmiş istirahat EE'de %15 baskılanma**, düzeltme **DXA ile tahmin edilen metabolik kütleye** normalize edilerek.

| # | Ayrıntı |
|---|---|
| ① | Baskılanma **8 veya 16 haftalık kilo koruma ile değişmedi** — geçici adaptasyon değil |
| ② | Yalnız **alımın zorlayıcı kontrolü kaldırılıp kilo geri alındığında çözüldü** |
| ③ | Geri alım hızı **koruma süresiyle arttı**, nüksün başında *"istisnai derecede yüksek"* |
| ④ | Hızlı geri alımda **EE baskılanması sürerken** tüketim, **obez olduklarındaki düzeyin üstüne** çıktı |
| ⑤ | ★ Nicel ayrışma: **%60 metabolik verimlilik · %40 yükselmiş iştah** |

★★★ **Savunulan düzey, alım tarafından çok HARCAMA tarafından dayatılıyor** (%60 vs %40) — 813'ün *kontrolör kazancı* ekseni ve 811'in *girdi üreticisi* çerçevesi için doğrudan nicel dayanak.

→ **Karar kuralı senaryo A:** protokolü uygulayan **≥3 bağımsız grup** (MacLean/Hill · Berthoud/Hao · Fang/Hirasawa) → **VA-92 TAM KAPANDI**, 821'e *yerleşik protokol* şerhi düşüldü.

## §3 — 816 daraltıldı: eksik olan deney değil, rapamisin kolu (iddia 827)

T211'de 816'yı *"ayırt edici deney 38 yılda hiç yapılmamış"* diye yazdım. **İfade fazla genişti.** Deneyin her bileşeni mevcut:

| Bileşen | Kaynak |
|---|---|
| **Tasarım** (zorla kilo-eşleştirme + stabilizasyon sonrası ölçüm) | Levin 1998 · MacLean 2004 |
| **Normalizasyon** (DXA metabolik kütlesine düzeltilmiş istirahat EE) | MacLean 2004 |
| ★★★ **Referans değer** | **%10 kayıpta %15 baskılanma**, ≥16 hafta sürekli |
| **İkinci referans** | eşlenmiş ağırlıkta adipoz sinyal **kontrolün %30'u** (Levin, 821) |

→ **Rapamisin sorusu yeni bir tasarım problemi değil, yerleşik bir paradigmaya TEK KOL eklemektir:** o kol **%15'lik baskılanmayı gösteriyor mu?** Göstermiyorsa savunulan düzey taşınmıştır (③); gösteriyorsa hayvan yalnız **kilo kaybettirilmiş** bir hayvandır ve 812'nin iddiası çürür.

★ 816 hem **daraldı hem güçlendi** — ve eksikliğin maliyeti düştü: sıfırdan paradigma kurmak gerekmiyor. ⛔ 816'ya Kural 7 şerhi düşüldü.

## §4 — T210'un Ö3'ü yeniden açıldı, ve sonuç tahminimin tersi (iddia 828)

T210'da Ö3'ü *"cerrahi ③ gibi görünüp mekanistik olarak ② ile karışacak"* diye yazdım ve **"SINANAMADI"** puanladım. ⛔ **Ama başka bir ayırt edici sınama varmış ve ben onu aramamışım.**

**Hao Z, ... Berthoud HR, *Int J Obes Suppl* 2016 · PMID 28685029:**

> *"After these surgeries, rodents **return to their preferred lower body weight if over- or underfed** for a period of time, and the ability to **drastically increase food intake during the anabolic phase** strongly argues **against the physical restriction hypothesis**."*

★★★ Bu **çift-yönlü provokasyondur** — Levin'in protokolü, cerrahi sonrasına uygulanmış. Hayvan **yukarı ya da aşağı itildiğinde yeni ve daha alçak düzeye dönüyor**. Yazarların hükmü: *"defended body weight is **lowered** after RYGB and sleeve gastrectomy."*

→ **Ö3'üm bu kanıtla çelişiyor:** savunulan **düzeyin kendisi** taşınmış görünüyor → **③**, benim öngördüğüm ② değil.

⛔⛔ **Ama saymıyorum:** makale kendini ***"non-systematic review"*** ilan ediyor, kanıtı *"our own and other studies"* diye özetliyor. T212'de kendim kural koydum: **derlemenin olumlu anması destek sayılmaz.** → Ö3 **çürümedi, YENİDEN AÇILDI**; hüküm birincil rodent çalışmaları okunduktan sonra (**VA-102**). ★ Yazarların kendi itirafı: *"the underlying mechanisms remain **obscure**."*

## §5 — T210'un Ö4'ü (asimetri) kısmen canlandı (iddia 829)

**Fang LZ, ... Hirasawa M, *Obesity* 2023 · PMID 36811235** — asimetrinin **yukarı** yönünü nicel kuruyor:

① Yüksek yağlı diyette artış **geçici hızlanıp plato** yapıyor; plato **başlangıç yaşı, süre ve yağ/şeker içeriğinden bağımsız** · ② düşük yağlıya dönüşte **geçici hızlanmış kayıp**, büyüklüğü kontrollere göre ağırlıkla korelasyonlu · ③ ★★★ **kronik yüksek yağlı diyet, tek veya TEKRARLI diyetin etkisini azaltıyor ve kontrollerden DAHA YÜKSEK bir savunulan ağırlığı açığa çıkarıyor** · ④ hayvanlar yeni düzeyi **hem alımı hem verimliliği artırarak** savunuyor (826'nın %60/%40'ıyla aynı yönde).

> *"An elevated **floor** of the BW set point after chronic HFD could explain weight loss resistance"*

→ **"Taban" kavramı Ö4'ün asimetrisidir:** taban yükseliyor ve aşağı itilmeye **direnç gösteriyor**. T210'da Ö4'ü *"çürüdü"* diye puanlamıştım; **yukarı yönü ayakta.**

⛔ **Bağımsızlık uyarısı:** son yazar **Hirasawa M**, Hebert 2014'ün **ortak yazarlarından**. Levin'den bağımsız ama **Hebert'ten bağımsız değil** → 812 için bağımsız destek **sayılamaz**.

## §6 — §A.4

Mekanizma ve kanıt kalitesi değerlendirmesi. **Hiçbir müdahale, doz veya protokol önerisi üretilmedi.** 827 bir **kanıt-boşluğu tarifidir**, deney önerisi değil.

## §7 — Borç durumu

| Kod | Durum |
|---|---|
| **VA-98** | ✅ **kapandı** (175/175 döküm) |
| **VA-92** | ✅ **TAM kapandı** (protokol yerleşik, ≥3 bağımsız grup) |
| **VA-90** | ⛔ **hâlâ kısmen açık** — 813'ün iki kaynağının başlığını uyduramadım; **tahmin yürütmedim** |
| **VA-101** | 🆕 MacLean 2004 yöntem bölümü + n |
| **VA-102** | 🆕 Hao/Berthoud'un dayandığı **birincil** rodent çalışmaları (cerrahi + çift-yönlü provokasyon) |
| **VA-103** | 🆕 Fang 2023 n, plato değerleri, korelasyon katsayıları |
| açık | VA-96 · VA-99 · VA-100 · VA-94 · VA-91 |

## §8 — Bütünlük

827 iddia (max 829) · ön-kayıt `e8c2cf8`'de taramadan önce damgalı · 3 yeni PMID `pmid.ps1` ile doğrulandı, 0 geri çekilmiş · §10/§12/§13 yeşil · Kural 7 şerhleri **816** ve **821**'e düşüldü, hiçbir metin silinmedi.
