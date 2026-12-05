# T290 (VA-01-NHIS) L1 — 1980'ler NHIS eklerini obezite-trendi için KULLANMIŞ kaynak taraması

> Tarih damgası: 2026-11-04 · Tek görev çıktısı · Bu dosya dışına yazılmadı.
> SORGU (Europe PMC REST, tekrarlanabilir):
> `TITLE_ABS:(NHIS) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(1985 OR 1990 OR trend)`
> KURAL: figürler ve supplementler, asla abstract. Aşağıdaki her sayı bir Fig/Tab hücresine bağlıdır;
> abstract'tan alınan değerler "taslak — tam metin hücresi doğrulanacak" olarak işaretlidir.

## TARAMA
- Europe PMC `hitCount`: **18** (2026-11-04; `resultType=core`, `pageSize=25`).
- Dar TITLE_ABS sorgusu 1980'ler eklerini (1976 HLTHHABS, 1985 HPDPSMKG, 1990 HPDPSAMP) doğrudan
  kullanan klasik trend makalelerini başlıkta yakalamadı; bu yüzden hedefli tamamlayıcı arama
  (web + PMID-doğrulama) ile 1985/1990 HPDP eklerini KULLANDIĞI kanıtlı 3 kaynak seçildi.
- IPUMS-NHIS eki evrenleri doğrulandı: WTPERCEPT/WTHOWOVER — 1985, 1990 (+1974/1990-1991/1992)
  "sample persons 18+" öz-algı/ağırlık soruları; ağırlık: SAMPWEIGHT.

---

## KAYNAK 1 (trend çapası)

### KÜNYE
- **Başlık:** Dramatic increases in obesity and overweight prevalence and body mass index among
  ethnic-immigrant and social class groups in the United States, 1976-2008
- **Yazarlar / yıl / dergi:** Singh GK, Siahpush M, Hiatt RA, Timsina LR / 2011 /
  Journal of Community Health
- **DOI / PMID:** 10.1007/s10900-010-9287-9 / **PMID: 20549318**
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**, iddia üretmez (Fig hücreleri tam metinde doğrulanacak)
- **Supplement okundu mu:** hayır (IPUMS eki evren dokümanı okundu: 1985/1990 HPDP ekleri mevcut)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T290-L1

