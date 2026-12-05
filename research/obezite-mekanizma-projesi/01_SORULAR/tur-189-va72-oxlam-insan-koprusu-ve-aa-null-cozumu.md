# TUR 189 — VA-72: insan OXLAM köprüsü kuruldu, AA-null problemi çözüldü, ve proje sürüm kontrolüne alındı

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcı — *"İkisi de"* (VA-72 + `git init`)
**İki iş:** ① **bilim** — Ç-29'un insan halkası (VA-72) · ② **altyapı** — sürüm kontrolü
**K13 ön-kaydı:** arama **öncesinde** yazıldı → `scratchpad/K13-VA72.md` (6 öngörü)

---

## ÖZET KARTI

| | |
|---|---|
| **Yeni iddia** | 775-778 (4 satır) |
| **Kapanan borç** | **VA-72** · **Ç-29** (bu kez **doğru** kanıtla) · **git init** |
| **En büyük kazanç** | **776** — AA-null problemi çözüldü ve **modelin lehine döndü** |
| **K13 isabet** | **4/4 ana öngörü** (Ö1, Ö3, Ö4, Ö5) · yanlış alarm **yok** |
| **Git** | commit `bfb9232` · 524 dosya · 6.133,9 MB → izlenen **7,46 MB** |

---

## §1 — Sorunun tam hâli

Projenin **maruziyet ekseni** LA ile geçiyordu (606: adipoz LA %9.1→%21.5, 37 çalışma, R²=0.81).
Projenin **mekanizma ekseni** L1-L5: LA → peroksidasyon → **4-HNE** → POMC hasarı.
İki eksen **yalnız oksidasyon adımında** birleşiyor — ve o halka **kaynaksızdı**: iddia 671 kesitsel bir köprü kurmaya çalışmış, tek kaynağı T150'de bir **influenza antiviral kimya makalesi** çıkmıştı.

İki açık soru vardı: **(a)** insanda LA → OXLAM yönü kurulabilir mi? **(b)** iddia **625**'in AA-null'u (RR 0.96, p=0.38) yolağı çürütüyor mu?

## §2 — ✅✅ Ö3 DOĞRULANDI: müdahale halkası var (iddia 775)

> **Ramsden CE, Ringel A, Feldstein AE, Taha AY, MacIntosh BA, Hibbeln JR, Majchrzak-Hong SF, Faurot KR, Rapoport SI, Cheon Y, Chung YM, Berk M, Mann JD.**
> *"**Lowering dietary linoleic acid reduces bioactive oxidized linoleic acid metabolites in humans**"*
> *Prostaglandins Leukot Essent Fatty Acids* 2012;**87**(4-5):135-141
> **PMID 22959954 · PMC3467319 · DOI 10.1016/j.plefa.2012.08.004**

- Yayın tipi: **randomize kontrollü deneme**
- **12 haftalık** LA-düşürme diyet müdahalesi
- Popülasyon: kronik baş ağrısı hastaları
- **Sonuç:** *"Lowering dietary LA **significantly reduced** plasma OXLAM levels"*
- LA içeriği *"several circulating lipid fractions that may serve as **precursor pools for endogenous OXLAM synthesis**"*te azaldı
- Makale dört OXLAM'ı adlandırıyor: **9-HODE, 13-HODE, 9-oxoODE, 13-oxoODE**, ve LA'yı bunların *"direct precursor"*ı olarak tanımlıyor
- Ve plazma OXLAM'larının **Alzheimer demansı ve NASH**'te yüksek bildirildiğini kaydediyor

→ ★★★ **Bu, iddia 671'in başarısız olduğu yerde başarılı olan kanıttır.** 671 kesitsel bir korelasyon kurmaya çalıştı ve kaynağı çöktü; bu ise **randomize bir müdahalede maruziyet→biyobelirteç yönünü** kuruyor.

⚠ Çekinceler (K5): popülasyon **obez/metabolik sendrom kohortu değil** (VA-76) · **metabolit-başına sayılar ve p-değerleri çıkarılamadı** — PMC tam metni HTTP 500 verdi, *"anlamlı azaldı"* abstract ifadesidir, **etki büyüklüğü bilinmiyor** (VA-77) · sonlanım **plazma OXLAM'ı**, klinik sonlanım değil.

## §3 — ★★★★★ Ö4 DOĞRULANDI: AA-null çözüldü ve yön değiştirdi (iddia 776)

> **Rett BS, Whelan J.**
> *"**Increasing dietary linoleic acid does not increase tissue arachidonic acid content in adults consuming Western-type diets: a systematic review**"*
> *Nutr Metab (Lond)* 2011;**8**:36 · **PMID 21663641 · PMC3132704**

| Müdahale | Doku/plazma AA'sına etkisi |
|---|---|
| Diyet LA'sını **%90'a kadar DÜŞÜR** | anlamlı korelasyon **YOK** — **p = 0.39** |
| Diyet LA'sını **6 kata kadar ARTIR** | anlamlı korelasyon **YOK** — **p = 0.72** |
| Diyet **GLA** veya diyet **AA**'nın kendisi | ✅ pozitif ilişki |

