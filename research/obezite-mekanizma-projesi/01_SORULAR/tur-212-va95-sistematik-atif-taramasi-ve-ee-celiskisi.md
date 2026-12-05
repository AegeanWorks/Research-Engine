# TUR 212 — VA-95: Hebert 2014'ün sistematik atıf taraması + EE çelişkisi + VA-90

**Tarih:** 2026-10-11 · **Tetikleyici:** kullanıcı — *"Continue with your research"*
**Gerekçe:** T211'de 816'ya kendi elimle bir sınır yazdım: *"tarama web aramasıdır, sistematik bir atıf-indeksi taraması yapılmadı → **bulunamadı ≠ yok**."* Bu tur o sınırı kaldırıyor.

---

# K13 ÖN-KAYIT — arama ÖNCESİ yazıldı

> ⛔ Hiçbir tarama yapılmadan yazıldı; aramadan önce ayrı commit olarak damgalanır.

## Hedefler

**(A)** Hebert 2014 (**PMID 24787262**) atıflarının **tam dökümü** — Europe PMC atıf API'si ile sayılabilir liste, sonra sınıflandırma.
**(B)** T211'de bulduğum **EE çelişkisi**: yaşlı farede oral rapamisin için iki ikincil özet **ters yön** veriyordu (biri *"maksimal O₂ ve vücut sıcaklığı değişmedi, RER yükseldi"*, diğeri *"O₂ tüketimi ve vücut sıcaklığı azaldı"*). K12 gereği hiçbiri birincil okunmadan alıntılanamaz.
**(C)** **VA-90**: iddia 813'ün üç kaynağının kimlik doğrulaması (DIO/DR %60 vs %20 · PVN melanokortin · leptin düşürme). 813 şu an **derece taşımıyor**.

## Öngörüler

### Ö1 — Atıf dökümünde **bağımsız replikasyon sıfır** olacak
Tek doz + savunulan-ağırlık/geri alım sonlanımı + **farklı laboratuvar** üçlüsünü sağlayan hiçbir makale bulunmayacak.
· **güven: orta-yüksek** · **ölçüt:** dökümdeki her makale sınıflandırılır; bu üçlüyü sağlayan sayı = 0.

### Ö2 — Atıfların **çoğunluğu** rapamisin/yaşlanma/ömür ve mTOR sinyal derlemeleri olacak
Vücut ağırlığı düzenlenmesi **azınlık** kalacak.
· **güven: yüksek** · **ölçüt:** ağırlık/alım düzenlemesini **birincil** sonlanım alan makale oranı <%25.

### Ö3 — Görmediğim en az bir ilgili makale çıkacak
Muhtemelen aynı Blundell grubundan veya Scarpace/Toklu grubundan.
· **güven: orta**

### Ö4 — ★ EE çelişkisi **"farklı ölçümler"** diye çözülecek
İki özet aynı kohort için ters yön vermiyor; biri **maksimal** O₂ tüketimini (egzersiz/zorlanma kapasitesi), diğeri **istirahat/bazal** O₂ tüketimini tarif ediyor olacak.
· **güven: orta** · **ölçüt:** birincil makalede iki ayrı ölçümün varlığı.
· ⛔ Alternatif: gerçekten aynı ölçüm için ters bildirim → o zaman **ikincil kaynaklardan biri hatalıdır** ve hangisi olduğu yazılır.

### Ö5 — 813'ün kaynakları gerçek çıkacak ama **en az bir sayı** ikincil özetten farklı olacak
· **güven: orta** · **dayanak:** T210 emsali (ikincil *"%6,7"* vs birincil **%5,5**).

## ★ En çok yanlış çıkmasını beklediğim: **Ö1**

Sistematik döküm, web aramasının görmediği bir replikasyonu ortaya çıkarabilir — bu turun **asıl amacı** da bu olasılığı dürüstçe sınamaktır.

---

## ⛔ KARAR KURALI — ayrışık (mutually exclusive) ve tüketici

> ★ İddia **817**'nin kaydettiği kusurun düzeltmesi: T211'de senaryolarım örtüşüyordu
> (A ile B aynı anda kısmen sağlandı). Bu kez **tam olarak biri** gerçekleşir.

Döküm sınıflandırıldıktan sonra, **tam olarak bir** kutu seçilir:

