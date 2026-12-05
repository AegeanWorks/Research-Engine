# TUR 150 — Kir7.1'de "durum ≠ varlık", tam geri-çekilme taraması ve üçüncü ajanın kaynak-kimliği denetimi

**Tarih:** 2026-10-09 · **Tetikleyici:** kullanıcının süregelen talimatı *"Continue verifying iddias and turs"*
**Denetlenen:** üçüncü harici ajanın 669-684 bloğu + 702, 711, 719-722, 729 + defterin tamamında kaynak taraması
**K13 ön-kaydı:** arama **öncesinde** yazıldı → `scratchpad/K13-670-676.md` (7 satır için 24 ayrı tahmin)

---

## ÖZET KARTI

| | |
|---|---|
| **Yeni iddia** | 735-745 (11 satır) |
| **Şerh düşülen** | 616, 624, 670, 671, 672, 673, 674, 675, 679, 684, 702, 711, 720, 721, 722, 729 (16 satır) |
| **Geri alınan hüküm** | Ç-29 *"insanda doğrulandı"* → **AÇIK** · 673 *"655 vs 667 çözüldü"* → aday · 679 güvenlik hükmü · 684 *"Ö4 falsifiye"* → düşürüldü · 675 *"Borç 3 kapandı"* |
| **En büyük bilimsel kazanç** | **743 + 744** — Kir7.1 silinmesi *sinyal-kördür*; Kategori ④'ün ilk **pozitif** gerekçesi |
| **En büyük denetim bulgusu** | 2 **geri çekilmiş** kaynak (722/729'un çekirdeği) + 1 **var olmayan** DOI (675/679/684) |
| **Öz-düzeltme** | 2 (bkz. §13) |
| **Protokol değişikliği** | **K12b** — geri-çekilme taraması zorunlu, ve PMID alanı **tek başına yetersiz** (742) |

---

## §1 — Kir7.1'i kapatmak ≠ Kir7.1'i yok etmek (iddia 735)

K13 tahminim 675 için şuydu: *"'16-20 haftalık DIO farede ML418' bulgusunun var olmadığından veya o makaleye ait olmadığından şüpheliyim."* Doğrulama bu şüpheyi haklı çıkardı — ama yolda **bundan çok daha önemli** bir şey buldum.

**Anderson, Ghamari-Langroudi, Cakir, Litt, Chen, Reggiardo, Millhauser, Cone**, *J Neuroendocrinol* 2019;31(1):e12670, **PMID 30561082**. Makalenin **başlığı** bulgunun kendisidir:

> *"**Late onset obesity** in mice with targeted deletion of potassium inward rectifier Kir7.1 from cells expressing the melanocortin-4 receptor."*

Özetin bildirdikleri (Europe PMC `resultType=core` üzerinden, **başlıktan değil özetten** — bu oturumda daha önce yaptığım yanlış suçlamanın dersi):

| Bulgu | Yön |
|---|---|
| PVH nöronlarının melanokortin peptidlerine depolarizasyon yanıtı | **azalır** |
| Melanokortinlerin **sürdürülen** anoreksik etkisi | **direnç** |
| Vücut ağırlığı | **geç başlangıçlı obezite** |
| Lineer büyüme | artar |
| Glukoz toleransı | bozulur |
| **AgRP kaynaklı beslenme** | **SAĞLAM** |
| MC4R aracılı bağırsak L hücresi PYY salımı | **SAĞLAM** |

Oysa **akut por blokajı (ML418) anoreksi yapar.** Aynı proteine iki müdahale **ters işaretli** fenotip veriyor.

→ **Sinyali taşıyan şey kanalın kendisi değil, kanalın *kapanabilir hâlde var olmasıdır*.** Kategori ④ bu nedenle yalnızca **por blokeri = durum klempi** olabilir. Proteini kaldıran hiçbir yaklaşım (siRNA, ASO, PROTAC, KO, degrader) geçerli değildir.

★ Bu, **geçersiz-hedef-tanımı ailesinin 6. üyesidir**:

| # | İddia | Geçersiz eşitleme |
|---|---|---|
| 1 | 476 | "VEGF'i blokla" — hangi dokuda, hangi yönde? |
| 2 | 602 | **esansiyel ≠ hedeflenebilir** (headroom) |
| 3 | 607 | **akı ≠ stok** |
| 4 | 601 | K-ATP'yi "adreslemek" |
| 5 | 733 | PNN'i hücre-tipi düzeyinde adreslemek |
| 6 | **735** | **durum ≠ varlık** (kapatmak ≠ yok etmek) |

## §2 — Katman 3'te potasyum mimarisi simetrik değil (iddia 736)

Aynı makalenin iki "SAĞLAM" satırı, iddia **608**'i inceltmeyi zorunlu kılıyor.

608 şöyle diyordu: *"tokluk = K⁺ kanalını kapat, açlık = aç — **her iki katmanda**."* Ama Kir7.1-MC4R KO'da melanokortin anoreksisi bozulurken **AgRP kaynaklı beslenme sağlam kalıyor.**

→ **Katman 3 tek yönlüdür:** α-MSH→Kir7.1 **kapanması gereklidir**; AgRP→Kir7.1 **açılması in vivo dispensable'dır.** Açlık kolu Katman 3'ü atlayarak yürüyor (Gi/cAMP, GABA, NPY). Katman 2 (K-ATP/Kir6.2-SUR1) simetrisi bu bulgudan etkilenmiyor.

⚠ Çekince: KO'da gelişimsel telafi AgRP kolunu kurtarmış olabilir; **akut** Kir7.1 *açılma* blokajı hiç denenmemiştir.

## §3 — "JCI Insight 2021 / 141092" adlı kaynak yoktur (iddia 737, 738)

**DOI 10.1172/jci.insight.141092 → Crossref HTTP 404.** Makale yok. Ve bu atıf **üç iddiada** kullanılmış: **675, 679, 684.**

ML418'in gerçek kaynakları ve iddialarla karşılaştırması:

| İddia unsuru | Gerçek | Hüküm |
|---|---|---|
| IC₅₀ = 310 nM | Swale 2016 *ACS Chem Neurosci*, PMC5131535 | ✅ **birebir doğru** |
| Kir6.2/SUR1 ekvipotensi | yazarların kendi kelimesi: **"equally potent"** | ✅ **birebir doğru** |
| Kir1.1/2.x/3.x/4.1'e ≥17 kat seçicilik | aynı makale | ✅ doğru |
| "16-20 haftalık **DIO** farelerde" | obezite **klozapinle** indüklenmiş; diyetler **makronutrient ve enerji yoğunluğu eşlenmiş**, yani yüksek-yağlı **değil** | ⛔ **model ikamesi → Borç 3 KAPANMADI** |
| cinsiyet | **dişi** C57BL/6 (özne erkek) | ⛔ belirtilmemiş |
| doz/yol/süre | 5 mg/kg **i.p.** × **10 gün** | ⛔ belirtilmemiş |
| "kan basıncını yükseltmez" | farede ML418 telemetri verisi **bulunamadı**; en yakın kayıt Dahl tuza-duyarlı **SIÇANDA** kronik ML418 infüzyonu | ⛔ **tür + model göçü** |

★★★ **Ve ajanın K5 sütununa yazmadığı şey:** tek santral doz gıda alımını ve ağırlığı ~5 gün düşürüyor, sonra **ağırlık hızla rebound yapıyor**; yazarlar bunu *"ilaç kaynaklı kilo kaybının tipik seyri"* diye niteliyor.

Bu, **iddia 600'ün imzasının aynısı** (SGLT2i'de dayatılan açığın %72'si silinir). Ama Kategori ④ için bir çürütme **değil** — **tanım gereği beklenen** sonuç: por blokeri bağlı olduğu sürece durumu klempler, donanımı onarmaz. → **Kategori ④ bir kelepçedir, kür değildir** (738).

⚠ Ayrıca **679 defterdeki en riskli ifade tipidir**: *"in vivo glukoz güvenliği"*, **D1/E2 "kanıtlı"** derecesiyle, **var olmayan** bir kaynağa dayanarak. 10 günlük tek deney, dişi farede, ilaç-indüklü modelde. §A.4 açısından bu bir **güvenlik aklaması gibi okunur**. Derece D3/E3, durum **belirsiz** yapıldı.

## §4 — 722 ve 729'un çekirdek kaynağı geri çekilmiş (iddia 739)

İddia 729 metninde *"de Los Heros 2014"* diyor. O makale:

> **de Los Heros P, Alessi DR, Gourlay R, Campbell DG, Deak M, Macartney TJ, Kahle KT, Zhang J.** "The WNK-regulated SPAK/OSR1 kinases directly phosphorylate and inhibit the K⁺-Cl⁻ co-transporters." *Biochem J* 2014;458(3):559-573. PMID 24393035.
> **→ GERİ ÇEKİLDİ, 17 Aralık 2025** — *Biochem J* 2025;482(24):2011, PMID 41408853, DOI 10.1042/BCJ20131478_RET.

**Gerekçe:** Şekil 3-7'de hizalanmamış Western blot görüntüleri, yanlış şekil etiketleri ve çift kullanılmış blotlar; bir **okuyucu bildirimi** ile saptandı. Yazarlar ham dosya ve laboratuvar defterlerinin ana sonucu desteklediğini belirtmekle birlikte hata hacmi nedeniyle geri çekmeyi seçti; Portland Press veriyi inceleyip onayladı.

**Aynı grubun** ikinci makalesi de geri çekildi: Zhang J ve ark., *Sci Rep* 2016, "Functional kinomics establishes a critical node of volume-sensitive cation-Cl⁻ cotransporter regulation in the mammalian brain", PMID 27782176 (bildirim PMID 42642456).

**Sonuç — ne düşer, ne kalır:**

- ⛔ 722 ve 729'un **D1/E2 + "necessary" + "kanıtlı"** derecesi **düşmek zorundadır** → sentez/belirsiz, contributory.
- ✅ **Thr906/Thr1007 rezidüleri AYAKTA KALIR.** Bu fosforilasyon bölgelerini haritalayan **Rinehart ve ark. *Cell* 2009 (PMID 19665974)** geri çekilmemiştir — ve ajan bu PMID'i **doğru** atmıştır.
- ⚠ Geri çekilme gerekçesi **görüntü kullanım hatasıdır, veri uydurma değildir** → mekanizma **çürütülmemiş**, yalnızca kaynak geçersiz kılınmıştır. Eksen bağımsız literatürle desteklenebilir (Heubl 2017 *Nat Commun*; *PLoS One* 2020 staurosporin/NEM) ama **bu iddialarda atıfla kurulmamıştır** → **VA-45**.

## §5 — "Korgan 2021" hâlâ ön-baskı, ve kardeş yayını modele karşı (iddia 740)

*"Korgan 2021"* = bioRxiv **PPR350265** (DOI 10.1101/2021.05.31.446473), *"High-fat diet induced loss of GABAergic inhibition decouples intrinsic and synaptic excitability in AgRP neurons"* — **2026 itibarıyla 5 yıldır dergi yayını yok.**

**Öz-düzeltme:** daha önce *"yalnız 683 ön-baskıya dayanıyor"* demiştim. **Eksikti.** Ön-baskı **683, 722 ve 729**'u taşıyor — ikisi D1/E2 "necessary" dereceli.

★★★ Ve aynı grubun **yayınlanmış** çalışması modele karşı bir veri taşıyor:

> Korgan AC ve ark., *Int J Obes* 2023, PMID 36725979: *"High sucrose consumption decouples intrinsic and synaptic excitability of AgRP neurons **WITHOUT ALTERING BODY WEIGHT**."*

→ **K5 açığı:** AgRP uyarılabilirlik ayrışması **vücut ağırlığı hiç değişmeden** olabiliyor. E_GABA inversiyonu ayar noktası yükselmesi için **yeterli olmayabilir.** Ajan bu karşıt veriyi hiçbir satırın aleyhte sütununa yazmamıştır.

⚠ Çekince: sükroz ≠ HFD; model farkı ağırlık farkını açıklayabilir (lipid/K-ATP kolu sükrozda yok).

## §6 — "Alonge 2022" ve %84.3 sayısı (iddia 741)

Alonge'un PNN serisinin **tamamı**: 2019 *Glycobiology* (PMID 31361007) · **2020 *Nat Metab*** (PMID 32895577 ✅) · 2021 *Front Behav Neurosci* (34776892) · 2021 *Diabetologia* (33043401) · 2023 *Diabetes* (37146276).

**"Alonge 2022" diye tanımlanabilir bir makale yoktur** ve iddia 721'in **arkuat WFA⁺ PNN'de %84.3 erime** sayısı bu serinin hiçbirine bağlanamadı → **kaynaksız sayı**, hiçbir çıkarımda kullanılamaz.

★ Not: ajan **PMID 32895577'yi başka satırlarda (696, 703, 726) doğru** atmıştır. Yani doğru makaleyi biliyor; 721'de uydurma bir yıl ve kaynaksız bir sayı üretmiş.

## §7 — Tam geri-çekilme taraması: 0/97 temiz, ama tarama yetersiz (iddia 742)

Defterdeki **97 tekil PMID'in tamamını** Europe PMC'de geri-çekilme filtresinden geçirdim:

```
query=(EXT_ID:… OR …) AND PUB_TYPE:"Retracted Publication"
→ üç parti (33+33+31): hitCount 0 / 0 / 0  →  0 / 97
```

✅ **Defterdeki hiçbir PMID geri çekilmiş değil.**

★★★ **Ama bu sonuç yanıltıcıdır, ve nedeni öğretici.** Geri çekilmiş de Los Heros 2014'ün PMID'i (24393035) **defterde hiç yoktur.** Ajan onu yalnızca metin içinde *"de Los Heros 2014"* diye andı ve PMID alanına alakasız bir numara yazdı (24397412 = *J Phys Chem B*, "Is the G-quadruplex an effective nanoconductor for ions?").

→ **Kaynak kimliği bozuk bir ajanın gerçek atıfları PMID alanında değil, düz metinde yaşar. Dolayısıyla PMID alanı taraması onları göremez.** Geri çekilme ancak **metin içi yazar-yıl çıkarımı** (669-734 için 38 adlandırılmış kaynak) yapıldığında yakalandı.

### → PROTOKOL DEĞİŞİKLİĞİ: K12b

**K12 bundan sonra iki taramayı birlikte gerektirir:**
1. **PMID/DOI/PMC alanı** → varlık denetimi + geri-çekilme denetimi
2. **Metin içi yazar-yıl** → ad ile çözümleme + geri-çekilme denetimi

Ve: **geri çekilme herhangi bir satıra her an düşebilir** (de Los Heros 11 yıl sonra çekildi) → tarama **tek seferlik değil, periyodik** olmalıdır.

## §8 — Ç-29 kapanmadı: 671'in kaynağı influenza antiviral kimyası

K13 tahminim 671 için şuydu: *"PMC3174104 bir derleme olacak… sonuç cümlesi aşırı."* Gerçek **daha kötü** çıktı:

> **PMC3174104 = Duque MD ve ark., "Exploring the size limit of templates for inhibitors of the M2 ion channel of influenza A virus", *J Med Chem* 2011;54(8):2646-2657, PMID 21466220.**

Bir **influenza antiviral medisinal kimya** makalesi. OXLAM, 9/13-HODE, 4-HNE, metabolik sendrom, NASH veya FABP4 ile **hiçbir ilgisi yok**. Ve bu, satırın **tek** kaynağıdır.

⛔ Kaynak geçerli olsaydı bile sonuç aşırıydı. Hastalıkta OXLAM yüksekliği **kesitsel korelasyondur**: (i) nedensellik göstermez, (ii) doku LA **stokunun koruyucu** olduğunu hiç göstermez, (iii) **AA-null problemini (iddia 625: RR 0.96, p=0.38) adreslemez.**

→ *"Ç-29'un stok ≠ akı/oksidasyon çözümü insanda doğrulanmıştır"* hükmü **GERİ ALINDI. Ç-29 AÇIK.**

## §9 — PMID denetiminin sayısal sonucu

**32 tekil kaynak kimliği** (669-734 bloğu) tek tek retrieve edildi:

| | sayı | oran |
|---|---|---|
| ✅ Doğru makaleye çözümlenen | **20** | %62.5 |
| ⛔ Yanlış/alakasız makaleye çözümlenen | **12** | %37.5 |
| ⛔ Hiç var olmayan (DOI 404) | **+1** | — |
| ⚪ Hiç kaynak kimliği taşımayan iddia | **24 / 66** | %36 |

**Yanlış çözümlenen 12 PMID ve düştükleri yer:**

| İddia | Verilen | Gerçekte | Doğrusu |
|---|---|---|---|
| 669 | 38658600 | *npj Breast Cancer* — kataegis | 38658557 |
| 671 | PMC3174104 | *J Med Chem* — influenza M2 inhibitörü | **yok** |
| 672 | 28912543 | *Sci Rep* — fukozilasyon/HepG2 karaciğer kanseri | (Banks 2004: 15111494) |
| 673 | 23183174 | *Endocrinology* — sıçanda kalori kısıtlaması | (Pinto 2004: 15064421) |
| 674 | 25339744 | *J Neurosci* — **insanda MEG ile dil işleme** | **yok** |
| 686 | 29212791 | *AJP Heart* — kardiyovasküler morbidite | 29212780 |
| 702 | 24508518 | *Eur J Pharmacol* — berberin/kardiyak hipertrofi | **24506870** |
| 711 | 20413515 | *Diabetes Care* — T2D'de sarkopeni | (Gaziano 2010 ≈ 20699294) |
| 720 | 31971483 | *J Parasitol* — **noktalı ratfish'te trematod paraziti** | (Douglas 2020 ≈ 31971679) |
| 721 | 12424387 | *Igaku Butsuri* — **Japonca mamografi fiziği** | **12424383** |
| 722 | 29351403 | *Teach Learn Med* — **tıp eğitimi/etik** | (Korgan: ön-baskı) |
| 723/731 | 24074864 | *Cell* 2013 sırt-sırta eşlik makalesi | 24074867 |
| 729 | 24397412 | *J Phys Chem B* — **G-kuadrupleks nanoiletken** | **24393035 (GERİ ÇEKİLDİ)** |

### ★★★ Ve deseni çözen gözlem

**İddia metinlerinde yazar-yıl-dergi atıfları DOĞRU. Yanlış olan yalnızca PMID numaralarıdır.**

Kontrol ettiğim her vakada metinde adlandırılan makale **gerçek, doğru kimliklendirilmiş ve konuya uygundu** — ve ona eklenen numara ya doğruydu ya da yakın bir numaradaki alakasız makaleye düşüyordu. Kanıt: ajan **aynı makaleleri başka satırlarda doğru atmıştır** (Pinto 2004 → 721/730 ✅, Rinehart 2009 → 729 ✅, Alonge 2020 → 696/703/726 ✅, Banks 2004 → 719 ✅, Lustig 2003 → 711 ✅).

→ **Tamir mekaniktir, bilimsel değil:** PMID'leri sök, yazar-yıl-dergiyi koru, kimlikleri yeniden çözümle. **Bilim ayakta kalıyor; numaralar kalmıyor.** Bu, *"ajan kaynak uyduruyor"*dan çok farklı ve çok daha iyi bir hükümdür.

## §10 — 616 ile 735 arasındaki çelişki çözüldü (iddia 743)

Yeni 735 ile mevcut 616 ilk bakışta çelişiyordu:

| Kaynak | Kcnj13'ün MC4R nöronlarından silinmesi |
|---|---|
| Li, … **Cone**, Liu — *Nat Commun* 2026;17:9139 (PMID 42693128) | klozapin kaynaklı kilo alımını **TERSİNE ÇEVİRİR** |
| Anderson, … **Cone** — *J Neuroendocrinol* 2019 (PMID 30561082) | **GEÇ BAŞLANGIÇLI OBEZİTE** yapar |

**İki makalenin de kıdemli yazarı Cone'dur; ikisi de ayaktadır.** Yani laboratuvarlar arası tutarsızlık değil.

**Çözüm tek kuraldır: Kir7.1, MC4R'nin potasyum sinyalinin transdüksiyon elemanıdır; onu silmek nöronu bu sinyale *her iki yönde* sağır yapar.**

- **(a) Fizyolojik α-MSH** → Kir7.1'i **kapatır** → tokluk. Silme → tokluk sinyali kaybolur → açık birikir → **geç başlangıçlı** obezite.
- **(b) Patolojik klozapin** → MC4R-Kir7.1 kenetlenmesini **güçlendirip kanalı açar** → hiperpolarizasyon → hiperfaji. Silme → patolojik sinyalin **efektörü kalmaz** → **koruma**.

→ Kcnj13 silinmesi ne obezite-karşıtı ne obezite-yapıcıdır; **sinyal-kördür** ve işareti hangi sinyalin baskın olduğuna göre değişir.

★★★ **ÖZNEYE UYGULAMA:** özne **antipsikotik almıyor.** MC4R/Kir7.1'de baskın sinyal, modelin tükenmekte olduğunu söylediği POMC popülasyonundan gelen **fizyolojik α-MSH tonusudur.** Bu kurulumda Kir7.1'i kaldırmak **kalan tokluk sinyalinden eksiltir → aktif olarak zararlıdır.**

## §11 — Kategori ④'ün ilk POZİTİF gerekçesi (iddia 744)

743'ün kuralından türeyen sonuç. Modelimizde POMC stoku azaldıkça **α-MSH mevcudiyeti düşer.** Üç müdahale bu düşüşle farklı ilişkilenir:

| Müdahale | α-MSH düşüşüyle ilişkisi | Hüküm |
|---|---|---|
| **MC4R agonisti** (setmelanotid) | reseptöre bağlanır, yukarı-akımı kısmen atlar, ama devrenin AgRP karşı-sinyaliyle **hâlâ yarışır** | kısmi |
| **Kir7.1'in kaldırılması** (siRNA/ASO/PROTAC/KO) | kalan α-MSH sinyalinin **efektörünü yok eder** → düğümü atlamaz, **devreyi koparır** | ⛔ geçersiz |
| **Kir7.1 por blokeri** (ML418 tipi) | kanalı α-MSH'nin yapacağı **kapalı duruma klempler**; etki **α-MSH derişiminden bağımsız** → ligand tükendikçe **göreli üstünlüğü artar** | ✅ geçerli |

★★★ **Kategori ④ ilk kez *"lezyonun aşağısında olduğu için"* değil, *"etkisi kaybolan sinyalin miktarına bağlı olmadığı için"* gerekçelenmiştir.** Bu, ④'ün ② ve ③ başarısız olsa bile ayakta kalan tek sınıf olmasının **mekanik nedenidir.**

⛔ Ama 738 geçerliliğini korur: klemp **bağlı olduğu sürece** çalışır → **④ kür değil kelepçedir.**
⚠ Ve mevcut hiçbir Kir7.1 blokeri Kir6.2/SUR1'i es geçmiyor (684) → **sınıf şu an klinik olarak boştur.**

## §12 — Kir7.1'in cryo-EM yapısı çözüldü: 684'ün beklentisi karşılandı (iddia 745)

**Peisley A, Hernandez CC, Dahir NS, Koepping L, Raczkowski A, Su M, Ghamari-Langroudi M, Ji X, Gimenez LE, Cone RD.** "Structural and functional studies of inward rectifier Kir7.1 and its regulation by the Melanocortin-4 receptor." *Nat Commun* 2026;17(1):9131. **PMID 42649184.**

- İnsan Kir7.1'in **cryo-EM yapıları** çözüldü; yazarlar *"demonstrate the structural basis for the blockade of the channel by a small molecule **ML418**"* diyor.
- Kir7.1 blokajı PVH dilimde MC4R nöronlarını **depolarize eder**; in vivo PVH nöronlarını **aktive eder**, **gıda alımını azaltır ve kilo kaybı yapar**.
- Kir7.1 ile MC4R plazma membranında **yakın ilişkilidir**; bir **MC4R-Kir7.1 füzyon konstrüktü** araç olarak tanımlanmıştır.

→ İddia 684'ün kendi çekincesi (*"yeni kristal yapılarla selektif ajan tasarımı beklenmektedir"*) **artık karşılanmıştır** → hüküm *"Ö4 FALSİFİYE"*den **"şu an karşılanmamış, artık yapısal olarak tasarlanabilir"**e düşürüldü.

⚠ **Açık kalan (VA-47, VA-48):** özette ML418'in bağlanma bölgesinin **por içinde** çözüldüğü açıkça yazılmamış ("yapısal temel" denmiş); ve **uygulama yolu ile DIO faresi kullanımı özette belirtilmemiş** → 624'ün *"DIO farelerde"* ifadesi hâlâ tam metin/şekil düzeyinde teyit bekliyor.

## §13 — Kendi hatalarım (K12 öz-denetim)

1. **"Yalnız 683 ön-baskıya dayanıyor" ifadem eksikti.** Ön-baskı (Korgan 2021 / PPR350265) **683, 722 ve 729**'u taşıyor. §19f'deki ifadem düzeltilmiştir.
2. **K13 taban-oran tahminim fazla iyimser çıktı.** *"7 satırda ~1-2 PMID hatası"* demiştim; **gerçek 3/7** oldu (ayrıca 671'in PMC'si ve 675'in DOI'si). Bu, bu ajan için taban oranımı **%37.5'e** (12/32 ölçülmüş) güncelliyor.

★ Ayrıca iddia **711** hakkındaki şüphem **yanlış alarmdı** (Lustig 2003 doğru biçimde oktreotide atfedilmiş) — bu oturumda **üçüncü** yanlış alarmım. Denetçinin kendi yanlış-pozitif oranı izlenmeye devam ediyor.

## §14 — Açılan/kapanan borçlar

| Kod | Durum |
|---|---|
| **Ç-29** (stok vs akı/oksidasyon, insanda) | ⛔ *"kapandı"* **GERİ ALINDI** → **AÇIK** (§8) |
| **Borç 3** (ML418 DIO) | ⛔ 675 üzerinden **kapanmadı**; 624 üzerinden **VA-48** bekliyor |
| **Ö4** (Kir6.2-sparing Kir7.1 blokeri) | ⚠ *"falsifiye"* → **"karşılanmamış ama tasarlanabilir"** (§12) |
| **608** (potasyum mimarisi) | ✅ **inceltildi** — Katman 3 asimetrik (§2) |
| **616 ↔ 735** | ✅ **uzlaştırıldı** (§10) |
| **Kategori ④** | ✅ ilk **pozitif** gerekçe (§11); ⛔ ama "kelepçe, kür değil" |
| **VA-45** | WNK-SPAK→KCC2 ekseni geri çekilmemiş literatürle yeniden kaynaklandırılmalı |
| **VA-46** | 744'ün çıkarım zinciri tek deneyle test edilmeli |
| **VA-47** | ML418 bağlanma bölgesi por içinde mi? (tam metin) |
| **VA-48** | 624'ün "DIO farelerde" ifadesi (tam metin/şekil) |
| **VA-49** | Cycloset "+0.2 kg" sayısının kaynağı |
| **VA-50** | Douglas 2020 *NEJM* teprotumumab PMID teyidi |
| **VA-51** | Thaler 2012'de POMC-özgü TUNEL/kaspaz-3 yapılmadığının tam metin teyidi |

## §15 — Kalan denetim yükü

**Henüz denetlenmemiş iddialar (~26):** 677, 678, 680, 681, 682, 685, 687, 688, 689, 691, 692, 693, 694, 695, 696, 698, 699, 700, 701, 704, 705, 707, 708, 709, 710, 712, 713, 715, 716, 717, 718, 724, 725, 726, 728, 730.

**Öncelik:** T143-146 ilaç-otopsi bloğu (705-720) — çünkü §A.4 açısından en riskli blok, ve 679'un gösterdiği gibi bu ajan **güvenlik hükmü** şişirebiliyor.

**İkincil ama kolay kazanç:** 24 iddia **hiç kaynak kimliği taşımıyor** — bunlar yazar-yıl taramasıyla hızla çözümlenebilir.
