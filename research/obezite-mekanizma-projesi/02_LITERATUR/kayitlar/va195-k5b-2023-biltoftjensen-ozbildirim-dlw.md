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
- **hitCount:** **14** — 14/14 başlık elendi, insan kilo-platosu isabeti 0 (bkz. turun 1. kaydı; dizge-sıfırı).
- **Bu kaydın seçimi:** hedefli tamamlayıcı çekiş — `EXT_ID:36805853` Europe PMC REST hitCount=1 (PMID 36805853, PMCID PMC10511678, CC-BY OA). Bireysel-k girdisi olan öz-bildirim-alımın DLW-karşısı çöküşünü Fig/Tab-düzeyinde verdiği için seçildi. Fig 2–3 + Tablo 1–3 + Abstract sayıları çıkarıldı.
- **Tekrar-üretim URL'si (görev dizesi):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3A%28plateau%20OR%20stall%29%20AND%20TITLE_ABS%3A%28weight%20OR%20%22weight%20loss%22%29%20AND%20TITLE_ABS%3A%28noise%20OR%20%22measurement%20error%22%20OR%20artifact%20OR%20%22scale%20fluctuation%22%29&format=json&pageSize=100&resultType=core`
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** Validation of the 2 × 24 h recall method and a 7-d web-based food diary against doubly labelled water in Danish adults
- **Yazarlar / yıl / dergi:** Biltoft-Jensen A, Ygil KH, Knudsen L, Matthiessen J, Fagt S, Trolle E, Nielsen TH, Hansen DM, Licht CL, Martens M, Hambly C, Speakman JR, Christensen T / 2023 / Br J Nutr 130(8):1444–1457
- **DOI / PMID:** 10.1017/S0007114523000454 / PMID 36805853 (Europe PMC ile doğrulandı; PMCID PMC10511678, CC-BY OA)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Fig 2–3 + Tablo 1–3 okundu; 2026-11-04)
- **Supplement okundu mu:** hayır (ek dosya yok; MSM-duyarlılık metin-içi)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA195-K5b alt-oturum (toplayıcı; hüküm ana oturumun)

## SINIFLANDIRMA
- **D kodu:** D3 (öneri — insan, çapraz-tasarım (sıra-randomize) yöntem-doğrulama; serbest-yaşam + DLW-referans + tartı-stabilitesi; müdahale yok) · nihai hüküm ana oturumun
- **E kodu:** E1 (öneri — eser-izotop DLW doğrudan-insan aralığında; 7-gün FD + 2/3×24-h DR aynı-bireyde) · nihai hüküm ana oturumun
- **İlgili katman(lar):** L1 (alım-ölçüm-hatası / enerji dengesi girdisi)
- **İlgili hipotez kartı/kartları:** ana oturum belirleyecek (VA195; bireysel-k girdisi olarak öz-bildirim-alım)
- **Rakip model bağlantısı:** M-EBM (girdi-kanalına karşı — I-girdisi çökerse bireysel-fit yorumlanamaz)