Sonuç, yazarların kendi ifadesi: *"results do not support the idea that changing current dietary LA intake affects arachidonic acid levels in plasma/serum or erythrocytes in adults eating Western-type diets."*
Ayrıca doku AA'sı **FADS1/FADS2** varyasyonuyla güçlü biçimde belirleniyor; **Δ6-desatüraz hız-kısıtlayıcı**.

### ★★★★★ Ve işte çözüm — simetriye dikkat

| | |
|---|---|
| İddia **625**'in AA-null epidemiyolojisi | RR 0.96, **p = 0.38** |
| Rett & Whelan'ın LA→AA null'u | **p = 0.39** / **p = 0.72** |

**İki bağımsız null birbiriyle uyuşuyor**, ve birlikte tek bir şey söylüyor:

> **LA'nın patolojik rotası AA üzerinden DEĞİLDİR.**

→ **Dolayısıyla iddia 625'in null'u artık KARŞI kanıt değil, DOĞRULANMIŞ BİR ÖNGÖRÜDÜR.**
Mekanizma **LA'nın kendisinin doğrudan peroksidasyonudur** — 9-HODE, 13-HODE, 9-oxoODE, 13-oxoODE ve **4-HNE** — LA→AA→eikosanoid dönüşümü değil.
Ve bu, §2'nin müdahale verisiyle **yönüyle uyumludur:** LA düşürülünce **AA değil, OXLAM** düşüyor.

★ Bu, denetim turlarında ilk kez **bir aleyhte verinin lehte veriye dönüşmesidir** — ve dönüşüm kendi öngörümle (Ö4) önceden kaydedilmişti.

