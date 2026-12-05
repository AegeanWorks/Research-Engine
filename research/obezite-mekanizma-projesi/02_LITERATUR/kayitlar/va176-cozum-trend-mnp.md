# VA-176 ÇÖZÜM — MNP TREND UPDATE (T365) — TASLAK

> **Durum:** TASLAK (Fig/Supplement doğrulanmadı — kanıt üretmez, toplama-only)
> **Kural:** figures+supplements only, never abstracts. Abstract'lar tarama triyajı dışında kanıt olarak kullanılmadı; YAZAR İDDİASI bölümü bu nedenle boş bırakıldı.
> **Kapsam:** exactly ONE search string (aşağıdaki ARAMA bölümü). Ledger/Z/synthesis/iddia-defteri/INDEX'e dokunulmadı. Omurga va176 kayıtları yeniden okunmadı.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` (arama-seviyesi uyarlama — VERİ bölümü Fig doğrulanmadan doldurulamaz → TASLAK)
> **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-swarm T365 VA-176

---

## ARAMA (tek sorgu)

- **Sorgu (verbatim, tek):**
  `TITLE_ABS:(("microplastic" OR nanoplastic OR MNP) AND TITLE_ABS:(trend OR "time series") AND TITLE_ABS:(obesity OR BMI OR cardiovascular))`
