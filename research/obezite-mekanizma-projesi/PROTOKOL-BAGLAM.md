# PROTOKOL-BAGLAM — BAĞLAM VE TOKEN PROTOKOLÜ (BAĞLAYICI)

**Yazıldığı tarih:** 2026-10-09 · **Kimin için:** bu projede çalışan **AI ajanı**
**Statüsü:** [INDEX.md](INDEX.md) §A'nın **eki**; §A ile çelişirse §A üstündür.
**Tek işi:** veri kaybı olmadan, oturum başına **sabit ve küçük** bir bağlam maliyeti kurmak.

> ⛔ **KURAL 7 BU PROTOKOLÜN ÜSTÜNDEDİR.** Burada *"çıkar / taşı / sıkıştır"* denen her
> işlem **YER DEĞİŞTİRMEdir, SİLME DEĞİL.** Hiçbir bayt yok edilmez; yalnızca **hangi dosyada
> durduğu**, dolayısıyla **her turda ödenip ödenmediği** değişir.

---

## 1. TEŞHİS — ÖLÇÜLMÜŞ SAYILAR (2026-10-09)

| Dosya | Boyut | ~Token | Her oturum gerekli mi? |
|---|---|---|---|
| `02_LITERATUR/iddia-defteri.md` | **982 KB** | **~245K** | **Hayır** — grep'lenir, okunmaz |
| `INDEX.md` | **488 KB** | **~122K** | **Yalnızca §A'sı** (94 satır) |
| **İkisi toplam** | **1.47 MB** | **~367K** | projenin **%36'sı, iki dosyada** |
| Proje (tüm .md) | 4055 KB | ~1038K | — |
| | 211 .md dosyası · 108 tur dosyası | | |

### 1a. ⛔ Mevcut protokol ARTIK UYGULANAMAZ
§A.0 *"önce INDEX'i oku"* diyor. **INDEX 122K token** → `Read` aracının sınırı (~25K) aşılıyor.
**2026-10-09 oturumunda bizzat çarpıldı:** `Read INDEX.md` → *"File content (38157 tokens)
exceeds maximum allowed tokens (25000)"*. → **Talimat fiilen yerine getirilemiyor.**

### 1b. Üç ayrı şişme mekanizması — her biri AYRI çözüm ister

| # | Mekanizma | Ölçüm | Çözüm |
|---|---|---|---|
| **Ş1** | **YİNELEME** — defterin başındaki tur-özeti blockquote'ları, tur dosyalarını kopyalıyor | **689 satır / 250 KB / ~64K token** | **Arşive çıkar** (bilgi kaybı **sıfır**: tur dosyaları birincil kayıt) |
| **Ş2** | **İDDİA SATIRLARI DENEMEYE DÖNÜŞTÜ** | 534 satır / 643 KB → **ortalama 1204 karakter/satır**, en uzun **4262** | **Satır tavanı** (ileriye dönük) |
| **Ş3** | **GİRİŞ DOSYASINDA EKLE-YALNIZ TARİH** — INDEX'in kronolojik logu | 85 başlık, 2438 satır | **Arşive çıkar; INDEX sabit boyuta geçer** |

### 1c. ⛔ VE INDEX LOGU SADECE BÜYÜK DEĞİL — **GÜVENİLMEZ**
- **Bölüm kimliği ÇAKIŞMIŞ:** `## 6zh` **iki kez** var (satır 843 ve 2418).
- **Kronolojik sırada DEĞİL:** 2026-10-09 → satır 868; 2026-10-08 → satır 1348, 2426, 2432;
  2026-10-03 → satır 2418.
- **Neden:** `6a → 6z → 6aa → 6zj → 6aaa → 6aan` şeması **sabit genişlikte değil** →
  sıralanamaz, çakışır. → **Ş4: kimlik şeması bozuk.**

### 1d. ⛔ VE ALTYAPI RİSKİ: **GİT YOK**
`Is a git repository: false`. **Geri alma mekanizması yok.** Bu protokolün her yapısal işlemi
**önce yedek** şartına bağlıdır (§5.1). ★ **Öneri: `git init`.** Kural 7'nin (*"hiçbir şey
silinmez"*) gerçek mühendislik karşılığı sürüm kontrolüdür; git varsa dosyalar **serbestçe**
sıkıştırılabilir, çünkü geçmiş geri alınabilir durur.