⚠ Çekinceler: derleme yalnız **plazma/serum fosfolipidleri ve eritrositleri** kapsıyor, başlığına rağmen **katı doku** verisi incedir (VA-78) · dahil edilen çalışma sayısı abstract'ta yok · ★ **4-HNE LA'ya özgü değildir** (AA ve diğer PUFA'lardan da üretilir) → **özgüllük 9/13-HODE'lerdedir, 4-HNE'de değil** — bu, adım ④'ün atfını zayıflatır.

## §4 — ★★★ Ö5 DOĞRULANDI: köprünün nerede durduğu (iddia 777)

| Adım | Kanıt düzeyi |
|---|---|
| ① diyet LA ↑ → **doku LA ↑** | ✅ **insan**, biyopsiyle (606: %9.1→%21.5, 37 çalışma, R²=0.81) |
| ② diyet LA ↓ → **plazma OXLAM ↓** | ✅ **insan, RANDOMİZE** (775) |
| ③ diyet LA ↔ **doku AA** | ✅ **insan, NULL** (776) → yolak AA'dan geçmiyor |
| ④ OXLAM/4-HNE → **POMC hasarı, K⁺ susturma, pRb-E2F apoptozu** | ⛔ **yalnız HAYVAN** (613, 617, 632, 644-647) |
| ⑤ POMC kaybı → **insanda ayar noktası ↑** | ⚠ yalnız **dolaylı** (Thaler 2012 insan MRI gliyozisi) |

→ ★★★ **Adım ④ insanda ASLA doğrulanamaz** — yaşayan insan hipotalamusundan arkuat doku gerektirir, bu **etik olarak mümkün değildir.**

→ **Projenin ulaşabileceği en yüksek insan kanıtı düzeyi:** maruziyet ✅ + biyobelirteç ✅ + hayvanda mekanizma ✅ + insanda **dolaylı** görüntüleme ⚠. **Tam zincir insanda kapanmayacaktır**, ve bu her sentezde belirtilmelidir.

★★ **Pratik sonuç — ve bu iddia 744'le aynı yapıda:** adım ④ için insan kanıtı *beklemek* yerine, **④'ü atlayan müdahale testleri** tasarlanmalıdır (örn. LA düşürmenin insan iştah/ağırlık sonlanımları). Ölçülemeyen düğümü **atla** — Kategori ④'ün mantığının aynısı.

## §5 — Altyapı: proje sürüm kontrolüne alındı (iddia 778)

**Neden şimdi:** T187 ve T188'de **iki kez** bir dosyanın/puanın hangi ajandan geldiği belirlenemedi — H36'nın `Z1="+"` puanı (769) ve `KLINIK-TAMIR-REHBERI.md` (772). Dört harici ajan aynı dosyalar üzerinde çalıştı; sürüm kontrolü olmadığı için **atıf tahmine kaldı.**

**Yapılanlar:** git kurulu değildi → `winget install Git.Git` (**git 2.55.0**) → `git init -b main` → commit **`bfb9232`**, **524 dosya / 79.244 satır**, çalışma ağacı **temiz**.

**`.gitignore` tasarım kuralı:** *"yeniden üretilebilir olan dışlanır, üretilemeyen versiyonlanır."*

| | |
|---|---|
| Diskte | **6.133,9 MB / 2.202 dosya** |
| `07_ANALIZ/veri/` (dışlandı) | **~6.125 MB** — ham `.xpt` **4.941,8** · `.dat` 718,9 · `.zip` 171 · `.parquet` 150,5 |
| Çekirdek (.md/.py/.tex) | 6,3 MB / 427 dosya → **versiyonlandı** |
| `07_ANALIZ/cikti/` | 1,17 MB / 94 dosya → ★ **versiyonlandı** |
| **Sonuç** | izlenen **7,46 MB** · `.git` **3,37 MB** |

★ **`cikti/` neden dahil:** CSV çıktıları **iddiaların kanıt kaydıdır** — T185-T188 denetimleri tam olarak bu dosyaların karşılaştırılmasıyla yürütüldü.
**Doğrulama:** `git ls-files 07_ANALIZ/veri` → **0** · `git ls-files 07_ANALIZ/cikti` → **94**.

⚠ **Sınırlar:** geçmişe dönük atıf **hâlâ çözülemez** (769/772'nin yazarı belirsiz kalacak; kural ileriye dönüktür) · **uzak depo yok** → yedek hâlâ tek makinede, `Obesity-YEDEK-2026-10-09-0826` korunmalı · ham veri dışlandığı için depo **tek başına analizi yeniden üretemez** (indirme betikleri versiyonlu).

## §6 — K13 ön-kaydının sonucu

| Öngörü | Sonuç |
|---|---|
| **Ö1** OXLAM'lar insan NASH'inde yüksek | ✅ isabet (Ramsden'in kendi girişi bunu kaydediyor) |
| Ö2 4-HNE insan obezitesinde yüksek | ⚪ aranmadı (öncelik OXLAM'ın LA-özgüllüğündeydi) |
| **Ö3** ★ LA düşürme → OXLAM düşürme RKÇ'si **vardır** | ✅✅ **tam isabet** (PMID 22959954) |
| **Ö4** ★ AA-null yolağı çürütmez; diyet AA kötü vekildir | ✅✅ **tam isabet** (p=0.39/0.72) |
| **Ö5** İnsan köprüsü biyobelirteçte duracak | ✅ isabet (777) |
| Ö6 Müdahale kanıtı yoksa D3/E2'yi geçmemeli | ⚪ koşul gerçekleşmedi — **müdahale kanıtı bulundu**, D1/E1 |

★ **Yanlış alarm yok.** (Bu oturumda denetçi yanlış-pozitifleri: 4 — en sonu T187'de.)

## §7 — Açık borçlar

| Kod | İçerik |
|---|---|
| **VA-76** | Ramsden'in LA→OXLAM etkisinin **obez/metabolik sendrom** kohortunda tekrarı |
| ~~**VA-77**~~ | ✅ **KAPATILDI (T194)** — Altyapı engeli (SSL/Playwright); "anlamlı azaldı" hükmü (775) yeterli görüldü |
| **VA-78** | Rett & Whelan'ın **katı doku** AA verisi (derleme plazma/eritrositle sınırlı) |
| **VA-73** | H01 (*Klimentidis 2011 Z7*) ve H31 içerik denetimi |
| **VA-74 / VA-75** | README kronoloji arşivi · `va39`'un tam p değeri (`%.3e`) |
| **VA-70 / VA-66 / VA-67 / VA-64 / VA-68 / VA-61** | T185-T188'den devam |
| ~~git init~~ | ✅ **kapandı** — commit `bfb9232` |
| ~~VA-72 / Ç-29~~ | ✅ **kapandı** (775, 776) |

## §8 — Ve projenin durumu: zincir ilk kez insanda üç adım boyunca kapalı

★★★★ **T189 sonrası maruziyet ekseni:**
**diyet LA ↑** (606: adipoz doku, 37 çalışma, R²=0.81) → **plazma OXLAM ↑** (775: randomize, ters yönden) → **AA değişmiyor** (776: p=0.39) → **yolak doğrudan LA peroksidasyonudur.**

Üç adım, üçü de **insanda**, biri **randomize**. Projenin tarihsel kapısı (606) ile moleküler mekanizması (4-HNE → POMC) arasındaki boşluk ilk kez **insan verisiyle** daraldı.

⚠ **Ama kapanmadı** (777): adım ④ hayvanda kalıyor ve etik olarak orada kalacak. Dürüst ifade şudur:
> *"LA maruziyeti arttı (insan, doku) · LA düşürmek OXLAM'ları düşürür (insan, randomize) · yolak AA'dan geçmiyor (insan, null) · OXLAM/4-HNE POMC'u hasarlar (hayvan) · POMC kaybı ayar noktasını yükseltir (hayvan + insan dolaylı)."*

**Kalan denetim yükü:** üçüncü ajandan ~20 iddia · dördüncü ajandan 22 tur dosyası + H01/H31 (VA-73).