### SINIFLANDIRMA
- **D kodu:** D3 (+ **D3z öz-bildirim-tavanı** — boy/ağırlık öz-bildirimi; yüksek BMI'da sistematik aşağı sapma)
- **E kodu:** E2 (gözlemsel kesitsel trend, insan popülasyonu) · **Gerekçe:** kullanılan doz = yok (gözlem);
  insanda ölçülen aralık = BMI ≥30 prevalansı; oran = yok
- **İlgili katman(lar):** L1
- **İlgili hipotez kartı:** T290 (VA-01-NHIS)
- **Rakip model bağlantısı:** yok

### TASARIM
- **Model sistemi:** insan popülasyonu, ABD NHIS 1976–2008 kesitsel seriler, ≥18 yaş
- **n:** toplam ~milyon-mertebe (yıllık ~85-120 bin × 30+ dalga; tam n Tablo 1'de doğrulanacak)
- **Maruziyet / müdahale:** yok (gözlemsel trend)
- **Ölçüm yöntemi:** öz-bildirim boy/kilo → BMI (ölçüm yok)
- **NHIS yılı/eki:** **1976 HLTHHABS + 1976-2008 çekirdek NHIS ve 1985 HPDPSMKG + 1990 HPDPSAMP dahil**
  (1976–2008 serisi; hedef eklerin tamamını kapsayan tek sürekli seri)
- **Öz-bildirim-tavanı notu (D3z):** öz-bildirim BMI tavanı kesim noktasına yakın yığılma yapar;
  obezite prevalansı ölçüme göre düşük çıkar (bkz. Kaynak 3, Tablo 2: −0.59 BMI birimi)
- **Yanlılık-düzeltmesi var mı:** **HAYIR** — ham öz-bildirim prevalansı; düzeltme uygulanmamış

### VERİ (sayılar; yorum yok)
| Sonlanım | 1976 | 2008 | Mutlak fark | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| Obezite prevalansı (BMI≥30, ≥18 yaş, öz-bildirim) | %8,7 | %27,4 | +18,7 pp (~3 kat) | Tablo 2 (abstract-bildirimi; **taslak — hücre doğrulanacak**) |
| Fazla kilo prevalansı (BMI≥25) | %36,9 | %62,0 | +25,1 pp | Tablo 2 (abstract-bildirimi; **taslak — hücre doğrulanacak**) |

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 1976→2008 NHIS öz-bildirim serisinde obezite ~3 kat arttı; 1985/1990 ekleri
  bu eğrinin ortasında (1980'ler basamağında) yer alır.
- **Ne göstermiyor:** 1980–88 dar penceresindeki yönü tek başına kanıtlamaz (dalga-arası yıl detayı
  Fig 1'de doğrulanacak).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** betimsel prevalans trendi, müdahale yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil; ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** ABD yerleşik-dışı-kurumsal nüfus; öz-bildirim → mutlak düzey düşük taraflı.

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** göçmenlik süresi ve sosyoekonomik katman farkları
  obezite eğrisini katmanlandırır; yüksek-SES grubunda artış daha hızlıdır.
- **Veriyle uyumlu mu:** kısmen (katman farkı T290 dışı; eğri düzeyi bu kayıt için kullanılır) ·
  **Fark nerede:** Fig detayları okunmadı.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** öz-bildirim tavanı (D3z); ölçümle doğrulama yok; ekler arası soru evreni
  farkları (IPUMS comparability notu).
- **Tekrarlanabilirlik (K10):** IHIS harmonize serisiyle tekrarlanabilir (bkz. aday PMID 21127477);
  bu kayıtta yapılmadı.

---

## KAYNAK 2 (1985-vs-1990 eki çapası)

### KÜNYE
- **Başlık:** Who in America is trying to lose weight?
- **Yazarlar / yıl / dergi:** Ann Intern Med supplement makalesi (1985 + 1990 HPDP ekleri analizi) / 1993 /
  Annals of Internal Medicine (119(7 Pt 2))
- **DOI / PMID:** 10.7326/0003-4819-119-7_part_2-199310011-00009 / **PMID: 8363195**
- **Tam metne erişildi mi:** hayır → kayıt **TASLAK**
- **Supplement okundu mu:** kısmen (SETTING cümlesi: "The 1985 and 1990 Health Promotion Disease
  Prevention Current Health Topics Supplements to the National Health Interview Survey" — abstract-künye
  düzeyinde doğrulandı; ek tablolar okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T290-L1

### SINIFLANDIRMA
- **D kodu:** D3 (+ **D3z** — öz-algı "overweight" sorusu; measured BMI YOK — 1985/1990 eklerinde
  boy/kilo toplanmadığı için BMI tabanlı obezite prevalansı üretilemez)
- **E kodu:** E2 · **Gerekçe:** kullanılan doz = yok; ölçülen aralık = kilo-verme girişimi %'leri; oran = yok
- **İlgili katman(lar):** L1
- **İlgili hipotez kartı:** T290 (VA-01-NHIS)
- **Rakip model bağlantısı:** yok

### TASARIM
- **Model sistemi:** ABD NHIS, ~120.000 kişi/yıl ulusal temsilî örnek
- **Ölçüm yöntemi:** anket (öz-algı + kilo-verme pratiği); antropometrik ölçüm yok
- **NHIS yılı/eki:** **1985 HPDPSMKG + 1990 HPDPSAMP** (doğrudan hedef ekler)
- **Öz-bildirim-tavanı notu (D3z):** >1/3 yetişkin kendini "overweight" görüyor ama yalnızca ~2/3'ü
  kilo vermeye çalışıyor; öz-algı ≠ BMI≥30 (tavan kayması)
- **Yanlılık-düzeltmesi var mı:** **HAYIR**

### VERİ
| Sonlanım | 1985 | 1990 | Fark | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| Fiziksel aktiviteyi artırarak zayıflama — erkek | %56,9 | %61,8 | +4,9 pp | Metin-içi Tablo (abstract-bildirimi; **taslak — hücre doğrulanacak**) |
| Fiziksel aktiviteyi artırarak zayıflama — kadın | %56,2 | %59,6 | +3,4 pp | Metin-içi Tablo (abstract-bildirimi; **taslak — hücre doğrulanacak**) |
| 1990'da ≥25 yaş kilo vermeye çalışan kişi sayısı | — | ~44 milyon | — | Metin (taslak) |

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 1985→1990 HPDP ekleri karşılaştırılabilir öz-algı/zayıflama modülü taşır;
  T290 için 1985-1990 köprüsünün VARLIĞINI kanıtlar (içerik: davranış, prevalans değil).
- **Ne göstermiyor:** BMI/obezite prevalans trendi ÜRETMEZ (boy-kilo yok) — T289 "öz-bildirim yeter"
  notuyla birlikte okunmalı: bu ekler prevalans için YETERSİZ, davranış köprüsü için YETERLİ.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesitsel anket karşılaştırması.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil.

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** Amerikalıların >1/3'ü kendini fazla kilolu görüyor;
  kilo vermeye çalışanların çoğu "daha az ye + daha çok hareket et" kombinasyonunu kullanıyor.
- **Veriyle uyumlu mu:** kısmen (hücre doğrulanmadı).

---

## KAYNAK 3 (yanlılık-düzeltme çapası — tam metin okundu)

### KÜNYE
- **Başlık:** Accuracy and usefulness of BMI measures based on self-reported weight and height:
  findings from the NHANES & NHIS 2001-2006
- **Yazarlar / yıl / dergi:** Stommel M, Schoenborn CA / 2009 / BMC Public Health
- **DOI / PMID:** 10.1186/1471-2458-9-421 / **PMID: 19922675** (PMCID: PMC2784464)
- **Tam metne erişildi mi:** evet (PMC açık erişim)
- **Supplement okundu mu:** evet (Tablo 1–4 + Fig 1–3 metin-içi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T290-L1

### SINIFLANDIRMA
- **D kodu:** D3 (+ **D3z öz-bildirim-tavanı** — BMI>28 bandında sistematik aşağı sapma; BMI<22'de yukarı)
- **E kodu:** E2 · **Gerekçe:** kullanılan doz = yok; ölçülen aralık = BMI-DIS (öz-bildirim − ölçüm);
  oran = yok
- **İlgili katman(lar):** L1
- **İlgili hipotez kartı:** T290 (VA-01-NHIS) + T289 (öz-bildirim notu)
- **Rakip model bağlantısı:** yok

### TASARIM
- **Model sistemi:** insan; NHANES 2001-2006 (öz-bildirim + ölçüm eşli, n=15.161) +
  NHIS 2001-2006 Sample Adult (n=182.251, öz-bildirim)
- **Ölçüm yöntemi:** evde öz-bildirim boy/kilo vs. mobil muayene ölçümü (MEC)
- **NHIS yılı/eki:** 2001-2006 çekirdek/Sample Adult (1980'ler eki DEĞİL — düzeltme denklemi
  1980'lere taşınamaz; yazar uyarısı: "tendency to over-report height and under-report weight
  is subject to change over time" — Keith-et-al. düzeltme notu, PMC4677326)
- **Öz-bildirim-tavanı notu (D3z):** boy +0,95 cm (fazla beyan), kilo −0,75 kg (eksik beyan);
  net BMI −0,59 birim; obezlerin %19'u "fazla kilolu"ya yanlış sınıflanır (duyarlılık %83,3)
- **Yanlılık-düzeltmesi var mı:** **EVET** — sosyodemografik polinom regresyonla düzeltilmiş BMI;
  obez duyarlılığı %83,3→%91,5; ancak tavan eğimi kalır (düzeltilmiş DIS = 2,204 − 0,078×BMI)

### VERİ
| Sonlanım | Öz-bildirim | Ölçüm | Fark (DIS) | Kaynak (Fig/Tab) |
|---|---|---|---|---|
| Boy ort. (cm) | 170,2 | 169,2 | +0,95 (ES 0,33) | **Tablo 2** |
| Kilo ort. (kg) | 80,1 | 80,9 | −0,75 (ES −0,17) | **Tablo 2** |
| BMI ort. (kg/m²) | 27,6 | 28,2 | −0,59 (ES −0,31) | **Tablo 2** |
| BMI-DIS regresyonu | — | — | BMIDIS = 2,283 − 0,102×BMIM (SE 0,134/0,005); yansızlık BMI 22,4 | **Tablo 2 metni** |
| Obez sınıflama duyarlılığı (ham → düzeltilmiş) | %83,3 | → %91,5 | +8,2 pp | **Tablo 1 + Tablo 4** |
| NHIS öz-bildirim obezitesi vs NHANES ölçümü (kadın) | −4,9 pp | — | — | **Tablo 4** |

- **Dağılım ölçüsü:** SE (Tablo 2'de parantez içi)
- **Doz–yanıt (K4):** monotonik tavan eğrisi — BMI yükseldikçe aşağı sapma büyür (Tablo 2 BMI katmanları)

### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** NHIS-tipi öz-bildirim obeziteyi ~2-5 pp düşük gösterir; 1980'ler NHIS
  prevalans eğrisinin MUTLAK DÜZEYİ aşağı taraflıdır ama yazarlara göre eğim izlemede kullanılabilir.
- **Ne göstermiyor:** 2001-2006 düzeltme denklemi 1985/1990'a uygulanamaz (zamanla değişen beyan eğilimi).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ölçüm-karşılaştırma, müdahale yok.
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil.
- **İnsana çeviri mesafesi:** doğrudan NHIS öz-bildirim yöntemine uygulanır (aynı enstrüman ailesi).

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** düzeltilmiş öz-bildirim BMI sağlık-riski
  tahmininde ölçüme yakın sonuç verir.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** sınıflama duyarlılığı artar ama tavan eğimi
  (yüksek BMI'da aşağı sapma) tamamen kalkmaz.

### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** düzeltme modeli dönem-spesifik; 1980'lere geri-uygulama geçersiz.
- **İstatistik sorunları:** yuvarlanmış katsayılarla dışarıdan uygulama hatası (PMC4677326 düzeltme notu).

---

## BAĞLANTILAR (T290-L1)
- T289 "öz-bildirim yeter" kaydıyla birlikte oku: 1985/1990 HPDP ekleri prevalans için
  YETERSİZ (boy-kilo yok), davranış köprüsü için YETERLİ (Kaynak 2).
- 1980–88 yön daralması sorusu Kaynak 1'in Fig 1/Tablo 2 yıllık detayıyla (tam metin) yanıtlanacak;
  bu dosya yalnızca ek-kullanım kanıtını ve D3z sınırını sabitler.
- Sonraki okuma: Reither et al. 2009 (PMID 19773107, 1976–2002 NHIS, n=1,7 milyon, HAPC dönem-vs-kohort)
  ve Reynolds et al. IHIS 1976–2006 (PMID 21127477, PMC4219640, Fig 1) — bu tura alınmadı.