| | Koşul | 811 ③ şerhi | 812 derecesi | VA-93 |
|---|---|---|---|---|
| **A** | ≥1 **bağımsız replikasyon** (farklı lab + tek doz + savunulan ağırlık/geri alım) | **kaldırılır/yeniden yazılır** | **yükselir** (D5/E3 yönünde) | *"replike edilmiş"* diye kapanır |
| **B** | Bağımsız replikasyon **yok**, ama ≥1 **bağımsız ve ilgili** çalışma (farklı lab, aynı sonlanım, farklı doz/tasarım) | **yeniden yazılır**, o desteği **adıyla** anar | **değişmez** | *"replike değil, kısmen desteklenmiş"* |
| **C** | İkisi de yok | **aynen kalır**, sayısal dökümle **güçlenir** (*"N atıf, 0 replikasyon"*) | **değişmez** | *"replike değil, sistematik olarak doğrulanmış"* |

⛔ **Her üç durumda da yasak:** bir *derlemenin* Hebert'i olumlu anması **destek sayılmaz** — derleme yeni veri üretmez (iddia 774'ün özet-katmanı dersi).

## §A.4 sınırı

Kanıt kalitesi denetimi. Rapamisin hakkında hiçbir müdahale/doz/protokol önerisi üretilmeyecek.

---

# TARAMA VE BULGULAR

**Kanonik kayıt:** iddia **818-821** · ön-kayıt commit'i **`eac5f93`** (taramadan önce)

## K13 PUANLAMASI

| Ö | Öngörü | Sonuç |
|---|---|---|
| **Ö1** | Bağımsız replikasyon sıfır | ✅ **TUTTU** — 29 atıf, **0** replikasyon |
| **Ö2** | Ağırlık düzenlemesi azınlık (<%25) | ✅ **TUTTU** — **3/29 = %10,3** |
| **Ö3** | Görmediğim ilgili bir makale çıkacak | ✅ **TUTTU** — insan denemesi (ama ilgisiz çıktı) |
| **Ö4** | EE çelişkisi "farklı ölçümler" diye çözülecek | ◐ **ŞEKLİNDE DOĞRU, MEKANİZMASINDA YANLIŞ** — farklı ölçüm değil, **aynı ölçümün iki farklı karşılaştırması** |
| **Ö5** | 813'ün en az bir sayısı ikincil özetten farklı olacak | ⛔ **ÇÜRÜDÜ** — %60/%20 birincil kaynakla **birebir uyuştu** |

★ **En çok yanlış çıkmasını beklediğim Ö1'di; tuttu.** Çürüyen Ö5 oldu — ikincil özet bu kez doğruydu.

---

## §1 — VA-95: 29 kez anıldı, sıfır kez sınandı (iddia 818)

Europe PMC atıf API'si ile **sayılabilir** döküm: **PMID 24787262 → 29 atıf**, tümü çekilip sınıflandırıldı.

| Sınıf | Sayı |
|---|---|
| Ağırlık/alım düzenlemesi **birincil** sonlanım | **3** (%10,3) — beyin sapı LIF · Toklu 2016 · Ato 2024 |
| Yaşlanma/ömür **derleme ve görüş** | **7** |
| Sinir/davranış, onkoloji, toksisite, ilgisiz | **19** |
| ⛔ **Tek doz + savunulan ağırlık + farklı laboratuvar** | **0** |
| ⛔ **Savunulanlığı veya ilaçsız kalıcılığı sınayan bağımsız çalışma** | **0** |

→ **Ön-kayıtlı senaryo C uygulandı:** 811'in ③ şerhi **aynen kaldı ve sayıyla güçlendi.**

★★ **27/28 numaralı atıf bir insan denemesiydi — baktım, ilgisiz çıktı:** sirolimus **6 mg/hafta × 13 hafta**, birincil sonlanım **30 saniyelik sandalyeden kalkma testi** (kas gücü, 65-85 yaş, n=40, **PMID 39354527**). Vücut ağırlığı **ikincil sonlanım bile değil.** Varsaymak yerine okumak gerekti.

★★★ **Örüntü — iddia 774'ün sayılmış hâli:** 7 derleme/görüş yazısı iddiayı **yayıyor**, hiçbiri veri **eklemiyor**. *Atıf yükseltmesi ≠ kanıt birikimi.* Ön-kayıtta *"derlemenin olumlu anması destek sayılmaz"* diye **önceden** yazmam tam burada iş gördü.

### ⛔ Dökümün kendi kapsama boşluğu — ölçüldü

**Kenny 2019 (PMID 30688487) listede YOK** — aynı laboratuvarın takibi, *"we extend our previous findings"* diyor. Europe PMC atıf indeksi APA dergilerini tam taramıyor.

→ **29 bir ALT SINIRDIR** ve *"0 replikasyon"* hükmü bu sınırla okunmalıdır. ★ Ama bu, web aramasının sınırından **daha iyi** bir sınır: **ölçülmüş ve adı konmuş.** (VA-96: Scopus/WoS karşılaştırması.)