## TASARIM
- **Model sistemi:** insan yetişkin, serbest-yaşam Danimarka örneklemi (18–60 yaş; 52 erkek / 68 kadın; BKİ>25 %38 erkek, %31 kadın)
- **n:** toplam 120 (2×24-h DR) / 115 (3×24-h DR); 7-gün FD tümünde ; **biyolojik replikat** 120 katılımcı / teknik replikat yok (tek-DLW dönemi)
- **Süre:** ~4 hafta serbest-yaşam (Eylül–Ekim 2017); 7-gün FD + 3×24-h DR (≥1 hafta-aralıklı, hafta-günleri dengeli) + 10-gün idrar + 21. gün nokta
- **Maruziyet / müdahale:** yok (doğrulama; sıra-randomize: önce-FD / önce-DR)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** referans = DLW-TEE (enerji-dengesi varsayımıyla gerçek-alım vekili); ağırlık-stabilitesi eşzamanlı-tartıyla doğrulandı
- **Randomizasyon:** var (başlangıç-yöntemi sıra-randomizasyonu) · **Körleme:** DLW-analizi kör (blind, Aberdeen); katılımcı/uygulayıcı kör-değil
- **Birincil sonlanım (önceden belirlenmiş):** bildirilen-EI (3 yöntem) vs DLW-TEE (ortalama-fark + korelasyon + Bland-Altman + Black-Cole sınıflaması)
- **Ölçüm yöntemi:** EI = web-tabanlı 7-gün FD (foto-porsiyon) + USDA-AMPM-tabanlı 2/3×24-h DR (yüz-yüze+telefon); TEE = DLW (2-havuz Speakman, izotop-seyreltme); PAEE = TEE − Henry-BMR
- **Kayıt (registry) no ve protokol uyumu:** etik-onay (Kopenhag + Veri-Koruma no. 17006825); kayıtlı-protokol no raporlanmadı

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — bu bölüm uygulanamaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Değer (ort ± dağılım) | Fark / oran | Kaynak (Fig/Tab) |
|---|---|---|---|
| TEE-DLW, tüm grup | 11,5 MJ/gün (%95 CI 11,0–12,0) [=2.749 kcal/gün] | — | Tablo 3 |
| EI 7-gün FD, tüm grup | 9,5 MJ/gün (9,0–9,9) [=2.271 kcal/gün] | TEE-farkı −2,0 (−2,5,−1,5) MJ/gün, p<0,01 | Tablo 3 + metin |
| EI 7-gün FD / TEE oranı | %84 (80–88); eksik-bildirim −%16 (−20,−12) | −478 kcal/gün (1 MJ=239 kcal) | Tablo 3 |
| EI 2×24-h DR, tüm grup | 11,5 MJ/gün (10,8–12,2) | TEE-farkı 0,0 (−0,6,+0,6) MJ/gün (≈±143 kcal) | Tablo 3 + metin |
| EI 2×24-h DR / TEE oranı | %102 (96–108) | grup-ortalamada yansız | Tablo 3 |
| Pearson r (EI:TEE) 7-gün FD | 0,44 (0,29–0,58); erkek 0,34 / kadın 0,16 (kadında ns) | yöntemler-arası fark ns | Tablo 3 + Fig 2 |
| Pearson r (EI:TEE) 2×/3×24-h DR | 0,43 (0,28–0,57) / 0,44 (0,28–0,58) | zayıf-orta, FD ile eşdeğer | Tablo 3 + Fig 2 |
| Yetersiz-bildiren oranı (Black-Cole %95 CL) | 7-gün FD %34 / 2×24-h DR %4 | eşikler: FD EI:TEE<0,73; 2×DR <0,62 | Abstract + Methods + Results |
| Bland-Altman uyum-sınırları | ±%50 (±5 MJ/gün ≈ ±1.195 kcal/gün) — FD + MSM-düzeltilmiş-DR | bireysel-hata grup-yansızlığını ezer | Results metni + Fig 3A–C |
| Ağırlık-değişimi (stabilite-kontrolü) | FD-dönemi −0,1±0,9 kg; DR-dönemi +0,2±1,0 kg; toplam +0,4±1,1 kg | ağırlık-stabil → fark yanlış-bildirimdir | Tablo 3 |
| Baz ağırlık | 73,5±12,4 kg (erkek 81,5±10,2 / kadın 67,3±10,2) | — | Tablo 1 |