- **REST URL:**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28%28%22microplastic%22%20OR%20nanoplastic%20OR%20MNP%29%20AND%20TITLE_ABS%3A%28trend%20OR%20%22time%20series%22%29%20AND%20TITLE_ABS%3A%28obesity%20OR%20BMI%20OR%20cardiovascular%29%29&format=json&pageSize=25&resultType=core`
- **hitCount:** 2
- **Tarih (UTC):** 2026-11-04
- **pageSize:** 25 · **resultType:** core · **İlk-25 taranan:** 2/2 (kalan 23 yok — hitCount=2)

---

## İLK-25 TARAMA (Fig+Supp only — abstract kanıt değil)

| # | Başlık / yıl / dergi | PMID / DOI | OA / Supp | Fig bilgisi (API) | Tarama kararı |
|---|---|---|---|---|---|
| 1 | Occupational and Environmental Exposures: Trends in Publications, Diseases, and Experimental Models. / Sert O, Yesil-Celiktas O / 2025 / Thorac Res Pract 26 Suppl 1:7-9 | PMID:41340211 / DOI:10.4274/thoracrespract.2025.s003 / PMCID:PMC12673184 | OA evet / hasSuppl:N (API) / hasPDF:Y | Figure 1: trend plots + bar charts + heatmaps (exposure-disease, exposure-model) — API abstractText içinden değil, makale Fig 1 başlığı olarak tarama ipucu; Fig içeriği okunmadı → TASLAK | Bibliometrik trend; biyolojik EKLEMLİ değil → AYRI (mekanistik açıdan). Fig 1 doğrulanmadan kanıt yok. |
| 2 | Effects of secondary polyethylene microplastic exposure on crucian (Carassius carassius) growth, liver damage, and gut microbiome composition. / Hu J et al. / 2022 / Sci Total Environ 802:149736 | PMID:34464809 / DOI:10.1016/j.scitotenv.2021.149736 | OA hayır / hasSuppl:N (API) / hasPDF:N (API) | Fig içeriği okunmadı → TASLAK. Doz/büyüme sayıları API abstractText'te geçiyor ancak kural gereği VERİ'ye alınmadı (yalnızca tarama ipucu). | Deneysel EKLEMLİ adayı (aynı kohortta MNP + büyüme/lipid + mikrobiyom) → joint-count'a girer, ancak Fig doğrulanmadı → TASLAK. |

- **Tarama notu:** Yukarıdaki doz/büyüme yönü ifadeleri (örn. düşük/orta dozda büyüme artışı, yüksek dozda düşüş eğilimi) API `abstractText` alanından gelen triyaj ipuçlarıdır; figures+supplements-only kuralı gereği VERİ kanıtı sayılmaz ve aşağıda VERİ'ye yazılmadı.

---

## EKLEMLİ≠AYRI + JOINT-COUNT

- **Tanım (uygulanan):** EKLEMLİ = aynı kohort / aynı zaman-penceresi / aynı analizde MNP maruziyeti + (obesity/BMI/cardiovascular/büyüme-lipid) birlikte ölçülmüş. AYRI = ayrı veri-setlerinin / bibliometrik sayımların yan yana getirilmesi, mekanistik EKLEMLİ sayılmaz.
- **joint-count (biyolojik EKLEMLİ):** 1
- **Toplam birlikte-geçen (tarama):** 2/2
- **Dağılım:**
  - #1 Sert 2025 → AYRI (bibliometrik birlikte-sayım: microplastic trend + cardiovascular aynı Fig 1 heatmap/bar analizinde, ancak biyolojik ortak-kohort yok)
  - #2 Hu 2022 → EKLEMLİ adayı = 1 (aynı balık kohortunda PE-MP dozu + büyüme/lipid-benzeri + mikrobiyom; Fig doğrulanmadı → TASLAK joint)
- **Sonuç:** `joint-count = 1 (TASLAK)`

---

## MARUZİYET-TAVANI (uygulama)

- **#1 Sert 2025:** uygulanamaz — bibliometrik, doz yok. E kodu verilemez.
- **#2 Hu 2022:** Tavan değerlendirilemedi (TASLAK). Tarama ipucu (abstract-kanıt değil): yemden PE-MP alımı mg/fish/day mertebesinde geçiyor; insan ölçülen aralığına göre tavan-üstü şüphesi var, ancak Fig/Methods doğrulanmadan `kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat` doldurulamaz. E kodu = TASLAK (tavan-aşımı şüphesi notu ile).
- **Hüküm:** MARUZİYET-TAVANI Fig doğrulanmadan işletilemez → kayıt TASLAK kalır.

---

## KÜNYE (arama-seviyesi)

- **Başlık:** VA-176 çözüm — MNP trend update (tek-sorgu taraması)
- **Yazarlar / yıl / dergi:** — (arama kaydı, tek-çalışma değil)
- **DOI / PMID:** — (aşağıdaki adaylar tarama adayıdır, tekil künye yok)
- **Tam metne erişildi mi:** hayır (Fig tam-metin okunmadı → kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır (API: her iki hit hasSuppl:N; supplement içeriği okunmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / literature-swarm T365 VA-176

## SINIFLANDIRMA

- **D kodu:** verilemez (TASLAK — Fig doğrulanmadı)
- **E kodu:** verilemez (TASLAK) · **Gerekçe:** kullanılan doz = ___ ; insanda ölçülen aralık = ___ ; oran = ___ kat (MARUZİYET-TAVANI yukarıda — Fig yok)
- **İlgili katman(lar):** verilemez (TASLAK)
- **İlgili hipotez kartı/kartları:** — (gather-only; atama yok)
- **Rakip model bağlantısı:** — (atama yok)

## TASARIM

- **Model sistemi:** #1 bibliometrik (PubMed 2000–2025 sayımları, tarama ipucu); #2 crucian sazanı yem-maruziyeti 30-gün (tarama ipucu, Fig doğrulanmadı) — detaylar TASLAK, VERİ'ye alınmadı.
- **n:** ___ ; grup başına ___ ; **biyolojik replikat** ___ / teknik replikat ___
- **Süre:** #2 için 30 gün (tarama ipucu, doğrulanmadı)
- **Maruziyet / müdahale:** #2 PE-MP yem (tarama ipucu, doz Fig'den doğrulanmadı)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ___ (okunmadı)
- **Randomizasyon:** belirtilmemiş · **Körleme:** __ / __ / __
- **Birincil sonlanım (önceden belirlenmiş):** ___ (registry yok)
- **Ölçüm yöntemi:** ___ (Fig okunmadı)
- **Kayıt (registry) no ve protokol uyumu:** ___ (K9 değerlendirilemedi)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [ ] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — okunmadı
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — okunmadı
- [ ] Sükroz/nişasta eşlenmiş — okunmadı
- [ ] Termonötralite belirtilmiş (___ °C) — okunmadı / balık çalışması
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — okunmadı
- [ ] Barındırma (tekli/çoklu) belirtilmiş — okunmadı
- [ ] Her iki cinsiyet — okunmadı

Hücre çalışması ise (§3.4): uygulanamaz (tarama adayları hücre değil / bibliometrik).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| (Fig okunmadı — TASLAK, boş) |  |  |  |  |  |  |

- **Dağılım ölçüsü:** belirtilmemiş (Fig okunmadı)
- **Baz değer (baseline) ve mutlak ölçek:** ___ (K8 değerlendirilemedi)
- **Doz–yanıt (K4):** ___ (Fig okunmadı; tarama ipucundaki non-monotonik yön VERİ sayılmaz)
- **Zaman seyri:** ___ (Fig okunmadı)
- **Etki büyüklüğü (standardize):** ___ (hesaplanamaz)
- **Dropout / kayıp veri:** ___ % ; nasıl ele alınmış (___)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** yok (figür okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — TASLAK, Fig yokluğunda hüküm yok)

- **Ne gösteriyor:** Fig doğrulanmadan gösterim yok. Tarama ipucu düzeyinde: #1 bibliometrik trend artışı + hayvan/in-vitro baskınlığı, organ-on-chip boşluğu; #2 aynı-kohort MNP-büyüme/lipid-mikrobiyom birlikteliği. Bunlar kanıt değil, okuma listesidir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Trend sayım artışı nedensellik göstermez (#1); balık büyüme yönü insan obezitesine çevrilemez, yüksek-doz baskılanması toksisite/iştahta olabilir (#2) — Fig yokluğunda hiçbiri iddia olmaz.
- **Nedensellik etiketi (K6):** #1 Sert 2025 = KORELE (bibliometrik sayım korelasyonu, TASLAK) · **Gerekçe:** yayın sayıları birlikte artıyor, biyolojik müdahale yok. / #2 Hu 2022 = KATKILI-adayı (TASLAK, Fig doğrulanmadı) · **Gerekçe:** aynı kohortta MNP + büyüme/lipid-benzeri değişim birlikteliği tarama ipucu; GEREKLİ/YETERLİ denemez, non-monotonik şüphe Fig ile doğrulanmalı.
- **Ters nedensellik kontrolü (K7):** #1 uygulanabilir değil (bibliometrik) ; #2 ayrıştırılamadı (TASLAK) — büyüme→alım / mikrobiyom-aracılığı / yüksek-doz toksisite ayrımı için Fig/Methods gerekli, yok.
- **İnsana çeviri mesafesi:** değerlendirilemedi (TASLAK) — #2 balık-yem-maruziyeti + tavan-üstü şüphesi, mesafe büyük; #1 çeviri yok.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*

- **Abstract/Discussion'da ne iddia ediliyor:** (kural gereği doldurulmadı — figures+supplements only, never abstracts)
- **Veriyle uyumlu mu:** değerlendirilemedi · **Fark nerede:** Fig okunmadı

## ZAYIFLIKLAR VE UYARILAR

- **Metodolojik sorunlar:** Fig/Supplement okunmadı → tasarım, n, randomizasyon, körleme, diyet-eşleme, ölçüm yöntemi değerlendirilemedi. #1 bibliometrik — mekanistik kanıt üretemez. #2 tam-metin kapalı (API hasPDF:N), doz-metodu Fig'den doğrulanmadı.
- **İstatistik sorunları:** değerlendirilemedi (Fig yok; çoklu karşılaştırma, n<5, alt-grup, test seçimi bakılmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bakılmadı (TASLAK).
- **Tekrarlanabilirlik (K10):** bağımsız tekrar ___ ; etki büyüklüğü tekrarda ___ (bakılmadı).

## BAĞLANTILAR (gather-only — atama yok)

- **Bu çalışmanın desteklediği iddia(lar):** — (iddia-defteri/ledger/Z/synthesis/INDEX'e dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** #1 PMC12673184 (OA, Fig 1 trend/heatmap doğrulanacak); #2 DOI:10.1016/j.scitotenv.2021.149736 (tam-metin + Fig: büyüme eğrisi, karaciğer histolojisi, mikrobiyom Fig'leri doğrulanacak)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmadı, dokunulmadı)