## §2 — EE çelişkisi: çelişki yoktu, hata benim okumamdaydı (iddia 819)

Birincil kaynak: **Neff F ve ark., *J Clin Invest* 2013;123(8):3272-3291 · PMID 23863708.** Makalenin kendi cümlesi:

> *"O₂ consumption (and thereby energy turnover) was **reduced in aged mice** and was **not improved by rapamycin treatment**."*

★★★ **İki ikincil özet aynı cümlenin iki ucunu okumuş:** biri **yaş etkisini** bildirdi, diğeri **ilaç etkisini**. **İkisi de doğruydu.** Ö4 şeklinde doğru, mekanizmasında yanlış — "maksimal vs istirahat" değil, **aynı ölçüm, iki karşılaştırma**.

### ★★ Birincil okuma bir etiket hatası ortaya çıkardı

Şekil *"**Maximal** O₂ consumption"* diyor — ama makale *"maksimal"*i **hiç tanımlamıyor** ve **egzersiz protokolü tarif etmiyor**. Ölçüm: yem ve suya **serbest erişimli** kafeslerde **21 saatlik** indirek kalorimetri. **Bu bir VO₂max değil.** Etiket, aşağı akışta *"egzersiz kapasitesi"* diye alıntılanmaya açık davetiye — **ezber-bulgu üreteci**.

★ İkinci tutarsızlık: **metin** rapamisinin RER'i *"genç kontrol düzeyine geri getirdiğini"* yazıyor, **Şekil 8 başlığı** *"RER'i artırdı"* diyor. Yaşlıda RER azalmış olduğu için uzlaşabilir, ama makale yönü iki ayrı biçimde ifade ediyor.

★ Neff'in kendi yöntem dersi **mantık olarak** aktarılabilir: rapamisinin etkileri **gençte de** göründüğü için yaşlıdaki bir etki *yaşlanma* etkisi sayılamaz → benzer mantıkla **ağırlıktaki bir etki *set-point* etkisi sayılamaz.** ⚠ Bu bir **mantık benzeşimi, kanıt aktarımı değil** (K12e).

## §3 — ⛔⛔ Yağsız kütle sorusu YENİDEN AÇILDI (iddia 820)

T211'de (815) Ato 2024'e dayanarak *"ağırlık kastan daha fazla düştü, kas göreli korundu"* dedim ve 812'nin açığına *"sınandı ve desteklenmedi"* şerhi düştüm. **Ama o açığın tam karşılığı olan ölçümün var olduğunu bilmiyordum.**

Neff 2013 **tüm-vücut kompozisyon** ölçüyor ve **genç farede**:

> *"suggested **body weight and lean mass reductions** by rapamycin"* · *"we were **unable to detect any effect** of rapamycin **on fat mass** in young mice."*

⛔ **Genç hayvanda ağırlık ve YAĞSIZ kütle düşüyor, yağda saptanabilir etki yok** → kayıp **yağsız-ağırlıklı**. Ato'nun normalize-kas bulgusunun **tersi**, ve **Hebert'in yaş grubunda**.

| | Ato 2024 (PMID 39637031) | Neff 2013 (PMID 23863708) |
|---|---|---|
| Tür | sıçan | fare |
| Yol / süre | i.p., 4 hafta | oral diyet, 3 ay |
| Eş-besleme | ✅ **var** | ⛔ yok |
| Tüm-vücut kompozisyon | ⛔ **ölçmedi** | ✅ **ölçtü** |
| Sonuç | kas **göreli korundu** | ağırlık **ve yağsız kütle** ↓, yağ etkisi yok |

★★★ **Dürüst konum: soru AÇIK.** Ne T210'un *"dışlanmamış karıştırıcı"*ı ne T211'in *"desteklenmedi"*si doğru ifadeydi — ve **hiçbiri Hebert'in paradigmasını kullanmıyor.**

★★ **Üç turda üç konum** (T210 dışlanmamış → T211 desteklenmedi → T212 açık) **kanıtın oynaklığı değil, birincil kaynak okudukça yaklaşımımın düzelmesidir.** Kural 7 izi koruduğu için görünür. 815'e geri alma şerhi düşüldü, **metin silinmedi**.

⚠ Neff'in kompozisyon ifadeleri **niteliksel**: *"suggested"*, *"tended to"*, *"fat and/or lean mass"* — sayı yok, P değeri yok, ve *"and/or"* yağ ile yağsızı ayırmıyor. **Ek tablo 11-12 okunmadı** → bu satır onlar okunmadan yükseltilemez (**VA-97**).

