# DÜZELTME 2026-10-25 — KİMLİK DENETİMİ (T229-T237 + miras alınan T123 iddiaları)

**Denetleyen:** bu oturum · **Denetlenen:** T229-T237 turlarında atıf yapılan **tüm** PMID'ler
**Yöntem:** K12/K12b otomatik — `08_ARACLAR\pmid.ps1`, Europe PMC REST, **67 tekil kimlik** tek tek sorgulandı
**Kural 7:** hiçbir metin silinmedi; yanlış kimlikler üstü çizilerek şerh düşüldü, doğrusu yanına yazıldı

---

## 0. ÖZET HÜKÜM

**67 kimlik sorgulandı · 59 doğru · 8 YANLIŞ (%12) · 0 geri çekilmiş.**

T150'de ölçülen oran %37,5'ti (iddia 762) → **oran düştü ama kusur sınıfı değişmedi.**
⚠⚠⚠ **Ve asıl bulgu şudur: 8 yanlış kimliğin 6'sı KANONİK DEFTERDE ve hepsi `kanıtlı` statüsünde.**
Yani kusur tur dosyasında kalmamış, **defterin kendisine geçmiş** — bu, iddia 774 deseninin
("kusur yalnız özet katmanında") **ilk kez ihlal edildiği** vaka: bu kez kanonik kayıt da yanlış.

| Katman | Durum |
|---|---|
| Bulgunun **yönü** ve mekanizma omurgası | denetlenmedi (bu denetim yalnız **kimlik** denetimidir) |
| **Kimlik (PMID)** | ⛔ 8 yanlış — 6'sı defterde |
| Geri çekilme | ✅ temiz (ama K12b uyarısı geçerli: metin içi yazar-yıl taranmadı) |

★ **Kusur imzası iki tip:**
① **komşu-PMID** (doğru makalenin kimliğine 2 hane uzak): 17728753 / 36280787
② **tamamen ilgisiz alan** (sıtma, maya genomu, el cerrahisi, atom tünelleme, ACL tekniği): 6 vaka

---

## 1. ⛔ KANONİK DEFTERDEKİ YANLIŞ KİMLİKLER (6 vaka, hepsi `kanıtlı`)

| İddia | Defterde yazan | Kimliğin GERÇEKTE ne olduğu | Doğrusu |
|---|---|---|---|
| **627** | `PMID 12594514` (*Nature* 2003) | Langkjaer RB, *"Yeast genome duplication was followed by asynchronous differentiation of duplicated genes"* — **maya genomiği** | ❓ belirlenemedi → VA-153 |
| **627** | `PMID 17728753` (*Nature* 2007) | Fölling S, *"Direct observation of second-order atom tunnelling"* — **kuantum fiziği** | ✅ **17728716** (Parton LE, *Nature* 2007, POMC glukoz algılaması) |
| **632** | `PMID 17728753` (*Nature* 2007) | aynı — kuantum fiziği | ✅ **17728716** (Parton 2007) |
| **889** | `PMID 10562534` | Dessens JT, *"CTRP is essential for mosquito infection by malaria ookinetes"* — **sıtma/sivrisinek** | ❓ belirlenemedi → VA-153 |
| **889** | `PMID 11440656` | Ayuso Jiménez P, *"[Secondary arterial hypertension in asymptomatic young man]"* — **İspanyolca olgu sunumu** | ❓ belirlenemedi → VA-153 |
| **889** | `PMID 15280384` | Wajih N, *"...matrix gamma-carboxyglutamic acid protein and BMP-2... fetuin"* — **vasküler düz kas** | ❓ belirlenemedi → VA-153 |
| **891** | `PMID 36280787` (*Nat Metab* 2022, "Steuernagel") | Drude NI, *"Voices of the new generation: my unconventional way to stay in academia"* — **kariyer yazısı**, araştırma makalesi değil | ✅ **36266547** (Steuernagel L, *Nat Metab* 2022, HypoMap) |

### 1a. ★★★★★ EN CİDDİ: İddia 889'un ÜÇ kimliğinin ÜÇÜ DE yanlış

İddia 889 (*"Retinoik asit agrekan ve CS-GAG matrisini ADAMTS/MMP ile yıkar"*) **D1/E2** ve
**`kanıtlı`** derecesiyle yazılmış; kanıt hücresinde *"kıkırdak/kondrosit ve fibroblast
ekstrasellüler matriks modelleri, neoepitop antikorları, zimmografi, rekombinant TIMP-3 bağlama
deneyleri"* **yazılı**. Bu yöntemlerin hiçbiri atıf verilen üç makalenin hiçbirinde yok:
sıtma ookineti, İspanyolca hipertansiyon olgusu ve fetuin/BMP-2 alımı.

→ **K12d gereği:** çözümlenebilir kimliği olmayan hiçbir satır D1/E1 yazılamaz, tavan D3/E3'tür.
Burada kimlikler **çözümleniyor ama ilgisiz makalelere** — bu, kimliksizlikten **daha kötüdür**,
çünkü `pmid.ps1`'in yalnız "bulundu/bulunamadı" bakan bir kullanımı bunu **temiz** gösterir.
★ Bu yüzden bu denetimde her kimliğin **başlığı** tek tek okundu, sayısı değil.

⚠ **Metin içi yazar-yıl künyeleri (Flannery 1999, Bluteau 2001, Kashiwagi 2004) bu denetimde
ÇÜRÜTÜLMEDİ.** K12g gereği bir *"makale yok"* hükmü tek bir türetilmiş nitelik denemesiyle
verilemez: başlık tahminiyle yapılan **bir** sorgu boş döndü, bu **yokluk kanıtı değildir.**
Künyelerin gerçek kimlikleri **VA-153**'te açık iş olarak kaydedildi.

