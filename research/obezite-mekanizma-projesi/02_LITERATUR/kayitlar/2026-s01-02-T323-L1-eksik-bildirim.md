# ÇALIŞMA KAYDI — S01.2 T323 L1 TEK-DİZE TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metin düzeyinden alındı, abstract'tan taşınan her sayı kaynağıyla işaretlendi. Tam-metinsizlerden sayı UYDURULMADI; Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.2 turu T323 — TEK arama-dizesi taraması (L1): dietary-recall / 24-saat / intake × eksik-bildirim (underreport* / reporting bias / misreport*) × obezite / BMI
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.2, T323
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (Europe PMC `resultType=core` abstract-düzeyi + açık-erişim tam-metin URL tespiti; Fig/Tab okunmadı → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T323-L1

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama; ölçüm-hatası / raporlama yanlılığı)
- **İlgili hipotez kartı/kartları:** S01.2 şiddetli-obezite kuyruk-ayrışması, T323 K13 öngörüleri + yanlılık-tavanı hesabı (kart no bu dosyada verilmedi)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu **230** (hitCount=230, pageSize=100 → 100/230 ilk dilim çekildi) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** TEK arama-dizesi, aynen:
  - `TITLE_ABS:(dietary recall OR "24-hour" OR intake) AND TITLE_ABS:(underreport* OR "reporting bias" OR misreport*) AND TITLE_ABS:(obesity OR BMI)` + filtre `PUB_YEAR:[2000 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'u al; (2) eksik-bildirim BÜYÜKLÜĞÜNÜ (obez vs normal-farkı, % kaç / kcal fark) taşıyanları öne çıkar — bu turda yanlılık-tavanı hesabında kullanılacak; (3) SSB'ye-özgü bias kanıtını ayrıca işaretle (T323 SSB-gram sorusuna doğrudan malzeme); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=100`, `format=json`; sıralama S01.2/T323 relevans sırası (manuel rank: obez-vs-normal büyüklük + DLW-doğrulama + SSB-özgüllük + sınıf-III temsil > genel-metot > konu-dışı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz

Hücre çalışması ise (§3.4):
- [ ] Besiyeri glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrı (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| L1 tek-dize | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(dietary%20recall%20OR%20%2224-hour%22%20OR%20intake)%20AND%20TITLE_ABS:(underreport*%20OR%20%22reporting%20bias%22%20OR%20misreport*)%20AND%20TITLE_ABS:(obesity%20OR%20BMI)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core` <br> Sorgu: `TITLE_ABS:(dietary recall OR "24-hour" OR intake) AND TITLE_ABS:(underreport* OR "reporting bias" OR misreport*) AND TITLE_ABS:(obesity OR BMI)` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **230** (100/230 ilk dilim) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok (130/230 ikinci dilim ÇEKİLMEDİ — duyarlılık borcu, V6) ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig/Tab-sayısı bu taramada OKUNMADI (Europe PMC `fullTextXML` 500 verdi; core-abstract düzeyinde kalındı). Aşağıdaki bütün büyüklükler abstract-düzeyidir; Fig-doğrulama Stage-3'e borç (V6).

### V2. Aday eleme (100/230 ilk dilim → S01.2/T323-relevanlar; abstract-düzeyi, relevans sırasıyla)

| # | PMID | Yıl / dergi | Tip | S01.2/T323 hükmü (abstract-düzeyi) |
|---|---|---|---|---|
| A1 ★ | 23867782 / PMC3872257 | 2014 / Int J Obes 38(4):603-609 (Emond vd.) | DLW-doğrulamalı kesitsel (n=250, 4× web 24-saat recall; SSB-kategorili) | SSB'ye-ÖZGÜ bias kanıtı: obez/fazla-kilolu SSB-tüketici %69 vs normal %47 + gerçek-bildiricilerde OR ~4 kat → **T323 SSB-gram sorusuna doğrudan malzeme** |
| A2 ★ | 38257084 / PMC10818297 | 2024 / Nutrients 16(2):191 (Howes vd., pilot) | Pilot (n=39 BMI≥25, 3×24-saat recall vs indirekt kalorimetri) | Obez-vs-fazla-kilolu MUTLAK fark: obez −477 kcal (p=0.02) → **yanlılık-tavanı ham girdisi** |
| A3 ★ | 32859325 | 2020 / Clin Nutr ESPEN 39:251-254 (Miyazawa vd., CLEVER-DM) | DLW-doğrulamalı (n=52 T2D 60-79 yaş, 3-gün kayıt) | EI/TEE-obezite gradyanı: kadınlarda obez 0.85 vs non-obez 1.01 (p=0.045); ortalama −238±412 kcal/gün (~%10 TEE) → **cinsiyet-tabakalı tavan girdisi** |
| A4 ★ | 31564257 / PMC10200469 | 2020 / Public Health Nutr 23(6):1031-1040 (Magalhães vd., IAN-AF) | Ulusal kesitsel (Portekiz 18-84 yaş, 2×24-saat recall, Goldberg) | Popülasyon-tavanı: eksik-bildirim %28.5; dışlayınca +204 kcal/gün; yüksek-BMI'de odds↑ → **NHANES-tavanına ölçek çıpası** |
| A5 ★ | 35257435 / PMC9286371 | 2022 / Am J Hum Biol 34(7):e23743 (Waterworth vd., NDNS DLW alt-örneklem n=221) | DLW-doğrulamalı (mutlak / oran / allometrik ölçek) | FALSİFİKATÖR: mutlakta obez daha fazla eksik-bildirir (p<.001) AMA allometrikte etki SIFIR (p=0.887) → **tavan-artefakt uyarısı** |
| A6 ★ | 38348552 | 2024 / Obes Rev 25(5):e13713 (Howes vd., sistematik derleme, 15 çalışma) | Sistematik derleme (DLW-validasyon) | Sınıf-III temsil açığı: 63/1784 (%3.5) vs ABD %9.2; 6 çalışmadan 5'i eksik-bildirim → **şiddetli-kuyruk Fig-borcu (kapalı erişim)** |
| A7 | 40287632 / PMC12034172 | 2025 / BMC Med Res Methodol (yaşlı fazla-kilolu/obez, recall vs DLW) | Metot-karşılaştırma (rEI:mEE vs rEI:mEI) | Kesim-etkisi metodu; büyüklük abstract-kesik → Fig-borcu |
| A8 | 36761004 / PMC9893221 | 2023 / Exp Ther Med (Japon obez kadın n=91, EI/BMR + keton) | Retrospektif (EI/BMR<1.35 + keton≥1.0 kısıtlayıcı-ayrımı) | Kısıtlama-vs-eksik-bildirim ayrımı → Fig-borcu |
| A9 | 35684126 / PMC9183022 | 2022 / Nutrients (gebelik, n=21 fazla-kilolu/obez, yoğun-boylamsal) | Boylamsal (hata %38±26) | Gebelik-özgü; kuyruğa dolaylı → Fig-borcu |
| A10 | 27724995 / PMC10261408 | 2017 / Public Health Nutr (Hollanda n=197, DP+24hR+FFQ vs biyobelirteç) | Doğrulama (BMI tutarlı belirleyici) | Yön-kanıtı; katsayı Fig-borcu |
| A11 | 31743814 | 2020 / Nutrition (olgu-kontrol n=410, 3-gün kayıt, Goldberg) | Diyet-patern × yanlış-bildirici-dahil/hariç | 100 eksik + 1 fazla-bildirici; dahil-dışı patern farkı → Fig-borcu |
| A12 | 30602028 / PMC6351144 | 2019 / J Nutr (çocuk, obezite-riski) | Kesitsel | Kuyruk-dışı yaş → düşük öncelik, Fig-borcu |
| A13 | 28561038 | 2018 / Eur J Clin Nutr (Leech vd.) | Kesitsel (yeme-paterni × adipozite × yanlış-bildirim) | Aracılık sorusu → Fig-borcu |
| A14 | 29859056 / PMC5984749 | 2018 / BMC Pregnancy Childbirth (gebelikte eksik-bildiren obez kadın karakterizasyonu) | Kesitsel | Gebelik-alt-grup → Fig-borcu |
| A15 | 25995289 / PMC4462334 | 2015 / Am J Epidemiol (HCHS/SOL, recovery-biyobelirteç kalibrasyonu) | Kalibrasyon | Metot-arka-planı → Fig-borcu |

- **Konu-dışı gürültü (kayıt açılmadı, sayı YOK):** 100'lük dilimin önemli kısmı S01.2-dışıdır — örn. diyet-kalite/skorlama (41211015 Traqq protokolü, 40295991 krononutrisyon), pediatrik MASLD/fruktoz (40004960), SSB-vergi modellemesi (39018346), metabolom (39536968), perinatal/anemi/Uzbek-tarama/depresyon (40507206, 41780342, 40226658), görüntü-tabanlı besin-tanıma derlemesi (34946400), okul-çocuk anket-validasyonu (27049894). Bu kayıtlar Fig-borcu DIŞIDIR (konu-dışı eleme).
- **Duyarlılık tavanı:** TITLE_ABS-tek-dize klasikleri KAÇIRIR — örn. Lichtman-1992 başlığında `underreport*` yok (repo'da `1992-lichtman-ozbildirim-dlw.md` ayrı kayıtlı, bu dizeye takılmaz); Goris-2000/Biltoft-Jensen-2023 DLW-zinciri başlık/özette `obesity/BMI` tamlamesi geçmiyorsa düşer. hitCount=230 "eksik-bildirim literatürü bu kadardır" kanıtı DEĞİLDİR.

### V3. Eksik-bildirim BÜYÜKLÜKLERİ (abstract-düzeyi; yanlılık-tavanı girdileri ★)

| Aday | Sonlanım (abstract aynen) | Mutlak fark | % fark / oran | Kaynak |
|---|---|---|---|---|
| A1 Emond-2014 (SSB, n=250) | Fazla-kilolu/obez SSB-tüketici %69 vs normal %47 (P<0.001); diğer içecekler farksız; Beyaz %48 vs Afrikalı-Amerikalı %68 SSB-tüketici (P=0.002) | tüketici-oran farkı **22 puan** | SSB≤medyan vs hiç: OR **2.1** (%95 GA 1.0-4.3, P=0.046); SSB>medyan: OR **2.6** (1.2-6.0, P=0.018); gerçek-bildiricilerde (n=108, öz-bildirim TEE'nin %25'i içinde) **~4 kat** | Abstract (Results) |
| A2 Howes-pilot-2024 (n=39) | Obez eksik-bildirir −477 kcal (p=0.02); fazla-kilolu +144 kcal fazla-bildirir (ns, p=0.18); damga-yapıları doğruluğu ÖNGÖRMEDİ | obez **−477 kcal/gün**; fazla-kilolu +144 ns | % YOK (TEE-paydası abstractta yok → Fig-borcu) | Abstract (Results) |
| A3 CLEVER-DM-2020 (n=52) | EI−TEE −238±412 kcal/gün (~%10 TEE); obez/non-obez EI ve TEE farksız (Japon BMI≥25 eşiği) | **−238 kcal/gün** | kadın obez EI/TEE **0.85±0.15 vs 1.01±0.21 (p=0.045)** → fark **0.16 (~%16 puan)**; erkek 0.85 vs 0.87 ns; EI/TEE-BMI kadın R=−0.437 (P=0.033), erkek R=−0.174 ns | Abstract (Results) |
| A4 Portekiz IAN-AF-2020 | Toplam yanlış-bildirim %29.9 (eksik %28.5 + fazla %1.4); dışlayınca enerji +853.5 kJ/gün | **+853.5 kJ/gün = +204 kcal/gün** (dışlayınca) | eksik **%28.5**; protein-yetersizliği ~%5 düşer (yalnızca makul-bildiriciler) | Abstract (Results) |
| A5 Waterworth-2022 (n=221) | Mutlak: öz-bildirim EI << DLW-TEE (F₁,₂₀₅=598.81, p<.001, ηp²=0.75); obez daha fazla eksik-bildirir (F=29.01, p<.001, ηp²=0.12); aktif (PAL>1.75) ve genç (≤55) de daha fazla | mutlak fark YÖN (kcal sayısı abstractta yok → Fig-borcu) | oran-ölçek etkiyi KÜÇÜLTÜR; allometrikte kütle-etkisi **F=0.02, p=0.887, ηp²=0.00** (SIFIR) | Abstract (Results) |
| A6 Howes-derleme-2024 | 8 çalışmada 63/1784 (%3.5) sınıf-III vs ABD %9.2; geçerlik-verisi olan 6 çalışmanın 5'i eksik-bildirim | sayı YOK (kapalı erişim) | temsil oranı **%3.5 vs %9.2** (geçerlik-büyüklüğü YOK) | Abstract |

- **Dağılım ölçüsü:** bu tabloda Fig/Tab-dağılım YOK (abstract-düzeyi; kural gereği boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** A2'de TEE-paydası yok; A5'te mutlak kcal yok; A1'de SSB-kcal eşikleri (>99 kcal/gün üst-kategori) metin-düzeyi — Fig-borcu
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli — (A1'de SSB-kategori gradyanı OR 2.1→2.6→~4 var ama doz-eğrisi değil, kategori-OR)
- **Zaman seyri:** tek-nokta kesitler (A9 hariç: gebelikte hata artar — bu turda kullanılmadı)
- **Etki büyüklüğü (standardize):** A5 ηp²=0.12 (obezite) / 0.75 (genel eksik-bildirim); A3 R=−0.437 (kadın) — geri kalanında hesaplanmadı
- **Dropout / kayıp veri:** — (Fig-borcu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A1–A6'nın Fig/Tab sayıları YOK (V6'ya borç).

### V4. Metin-düzeyi kritik sayılar (tavan-arka-planı; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

| Aday | Sonlanım (abstract aynen) | Hüküm |
|---|---|---|
| A10 Trijsburg-2017 (n=197) | Yüksek-BMI; enerji + protein + K eksik-bildirimiyle ilişkili (DP + 24hR + FFQ, biyobelirteç-karşılıklı) | Yön-kanıtı (katsayı Fig-borcu) |
| A8 Etm-2023 (n=91 Japon obez kadın) | EI/BMR<1.35 + keton<1.0 = eksik-bildirici; EI/BMR<1.35 + keton≥1.0 = enerji-kısıtlayıcı | Kısıtlama-ayrımı tavan-düzeltmesine malzeme (kesim Fig-borcu) |
| A11 Nutrition-2020 (n=410) | 100 eksik + 1 fazla-bildirici; dışlama enerji/lif/boş-kalori/kolesterol/sodyum/magnezyum/folat/C/PP/A + irmik/sebze/kahve/su farklarını DEĞİŞTİRDİ | Dışlama-duyarlılığı (yön, sayı Fig-borcu) |
| Tarihsel çıpa (repo, bu dizeden DEĞİL) | Lichtman-1992: öz-bildirim alım **%47 düşük** + aktivite %51 yüksek (`1992-lichtman-ozbildirim-dlw.md`, D4/E3 tavanı) | Tavan-çıpası; bu turda YENİDEN çıkarılmadı |

### V5. KARŞILAŞTIRMA işareti (yanlılık-tavanı sorusu) ★

- ★ **A1 SSB-yönü (metin-düzeyi):** eksik-bildirim SSB-obezite ilişkisini KÖRELTİR (tüm-örneklem OR 2.1–2.6 → gerçek-bildiricilerde ~4 kat). T323 yorumu: NHANES DR1DR2'de şiddetli-kuyruk daha fazla SSB-gram gösterirse, bu fark raporlama-yanlılığıyla SİLİNEMEZ — aksine gerçek fark raporlanandan BÜYÜK olabilir. Tersine (kuyruk daha AZ SSB gösterirse) bias-tavanı o gözleme EL KOYAR.
- ★ **A2+A3 mutlak-tavan (metin-düzeyi):** obez eksik-bildirimi ~238–477 kcal/gün bandında; kadınlarda EI/TEE 0.16 puan açılır (~%16). Tavan-örnek: kuyruk-vs-normal toplam-kcal farkı bu bandın ALTINDA kalırsa alım-hipotezi bu turda KORUNAMAZ (ön-kayıtlı yorum kuralına bağla).
- ★ **A5 falsifikatör (metin-düzeyi):** allometrik ölçekte obezite-etkisi SIFIRLANIR (p=0.887). Tavan-uyarısı: mutlak-kcal tavanı enerji-ihtiyacı artefaktı taşıyabilir; T323 analizinde mutlak + enerji-düzeltmeli (yoğunluk/%E + kalıntı) İKİ tavan birlikte koşulmalı.
- ★ **A6 temsil-açığı (metin-düzeyi):** DLW-geçerlik literatüründe sınıf-III %3.5 vs popülasyon %9.2 → şiddetli-kuyruğa ÖZGÜ bias-büyüklüğü bu dilimde YOK; BMI-sürekli gradyanından kuyruğa DIŞ-DEĞERLEME yapılamaz (Fig-borcu).
- ★ **A4 popülasyon-ölçeği (metin-düzeyi):** %28.5 eksik-bildirim + dışlayınca +204 kcal/gün → NHANES-benzeri 24-saat recall verisinde beklenen kayma mertebesi.

### V6. Fig-borcu (tam-metinsizler — sayı YOK, hüküm TASLAK)

- A1 (PMID 23867782 / PMC3872257, AÇIK erişim): SSB-kcal kategori-eşikleri (>99 kcal/gün üst-kategori gram-karşılığı), gerçek-bildirici-alt-örneklem (n=108) 2×2 tablosu + Fig'ler, ırk-tabakalı EI/TEE → Stage-3'e borç (bu dosyaya Fig-sayısı YAZILMADI).
- A2 (PMID 38257084 / PMC10818297, AÇIK): TEE-paydası + % eksik-bildirim + BMI-tabakalı Fig (obez −477 kcal'in yüzdesi) → borç.
- A3 (PMID 32859325, KAPALI): cinsiyet×obezite EI/TEE Fig/Tab'ı (0.85/1.01 SD'leri, R=−0.437 saçılımı) + Japon BMI≥25 eşiğinin ABD-sınıf-III'e taşınabilirliği → kütüphane borcu.
- A4 (PMID 31564257 / PMC10200469, AÇIK): Goldberg-kesim Fig'i + BMI-katmanlı eksik-bildirici-oranları + makro/mikro-kayma Tablosu → borç.
- A5 (PMID 35257435 / PMC9286371, AÇIK): mutlak-kcal farkı Tablosu + oran/allometrik Fig'leri (ηp²=0.12'nin kcal-karşılığı) → borç.
- A6 (PMID 38348552, KAPALI): 6 çalışmanın sınıf-III geçerlik-büyüklükleri (5 eksik-bildirim çalışmasının %/kcal değerleri) → kütüphane borcu.
- A7–A15: tüm Fig/Tab detayları → borç.
- Dilim-borcu: 130/230 ikinci dilim ÇEKİLMEDİ (2026-11-04 ilk-dilim taraması; yokluk kanıtı değil).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V1) TEK dize 230 vuruş verir; 100/230 ilk dilim çekildi (2026-11-04). S01.2/T323-relevan çekirdek A1–A6'dır.
  - (V3) Abstract-düzeyinde büyüklük bandı: obez eksik-bildirimi mutlak ~238–477 kcal/gün (A2+A3); kadınlarda EI/TEE açığı 0.16 puan (~%16) (A3); popülasyon eksik-bildirim %28.5 ve dışlayınca +204 kcal/gün (A4).
  - (V3) SSB'ye-özgü yön (A1): fazla-kilolu/obezde SSB-tüketici oranı 22 puan yüksek (%69 vs %47); raporlanan OR 2.1–2.6 iken gerçek-bildiricilerde ~4 kat → bias SSB-obezite ilişkisini KÖRELTİR, şişirmez.
  - (V3) Falsifikatör (A5): allometrik ölçekte obezite-etkisi sıfırlanır (p=0.887) → mutlak-kcal tavanı tek başına KULLANILAMAZ.
  - (V3) Temsil-açığı (A6): sınıf-III DLW-geçerlik literatüründe %3.5 vs %9.2 → kuyruğa-özgü bias-büyüklüğü YOK.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=230 "eksik-bildirim literatürü 230 çalışmadır" DEMEK DEĞİLDİR (çoğu konu-dışı; V2 eleme tablosu).
  - A1'in ~4-kat OR'ı NHANES-DR1DR2 SSB-gram farkının BÜYÜKLÜĞÜ DEĞİLDİR (farklı-örneklem OR-kanıtı; gram-tavanı T323 analizinde hesaplanır).
  - A2'nin −477 kcal'i sınıf-III kuyruk-tavanı DEĞİLDİR (n=39 pilot, TEE-paydası yok, sınıf-III ayrımı yok).
  - A5'in allometrik-sıfırı "obezler eksik-bildirmez" DEMEK DEĞİLDİR (mutlakta p<.001 fark var; ölçek-seçimi sorusu).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. A1–A5'in tamamı GÖZLEMSEL doğrulama/kesitsel çalışmadır (müdahale yok).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** ABD/Japon/Portekiz/İngiliz yetişkin örneklemlerde ÖLÇÜLMÜŞ DLW/biyobelirteç-karşılıklı veri (dış geçerlik yetişkin için orta-güçlü); NHANES-DR1DR2 24-saat recall'a transferde metot-benzerliği VAR (A1/A4 24-saat recall) ama sınıf-III-kuyruk temsil-açığı (A6) mesafeyi BÜYÜTÜR.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - A1 (Emond 2014, Conclusions): "SSB-alımının eksik-bildirilmesi, SSB-alımı ile fazla-kilolu/obez-olma riski arasındaki gerçek ilişkileri ZAYIFLATIYOR olabilir."
  - A2 (Howes 2024, Conclusions): "Obeziteli kişiler [bu pilotta] eksik-bildirdi; damga-yapıları doğruluğu öngörmedi; daha büyük ve çeşitli örneklemde DLW ile nicelleştirilmeli."
  - A3 (Miyazawa 2020, Conclusions): "3-günlük DR ile hesaplanan EI, diyabetli non-obez kadınlar DIŞINDA alışılmış alımı (DLW-TEE'ye eşit varsayılan) DÜŞÜK tahmin ediyor olabilir."
  - A4 (Magalhães 2020, Conclusions): "Yanlış-bildiricileri dışlamanın ham enerji/besin tahminlerine etkisi KÜÇÜK, yetersizlik-prevalansına etkisi ORTA."
  - A5 (Waterworth 2022, Conclusion): "Ağırlığı-stabil yetişkinlerde obezler, obez-olmayanlardan DAHA FAZLA eksik-bildirmez [allometrik-ölçekte]. Bu sonuçlar obezitenin daha-fazla eksik-bildirimle ilişkili olduğunu gösteren önceki araştırmalarla ÇELİŞİR."
  - A6 (Howes 2024 derleme): "Sınıf-III obeziteli katılımcılar diyet-geçerlik çalışmalarında AZ temsil ediliyor; ağırlık-durumunun rapor-doğruluğundaki rolünü gelecek araştırmalar incelemeli."
- **Veriyle uyumlu mu:** A1–A5 için kısmen-uyumlu (abstract-sayıları iddia yönüyle aynı yönde; bağımsız Fig-doğrulama YOK) · **Fark nerede:** Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ; A5'in allometrik-sıfırı A2/A3 mutlak-farklarıyla GERİLİMLİDİR (ölçek-seçimi Stage-3'te çözülecek).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; Europe PMC jeton-eşleşmesi konu-dışı üretir, klasik DLW-kayıtları (Lichtman-1992 gibi başlığında `underreport*` geçmeyenler) KAÇAR (duyarlılık tavanı; repo-kaydı ayrı durur).
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04), TEK dilim (100/230); tekrar-taranabilirlik için tam sorgu V1'de aynen korundu.
  - Bu dosya abstract/core-düzeyindedir: Europe PMC `fullTextXML` 500 verdi; açık-erişim makalelerin Fig/Tab'ları OKUNMADI (A1/A2/A4/A5 PMC-açık ama Fig-borcu sürer).
  - Japon BMI≥25 obezite-eşiği (A3) ile ABD sınıf-III (BMI≥40) kuyruğu BİRBİRİNE EŞİT DEĞİLDİR (eşik-uyumsuzluğu tavan-taşımayı sınırlar).
  - NCHS/NHANES-benzeri ağırlıklı-tasarım ile NDNS/IAN-AF tasarımları karıştırılamaz (örneklem-ağırlığı Fig-borcu).
- **İstatistik sorunları:** A2 n=39 pilot (güçsüz, p=0.02 tekil); A5'te çoklu-karşılaştırma + PAL/yaş karıştırıcıları (obezite-etkisi ηp²=0.12, genel-eksik-bildirim ηp²=0.75 yanında küçük); A1'de %25-içi "gerçek-bildirici" kesimi keyfîdir (duyarlılık Fig-borcu).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A1 NIH R01-CA105048 + T32-GM084896; A3 Japan-AMED + enzimoloji-vakfı; A5/A2 kurumsal (Essex / Virginia-Tech); A4 IAN-AF-konsorsiyumu kamu fonu — çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **kısmen** (DLW-eksik-bildirim yönü A1–A4–A6'da AYNI yönde; AMA A5 allometrik-sıfırı yön-birliğini BOZAR; SSB-özgüllüğü tek-kaynaklıdır) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, T323 yanlılık-tavanı): A1 PMC3872257 SSB-kategori Tablosu + gerçek-bildirici (n=108) 2×2'si (OR ~4'ün CI/p'si + >99 kcal/gün gram-karşılığı); A3 CLEVER-DM EI/TEE Fig/Tab'ı (kadın 0.85/1.01 SD'leri); A2 PMC10818297 TEE-paydası + % eksik-bildirim Fig'i.
  - Öncelik-2 (falsifikatör çözümü): A5 PMC9286371 mutlak-kcal Tablosu + oran/allometrik Fig'leri (mutlak + yoğunluk/%E + kalıntı ÜÇ tavanın birlikte koşulması için).
  - Öncelik-3 (popülasyon-ölçeği + temsil-açığı): A4 PMC10200469 Goldberg-kesim Fig'i + BMI-katmanlı oranlar; A6 kapalı-derleme 6 çalışmanın sınıf-III büyüklükleri (kütüphane borcu).
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) sınıf-III (BMI≥40) kuyruğa-özgü 24-saat-recall eksik-bildirim BÜYÜKLÜĞÜ (%/kcal, obez-vs-normal farkı) bu TEK-dize ilk-diliminde abstract-düzeyinde BULUNAMADI — A2/A3 mutlak-bandı BMI-sürekli gradyanından ödünç tavandır; ikinci-dilim (130/230) + Fig-doğrulama Stage-3'e devredildi.

(End of file — T323-L1, 2026-11-04, hitCount=230, 100/230 ilk dilim)