## §4 — ★★★ VA-92: ölçüm protokolü 1998'de zaten kurulmuş (iddia 821)

T210'da *"girdi üreticisi operasyonel olarak ölçülemiyor"* yazmıştım; derlemeler de *"savunulan set-point'i gösterecek elverişli ölçüt yok"* diyordu. ⛔ **Yanlış.**

**Levin BE ve ark., *Am J Physiol* 1998 · PMID 9486299** savunulanlığı **üç provokasyonla** ölçüyor:

| # | Deney | Sonuç |
|---|---|---|
| ① | DR sıçanlar Ensure ile obez edildi → normal yeme | Alım **%60 düştü**; ağırlık/RP yağ/leptin/insülin 2 hafta düşüp **6 haftada kontrol düzeyinde STABİLİZE** → **alçak set-point savunuldu** |
| ② | Karşılaştırılabilir obez DIO → normal yeme | Alım yalnız **%20** azaldı, ağırlık **plato** yaptı (kontrole **dönmedi**) → **yüksek set-point savunuldu** |
| ③ | ★★★ DIO alt grubu **önceki alımının %60'ına kısıtlandı** | Ağırlık 2 haftada kontrol düzeyine indi, **ama leptin ve insülin kontrolün %30'una — ORANSIZ — düştü**; kısıtlama kalkınca alım ve yem verimliliği **anında** yükseldi, **2 hafta içinde** DIO düzeyine döndü |

★★★ **Deney ③, "girdi üreticisi"nin ölçüm protokolüdür:** zorla kilo-eşleştir → **eşlenmiş ağırlıkta adipoz sinyal düzeyini oku** → bırak → **dönüş hızını ölç**. DIO hayvan kontrolle *aynı ağırlıkta* iken adipoz sinyali kontrolün **%30'u** — sistem o ağırlığı bir **açık** olarak okuyor.

★★ **Ve bu tam olarak 816'da rapamisin için tarif ettiğim tasarımdır** — yani önerdiğim deneyin **aynı suşta 1998 emsali var.** Yapılması gereken, onu bir rapamisin koluyla tekrarlamak.

⛔ **Ö5 bu kaynak için çürüdü:** ikincil özetin %60/%20 sayıları birincil kaynakla **birebir uyuştu** (T210'un %6,7-vs-%5,5 emsali burada tekrarlanmadı). ⚠ Makalenin leptin ifadesi **koşullu**: *"**If** leptin affects energy homeostasis, it does so differentially in DIO vs DR"* → oransız düşüş savunmanın **imzası**, aracısı olduğu **kanıtlanmadı**.

## §5 — §13 kendi geri alışımı yakaladı

Kural 7 şerhi 815'e düşülünce `kontrol.ps1` **§13**'ün geçersiz-iddia sayısı **34 → 35**, onları anan satır **47 → 51** oldu ve **51/51'i şerhli** çıktı. ★ Yani çöküş çağlayanı nöbetçisi (T209'da sıfır bulgu vermişti) artık **benim kendi geri alışımı** izliyor — kurulduğu amaç tam buydu.

## §6 — §A.4 sınırı

Kanıt kalitesi denetimi. **Hiçbir müdahale, doz veya protokol önerisi üretilmedi.**

## §7 — Borç durumu

| Kod | Durum |
|---|---|
| **VA-95** | ✅ **kapandı** (sistematik döküm yapıldı) |
| **VA-92** | ◐ **kısmen kapandı** (ölçüm protokolü bulundu; rapamisin koluyla uygulanması açık) |
| **VA-90** | ◐ **kısmen** — DIO/DR doğrulandı; PVN melanokortin ve leptin-düşürme **hâlâ doğrulanmadı** |
| **VA-93** | ✅ kapandı (T211) |
| **VA-96** | 🆕 Scopus/WoS ile atıf dökümü karşılaştırması (29 bir alt sınır) |
| **VA-97** | 🆕 Neff 2013 ek tablo 11-12: kompozisyonun **sayısal** değerleri + P |
| **VA-98** | 🆕 Levin 1998 replike edildi mi? (28 yıllık sonuç) |
| **VA-94** | açık (Kenny tam metni + Ö5 hipotalamik mTORC1) · **VA-91** açık |

## §8 — Bütünlük

819 iddia (max 821) · ön-kayıt `eac5f93`'te taramadan önce damgalı · 4 yeni PMID `pmid.ps1` ile doğrulandı (23863708, 9486299, 39354527, + 29'luk döküm), 0 geri çekilmiş · §10/§12/§13 yeşil · Kural 7 şerhleri 813 ve 815'e düşüldü, **hiçbir metin silinmedi**.