---

## 2. MİMARİ — **ERİŞİM SIKLIĞINA** GÖRE AYIR (konuya göre değil)

Projenin hatası, üç farklı erişim örüntüsünü **aynı dosyalara** koymasıydı:

| Katman | İçerik | Erişim | Tavan |
|---|---|---|---|
| **K0** | bağlayıcı kurallar · hedef · **canlı durum** | **her oturum, tam okunur** | **≤ 24 KB** (bkz. §5.7 — 8 KB tutturulamadı, revize edildi) |
| **K1** | iddia tablosu · tur dosyaları · gözlemler · model | **talep üzerine, GREP ile** | tavan yok |
| **K2** | `00_ARSIV/` — kronoloji, çıkarılmış özetler, aşılmış metin | **yalnızca denetimde** | tavan yok |

**K0 = `INDEX.md`.** Dosya adı korunur (211 dosyadaki bağlantılar kırılmasın diye).
İçeriği K0'a indirilir; çıkarılan her şey K2'ye gider ve yerine **tek satır işaretçi** kalır.

### 2a. K0'ın zorunlu içeriği (bundan fazlası giremez)
1. §A bağlayıcı kurallar (mevcut satır 12-105)
2. **HEDEF** — birebir, kullanıcının cümlesiyle
3. §A.4 sınırı
4. **DURUM bloğu** — *eklenmez, ÜZERİNE YAZILIR*: aktif iddia sayısı · açık çelişkiler
   (yalnızca ID + bir satır) · **ilk 5 borç** · duran tanı · son tur no
5. **İŞARETÇİ TABLOSU** — *"hangi soru → hangi dosya"*
6. **GREP REÇETELERİ** (§4)

⛔ **K0'a GİRMEYECEKLER:** tur özeti · iddia metni · kronoloji · alıntı · künye · tartışma.

---

## 3. YİNELENMEYİ ÖNLEYEN BEŞ KURAL (asıl çözüm bunlar)

> **Kök neden:** §A.2 tur-sonu listesi, **aynı bulguyu birden fazla dosyaya yazdırıyordu** —
> tur dosyası + iddia satırı + defter başlığı blockquote + INDEX log girdisi + model kartı =
> **tek olgunun BEŞ kopyası.** Sıkıştırma tek seferliktir; **disiplin kalıcıdır.**

### K-T1 · **TEK EV**
Her olgunun **tek** yetkili dosyası vardır. Başka her yerde **yalnızca bağlantı** durur, kopya
durmaz.

| Olgu türü | **Tek evi** |
|---|---|
| Bir turun anlatısı, ön-kayıt, K13 kartı, borç listesi | **tur dosyası** |
| Bir iddianın kaydı (nicel + D/E + aleyhte veri) | **`iddia-defteri.md` satırı** |
| n-of-1 bildirimi | **`04_GOZLEMLER/G##`** |
| Hedef tanımı / model kartı | **model dosyası** |
| Denetim bulgusu | **`DUZELTME-*.md`** |
| **Canlı durum** (sayaç, açık çelişki, borç) | **`INDEX.md` DURUM bloğu (üzerine yazılır)** |
| Tarih / kronoloji | **`00_ARSIV/`** |

### K-T2 · **SATIR TAVANI — iddia satırı ≤ ~1000 karakter** *(2026-10-09'da 400'den revize)*
İddia satırı bir **arama kaydıdır**, deneme değil. Tartışma turun dosyasında durur; satır ona
**bağlanır**. **Zorunlu alanlar:** nicel çekirdek · D/E kodu · **aleyhte veri** · durum · bağlantı.