---

## 2. ⚠ YALNIZ TUR DOSYASINDA KALAN YANLIŞ KİMLİKLER (2 vaka, deftere geçmemiş)

Her ikisi de **tur-235**'te:

| Tur-235'te yazan | Gerçekte ne | Doğrusu |
|---|---|---|
| `Yang 2012 (*Cell*, PMID 22883898)` | Yeh PC, *"Tendon ruptures: mallet, flexor digitorum profundus"* — **el cerrahisi** | ✅ **22201683** — ve yazar **Yang değil Thaler JP** (*J Clin Invest* 2012, hipotalamik hasar) |
| `Imoesi 2023 (*Front Neurosci*, PMID 36814981)` | Hopper GP, *"SAMBBA Plus Technique for Combined ACL Repair"* — **diz artroskopisi** | ✅ **37599827** (*iScience* 2023) |

### 2a. ★★★★ K12c "GERİLEME" — iki vaka, ikisi de aynı turda

K12c gerilemeyi şöyle tanımlar: *"defterde zaten doğru olan kimliği yanlışla ikame etmek."*
**T235 bunu iki kez yaptı:**

- **Imoesi 2023**, T229'da **doğru** kimlikle yazılmıştı (`37599827`, *iScience*). T235 aynı
  kaynağı **yanlış dergi + yanlış PMID** (*Front Neurosci*, 36814981) ile yeniden yazdı.
- **Thaler 2012**, defterde (iddia 632) **doğru** kimlikle duruyor (`22201683`, *JCI*). T235 aynı
  kaynağı **yanlış yazar + yanlış dergi + yanlış PMID** (Yang, *Cell*, 22883898) ile yeniden yazdı.

★ **Çıkarım:** gerileme, kimliği **hiç bilmemekten** değil, kaynağı **yeniden yazmaktan** doğuyor.
K-T7'nin ("her bulgu bir kez yazılır") **epistemik** gerekçesi budur — token tasarrufu değil:
bir künye ikinci kez elle yazıldığında bozulma olasılığı sıfır değildir. → iddia 931.

---

## 3. ✅ TEMİZ ÇIKAN TURLAR

**T231, T232, T233, T234, T236, T237** — atıf yapılan tüm kimlikler çözümlendi **ve**
başlıkları atıf bağlamıyla uyumlu. T236/T237'nin 2026 tarihli beş kimliği (41486179, 41651333,
42010688, 42878930, 42904878) **tek tek doğrulandı ve beşi de gerçek** — bunların komşu-PMID
üretimi olabileceği yönündeki ön şüphem **yanlış çıktı** (§4).

---

## 4. DENETÇİNİN KENDİ SİCİLİ (SKILL §8)

| Şüphe | Sonuç |
|---|---|
| T236/T237'nin 2026 tarihli yüksek PMID'leri (42904878 vb.) uydurma olabilir | **YANLIŞ ALARM** — beşi de gerçek, başlıkları atıf bağlamına tam uyuyor |
| Kusur, T150'deki gibi *yalnız özet katmanında* olacak (iddia 774 deseni) | **YANLIŞ** — bu kez **kanonik defter de** yanlış; desen ilk kez kırıldı |

**Bu denetimde yanlış-pozitif oranım: 1/9 şüphe ≈ %11.**
★ İkinci satır, kendi başına bir bulgudur: iddia 774'ün *"çalışma katmanı dürüsttür"* güvencesi
**koşulsuz değildir**; bir denetim turunun *"defter temizdir"* varsayımıyla başlaması yanlıştır.

---

## 5. AÇILAN BORÇ

| ID | İş |
|---|---|
| **VA-153** | İddia 889'un (Flannery 1999, Bluteau 2001, Kashiwagi 2004) ve iddia 627'nin (12594514 yerine geçecek kaynak) **gerçek kimliklerinin** belirlenmesi; bulunamazsa K12d gereği **D1/E2 → D3/E3** indirilmesi ve `kanıtlı` statüsünün düşürülmesi |
| **VA-154** | **VA-144 … VA-152**'nin `veri-aciklari.md`'ye geriye dönük işlenmesi (§6) |

⛔ **VA-153 kapanana kadar iddia 889 ve 627 kimlik-şerhli sayılır** (§1 tablosu + defter şerhleri).

---

## 6. ⚠ İKİNCİ BULGU: DOKUZ VERİ AÇIĞI KAYIT DIŞI (yapısal)

Kimlik denetimi sırasında ayrıca şu ölçüldü: **`02_LITERATUR/veri-aciklari.md` VA-143'te bitiyor.**
T229-T237 turları **VA-144 … VA-152** aralığında dokuz açık açtı (ör. VA-149 test protokolü,
VA-151 Retatrutide-cerrahi karşılaştırması, VA-152 ARSB kombinasyonu) — hepsi yalnız **tur
dosyalarında ve iddia metinlerinde** yaşıyor, kanonik açık dosyasında **hiç yok**.

A.1/3 ve INDEX §8 açığın kanonik evini bu dosya olarak tanımlar. → **kayıt dışı açık, açık
sayılmaz:** bir sonraki ajan `veri-aciklari.md`'yi okuduğunda T229 sonrası hiçbir borç görmez.
Bu, SKILL §7'nin **"Yapı: kayıt dışı çalışma"** tipidir (iddia 752'nin hafif biçimi) — bulgu
kaybı değil, **muhasebe** kaybı. → **VA-154**.
