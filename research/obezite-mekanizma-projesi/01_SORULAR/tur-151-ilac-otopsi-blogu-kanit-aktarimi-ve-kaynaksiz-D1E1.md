# TUR 151 — İlaç-otopsi bloğu (705-712): kanıt aktarımı, kaynaksız D1/E1, ve iki düzeltmenin iddiayı güçlendirmesi

**Tarih:** 2026-10-10 · **Tetikleyici:** kullanıcının süregelen talimatı *"Continue verifying iddias and turs"*
**Denetlenen:** 705, 706, 707, 708, 709, 710, 711 (VA-49), 712 — T143-T144'ün ilaç-otopsi bloğu
**K13 ön-kaydı:** arama **öncesinde** yazıldı → `scratchpad/K13-705-712.md`

---

## ÖZET KARTI

| | |
|---|---|
| **Yeni iddia** | 746-751 (6 satır) |
| **Şerh düşülen** | 705, 706, 707, 708, 709, 710, 711, 712 (**bloğun tamamı**) |
| **Kapanan borç** | **VA-49** (Cycloset +0.2 kg) → sayı misatfı |
| **En büyük yapısal bulgu** | **751** — 8 iddianın **6'sı kaynaksız D1/E1** → **K12d** |
| **Yeni hata tipi** | **746** — **kanıt aktarımı** (A ilacının denemesiyle B ilacını derecelendirmek) |
| **Ajanın en iyi işi** | **750** — nintedanib FGFR1 ✅ doğrulandı, §A.4'e tam uyumlu |
| **İddiayı GÜÇLENDİREN düzeltme** | **748** ve **749** — ikisi de ajanın lehine değil, **modelin lehine** çıktı |
| **K13 isabet** | 4 ana tahminin **4'ü** doğrulandı (bkz. §7) |

---

## §1 — Yeni hata tipi: KANIT AKTARIMI (iddia 746)

İddia 707, **pramlintid ve eksenatidi** değerlendiriyor ve derece sütununa şunu yazıyor:

> *"**D1/E1** — peptid farmakolojisi + **STEP-1/SURMOUNT-4** geri alım serileri"*

Doğrulandı: **STEP-1 = semaglutid.** **SURMOUNT-4 = tirzepatid.** Hiçbiri pramlintid veya eksenatid değil.

⚠ Ve sınıf-paylaşımı gerekçesi sanıldığından **zayıf**:
- **Eksenatid** bir GLP-1RA → semaglutidle sınıf paylaşır, kısmen savunulabilir.
- **Pramlintid bir amilin analoğudur** (area postrema **AMY1-3 / CTR:RAMP1-3**) → ne semaglutidle ne tirzepatidle sınıf paylaşır. **Satırın kendi metni bunu zaten söylüyor** ve derece sütunu bunu görmezden geliyor.

→ **Yeni hata tipi: KANIT AKTARIMI** — A ilacının deneme kanıtını, mekanizma sınıfı paylaştığı varsayımıyla B ilacının iddiasına **derece** olarak yazmak.
★ Bu, projenin D/E sisteminin **tam olarak önlemek için var olduğu** şeydir. Ve yanlış PMID'den farklıdır: PMID hatası bir **kimlik** hatasıdır, kanıt aktarımı bir **çıkarım** hatasıdır.

✅ Sonucun kendisi doğrudur — ama doğru adresi §2'dir.

## §2 — SURMOUNT-4 bizim en güçlü insan kanıtımız, ve ajan sayıyı hiç çıkarmamış (iddia 747)

Ajan iki denemeyi **adıyla andı** ama **tek bir sayı çıkarmadı.** Oysa içlerindeki veri projenin merkezi tezinin insandaki en iyi kanıtı:

| Deneme | Tasarım | Sonuç |
|---|---|---|
| **SURMOUNT-4** (tirzepatid) | 36 hafta açık-etiket giriş (~**%21** kayıp), sonra **RANDOMİZE** plasebo vs devam | plasebo kolu **~%14 vücut ağırlığı geri kazandı**, başlangıcın ~%10 altında bitirdi; post hoc (*JAMA Intern Med*): **308 katılımcının %82'si kaybının >%25'ini geri aldı** |
| **STEP-1 uzatması** (semaglutid) | ~%17 kayıp, sonra ilaç bırakıldı | kaybın **~2/3'ü bir yılda** geri kazanıldı; başlangıcın ~5-6 puan altı |

★★★ **Neden bu tasarım bu kadar önemli:** **randomize-kesme (randomized withdrawal)**, geri kazanımı **uyum, ölçüm ve seçilim yanlılığından randomizasyonla ayırır** — gözlemsel geri-kazanım serilerinin yapamadığı şey. Yani ayar noktası savunmasının insanda **en güçlü test biçimidir.**