⚠⚠ **TAVAN NEDEN 400 DEĞİL — ölçüldü ve 400 TUTTURULAMADI.** Kuralı yazdıktan sonra kendi
satırlarımda (600-608) denedim: **ortalama 2555 → 982 karakter (%62 azalma)**, ama **400'ün
altına inmek yalnızca §7b'nin KORUMALI kalemlerini keserek mümkündü** — özellikle **aleyhte veri
sütununu.** Çünkü yararlı bir aleyhte veri **özgül** olmak zorundadır (*"artan alım ölçülmedi,
modelle geri hesaplandı; metabolik oda yok → E4, E2 değil"* tek başına ~120 krk).

→ **Protokol kendi §7f kuralına uydu:** *"bir sıkıştırma, aleyhte geçişi azaltıyorsa
yapılmaz."* **Tavan 400 → ~1000'e revize edildi; içerik kesilmedi.**
*(Gerçekleşen: 9 satır, 22.999 → 8.841 krk, ~3.5K token kazanç, en uzun 1240 krk.)*

⚠ **Geriye dönük kısaltma yapılmaz** (Kural 7) — *tek istisna:* tam metni **başka bir dosyada
kanıtlanabilir biçimde duran** satırlar. *(600-608 bu istisnaya girdi: tam metinleri `tur-118` ve
`DUZELTME-2026-10-09`'da duruyor. Kalan 481 satır **dokunulmadı.**)*

### K-T3 · **KRONOLOJİ ARŞİVE**
`INDEX.md` **tarih tutmaz.** Tur sonunda: **(a)** DURUM bloğu **güncellenir** (eklenmez),
**(b)** tam girdi `00_ARSIV/kronoloji-<YYYY-AY>.md` dosyasına yazılır.
→ **INDEX böylece büyümeyi bırakır.** Bu, protokolün tek en önemli yapısal değişikliğidir.

### K-T4 · **SIRALANABİLİR KİMLİK**
Yeni kimlikler **sabit genişlikte ve sıralanabilir** olacak:
- Tur: **`T118`** (üç hane, sıfır dolgulu)
- Kronoloji girdisi: **`<YYYY-MM-DD>-T118`**
- ⛔ `6aan` türü şema **kullanılmaz** (çakıştı: §1c).
Eski kimlikler **değiştirilmez**; yalnızca yenileri bu biçimde açılır.

### K-T5 · **BÜTÇE DENETİMİ — her 10 turda**
`INDEX.md` ≤ **26 KB** mi? Aşıldıysa **önce NAKİL'i çıkar** (§7a), AKIL'ı değil. Ölçüm §4.4.

**📐 ÖLÇÜLMÜŞ TABAN — 2026-10-09 (tavan neden 26 KB):**
| Bölüm | Boyut | Kesilebilir mi |
|---|---|---|
| §A.1 on bir bağlayıcı kural | **4.2 KB** | ⛔ bağlayıcı |
| §6 K13 hata kaydı | **3.9 KB** | ⛔ kendi başlığı *"bu liste kısaltılmaz"* diyor |
| §A.2 tur sonu listesi | 2.0 KB | ⛔ bağlayıcı |
| DURUM bloğu | 1.8 KB | ⛔ canlı durum |
| §3 ID sistemleri | 1.5 KB | ⛔ kod çözücü |
| A.0/A.3/A.4/A.5 · §0 · §1 · işaretçiler | ~11 KB | kısmen |
| **TOPLAM** | **~24.6 KB** | → **taban budur** |

⚠⚠ **Tavan İKİ KEZ revize edildi: 8 → 24 → 26 KB.** Üçünde de bağlayıcı kısıt **kesilemeyecek
içerik** çıktı. 24'ü aşınca gerçekten kesilen tek şey, §0'daki **okuma sırası tablosu** oldu —
çünkü o **NAKİL**'di: §A.0'ı tekrarlıyordu **ve bayattı** (*"34 iddia"* diyordu, 490 var;
taşınmış §4'e işaret ediyordu). → **Doğru davranış buydu: tavanı tutturmak için AKIL kesmek
yerine, tavanı ölçülen tabana çekmek.**

→ **26 KB aşılırsa kesilme sırası:** ① bayat/yinelenen işaretçi ② §0'ın kalanı (§A ile örtüşen
kısım) ③ §1 dizin ağacı (→ `HARITA-DOSYA-DIZINI.md`'ye). ⛔ **§A.1, §A.2, §6 ve DURUM
kesilmez** — bunlar §7b korumalı listesindedir.

---

## 4. GREP REÇETELERİ — pahalıya öğrenilmiş teknik gerçekler

> Bu bölüm, *"dosyayı okumadan veriyi al"* pratiğinin tamamıdır. **K1 asla bütün okunmaz.**

**4.1 — İddiayı numarasıyla bul.** ⚠ **Tuzak:** `^\| \*\*(\d{3})\*\*` deseni **1-99 arası
iddiaları KAÇIRIR** (2026-10-09'da bizzat yaşandı).
→ Doğrusu: `^\| \*\*606\*\*` (tam numara) veya `^\| \*\*\d+\*\*` (hepsi).

**4.2 — Büyük dosyanın belirli satırları** (`Read` > 25K token'da başarısız olur):
`(Get-Content <dosya> -Encoding UTF8)[942..948]` · `-TotalCount N` · `| Select-Object -Skip N -First M`
⚠ **`-Encoding UTF8` zorunlu** — yoksa Türkçe karakterler bozulur.

**4.3 — Yapı/başlık dökümü:** `Grep -pattern "^#{1,3} " -output_mode content -n`

**4.4 — Bütçe ölçümü (K-T5):**
`Get-ChildItem -Recurse -Filter *.md | Sort-Object Length -Descending | Select -First 10 Length,Name`

**4.5 — PowerShell 5.1 tuzakları:** `&&` / `||` **yok** → `A; if ($?) { B }` ·
`Get-ChildItem -Filter` **dizi kabul etmez** → `Where-Object { $_.Name -match "..." }` ·
boş pipe öğesi hata verir (`} } | Select` → önce değişkene topla).

**4.6 — Künye doğrulaması (K12), ödemeli dergi için:** PMC CAPTCHA'ya takılır. Çalışan yol:
`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"<doi>"&resultType=core&format=json`
→ pmid, pmcid, **isOpenAccess** ve özeti verir. ★ 2026-10-09'da **kendi PMID hatamı** bu
yöntemle yakaladım (32327595 → **32327598**).

---

## 5. GÖÇ PLANI — sırayla, her adımda doğrulama

### 5.1 ⛔ ADIM 0 — YEDEK (atlanamaz, git olmadığı için)
`Copy-Item` ile `..\Obesity-YEDEK-<tarih-saat>`; **dosya sayısı VE toplam bayt** karşılaştırılır.
*(2026-10-09: 2082 dosya / 6 279 504 KB — doğrulandı.)*

### 5.2 ADIM 1 — Defterin blockquote'larını çıkar **(en yüksek kazanç, en düşük risk)**
689 satır / **~64K token**, ve **tur dosyalarının kopyası** → bilgi kaybı **sıfır**.
→ `00_ARSIV/iddia-defteri-tur-ozetleri-ARSIV.md`; defterin başına **tek satır işaretçi**.
**Doğrulama (bayt korunumu):** `çıkarılan + kalan == orijinal`.

### 5.3 ADIM 2 — INDEX'in kronolojisini çıkar
85 başlığın §A ve harita dışındakileri → `00_ARSIV/INDEX-kronoloji-ARSIV.md`.
**Risk ölçüldü: tüm projede yalnızca 1 derin bağlantı var** (`G18`) → düşük.
`INDEX.md` **adı korunur**; K0 iskeletine indirilir.

### 5.4 ADIM 3 — K0 iskeletini kur
§2a'daki 6 bölüm. **DURUM bloğu bundan sonra ÜZERİNE YAZILIR, eklenmez.**

### 5.5 ADIM 4 — Kendi uzun satırlarımı örnekle kısalt
İddia **600-608** denemeye dönüşmüş satırlardır (603 = 3904 krk) **ve tam metinleri
`tur-118` ile `DUZELTME-2026-10-09`'da zaten var** → K-T2'nin istisnası geçerli: kısaltılır,
bağlantı bırakılır. **Kuralı yazan önce kendi satırına uygular.**

### 5.6 GERÇEKLEŞEN SONUÇ (2026-10-09, ölçüldü)

| | Önce | Sonra | Kazanç |
|---|---|---|---|
| **`INDEX.md`** (zorunlu okuma) | **488.4 KB / ~125K token** — *ve `Read` ile açılamıyordu* | **21.8 KB / ~5.6K token** | **22×** |
| `02_LITERATUR/iddia-defteri.md` | 981.7 KB / ~245K token | **762.8 KB / ~195K token** | 219 KB |
| **Kaybolan bilgi** | — | **SIFIR** | — |

**Satır korunumu — ikisi de doğrulandı:**
- Defter: **çıkarılan 616 + kalan 821 = orijinal 1437** ✅
- INDEX: **çıkarılan 1759 + kalan 679 = orijinal 2438** ✅
- Dev satır bayt bayt korundu: arşivde en uzun satır **63.345 karakter** = orijinal ✅
- Proje toplamı **4055 → 4080 KB** (net **artış**: eklenen başlık/işaretçi/protokol) → **silme yok** ✅

**Oluşan yeni dosyalar:**
| Dosya | Boyut | Katman |
|---|---|---|
| `PROTOKOL-BAGLAM.md` (bu dosya) | ~11 KB | K0 eki |
| `HARITA-DOSYA-DIZINI.md` | 125 KB | **K1** |
| `OPERASYONEL-BILGI-BANKASI.md` | 18.8 KB | **K1** |
| `00_ARSIV/` (5 dosya) | **556 KB** | **K2** |

### 5.7 ⚠ HEDEF DÜZELTMESİ — 8 KB tutturulmadı, **24 KB**'ye revize edildi

§2'de K0 tavanını **8 KB** yazmıştım; gerçekleşen **21.8 KB.** Fark, DURUM bloğunun
beklediğimden uzun olmasından geliyor. **Hangisinin değişmesi gerektiğini dürüstçe seçmek
gerekiyordu:** 8 KB'yi tutturmak için ya §A kurallarını (6.3 KB) ya §6 K13 hata kaydını (3 KB)
ya da DURUM'u kesmek gerekirdi — **üçü de oturum başında gerçekten gerekli.**

→ **K0 tavanı 24 KB / ~6K token olarak revize edildi.** Asıl kazanım zaten sağlandı:
**125K → 5.6K token**, ve dosya artık `Read` ile **tek seferde açılabiliyor** (§1a'daki
uygulanamazlık giderildi). **K-T5 denetimi bundan sonra 24 KB'ye göre yapılır.**

⚠ **Hâlâ açık:** `HARITA-DOSYA-DIZINI.md` **125 KB** (211 dosya için ≈536 bayt/satır) — K1
olduğu için acil değil, ama K-T2'nin ihlalidir. **Satırları tek cümleye indirmek ayrı bir iş.**

---

## 7. ⚡ AZ TOKEN, TAM AKIL — sıkıştırmanın NEREYE dokunmayacağı

> **Bu bölüm bir uyarıyla başlar:** *"daha az token kullan"* talimatı **yanlış uygulanırsa bu
> projeyi bozar.** Çünkü bu projede hatayı yakalayan üç şey — **ön-kayıt, aleyhte arama,
> birebir alıntı** — hepsi **token harcar.** Onları kesen bir ajan, maliyeti düşürüp
> **güvenilirliği de düşürür.** Bu yüzden kural, *"az harca"* değil:

### 7a. 🔑 AYIRT EDİCİ SORU — her token için
> ### **"Bu token bir ÇIKARIM ÜRETİYOR mu, yoksa yalnızca bilgi TAŞIYOR mu?"**

| | **AKIL harcaması** (çıkarım üretir) | **NAKİL harcaması** (yalnızca taşır) |
|---|---|---|
| Örnek | ön-kayıtlı öngörü · aleyhte arama · bir sayıyı kaynağa karşı doğrulama · iki rakip hipotezi birlikte tutma | bildiğini yeniden okuma · tek sayı için düz yazı okuma · kopya · süs · önceki bulguyu yeniden anlatma |
| Kural | ⛔ **ASLA KISILMAZ** | ✅ **TABANA İNDİRİLİR** |

**Hedef: NAKİL'i sıfıra yaklaştırıp, kazanılan bütçeyi AKIL'a vermek** (§7f).

---

### 7b. ⛔ ASLA SIKIŞTIRILMAZ — ve her biri bu projede maliyetini ÖDEDİ

| # | Kalem | Bu projede neyi yakaladı |
|---|---|---|
| 1 | **K13 ön-kayıt** (aramadan önce Ö1…Ön) | T118'de Ö4/Ö5 **riskli** öngörüydü ve tuttu → iddia 606. Sonradan yazılsa değeri **sıfır** olurdu |
| 2 | **K5 aleyhte arama** (ayrı geçiş) | **Ç-29**'u üretti: LA mekanizması zararlı ama epidemiyolojisi koruyucu. Aleyhte geçiş olmasa iddia 606 **tek yanlı** kaydedilirdi |
| 3 | **K12 birebir alıntı — *sözcüğün kendisi kanıt olduğunda*** | *"**UP TO** 2.3"* ≠ *"tam 2.3"* · *"**markedly shortens**"* ≠ *"completely vanished"* · **afinite 37 / potans 600** (tur 95 ikisini birleştirmişti) |
| 4 | **Aleyhte veri sütunu** | Kesilirse her iddia olduğundan **güçlü** görünür. İddia 606'nın değeri, K6 çekincesiyle **birlikte** okunmasındadır |
| 5 | **Çelişki kaydı (Ç-xx), iki yanı birlikte** | Ç-28/Ç-29: *"iki yanı tutmak"* analizin kendisidir, fazlalık değil |
| 6 | **§6 K13 hata kaydı** (INDEX) | Kendi hata desenim. 3 KB, ve *"merkezi kontrol hipotalamustadır"* desenini görmemi sağladı |
| 7 | **Kural 7 üstü çizili metin** | Silinmez — **ama K2'ye taşınabilir** (yer değiştirme ≠ kesme) |

⚠ **(3)'ün ayırt edicisi:** birebir alıntı, **yalnızca sözcüğün kendisi kanıt olduğunda**
tutulur — bir çekince (*"up to"*), bir **işaret**, bir yazar kaydı. Sayının kendisi yeterliyse:
**sayı + künye yeter, cümle gerekmez.** Bu, körlemesine *"alıntı yapma"* ile
*"her şeyi alıntıla"* arasındaki tek doğru çizgidir.

---

### 7c. ✅ SIKIŞTIRILIR — ölçülmüş hedeflerle

| # | Kalem | **Ölçüm (2026-10-09)** | Hedef | Kazanç |
|---|---|---|---|---|
| **S1** | **İDDİA SATIRI UZUNLUĞU** — asıl maliyet | ortalama **1276 krk**; 490 satır = **610 KB / ~156K token** | **≤~1000 krk** (K-T2; **400 denendi, tutturulamadı** — aleyhte veri korumalı) | **ileriye dönük**; gerçekleşen: 9 satır **−%62**, ~3.5K tok |
| **S2** | **TUR ÖZET KARTI** — en yüksek kaldıraç | bir turu okumak **3.8–7.8K token**; 108 tur = **~410K token** | **≤10 satır kart** (§7e) | **~36×** sorgu başına |
| **S3** | **SÜS** | **2706 ★**, 1008 ⛔/⚠, **13.277 `**`** = **36.8 KB = %6 = ~9.4K token**; en kötü satırda **25 yıldız** | kayıt başına **tek ★ kademesi**; `**` yalnızca **nicel çekirdek** | ~7K token |
| **S4** | **GÖZLEM DOSYALARI** | 22 dosya / **~44K token** — ve hepsi **D8/E1** (iddia desteklemez) | kanıt ağırlığıyla orantılı: **≤1 sayfa** | ~20K token |
| **S5** | **ARAMA** | bu oturumda ~12 arama; **MC4R Kd'si için 2 arama, ikisi de boş** | §7d kuralı | değişken, **en büyük tek kalem** |
| **S6** | **ARAÇ ÇIKTISI** | tablo/liste süslemesi | *"sonraki eylemi belirleyen minimum"* | — |

⚠ **S1 ve S2 GERİYE DÖNÜK UYGULANMAZ** (Kural 7). **Tek istisna:** tam metni **başka bir
dosyada kanıtlanabilir biçimde duran** kayıtlar — kısaltılır, bağlantı bırakılır.
*(Ör. iddia 600-608'in tam metni `tur-118` ve `DUZELTME-2026-10-09`'da mevcut.)*

---

### 7d. 📏 TUR BAŞINA BÜTÇE

| Kalem | Kural |
|---|---|
| **K0 okuma** | **oturumda BİR KEZ** (~5.6K token). **Yeniden okunmaz.** |
| **K1 okuma** | ⛔ **asla bütün okunmaz** — yalnızca grep (§4). Bir dosyayı bütün okumak **gerekçe ister** |
| **Arama** | **önce `standard`**; `extended` yalnızca sonuç **ince/eski/niş** çıkarsa. Aynı turda **birden fazla arama varsa TEK mesajda** gönderilir |
| **Arama ön-koşulu** | ⛔ **Aramadan önce yaz: "bu arama hangi iddianın durumunu değiştirebilir?"** Yanıt *"hiçbiri"* ise **arama yapılmaz.** *(Kd aramam bu kuralı ihlal etti: ikinci arama birinciyle aynı soruyu sordu.)* |
| **Yazma** | iddia **≤400 krk** · tur **özet kartı ≤10 satır** · gözlem **≤1 sayfa** |
| **Tekrar** | ⛔ **Önceki turda kurulmuş bir bulgu YENİDEN ANLATILMAZ** — numarasıyla **bağlanır** (`iddia 606`) |

---

### 7e. 📇 TUR ÖZET KARTI — zorunlu biçim (her tur dosyasının EN BAŞI)

> **Amaç:** *"tur 95 ne buldu?"* sorusunun maliyetini **5400 token'dan ~150 token'a** indirmek.
> Anlatı **silinmez**, kartın **altında** kalır.

```
## KART
T<no> · <tarih> · <3-6 kelime konu>
SORU    : <tek cümle>
ÖN-KAYIT: Ö1..Ön <tek satır özet> | SONUÇ: n/m tuttu
BULGU   : <en fazla 3 madde, her biri tek satır, iddia no ile>
DURUM   : yeni iddia <no-no> · çelişki <Ç-xx> · elenen <no>
BORÇ    : <en fazla 3, tek satır>
```

⛔ **Kartta olmayacaklar:** alıntı · künye · tartışma · süs. **Hepsi altındaki anlatıda.**

---

### 7f. 🎯 KAZANILAN BÜTÇE NEYE HARCANIR — *"baskılamama"* garantisi budur

Sıkıştırmanın amacı **daha az düşünmek değil, aynı bağlamda daha çok düşünmek.** Kazanılan
bütçenin gideceği yer **önceden belirlenmiştir:**

1. **Daha fazla aleyhte geçiş** (K5) — her iddia için bir tane değil, **mekanizma + popülasyon**
   olarak iki tane
2. **Daha fazla birincil doğrulama** (K12) — ikincil derleme yerine **birincil metin**
   *(şu an açık borç: 603'ün Kd'si, 607'nin GSH kimyası, 606'nın birincil metni)*
3. **Rakip hipotezi birlikte tutmak** — Ç-28/Ç-29 gibi, **erken kapatmamak**
4. **Denetim geçişleri** — 19 turun içeriği hâlâ denetlenmedi

> ★ **Ölçüt:** bir sıkıştırma, yukarıdaki dördünden **birini bile** azaltıyorsa **yapılmaz.**
> Token tasarrufu bir **amaç değil, bir bütçe kaynağıdır.**

---

## 6. TUR SONU — YENİ KONTROL LİSTESİ (§A.2'nin yerine)

0. ⚡ **TUR ÖZET KARTI** — dosyanın **en başına**, §7e biçiminde, **≤10 satır**
   *(örnek/şablon: [tur-118](../01_SORULAR/tur-118-linoleik-asit-yakinsamasi-nac-glynac-null-ve-agrp-hiperpolarizasyon-adreslemesi.md) başı)*
1. **Tur dosyası** — anlatı, ön-kayıt, K13 kartı, borçlar *(tek ev)*
1b. 🔍 **VERİFİKASYON GEÇİŞİ (K14)** — Çifte kontrol:
    - **Groundedness:** Her yeni iddia doğrudan birincil veriye mi dayanıyor? Model senteziyse `çıkarım (K9)` veya `öngörü` ayrımı yapıldı mı?
    - **Citation doğruluğu:** Yazar, yıl, dergi ve PMID/DOI gerçek ve teyitli mi (K12)? Uydurma veya birleştirilmiş atıf var mı?
2. **İddia satırı** — **≤400 krk**, D/E + aleyhte veri + bağlantı *(tek ev)*
3. **Gözlem/model/düzeltme** — ilgiliyse, **yalnızca ilgili olana** *(tek ev)*
4. **INDEX DURUM bloğu** — **güncelle, eklemeden**
5. **`00_ARSIV/kronoloji-<YYYY-AY>.md`** — tam girdi, `<tarih>-T###` kimliğiyle
6. **Her 10 turda:** K-T5 bütçe ölçümü

⛔ **Bir bulgu birden fazla yere KOPYALANMAZ. Yalnızca bağlanır.**
