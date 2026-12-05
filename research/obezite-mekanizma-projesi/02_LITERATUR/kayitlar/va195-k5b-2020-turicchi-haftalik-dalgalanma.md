# ÇALIŞMA KAYDI

> VA195-K5b — bireysel-trajektori karşıtı delil (sorgu damgası: 2026-11-04).
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## ARAMA KÜNYESİ (VA195-K5b, 2026-11-04)

- **Görev sorgu dizesi (değiştirilmeden):**
  `TITLE_ABS:(plateau OR stall) AND TITLE_ABS:(weight OR "weight loss") AND TITLE_ABS:(noise OR "measurement error" OR artifact OR "scale fluctuation")`
- **Tarih damgası:** 2026-11-04
- **Veritabanı + uç:** Europe PMC REST `search?query=<yukarıdaki>&format=json&pageSize=100&resultType=core`
- **hitCount:** **14** — 14/14 başlık tek tek elendi, **insan kilo-platosu isabeti 0** (tibial-plato köpek kırığı PMID 42510991; uzay-zaman gürültüsü/kuantum preprintleri; ARDS ventilasyon kilosu PMID 42675517; rüzgar-türbini, siber-savunma, yörünge-tuzağı MS, yağış-tahmini, serçe-kapı-stresi PMID 29170021, osteoartrit-gen PMID 30448533, BT-kVp PMID 20858833, özofagus-basıncı PMID 20019160, polimer-iletkenlik PMID 16942257, demir-oksit MR PMID 10194716). **Özgüllük tuzağı:** üçüncü kloz başlık/özette geçmediği için exact-string sonuç **absence-holding değil, dizge-sıfırıdır.**
- **Bu kaydın seçimi:** hedefli tamamlayıcı çekiş — DOI-sorgusu `DOI:10.1371/journal.pone.0232152` Europe PMC REST hitCount=1 (PMID 32353079, PMCID PMC7192384, OA). Tam metin XML + Fig 2–6 + Tablo 1–4 okundu.
- **Tekrar-üretim URL'si (görev dizesi):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28plateau%20OR%20stall%29%20AND%20TITLE_ABS%3A%28weight%20OR%20%22weight%20loss%22%29%20AND%20TITLE_ABS%3A%28noise%20OR%20%22measurement%20error%22%20OR%20artifact%20OR%20%22scale%20fluctuation%22%29&format=json&pageSize=100&resultType=core`
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** Weekly, seasonal and holiday body weight fluctuation patterns among individuals engaged in a European multi-centre behavioural weight loss maintenance intervention
- **Yazarlar / yıl / dergi:** Turicchi J, O'Driscoll R, Horgan G, Duarte C, Palmeira AL, Larsen SC, Heitmann BL, Stubbs J / 2020 / PLoS One 15(4):e0232152
- **DOI / PMID:** 10.1371/journal.pone.0232152 / PMID 32353079 (Europe PMC ile doğrulandı; PMCID PMC7192384, CC-BY OA)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 2–6 + Tablo 1–4 + Results metni okundu; 2026-11-04)
- **Supplement okundu mu:** kısmen (S2–S4 Tablo atıfları metin-içi; ANOVA detay hücreleri çekilmedi — sayı uydurulmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA195-K5b alt-oturum (toplayıcı; hüküm ana oturumun)

## SINIFLANDIRMA
- **D kodu:** D3 (öneri — insan, prospektif-gözlemsel kohort; NoHoW kilo-koruma denemesinin serbest-yaşam akıllı-tartı verisi; müdahale-etkisi değil ritim-deseni analizi) · nihai hüküm ana oturumun
- **E kodu:** E4 (öneri — maruziyet ajanı/doz yok; gözlenen doğal tartı ritmi; tartı + LOESS-detrending) · nihai hüküm ana oturumun
- **İlgili katman(lar):** L1 (organizma düzeyi tartı-sinyali / ölçüm-gürültüsü)
- **İlgili hipotez kartı/kartları:** ana oturum belirleyecek (VA195; bireysel-k / Hall-k yorumlanabilirliği)
- **Rakip model bağlantısı:** M-EBM (bireysel-düzey kullanıma karşı — grup-ortalamayı değil, bireysel-eğri okumasını vurur)

## TASARIM
- **Model sistemi:** insan yetişkin, kilo-kaybı sonrası koruma programındaki serbest-yaşam katılımcıları (3 ülke: Danimarka/Portekiz/İngiltere; kadın ~%69–70)
- **n:** haftalık analiz 1.421 / tatil (Noel) analizi 1.062 / mevsimsel analiz 1.242 ; **biyolojik replikat** katılımcı / teknik replikat yok (günde ilk tartı alındı)
- **Süre:** katılımcı-başına ort. 566–607 gün (Tablo 1); katılımcı-başına 220–262 tartı noktası
- **Maruziyet / müdahale:** yok (bu kayıt için); desen haftanın-günü / Noel / mevsim pencerelerine göre modellendi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (birey-içi detrended-sapma; LOESS-trend çıkarıldı)
- **Randomizasyon:** yok (NoHoW kaynak denemesi randomize, bu analiz gözlemsel-deseni) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** trendden-arındırılmış (detrended) rölatif ağırlık sapması (haftalık/Noel/mevsimsel)
- **Ölçüm yöntemi:** ev akıllı-tartısı (katılımcı-günlük, standardize-protokolsüz serbest-yaşam); LOESS ile trend-ayrıştırma
- **Kayıt (registry) no ve protokol uyumu:** NoHoW Horizon 2020 no. 643309; ritim-sonlanımları kayıtlı RKÇ sonlanımı değil (tanımlayıcı)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Değer (ort ± dağılım) | Mutlak karşılık (~84 kg bazda) | Kaynak (Fig/Tab) |
|---|---|---|---|
| Bazal ağırlık, haftalık analiz | 84,4 ± 0,4 kg (ort ± SE) | — | Tablo 1 |
| Bazal ağırlık, tatil / mevsimsel analiz | 84,2 ± 0,5 / 84,1 ± 0,5 kg | — | Tablo 1 |
| Haftalık dalgalanma genliği, tüm grup | ~%0,35 (tepe-çukur) | ~0,30 kg | Results metni + Fig 4 |
| Haftalık ritim, erkek / kadın | %0,41 / %0,29 | ~0,35 / ~0,24 kg | Results metni + Fig 4A |
| Hafta-içi uçlar | en yüksek Pazartesi+Pazar, en düşük Cuma (hafta-içi düşüş) | — | Results metni + Fig 4 + Tablo 2 |
| Noel dönemi artışı, tüm grup | %1,35 (±1,74) | ~1,14 kg | Results metni + Fig 5 + Tablo 3 |
| Noel artışı, erkek / kadın | %1,30 (±1,67) / %1,37 (±1,79) | ~1,09 / ~1,15 kg | Results metni + Fig 5A |
| Noel-sonrası kalıntı (Mart'a kadar) | Noel-öncesine göre ≥%0,35 yüksek kaldı | ~≥0,29 kg | Results metni + Fig 5 |
| Mevsimsel dalgalanma, tüm grup | yılda ~%0,8 | ~0,67 kg | Results metni + Fig 6 + Tablo 4 |
| Tartı sıklığı seyri | ~4/hafta → ~2,5/hafta (2 yılda düşüş) | — | Fig 3 |

- **Dağılım ölçüsü:** sürekli değişkenler ort ± SE (Tablo 1–4); Noel-artışı ort (±SD)
- **Baz değer (baseline) ve mutlak ölçek (K8):** ~84 kg; %0,35 ≈ 0,30 kg, %1,35 ≈ 1,14 kg, %0,8 ≈ 0,67 kg (K8 dönüşümü bu kayıt içinde)
- **Doz–yanıt (K4):** uygulanamaz (gözlemsel ritim; doz yok)
- **Zaman seyri:** hafta-içi monoton düşüş (Pzt→Cuma); Noel piki Ocak-2.gün; yaz-kış ~%0,8 salınım
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** analiz-bazında n düşüşü (1.421→1.062/1.242); ele alınışı (imputasyon/ITT) raporlanmadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 4 (gün-gün detrended sapma + ülke/BMI/yaş panelleri), Fig 5 (Noel-eğrisi + ülke panelleri), Fig 6 (mevsim-eğrisi); S2–S4 ANOVA hücreleri çekilmedi

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bireysel tartı eğrisinin "sinyal" sayılan kısmı, düzenli ve kaçınılmaz bir gürültü tabanına gömülüdür: haftada ~0,3 kg ritmik salınım + Noel'de ~1,1 kg basamak + yılda ~0,7 kg mevsim-dalgası (n>1.000, 3 ülke, 2-yıllık seri). 84 kg bireyde <%5/12-hafta plato eşiği (~4,2 kg) ile kıyaslandığında haftalık ritim eşiğin ~%7'si, Noel basamağı ~%27'sidir — kısa-pencereli bireysel-k/Hall-k eğim okuması bu bandın altında ezilir.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Uzun-dönem enerji dengesinin bireyde hiç okunamayacağını göstermiyor — LOESS-trend uzun-dönemde izlenebilir; vurulan şey haftalar-mertebesi bireysel-hız (k) kestirimidir. Su-bölmesi ayrıştırmıyor (detrended-sapmanın su/gıda-içeriği payı ölçülmedi).
- **Nedensellik etiketi (K6):** KORELE (tanımlayıcı ritim; müdahale yok) · **Gerekçe:** hafta-günü/Noel/mevsim → detrended-sapma ilişkisi, manipülasyon yok
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (nedensel yön iddiası yok)
- **İnsana çeviri mesafesi:** doğrudan insan serbest-yaşam tartısı; ancak kilo-koruma kohortu (aktif kilo-kayıp fazı değil) ve standardize-olmayan ev-tartısı

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Hafta-içi ~%0,35 dalgalanma (hafta-sonu alımı + hafta-içi düşüşü); Noel'de ~%1,35 artış ve sonraki aylarda tam telafi yok; desen tüm gruplarda tekrarlanabilir; kilo-yönetimi Noel/hafta-sonu dönemlerine hedeflenmeli.
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazarlar bireysel-k/model-fit iddiasında bulunmuyor; bu kaydın "gürültü-bandına-gömülme" çıkarımı bizim yorumumuzdur, yazar-hükmü değildir.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ev-tartısı standardize değil (gün-içi saat, giysi, hidrasyon kontrolsüz); LOESS-span seçimi rapor-gövdesinde sayısal değil (S2 Fig'e havale); kayıp-veri/imputasyon raporlanmadı; kompozisyon (su/yağ) ayrımı yok
- **İstatistik sorunları:** çoklu-grup ANOVA (gün×cinsiyet×ülke×BMI×yaş) — düzeltme S-tablolarda, gövdede belirtilmedi; Fig 4–6 SE-bantları küçük-n alt-gruplarda dar görünebilir
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Horizon 2020 NoHoW (no. 643309); bildirilen COI yok
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu makalede yok; NoHoW-içi 3 analiz-penceresi yön-uyumlu; dış-kohort tekrarı raporlanmadı

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia-defteri satır no — ana oturum işleyecek
- **Bu çalışmanın zayıflattığı iddia(lar):** "haftalar-mertebesi bireysel tartı-eğiminden bireysel enerji-açığı/hız-sabiti (k) okunur" — zayıflatır (ritmik taban ~0,3 kg/hafta + ~1,1 kg Noel basamağı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Bhutani 2017 2-hafta kompozisyon (repo-içi VA195 kaydı ile çakışma-kontrolü); Hall & Chow 2011 bireysel-CI (bu turun 2. kaydı); Biltoft-Jensen 2023 öz-bildirim-DLW (bu turun 3. kaydı)
- **Açtığı veri açığı:** tartı + eşzamanlı TBW-izotopu ile su-düzeltmeli bireysel-k kestirimi yok

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=TITLE_ABS:(plateau OR stall) AND TITLE_ABS:(weight OR "weight loss")
   AND TITLE_ABS:(noise OR "measurement error" OR artifact OR "scale fluctuation")
  &format=json&pageSize=100&resultType=core
# hitCount=14 (2026-11-04) — 14/14 elendi, insan kilo-platosu isabeti 0

GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1371/journal.pone.0232152&format=json&resultType=core
# hitCount=1 · PMID 32353079 · PMCID PMC7192384
# Tablo 1 (n + baz ~84 kg) + Results (0.35% / 1.35% / 0.8%) + Fig 4-6 bu kayda alindi
# S2-S4 ANOVA hucreleri BORC — sayi uydurulmadi
```