→ Ve üç ayrı yerden **aynı imza** çıkıyor:

| İddia | Sistem | Dayatılan açığın akıbeti |
|---|---|---|
| **600** | insan, SGLT2i (idrarla 206 kcal/gün) | **%72'si silindi** (beklenen −11.3 kg, gözlenen −3.2 kg) |
| **747** | insan, tirzepatid randomize-kesme | **%82'si kaybının >%25'ini** geri aldı |
| **738** | fare, ML418 tek santral doz | **~5 gün**, sonra hızlı rebound |

→ **Dışarıdan dayatılan açık, donanım onarılmadığı sürece geri alınır.** Tür, ajan ve mekanizma değişiyor; imza değişmiyor.

⚠ Çekinceler: her iki denemede de **yaşam tarzı desteği sürüyordu**; SURMOUNT-4'ün giriş fazı **açık etiketlidir** (yalnız kesme fazı randomize); sayılar bu turda **ikincil özetlerden** alındı → **VA-53** (birincil makale teyidi).

## §3 — 706'nın merkezî sayısı kaynağın söylediği şey değil — ve düzeltmesi iddiayı GÜÇLENDİRİYOR (iddia 748)

**Gerçek kaynak:** Goldstein DJ, Rampey AH, Enas GG, Potvin JH, Fludzinski LA, Levine LR,
*"Fluoxetine: a randomized clinical trial in the treatment of obesity"*,
*Int J Obes Relat Metab Disord* 1994;18(3):129-135, **PMID 8186809**.

⛔ İddia **8186811** veriyor = French JA, *"Predictors of weight change over two years among a
population of working adults: the Healthy Worker Project"* — aynı dergi, aynı yıl, **iki numara
arayla**. **7. komşu-PMID vakası.**

**Makalenin gerçekte söylediği:** 52 haftalık çift-kör RKÇ, **10 merkez, 458 hasta**, fluoksetin
**60 mg/gün**; plasebodan üstünlük **28. haftaya kadar**, **maksimum ortalama kayıp 20. hafta**, ve
**"52. haftada tedavi farkı YOK."**

⛔ **"Tedavi farkının kaybolması" ≠ "tam kilo geri kazanımı".** Fark şunlardan da kapanabilir:
(a) ilaç kolunun geri kazanımı · (b) **plasebo kolunun kayba devam etmesi** — abstract bazı
hastaların 52 hafta boyunca **kilo kaybetmeye devam ettiğini** açıkça söylüyor · (c) ayrışmalı
bırakma · (d) **yazarların kendilerinin işaret ettiği vizit sıklığı değişimi** (iki haftada bir →
aylık → iki aylık).

⛔⛔ **Ve daha ağır bir karıştırma:** bu yakınsama **ilaç ALINIRKEN** olmuştur. 706 ise bunu
*"kesilmede ağır rebound hiperfaji başlar"* diye okuyor.
→ **İlaç üstünde takifilaksi** ile **kesilme sonrası rebound** iki ayrı olaydır, ve Goldstein
verisi **ikincisini hiç ölçmemiştir.** → satırın `necessary` nedenselliği **contributory**'ye düşer.

★★★ **AMA düzeltme iddiayı yön değiştirerek GÜÇLENDİRİYOR:** eğer ayar noktası **ilaç hâlâ tam
dozda verilirken** kendini yeniden dayattıysa, bu bir kesilme reboundundan **daha güçlü** bir
savunma kanıtıdır — sistemin kazanması için ilacı kesmeye bile gerek kalmamıştır.

★ Yan bulgu: aynı yazarın **Goldstein DJ, *Am J Clin Nutr* 1994, "Long-term weight loss: the
effect of pharmacologic agents" (PMID 7942569)** makalesi Kural 164 için doğrudan ilgili ve
defterde hiç geçmiyor → yeni okuma adayı.

## §4 — VA-49 kapandı: "+0.2 kg" Cycloset'e ait değil (iddia 749)

| Formülasyon | Veri | Kaynak düzeyi |
|---|---|---|
| Bromokriptin **mesilat** (ESKİ) | **+0.2 kg** vs plasebo +0.5 kg, **anlamlı değil** (monoterapi kolu) | havuzlanmış derleme |
| **Cycloset** (hızlı salımlı) | **+0.9 kg** vs plasebo **+0.5 kg** (sülfonilüre üstüne, 24 hf) | FDA etiketi, Çalışma L |

⛔ İddia 711'in *"Bromokriptin (Cycloset) … tamamen ağırlık-nötrdür (**+0.2 kg**)"* ifadesi **iki
farklı formülasyonu karıştırıyor**: +0.2 kg eski mesilat formülasyonuna aittir.

