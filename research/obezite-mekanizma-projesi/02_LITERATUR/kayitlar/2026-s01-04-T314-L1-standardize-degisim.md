# ÇALIŞMA KAYDI — S01.4 T314 L1 TEK-DİZE TARAMASI (Europe PMC, 2026-11-04)

> Kaynak şablon: `99_SABLONLAR/calisma-kaydi.md` aynen uygulandı.
> **Kural K1:** "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz ilkesi bu taramaya uygulandı: sayı Fig/Tab/metin düzeyinden alındı, abstract'tan taşınan her sayı kaynağıyla işaretlendi. Tam-metinsizlerden sayı UYDURULMADI; Fig-borcu listelendi.
> Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** S01.4 turu T314 — TEK arama-dizesi taraması (L1): yaş-standardize kilo/BMI-değişimi NHANES/popülasyon Fig-avı
- **Yazarlar / yıl / dergi:** Tarama kaydı (birincil çalışma değil); tur S01.4, T314
- **DOI / PMID:** yok (tarama kaydı; adayların DOI/PMID'leri VERİ bölümünde)
- **Tam metne erişildi mi:** kısmen (Li-2025 PMC12728068 + de Groot-2026 PMC13194262 fullTextXML Fig-başlığı düzeyinde okundu; diğer 3 aday abstract/core-düzeyi → kayıt **taslak**, iddia üretmez)
- **Supplement okundu mu:** hayır (hiçbir adayın supplementine bakılmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T314-L1

## SINIFLANDIRMA
- **D kodu:** D0 (tarama kaydı; birincil D kodu yok — GUIDELINE §3.1'e göre adaylar tek tek kodlanacak)
- **E kodu:** E-yok (bu dosya doz-maruziyet kaydı değil) · **Gerekçe:** kullanılan doz = yok (arama kaydı) ; insanda ölçülen aralık = yok ; oran = yok
- **İlgili katman(lar):** L1 (tarama)
- **İlgili hipotez kartı/kartları:** S01.4 yaş-cinsiyet ters-desen sorusu (kadın 20–29 +13.1 kg / erkek 60–74 +14.9 kg, T307-P1 Advance-347 karşılığı) + yaş-standardizasyonun hücre-gradyanına payı sorusu (ham-vs-standardize karşılaştırması; kart no bu dosyada verilmedi)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı)

## TASARIM
- **Model sistemi:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`); insan/hayvan/hücre yok (literatür taraması)
- **n:** toplam aday havuzu **1116** (hitCount=1116, pageSize=100 → ilk 100 relevance-dilimi çekildi, 1016 kayıt bu dosyada TARANMADI) ; grup başına yok ; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** tek-gün taraması (2026-11-04 damgası)
- **Maruziyet / müdahale:** TEK arama-dizesi, aynen:
  - `TITLE_ABS:(age-standardized OR age-adjusted) AND TITLE_ABS:(weight-change OR BMI-change) AND TITLE_ABS:(NHANES OR "population")` + filtre `PUB_YEAR:[2000 TO 2026]`
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (arama kaydı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** (1) hitCount'u al; (2) yaş-standardize kilo/BMI-değişimi Fig'i taşıyanları Fig-düzeyinde öne çıkar (yön + eğim + dönem); (3) ham-trendle KARŞILAŞTIRANLARI özellikle işaretle (kompozisyon-artefaktı sorusuna doğrudan yanıt); (4) tam-metinsizleri Fig-borcu listele, sayı uydurma
- **Ölçüm yöntemi:** Europe PMC `resultType=core`, `pageSize=100`, `format=json`; sıralama S01.4 relevans sırası (varsayılan relevance; manuel rank: yaş-standardize kilo/BMI-değişim Fig'i > ham-vs-standardize karşılaştırmalı Fig > yaş-standardize BMI-değişim + popülasyon-kohortu > NHANES kilo-değişim (standardizasyonsuz) > konu-dışı)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; tarama kaydı, sonlanım kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — uygulanamaz (tarama)
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — uygulanamaz
- [ ] Sükroz/nişasta eşlenmiş — uygulanamaz
- [ ] Termonötralite belirtilmiş (___ °C) — uygulanamaz
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — uygulanamaz
- [ ] Barındırma (tekli/çoklu) belirtilmiş — uygulanamaz
- [ ] Her iki cinsiyet — uygulanamaz (bu taramanın sorusu yaş-standardizasyondur; aday-Fig'lerde aranır)

Hücre çalışması ise (§3.4):
- [ ] Besiyemi glukozu ___ mM · insülin ___ nM — uygulanamaz
- [ ] Serum tipi/konsantrasyonu ___ — uygulanamaz
- [ ] O₂ gerilimi ___ % — uygulanamaz
- [ ] Yağ asidi taşıyıcı: albümin / çözücü ___ · çözücü kontrolü var mı — uygulanamaz
- [ ] Hücre hattı + pasaj no ___ — uygulanamaz
- [ ] Fonksiyonel ölçüm var (yalnızca lipid boyaması değil) — uygulanamaz

## VERİ  ⟵ *sayılar buraya; yorum yok*

### V1. Çağrı (aynen)

| Kol | Tam sorgu / endpoint | Tarih | Filtre | hitCount |
|---|---|---|---|---|
| L1 tek-dize | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(age-standardized%20OR%20age-adjusted)%20AND%20TITLE_ABS:(weight-change%20OR%20BMI-change)%20AND%20TITLE_ABS:(NHANES%20OR%20%22population%22)%20AND%20PUB_YEAR:[2000%20TO%202026]&format=json&pageSize=100&resultType=core` <br> Sorgu: `TITLE_ABS:(age-standardized OR age-adjusted) AND TITLE_ABS:(weight-change OR BMI-change) AND TITLE_ABS:(NHANES OR "population")` | 2026-11-04 | `PUB_YEAR:[2000 TO 2026]` | **1116** (ilk 100 relevance-dilimi çekildi; 1016'sı taranmadı) |

- **Dağılım ölçüsü:** uygulanamaz (arama sayımı)
- **Baz değer (baseline) ve mutlak ölçek:** (K8 — uygulanamaz)
- **Doz–yanıt (K4):** kaç doz seviyesi yok ; monotonik mi yok ; eğrinin şekli yok
- **Zaman seyri:** tek-gün taraması
- **Etki büyüklüğü (standardize):** yok
- **Dropout / kayıp veri:** yok ; nasıl ele alınmış — uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Li-2025-Fig-1 + de Groot-2026-Fig-3 başlık-düzeyi sayılar aşağıda (V3); diğer adaylardan Fig-sayısı ALINMADI (Fig-borcu, V6).

### V2. Aday eleme (ilk-100 diliminden S01.4-relevanlar; başlık/özet + 2×fullTextXML-Fig-başlığı düzeyi, relevans sırasıyla)

| # | PMID / PMCID | Yıl / dergi | Tip | S01.4 hükmü (başlık/özet/Fig-başlığı düzeyi) |
|---|---|---|---|---|
| A1 ★ | 41450502 / PMC12728068 | 2025 (kayıt 2026) / Front Public Health 13:1738126 (Li vd.) | Birincil araştırma (Çin offshore petrol işçileri sağlık-taraması 2014–2024; fullTextXML Fig-başlığı okundu) | Ham-vs-yaş-standardize KARŞILAŞTIRMASI VAR (Fig 1 sol ham / sağ yaş-standardize) AMA sonlanım kilo/BMI-değişimi DEĞİL (hipertansiyon/diyabet/dislipidemi prevalansı) → **yöntem-şablonu olarak değerli, S01.4 kilo-gradyanına doğrudan malzeme DEĞİL** |
| A2 ★ | 42168653 / PMC13194262 | 2026 / Eur J Pediatr 185(6):427 (de Groot vd.) | Birincil araştırma (Rotterdam Generation-R popülasyon-kohortu, n=3.528, 2002–2006 doğumlular, 2–20 yaş BMI-SDS tekrarlı; fullTextXML Fig-başlığı okundu) | BMI-değişimi Fig'i VAR (Fig 3 yaş-pencereli BMI-değişim grupları) + cinsiyet-ve-yaş-düzeltilmiş BMI-SDS; popülasyon-tabanlı EVET, NHANES HAYIR → **kısmi eşleşme (yaş-düzeltilmiş BMI-değişim Fig-borcu Fig-başlığı üstü açılmadı)** |
| A3 | 42521837 | 2026 / Int J Obes (Zhong vd.) | Birincil araştırma (NHANES, n=5.097, 60+ yaş, genç/orta-erişkin hatırlanan kilo + geç-yaşam kognisyon; abstract-düzeyi, PMCID yok) | Kilo-değişimi VAR (5 grup: ≥2.5 kg kayıp / ±2.5 kg referans / +2.5–10 / +10–20 / ≥+20 kg) + NHANES EVET AMA yaş-standardize ibaresi abstract'ta YOK → **standardizasyon belirsiz; Fig-borcu** |
| A4 | PPR1117196 (preprint) | 2025 / medRxiv (Zhang vd.) | Preprint (NHANES 1999–2002, n=2.222, 50+ yaş, 8 obezite-indeksi + yaşam-boyu kilo-değişimi, epigenetik-yaş aracılığı; abstract-düzeyi) | Kilo-değişimi + NHANES VAR AMA yaş-standardize ibaresi abstract'ta YOK (weight-adjusted-waist indeksi yaş-standardizasyon DEĞİL) + hakem-denetimsiz → **Fig-borcu, taslak** |
| A5 | 42565795 | 2026 (JGO e12) / J Gynecol Oncol (Huang vd.) | Birincil araştırma (GBD-2023 + NHANES 1999–2023, ABD uterus-kanseri; abstract/core-düzeyi, PMCID yok) | Yaş-standardize mortalite/DALY (ASMR/ASDR 1990–2023) + NHANES EVET AMA sonlanım kilo/BMI-değişimi DEĞİL (kanser-yükü) → **konu-dışı; S01.4 Fig-borcu DIŞI** |

- **Konu-dışı gürültü (kural gereği kayıt açılmadı, sayı YOK):** ilk-100 diliminin ezici çoğunluğu GBD-2021/2023 yaş-standardize hastalık-yükü makalesidir (`age-standardized` + `high BMI` + `population` + `change/trend` jeton-OR eşleşmesi; örn. gut/CKD/astım/tiroid/kanser-yükü serileri). Bu TEK-dizede `weight-change` tireli-ibaresi `weight` + `change` jetonlarına, `BMI-change` `BMI` + `change` jetonlarına bölünür; `change` herhangi bir temporal-trend kelimesini, `population` herhangi bir population-based/GBD ibaresini yakalar. A5 bu sınıfın NHANES-içeren örneğidir.
- **Duyarlılık tavanı:** klasik NHANES kilo/BMI-trend makaleleri (başlık/özette "age-standardized/age-adjusted" + "weight-change/BMI-change" tamlamalarını BİRLİKTE taşımayanlar, örn. Ogden/Flegal/Hales/Stierman serisi + T307-P1 Advance-347) bu TEK dizeye takılmaz; hitCount=1116 "literatürde bu kadar var" kanıtı DEĞİLDİR (tam tersi: gürültü-tavanıdır). İlk-100-dışı 1016 kayıt taranmadı.

### V3. Fig-seviyesi mini-ekstraksiyon (Fig-başlığı + abstract-düzeyi; Fig-piksel okunmadı, sayı UYDURULMADI)

- **A1 Li 2025 (PMID 41450502, PMC12728068 fullTextXML; Çin offshore-işçi 2014–2024):**
  - **Tasarım (abstract aynen):** ham prevalans (CPR, yaş-yapı düzeltmesiz) + yaş-standardize prevalans (ASPR, standart-popülasyona ayarlı) İKİSİ hesaplandı; Joinpoint ASPR-trendi + çok-değişkenli lojistik (yaş × BMI etkileşimi).
  - **Düzey (abstract aynen):** 2014–2024 ortalama CPR hipertansiyon %22.41 / diyabet %2.53 / dislipidemi %29.64.
  - **Trend (abstract kesik + Fig-1 başlığı):** Fig 1 sol-panel ham-eğriler (hipertansiyon/dislipidemi dalgalı, diyabet düşük-seyirli) / sağ-panel yaş-standardize eğriler (hipertansiyon-düşüş, dislipidemi-dalgalı); abstract APC cümlesi kesik geldi (`APC: 24.0...` sonrası bu dosyaya ALINMADI — borç).
  - **Fig 2 (başlık-düzeyi):** 6 panel: üst-satır yaş-gruplu (20–30 / 31–40 / 41–50 / 51–61) × 3 hastalık; alt-satır BMI-gruplu (zayıf/normal/fazla/obez) × 3 hastalık.
  - **Fig 3 (başlık-düzeyi):** yaş × BMI 3B-etkileşim yüzeyleri (OR renk-kodlu; mavi OR<2 düşük-risk).
  - **Ham-vs-standardize hükmü:** KARŞILAŞTIRMA VAR (Fig 1 sol-vs-sağ) AMA sonlanım kronik-hastalık prevalansıdır; kilo/BMI-değişim eğrisi DEĞİLDİR. S01.4'e yöntem-şablonu (ham-vs-ASPR panel-çifti) olarak taşınır, sayı olarak taşınmaz.
  - **Dağılım:** bu dosyaya Fig-CI/SE ALINMADI (Fig-başlığı düzeyi; piksel/C-Tablo borcu).
  - **Kaynak:** `PMC12728068/fullTextXML` Fig-başlıkları + abstract.
- **A2 de Groot 2026 (PMID 42168653, PMC13194262 fullTextXML; Rotterdam n=3.528):**
  - **Tasarım (abstract aynen):** gestasyonel-yaş-düzeltilmiş doğum-kilosu + cinsiyet-ve-yaş-düzeltilmiş BMI (BMI-SDS) 2–20 yaş arası tekrarlı; çocukluk BMI-SDS → genç-erişkin (17–21 yaş) BMI-SDS + fazla-kilo/obezite ilişkisi; 30-imputasyon havuzlu OR'lar, FDR-düzeltmeli.
  - **Düzey (abstract kesik):** 2/6/10/14 yaşta fazla-kilolu olanlardan genç-erişkinde fazla-kilolu kalanlar %32.6 / %54.0 / ... (abstract 600-karakter penceresinde kesildi; devamı bu dosyaya ALINMADI — borç).
  - **Fig-başlıkları (aynen):** Fig 1 çocukluk BMI-trajektori Sankey (%’ler 30-imputasyon ortalaması); Fig 2 çocukluk-yaşlarına göre genç-erişkin fazla-kilo OR'ları (havuzlu-standardize, FDR); Fig 3 farklı-yaş-pencerelerinde BMI-değişim grupları (her panel bir değişim-aralığı; 9 kilo-değişim grubu: başlangıç düşük/normal/yüksek × varış).
  - **Ham-vs-standardize hükmü:** YOK. Tüm eğriler yaş-düzeltilmiş-SDS iskeletinde; ham-BMI eğri-çifti Fig'de VERİLMEDİ; kompozisyon-artefaktı bu dosyada TEST EDİLEMEDİ.
  - **Kaynak:** `PMC13194262/fullTextXML` Fig-başlıkları + abstract (Fig-piksel/Tablo-OR borcu).

### V4. Metin-düzeyi kritik sayılar (abstract-düzeyi; Fig-borcu — sayı UYDURULMADI, Fig no VERİLMEDİ)

| Aday | Sonlanım (abstract aynen) | Mutlak fark / % fark / yön | Kaynak |
|---|---|---|---|
| A3 Zhong-2026 (NHANES 60+) | Kilo-değişim kategorileri: ≥2.5 kg kayıp / ±2.5 kg referans / +2.5–10 / +10–20 / ≥+20 kg; n=5.097, 60+ yaş, genç/orta-erişkin hatırlanan kilo | yön: bu dosyaya SONUÇ YÖNÜ ALINMADI (abstract sonuç-cümlesi pencerede yok; Fig-borcu) | Abstract (Methods) |
| A4 Zhang-2025-preprint (NHANES 1999–2002) | n=2.222, 50+ yaş; 8 obezite-indeksi (BMI, bel-çevresi, WHtR, WWI, BRI, ... + yaşam-boyu kilo-değişimi) + epigenetik-yaş-hızlanması aracılığı; tüm-neden/nedene-özgü mortalite | yön: bu dosyaya SONUÇ YÖNÜ ALINMADI (abstract sonuç-penceresi çekilmedi; preprint + Fig-borcu) | Abstract (Methods) |
| A5 Huang-2026 (GBD+NHANES) | NHANES 1999–2023 birey-düzeyi BMI + GBD-2023 ulusal/eyalet ASMR/ASDR 1990–2023; Joinpoint + frontier + ARIMA | yön: bu dosyaya YÜK-SONUCU ALINMADI (konu-dışı; Fig-borcu DIŞI) | Abstract (Methods) |
| A1 ek (CPR düzeyi) | Ortalama CPR 2014–2024: hipertansiyon %22.41 / diyabet %2.53 / dislipidemi %29.64 | düzey (trend-eğim DEĞİL) | Abstract |
| A2 ek (kalıcılık) | 2 yaşta fazla-kilolu → genç-erişkinde %32.6; 6 yaşta → %54.0 (devamı kesik) | YUKARI (yaşla kalıcılık artar; kesik) | Abstract (kesik) |

- **Dağılım ölçüsü:** bu tabloda Fig/Tab-dağılım YOK (abstract-düzeyi; kural gereği boş bırakıldı)
- **Baz değer ve mutlak ölçek (K8):** bu dosyada açılmadı (Fig-borcu; A1 CPR-düzeyleri V3'te verildi, trend-bazı borcu duruyor)
- **Doz–yanıt (K4):** — ; monotonik mi — ; eğrinin şekli —
- **Zaman seyri:** A1: 2014→2024 (10 yıl, işçi-kohortu); A2: 2002–2006 doğum → 17–21 yaş izlem; A3: genç/orta-erişkin hatırlanan kilo → 60+ kognisyon (kesitsel); A4: 1999–2002 baz + mortalite-takibi; A5: 1990→2023 yük-trendi
- **Etki büyüklüğü (standardize):** — (hesaplanmadı; A2 havuzlu-OR'ları Fig-Tablosu borcu)
- **Dropout / kayıp veri:** — (Fig-borcu; A2 30-imputasyon uygular — detay borcu)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** A1 Fig-1 ham/ASPR eğri-pikselleri + Fig-2/3 panel-değerleri YOK (Fig-başlığı üstü açılmadı); A2 Fig-1/2/3 piksel/OR-değerleri YOK (borç, V6).

### V5. KARŞILAŞTIRMA işareti (yaş-standardize vs ham-trend sorusu) ★

- ★ **A1 (Fig-başlığı düzeyi, POZİTİF yöntem-kanıtı, NEGATİF sonlanım):** AYNI Fig'de ham (CPR, sol-panel) + yaş-standardize (ASPR, sağ-panel) eğri-çifti VERİLDİ → ham-vs-standardize panel-karşılaştırması bu dilimde TEK örnektir. AMA sonlanım kronik-hastalık prevalansıdır (hipertansiyon/diyabet/dislipidemi); kilo/BMI-değişim eğrisi DEĞİLDİR → S01.4 kilo-gradyan artefakt-sorusuna DOĞRUDAN yanıt VERMEZ; panel-çifti şablonu olarak Stage-3'e taşınır.
- ★ **A2 (Fig-başlığı düzeyi, NEGATİF bulgu):** TÜM eğriler yaş-düzeltilmiş-SDS iskeletinde (BMI-SDS); ham-BMI eğri-çifti Fig'de YOK → kompozisyon-artefaktı (yaş-kompozisyonunun şişirdiği ham-trend payı) bu kayıtla TEST EDİLEMEZ. BMI-değişim Fig'i (Fig 3) standardize-dünyada pencere-etkisini gösterir (ham-dünya bilinmeden artefakt yönü hükme bağlanamaz).
- **A3 (metin-düzeyi, Fig-borcu):** yalnızca ham hatırlanan-kilo kategorileri verildi; yaş-standardize eğri YOK → artefakt testi YOK.
- **A4 (metin-düzeyi, Fig-borcu):** weight-adjusted-waist yaş-standardizasyon DEĞİLDİR (indeks-içi ağırlık-ayarlaması; kategori-kayması uyarısı) → artefakt testi YOK.
- **A5:** ASMR/ASDR yaş-standardize YÜK-trendidir, kilo-trend DEĞİLDİR → artefakt sorusuna malzeme DEĞİL.
- **Tohum-üstü not:** ham-kilo/BMI-değişim eğrisiyle YAŞ-STANDARDİZE eğriyi AYNI Fig'de veren bir NHANES kaydı bu ilk-100 diliminde başlık/özet/Fig-başlığı düzeyinde BULUNAMADI (dilim-kısıtı, yokluk kanıtı değil; 1016 kayıt taranmadı).

### V6. Fig-borcu (tam-metinsizler + supplement — sayı YOK, hüküm TASLAK)

- A3 (PMID 42521837): dönem-trend/kategori-sonuç Fig/Tab'ı (5 kilo-değişim grubunda kognitif-skor eğrileri + OR'lar; yaş-standardize mi değil mi yöntem-doğrulamasıyla) — HANGİ Fig no, eğri değerleri, SE → Stage-3'e borç (bu dosyaya sayı YAZILMADI; PMCID yok).
- A4 (PPR1117196): 8-indeks × kilo-değişim mortalite Fig/Tab'ları + epigenetik-aracılık Fig'i + NHANES-ağırlık notu — preprint tam-metin + hakem-sürüm takibi borcu.
- A5 (PMID 42565795): ASMR/ASDR trend-Fig'leri + NHANES-birey-BMI Tablo'su — S01.4 Fig-borcu DIŞI (konu-dışı; Fig no doğrulanmadı).
- A1 ek-borç: Fig 1 ham/ASPR eğri-pikselleri + Joinpoint-APC Tablo'su (abstract-APC kesik) + Fig 2 yaş/BMI-alt-grup panelleri + Fig 3 3B-OR yüzey-değerleri + supplement (yok) → Stage-3'e borç (yöntem-şablonu için piksel-doğrulama gerekir).
- A2 ek-borç: Fig 1 Sankey-yüzdeleri + Fig 2 havuzlu-OR Tablo'su (FDR'lı CI'lar) + Fig 3 9-grup yüzde-Tablosu + imputasyon-notu + supplement → borç.
- Tohum-üstü not: NHANES-ölçümlü kilo/BMI-değişiminin AYNI Fig'de ham + yaş-standardize eğriyle verildiği bir kayıt bu TEK-dize ilk-100 dilimiyle BULUNAMADI — S01.4'ün T307-P1 ham-hücre-gradyanına (+13.1 / +14.9 kg) standardize-karşılık üreten Fig bu dilimde YOK (Rotterdam-A2 en yakın vekildir; NHANES-değil, çocuk-kohortu, ham-çift YOK).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - (V1) TEK dize 1116 vuruş verir; ilk-100 relevance-dilimi çekildi (2026-11-04). S01.4-relevan çekirdek A1–A4'tür; A5 + GBD-yük serileri jeton-OR gürültüsüdür.
  - (V3) Fig-başlığı düzeyinde kanıt: A1'de ham-vs-yaş-standardize panel-çifti VARDIR (Fig 1 sol-vs-sağ) AMA kilo-sonlanımlı DEĞİLDİR; A2'de BMI-değişim Fig'i VARDIR (Fig 3, 9-grup) AMA ham-çift YOKTUR ve NHANES DEĞİLDİR (Rotterdam, BMI-SDS).
  - (V4) Metin-düzeyinde kanıt: A3 NHANES-60+ kilo-değişim kategorileri (±2.5 referanslı 5-grup, n=5.097) + A4 NHANES-50+ yaşam-boyu kilo-değişimi (n=2.222) YUKARI/AŞAĞI yönü bu dosyada KİLİTLENMEDİ (sonuç-penceresi borcu).
  - (V5) Ham-vs-standardize KARŞILAŞTIRMASI kilo/BMI-değişim sonlanımında bu dilimde YOK → S01.4 kompozisyon-artefaktı sorusu bu TEK-dizeyle YANITLANAMADI.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - hitCount=1116 "yaş-standardize kilo-değişim literatürü 1116 çalışmadır" DEMEK DEĞİLDİR (jeton-OR gürültü-tavanı; V2).
  - A1'in Fig-1 panel-çifti S01.4 kilo-gradyan kanıtı DEMEK DEĞİLDİR (sonlanım hipertansiyon/diyabet/dislipidemi; Çin-işçi-kohortu; genel-popülasyon NHANES'e genellenemez).
  - A2'nin BMI-SDS değişim-Fig'i NHANES-erişkin kilo-trendi DEMEK DEĞİLDİR (Rotterdam çocuk-kohortu 2→21 yaş; BMI-SDS yaş-düzeltilmiş-skoru ham-kg DEĞİL).
  - A3'ün ±2.5 kg kategorileri yaş-standardize-trend DEMEK DEĞİLDİR (hatırlanan-kilo kesitseli; standardizasyon belirsiz).
  - A4'ün weight-adjusted-waist indeksi yaş-standardizasyon DEMEK DEĞİLDİR (indeks-içi ayar; kategori-kayması).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** Bu dosya tarama kaydıdır; aday üretmez. A1–A5'in tamamı GÖZLEMSEL prevalans/trajektori/izlem çalışmasıdır (müdahale yok).
- **Ters nedensellik (K7):** uygulanabilir değil ; ayrıştırıcı veri yok
- **İnsana çeviri mesafesi:** A3–A4 ABD NHANES-ölçümlü/hatırlamalı kilo (dış-geçerlik ABD-yaşlı için kısmi, hatırlama-yanlılığı BÜYÜK); A1 Çin-işçi-kohortu erişkin-soruya DOLAYLI; A2 Hollanda-çocuk erişkin-kilo-soruya DOLAYLI; nedensellik ve bireysel-tahmin mesafesi BÜYÜK (ekolojik/kohort-trend verisi).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:**
  - A1 (Li 2025, abstract-hüküm): "2014→2024 offshore-işçilerde kronik-hastalık prevalans-trendleri + yaş × BMI etkileşimi; kilo-yönetimi/yaşam-tarzı, orta-yaş öncelikli" (Fig-başlığı "weight management önerir" — tam-metin Discussion borcu).
  - A2 (de Groot 2026, abstract-hüküm): "çocukluk-BMI-değişim pencereleri genç-erişkin fazla-kiloyu öngörür" (detay Fig-2/3 borcu; abstract'tan iddia taşınmadı).
  - A3 (Zhong 2026): abstract-sonuç bu dosyaya ÇIKARILMADI (tam-metin borcu; abstract'tan iddia taşınmadı).
  - A4 (Zhang 2025-preprint): abstract-sonuç bu dosyaya ÇIKARILMADI (preprint + Fig-borcu).
  - A5 (Huang 2026): "ABD uterus-kanseri mortalitesi yükselirken diğerleri düşer; yüksek-BMI en-güçlü değiştirilebilir risk" (konu-dışı; detay taşınmadı).
- **Veriyle uyumlu mu:** A1 için kısmen-uyumlu (CPR-düzeyleri + Fig-1 panel-tarifi aynı-yönlü; APC/OR-doğrulama YOK) · **Fark nerede:** A2–A4 için Fig-borcu kapatılmadan uyum hükmü VERİLEMEZ.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:**
  - Bu tarama TITLE_ABS-düzeyindedir; Europe PMC jeton-OR eşleşmesi tireli-ibareleri böler (`weight-change`→`weight`+`change`); `change`=herhangi-trend, `population`=herhangi-popülasyon/GBD yakalar (V2). A5-sınıfı 1000+ GBD-yük serisi bu mekanizmayla vurur.
  - TEK veritabanı (Europe PMC), TEK tarih (2026-11-04), TEK-dize, İLK-100 dilimi; 1016 kayıt taranmadı. Tekrar-taranabilirlik için tam sorgu V1'de aynen korundu.
  - A1 Çin-işçi-kohortu + kronik-hastalık sonlanımıdır (kilo-değişimi değil); S01.4'ün NHANES kilo-gradyan sorusuna VEKİL-YÖNTEM malzemesidir, birincil-kanıt statüsünde girmez.
  - A2 Rotterdam-çocuk + BMI-SDS skorudur (ham-kg değil); S01.4'ün erişkin-ham-kg-gradyanına (T307-P1 +13.1/+14.9) doğrudan-karşılık DEĞİLDİR.
  - A3 hatırlanan-kilo (genç/orta-erişkin retrospektif) + 60+ kesitsel-kognisyon; hatırlama-yanlılığı + sağkalım-yanlılığı bu dosyada AÇILMADI.
  - A4 preprint + hakem-denetimsiz + epigenetik-aracılık (yöntem-borcu); weight-adjusted-waist yaş-standardizasyonla karıştırılmamalı.
- **İstatistik sorunlar:** (çoklu karşılaştırma, n<5, alt grup, uygunsuz test, grafiklerde eksik dağılım — A1 dışı adaylarda bu dosyada açılmadı; Fig-borcu; A1'de Joinpoint-APC abstract-kesik, CI borcu; A2'de 30-imputasyon havuzlu-OR CI'ları Fig-Tablosu borcu)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** A1–A5: çıkarılmadı (Fig-borcu ile birlikte bakılacak)
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var mı **yok** (bu dilimde ham-vs-standardize kilo-Fig'i TEK-örneksiz; A1-yöntem + A2-BMI-değişim FARKLI-sonlanımlıdır → etki-büyüklüğü tekrarı YOK) ; etki büyüklüğü tekrarda — (sayı YOK; Fig-borcu)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — YAZILMADI; tarama dosyası iddia yazmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** — (YAZILMADI)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:**
  - Öncelik-1 (Stage-3 Fig-doğrulama, T314 artefakt hattı): A1 Fig-1 ham/ASPR eğri-pikselleri + APC-Tablosu (kesik-APC tamamlaması) + Fig-2/3 panelleri (aynı-Fig'de ham-vs-standardize panel-şablonu olarak).
  - Öncelik-2 (BMI-değişim köprüsü): A2 Fig-3 9-grup yüzde-Tablosu + Fig-2 havuzlu-OR'lar (Rotterdam → NHANES-erişkin köprüsü için ham-kg karşılığı aranacak).
  - Öncelik-3 (NHANES kilo-değişim): A3 5-grup kognisyon-Fig/Tab'ları (yaş-standardize mi değil mi yöntem-doğrulamasıyla) + A4 preprint-hakem-sürüm takibi + T307-P1 Advance-347 ham-hücre Tabloları ile çapraz-doğrulama.
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı bu dosyada VERİLMEDİ) NHANES-ölçümlü kilo/BMI-değişiminin AYNI Fig'de ham + yaş-standardize eğriyle verildiği bir kayıt bu TEK-dize ilk-100 dilimiyle bulunamadı — kompozisyon-artefaktı testi Stage-3'e (NCHS-DB ham-vs-adjusted serisi + yazar-verisetiyle türetim + T313-K5 %6-CR köprüsü) devredildi.

(End of file — T314-L1, 2026-11-04, hitCount=1116, ilk-100 tarandı)