- **Dağılım ölçüsü:** grup-ortalamalar %95 CI; ağırlıklar ort±SD; r-değerleri %95 CI; LOA Bland-Altman
- **Baz değer (baseline) ve mutlak ölçek (K8):** baz ~73,5 kg; TEE ~2.749 kcal/gün; FD-açığı ~478 kcal/gün; bireysel-LOA ~±1.195 kcal/gün (K8 dönüşümleri bu kayıt içinde)
- **Doz–yanıt (K4):** uygulanamaz (tek-serbest-diyet; 3. DR ek-faydası yok: 2×≈3×)
- **Zaman seyri:** 7-gün FD + 3×24-h DR aynı ~4-hafta penceresinde; gün-dağılımı dengeli (Tablo 2)
- **Etki büyüklüğü (standardize):** raporlanmadı
- **Dropout / kayıp veri:** 120→115 (3×DR'de 2 eksik-telefon + 3 güç-kesintisi kaybı); aykırı-değerler tutuldu (sonuç-değişmedi)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 (TEE-EI saçılımı, 3 yöntem), Fig 3 (3 Bland-Altman; MSM-düzeltilmiş panel dahil); Tablo 2 (gün-dağılımı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bireysel-k/Hall-k fitlerinin I-girdisi serbest-yaşamda çökmüştür: en-yaygın-girdi (7-gün FD) −478 kcal/gün yanlı + %34 yetersiz-bildiren + kadınlarda r≈0,16 (sıfır). En-iyi-girdi (2×24-h DR) grupta yansız görünür ama bireysel-LOA ±1.195 kcal/gün — tipik-kilo-kayıp-açığı (~500 kcal/gün) bandın yarısıdır. Ağırlık-stabil (+0,4±1,1 kg) iken gap sürer: fark az-yeme değil, yanlış-bildirimdir. Seyrek-klinik-tartı + öz-bildirim-I ile bireysel-hız (k) kestirimi, girdi-hatası > sinyal koşulundadır.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Tüm-I-yöntemlerinin çöktüğünü göstermiyor — 2×24-h DR grup-ortalamada doğru + MSM ile LOA FD-düzeyine iner; vurulan şey **bireysel-düzey I-girdisidir**, ulusal-anket grup-ortalaması değil. Obez-ağırlıklı-genellenebilirlik sınırlı (örneklem BKİ>25 azınlıkta; sınıf-III-obezite n belirtilmedi).
- **Nedensellik etiketi (K6):** KORELE (yöntem-uyum; nedensel müdahale yok) · **Gerekçe:** bildirilen-EI vs DLW-referans karşılaştırması
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil
- **İnsana çeviri mesafesi:** doğrudan insan serbest-yaşam DLW-doğrulaması; kısıt: Danimarka-örneklemi, eğitim-yanlılığı (uzun-eğitim ~%45), tek-DLW-dönemi

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** 2×24-h DR mevcut-7-gün-FD'den daha-iyi (grup-yansız, yetersiz-bildirim %4 vs %34); MSM-kullanımı LOA'yı iyileştirir; pedometre-adımı + öz-bildirim-MVPA PAEE'nin iyi-yordayıcısıdır (r 0,44 / 0,58).
- **Veriyle uyumlu mu:** evet (grup-kısmı) · **Fark nerede:** yazar "daha-iyi" derken grup-yansızlığı kasteder; bireysel-LOA (±%50) yazar-metininde de kabul edilir ve bu kaydın bireysel-karşıtı hükmünü destekler, yazarın-lehte grup-hükmünü devralmaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** tek-DLW-dönemi (gün-içi CV %8,2 varsayımı Black-Cole'dan); FD-porsiyonları jenerik-reçeteli (marka/pişirme-detayı yok); DR-görüşmeci-etkisi (sosyal-istenirlik) ölçülmedi; PAEE BMR-formülüne-bağımlı (Henry)
- **İstatistik sorunları:** kadın-FD r=0,16 ns alt-grup (n=68); aykırı-değer duyarlılığı raporlandı (değişmedi — güçlü-yan); çoklu-korelasyon düzeltmesiz (ana-hüküm LOA-genişliği, şişme-lehte-değil)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** DTU-Gıda-Enstitüsü + EFSA-EU-Menü bağlamı; bildirilen COI yok
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu makalede yok; AMPM-DLW zinciri (Rhaman-2013 benzeri %11-eksik) yön-uyumlu; düzeltme (erratum PMID 38832516) sonuç-değiştirmedi

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** iddia-defteri satır no — ana oturum işleyecek
- **Bu çalışmanın zayıflattığı iddia(lar):** "öz-bildirim-alım bireysel-k/Hall-k fitine girdi-olur" — zayıflatır (FD −478 + %34 + LOA ±1.195; en-iyi-DR bile bireysel-band ~±1.195)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Howes 2024 sınıf-III-obezite derlemesi (PMID 38348552, temsil-%3,5 uyarısı); Storz 2025 NHANES 18.150-kişi eksik-bildirim (PMID 41127032, düşük-kalorili %38,84)
- **Açtığı veri açığı:** obez-ağırlıklı + sınıf-III-içeren seri-DLW + su-düzeltmeli-tartıda bireysel-k dış-doğrulaması yok

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:36805853&format=json&resultType=core
# hitCount=1 · PMID 36805853 · PMCID PMC10511678
# Tablo 3 (TEE 11.5 / FD 9.5 / fark -2.0 / %84 / r 0.44; DR 11.5 / fark 0.0 / %102)
# + Fig 3 (LOA ±%50 ±5MJ) + agirlik-stabilitesi (+0.4±1.1kg) bu kayda alindi
# Supplement yok; MSM-detayi metin-ici — sayi uydurulmadi
```