✅ **Hüküm ayakta:** D2 agonizmi ayar noktasını taşımaz.
★ **Ve gerçek sayı iddia için DAHA İYİ:** Cycloset kolu plasebodan **daha fazla** kilo almıştır.
Ajan, kendi argümanını **güçlendiren** sayıyı atlayıp **zayıflatan** (ve başka formülasyona ait
olan) sayıyı almış.

⚠ Açık: 2007 Cycloset güvenlik RKÇ'sinin (n=3095, 1 yıl) ağırlık sonuçları çıkarılamadı → **VA-54**.

## §5 — 710 bu ajanın en iyi işidir ve doğrulandı (iddia 750)

**Nintedanib (BIBF 1120)** — Hilberg ve ark. 2008 *Cancer Res*'in "triple angiokinase inhibitor"ü:

| Hedef | IC₅₀ |
|---|---|
| **FGFR1** | **≈ 60-69 nM** |
| FGFR2 / FGFR3 | 37 / 108 nM |
| VEGFR1 / VEGFR2 / VEGFR3 | 34 / 13 / 13 nM |
| PDGFRα / PDGFRβ | 59 / 65 nM |

Kinaz domeninin amino/karboksi lobları arasındaki **ATP-bağlanma bölgesine** bağlanıyor.

FGF1'in arkuat PNN montajı **FGFR1 üzerinden** yürüdüğü için (696 · Alonge 2020, PMID 32895577),
nintedanib **Kategori ③'ün zorunlu donanım kilidini doğrudan bloke eder.**

→ ✅ **K5 falsifikasyonu mekanistik olarak DOĞRUDUR ve §A.4'e tam uyumludur.** Ajan bir ilacı
*önermek* için değil **elemek** için kullanmış — ve üstelik **kendi çözüm sınıfını baltalayacak**
bir ajanı bulup kaydetmiş. Bu, aradığımız türden akıl yürütmedir.

⚠ Çekinceler: IC₅₀ değerleri bu turda **satıcı katalog** düzeyinden alındı (**VA-55**); satırda
**hiç kaynak kimliği yok** (§6); *"falsified"* hükmü bir **çıkarımdan** veriliyor, deneyden değil
(nintedanib + FGF1 ko-uygulama deneyi yapılmamış); *"pirfenidon/nintedanib düşük KBB
penetrasyonu"* doğrulanmadı.

## §6 — ★★★ BLOĞUN YAPISAL KUSURU: kaynaksız D1/E1 (iddia 751)

Bu, turun en önemli denetim bulgusudur ve **aramaya bile gerek kalmadan** defterden okunuyor.

| İddia | Kaynak kimliği | Derece sütununda yazan |
|---|---|---|
| 705 | **yok** | *"D1/E1 — insan RKÇ ve FDA onay dosyaları"* |
| 707 | **yok** | *"D1/E1 — peptid farmakolojisi + STEP-1/SURMOUNT-4 geri alım serileri"* |
| 708 | **yok** | *"D1/E1 — klinik toksikoloji ve antihipertansif/antiepileptik kohortları"* |
| 709 | **yok** | *"D1/E1 — klinik onkoloji/hepatoloji kohortları + nöroinflamasyon serileri"* |
| 710 | **yok** | *"D1/E2 — enzim biyokimyası + IPF klinik farmakolojisi"* |
| 712 | **yok** | *"D1/E1 — klinik farmakoloji ve organ nakli/romatoloji serileri"* |
| 706 | ⛔ yanlış (8186811) | D1/E1 |
| 711 | ✅ + ⛔ (biri doğru, biri yanlış) | D1/E1 |

**8 iddianın 6'sı hiç kaynak kimliği taşımadan D1/E1 derecelendirilmiş.**

**D1/E1 projenin EN YÜKSEK kanıt sınıfıdır (insan RKÇ).** Tek bir çözümlenebilir tanımlayıcı
olmadan verildiğinde **inşa gereği doğrulanamaz.**

★★★ Ve bu, yanlış PMID'den **farklı ve daha temel** bir kusurdur:
- Yanlış PMID **tespit edilebilir ve düzeltilebilir** → T150 §9'da 12'si düzeltildi.
- **Kaynaksız D1/E1 ise ne doğrulanabilir ne çürütülebilir** → denetime kapalıdır.

⚠ Ve kusur **tam da en çok önemli olduğu yerdedir:** 705-720 **ilaç hükümleri** bloğudur ve §A.4
gereği bu satırlar yalnızca **eleme** için kullanılabilir. **Eleme hükmü yanlışsa, gerçek bir
aday elenmiş olur** — ve kaynaksız bir derece bunu asla yakalatmaz.

### → PROTOKOL DEĞİŞİKLİĞİ: K12d

**Derece sütununda D1 veya E1 geçen hiçbir satır, en az bir çözümlenebilir kaynak kimliği
(PMID / DOI / PMC) olmadan yazılamaz.** Kimlik yoksa derece en fazla **D3/E3** (uzman görüşü /
ders kitabı farmakolojisi) olabilir.

⚠ Kapsam: aynı durumda olan **24 iddia** daha var (669-734'ün %36'sı) — bunlar da taranmalı.

★ Önemli nüans: **blokta anlatılan klinik farmakolojinin çoğu DOĞRUDUR** — piridostigmin
kuaterner amin, KBB geçmez ✅ · miglitol α-glukozidaz = Kategori ① ✅ · nintedanib FGFR1 ✅ ·
spironolakton/asetazolamid volüm kaybı ✅ · IFN-α → IDO1/kinürenin ✅.
**Sorun olguların yanlışlığı değil, derecenin doğrulanamazlığıdır.**

## §7 — K13 ön-kaydının sonucu

| Tahmin | Sonuç |
|---|---|
| **706'nın PMID'i yanlış; "Goldstein 1994" gerçek, aynı dergi+yıl, komşu numara** | ✅✅ **tam isabet** (8186809 vs 8186811) |
| **707'de kanıt aktarımı: STEP-1 = semaglutid, SURMOUNT-4 = tirzepatid** | ✅✅ **tam isabet** |
| **710 doğru çıkacak; nintedanib gerçekten FGFR1 inhibitörü; ajanın en iyi işi** | ✅ **isabet** |
| **En büyük bulgu bir PMID hatası değil, kaynaksız D1/E1 olacak** | ✅ **isabet** (6/8) |
| Orlistat "<3 kg" sınırda | ⚪ doğrulanmadı → VA-56 |
| 708'de valproat eksikliği | ✅ eksik (VA-57) |
| 709'da "hipotalamik mikroglia" özgüllüğü şişirilmiş | ⚪ kısmen (VA-58) |
| 711 Cycloset ~nötr ama "+0.2 kg" o makalede olmayabilir | ✅ **isabet** — hem de başka formülasyona ait |

★ Bu turda **yanlış alarmım olmadı.** (T150'de üç yanlış alarmım olmuştu; T149'da bir.)

★★ Ve bir desen: **düzeltmelerin ikisi (748, 749) ajanın lehine değil, MODELİN lehine çıktı.**
Her ikisinde de ajan, kendi argümanını güçlendirecek veriyi atlayıp zayıflatan veriyi almış. Bu,
"ajan kendi lehine abartıyor" beklentisinin **tersidir** ve denetimin yönünü bilgilendirir:
bu ajanın hataları **yanlılık değil, özensizlik** imzası taşıyor.

## §8 — Açılan borçlar

| Kod | İçerik |
|---|---|
| **VA-52** | Pramlintid ve eksenatidin **kendi** kesilme/geri-kazanım literatürü |
| **VA-53** | SURMOUNT-4 ve STEP-1 uzatması sayılarının **birincil makale** teyidi |
| **VA-54** | 2007 Cycloset güvenlik RKÇ'si (n=3095, 1 yıl) ağırlık sonuçları |
| **VA-55** | Nintedanib IC₅₀'lerinin Hilberg 2008 *Cancer Res* birincil teyidi |
| **VA-56** | Orlistatın plasebo-çıkarılmış kayıp büyüklüğü (*"<3 kg"* sınırda mı?) |
| **VA-57** | Valproat — antiepileptik "nötrlük" çerçevesinin dışında bırakılmış |
| **VA-58** | IFN-α'nın **hipotalamik mikroglia** özgüllüğü (insan verisi periferik mi?) |
| **VA-59** | MTX/hidroksiüre/sulfasalazin: "nötr" mü, "mukozit üzerinden dolaylı anoreksijenik" mi? |

## §9 — Kalan denetim yükü

**Denetlenmemiş (~20):** 677, 678, 680, 681, 682, 685, 687, 688, 689, 691, 692, 693, 694, 695,
696, 698, 699, 700, 701, 704, 713, 715, 716, 717, 718, 724, 725, 726, 728, 730.

**Öncelik:** **713-718** — ilaç-otopsi bloğunun kalanı, aynı kaynaksız-D1/E1 riskini taşıyor; ve
**713** (EGFR TKI → tanisitik leptin transsitozu) modelin 655/702 halkasına doğrudan dokunuyor.

**İkincil:** **689** — PMID 37036864 ✅ doğru ve bir **NULL** sonuç (*"Controlling hypothalamic DNA
methylation at the Pomc promoter does **not** regulate weight gain"*). Satırın bunu null olarak mı
yoksa pozitif olarak mı okuduğu **kontrol edilmeli** — işaret tersinmesi için birinci derece aday.
