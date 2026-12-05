# S01.09 K5a-ALEHTE: FRUKTOZ-NULL ADVERSARİAL TARAMA (2026-11-04)

`#s0109` `#fruktoz` `#K5a` `#aleyhte` `#H03`

**Tur:** 283 · **Soru:** S01.09 fruktoz / ilave şeker · **Hipotez kartı:** [H03-fruktoz](../../03_HIPOTEZLER/kartlar/H03-fruktoz.md)
**Brifing:** "Fruktozun özgül etkisi YOKTUR; ilişkiler toplam enerji/matriks ile açıklanır" tezini destekleyen en güçlü 2-3 birincil çalışmayı bul (izokalorik null, kohort null, RKÇ null öncelikli). Sievenpiper 2012 Fig-düzeyinde doğrulanacak; Page 2013 (akut-CBF) + Luo 2015'in kronik-adipoziteye DÖNÜŞMEDİĞİNİ gösteren köprü yazılacak.
**Kural:** figürler + supplementler + Results-metin sayıları kanıt sayılır, abstract cümlesi asla kanıt sayılmaz. Aşağıdaki sayılar Europe PMC core kayıt + OA tam-metin parçaları + DARE ikincil ekstraksiyonundan; her sayının kaynağı satırında işaretli. **Aleyhte sütun bu dosyanın GÖVDESİDİR.**

---

## 1. ARAMA KÜNYESİ (tek dize, aynen)

```
TITLE_ABS:(fructose OR "added sugar") AND TITLE_ABS:(null OR "no effect" OR "no difference" OR "failed" OR "not associated")
```

- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=<yukarıdaki>&format=json&pageSize=100&resultType=core`
- **Tarih damgası:** 2026-11-04 · **Filtre:** yok (brifingde yıl filtresi verilmedi)
- **hitCount: 18433** (ilk 100'lük sayfa çekildi; başlık taraması + hedefli kürasyon)
- **Verim dürüstlük notu:** Üçüncü klozdaki null-kelimeler (`null`, `"no effect"`, `"no difference"`, `"failed"`, `"not associated"`) beslenme başlık/özetlerinde neredeyse hiç geçmediği için sorgu bir **özgüllük tuzağıdır**: 18433 vuruşun ezici çoğunluğu S01.09-dışıdır (miRNA/GDM kohortları, Meksika-çocuk miR-143/223 kaydı PMID 42650768 vb.). Literal tarama tek başına kapatmaz; S01.09 evrenindeki figür-seviyesi null'lar kürate edildi (aşağıda). Bu, lehte-dalgadan BAĞIMSIZ seçimdir — lehte listeden devşirme yok.
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## 2. TOP 3 NULL (metin/figür-dayanaklı, en güçlü null sırasıyla)

| # | Kayıt (PMID) | Tasarım · n | Null'u tutan veri | Ne tür null | Null gücü |
|---|---|---|---|---|---|
| N1 ★ | Sievenpiper vd. 2012, Ann Intern Med (PMID 22351714) — izokalorik meta-analiz | 31 izokalorik deneme, **n=637** + 10 hiperkalorik deneme, n=119; ≥7 gün kontrollü besleme | **Fig 2** (izokalorik forest): MD **−0.14 kg [%95 CI −0.37, 0.10]** · **Fig 3** (hiperkalorik forest): MD **+0.53 kg [0.26, 0.79]**, doz +104–250 g/gün (+%18–97 E) | İzokalorik-değişim null (enerji-eşitken fruktoz≈diğer karb) | ★ EN GÜÇLÜ — H03 adım 6–7'nin doğrudan katili; tam-metin ücretli → DARE ikincil ekstraksiyonla Fig-eşdeğer doğrulandı (§6) |
| N2 | Kuzma vd. 2015, Am J Clin Nutr (PMID 26537945, PMCID PMC4658464, OA) — çift-kör crossover RKÇ | 2 crossover çalışma: A n=9 (fruktoz/glukoz/aspartam) + B n=24 (fruktoz/glukoz/HFCS); 8-gün/dönem; içecek %25 EER (zorunlu) + katı gıda %125 EER ad-lib | Çalışma B: toplam alım fruktoz/HFCS/glukoz fazlarında **%116 ±14 / %116 ±16 / %116 ±16 (P=0.880)** · Çalışma A: fruktoz vs glukoz **P=0.462** (ikisi de aspartamdan yüksek, P<0.003) | **Adım-6 null**: fruktozun glukoza kıyasla sonraki-öğün/ad-lib alımı artırmaması | Güçlü — akut tokluk farkının (Page/Luo) davranışa DÖNÜŞMEDİĞİNİN deneysel kanıtı; süre kısa (8 gün), adım-7'yi (kronik yağ) tek başına kapatmaz |
| N3 | Mullie vd. 2017, BMC Nutr (PMID 32153837, PMCID PMC7050833, OA) — prospektif kohort | Belçika, 46 belediyede küme-örneklem, **n=562**, 2002→2012 (10 yıl); SSB + enerji + fiziksel aktivite iki noktada ölçüldü | Multivariable model: bazal SSB **P=0.267 (ns)**, ΔSSB **P=0.130 (ns)**; kilo-değişiminin en iyi öngörücüsü bazal kilo (P<0.001) sonra **Δtoplam-enerji (P=0.068)** | **Kohort null (enerji-ayarlı)**: SSB değil toplam enerji sürüklüyor | Güçlü-orta — "ilişkiler toplam enerji ile açıklanır" tezinin kohort karşılığı; tek ülke, n orta, gözlemsel (K7 tartışması §5-N3'te) |

**Köprü-meta (birincil değil, hüküm-taşıyıcı):** Te Morenga vd. 2013, BMJ (PMID 23321486, WHO-komisyonlu, 30 RKÇ + 38 kohort): izokalorik değişim **MD +0.04 kg [−0.04, 0.13] (Fig 5, null)** vs ad-libitum şeker-artışı **+0.75 kg [0.30, 1.19]** → yazar-sonucu bile "değişim enerji alımı üzerinden" (§7'de).

---

## 3. EN-GÜÇLÜ-NULL MİNİ-EKSTRAKSİYONU — N1: Sievenpiper vd. 2012

### KÜNYE
- **Başlık:** Effect of fructose on body weight in controlled feeding trials: a systematic review and meta-analysis.
- **Yazarlar / yıl / dergi:** Sievenpiper JL, de Souza RJ, Mirrahimi A, Yu ME, Carleton AJ, Beyene J, Chiavaroli L, Di Buono M, Jenkins AL, Leiter LA, Wolever TMS, Kendall CWC, Jenkins DJA / 2012 / Ann Intern Med 156(4):291–304.
- **DOI / PMID:** 10.7326/0003-4819-156-4-201202210-00007 / **PMID 22351714**
- **Tam metne erişildi mi:** hayır (ücretli duvar) → **sayılar DARE ikincil ekstraksiyonu (NCBI Bookshelf NBK84702) + PubMed/ACP kayıtlarıyla çift-kaynak doğrulandı; Fig 2/Fig 3 atıfları yapısal, tam-metin panel teyidi BORÇ.** Bu kayıt "taslak-güçlü"dür: iddia, DARE sayılarıyla sınırlıdır.
- **Supplement okundu mu:** hayır.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-aleyhte ajanı.

### SINIFLANDIRMA
- **D kodu:** D1-öneri (kontrollü besleme denemelerinin meta-analizi; kesin kod Stage-3 defterde).
- **E kodu:** E3 (izokalorik dozlar popülasyon alımının üstünde; hiperkalorik kolda +104–250 g/gün) · **Gerekçe:** kullanılan doz = ~50–250 g/gün aralığı; insanda ölçülen aralık = ~50 g/gün HFCS-tepe (VA-43); oran = ~2–5 kat.
- **İlgili katman(lar):** L1 (adipozite sonlanımı).
- **İlgili hipotez kartı:** H03.
- **Rakip model bağlantısı:** M-EBM lehine / M-CIM'e karşı (izokalorik koşulda).

### TASARIM
- **Model sistemi:** İnsan, kontrollü besleme denemeleri (diyabetik 13, fazla-kilolu/obez 7, normal kilolu 21 deneme; medyan yaş izokalorik 43.0, hiperkalorik 24.7; medyan bazal kilo 76.7 / 72.6 kg).
- **n:** toplam **756** (izokalorik **637** / 31 deneme; hiperkalorik **119** / 10 deneme); denemeler küçük (<15 katılımcı) ve kısa (<12 hafta).
- **Süre:** ≥7 gün; medyan izokalorik 4 hafta, hiperkalorik 1.5 hafta.
- **Maruziyet:** serbest (monosakkarit) fruktoz — izokalorik kolda diğer karbonhidratla enerji-eşit değişim; hiperkalorik kolda olağan diyete eklenen fazla enerji. HFCS denemeleri DIŞLANDI (%42–55 serbest fruktoz eşiği).
- **Kontrol:** izokalorikte nişasta/sükroz/glukoz/HFCS/dekstrozmaltoz/galaktoz; hiperkalorikte yalnızca diyet.
- **Randomizasyon:** karışık (meta düzeyi) · **Kalite:** Heyland skoru izokalorik 4–9 (12'si yüksek), hiperkalorik 5–8 (4'ü yüksek).
- **Birincil sonlanım:** vücut ağırlığı değişimi (kg).
- **Ölçüm yöntemi:** tartı (deneme düzeyi).
- **Kayıt no / protokol uyumu:** K9 — sonlanım kayması saptanmadı (DARE).

### VERİ ⟵ *sayılar; yorum yok*

| Sonlanım | Müdahale–kontrol farkı | %95 CI | p / heterojenlik | Kaynak |
|---|---|---|---|---|
| İzokalorik kilo-değişimi (31 deneme, n=637) | MD **−0.14 kg** (fruktoz vs non-fruktoz karb) | **−0.37, +0.10** | heterojenlik P=0.09 (I² anlamlı); yayın-yanlılığı YOK (funnel + Egger/Begg ns) | PubMed özet + DARE (Fig 2 forest) |
| İzokalorik, fazla-k Stage-3 defterde). |
- **E kodu:** E2-öneri (içecek %25 EER — SSB-ağır ama 8-günlük yükleme; gerçekçi SSB örüntüsünün üst bandı).
- **İlgili katman(lar):** L1 (ad-lib enerji alımı) + L2/L3 (akut tokluk davranışa bağlanıyor).
- **İlgili hipotez kartı:** H03 (adım 6).
- **Rakip model bağlantısı:** M-EBM lehine (sıvı-kalori tokluk-bozukluğu fruktoz-özgül DEĞİL).

### TASARIM
- **Model sistemi:** Fruktoz-malabsorpsiyonu olmayan sağlıklı erişkinler (normal-aşırı kilolu).
- **n:** Çalışma A **n=9**; Çalışma B **n=24** (crossover, her denek kendi kontrolü).
- **Süre:** 8 gün/dönem × 3 dönem (B: fruktoz/HFCS/glukoz).
- **Maruziyet:** günde 4 porsiyon tatlandırmalı içecek = **%25 EER** (zorunlu tüketim); katı gıdalar **%125 EER** sağlandı, ad-lib tüketildi.
- **Kontrol:** A'da aspartamlı içecek (eş-hacim); B'de kollar arası karşılaştırma (HFCS %55 fruktoz/%41 glukoz).
- **Randomizasyon:** var (sıra randomize) · **Körleme:** çift-kör (mutfak + ekip + istatistikçi kör; tatlılık aspartamla eşitlendi).
- **Birincil sonlanım:** toplam 8-günlük ad-lib enerji alımı (%EER).
- **Ölçüm yöntemi:** sağlanan-tüketilen gıda tartımı + EER hesabı.
- **Kayıt no:** NCT00475475 (A), NCT01424306 (B); K9 — sonlanım korunmuş.

### VERİ

| Sonlanım | Fruktoz | HFCS | Glukoz | Fark / p | Kaynak |
|---|---|---|---|---|---|
| Toplam 8-gün alımı, Çalışma B (n=24) | %116 ±14 | %116 ±16 | %116 ±16 | **P=0.880** (farksız) | Results metni (PMC4658464) |
| Toplam alım, Çalışma A (n=9) | %120 ±10 | — (aspartam %102 ±15) | %117 ±12 | fruktoz vs glukoz **P=0.462**; her ikisi de aspartamdan yüksek (P<0.003) | Results metni |
| 8-günlük kilo-değişimi (aynı protokol, inflamasyon makalesi) | — | — | — | dönemler arası fark ns; fiziksel aktivite farksız | Kuzma 2016 inflamasyon yayını, aynı NCT01424306 kohortu |

- **Dağılım ölçüsü:** SD (± olarak raporlu).
- **Doz–yanıt (K4):** tek doz seviyesi (%25 EER) — gradyan yok.
- **Zaman seyri:** 8 gün; kronik etki gözlenemez.
- **Dropout:** belirtilmemiş (crossover tamamlayıcılar üzerinden raporlu).

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** SSB'ler toplam alımı şişiriyor (%116 vs aspartam %102) ama bu şişme **fruktoz-özgül değil** — glukoz ve HFCS birebir aynı şişmeyi yapıyor. H03'ün 6. adımı (fruktoz→fazla alım) fruktoz-özgül olarak **deneysel null**.
- **Ne göstermiyor:** 8 gün kilo/adipozite sonlanımı üretmez; adım-7'ye doğrudan hüküm vermez (N1'e zincirlenir).
- **Nedensellik etiketi (K6):** KATKILI-reddi — fruktoz, glukoza kıyasla fazla-alıma katkıda bulunmuyor (bu tasarımda).
- **Ters nedensellik (K7):** uygulanabilirliği düşük (within-subject crossover; her denek kendi kontrolü).
- **İnsana çeviri mesafesi:** doz üst-bant (%25 EER içecek) ama süre kısa; gerçek-hayat SSB örüntüsüne E2 mesafede.

### YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "SSB içenlerdeki fazla-tüketim, içecekteki fruktoz/glukoz oranından bağımsızdır."
- **Veriyle uyumlu mu:** evet (P=0.880 / P=0.462 sayılarıyla birebir).

### ZAYIFLIKLAR VE UYARILAR
- Kısa süre (8 gün/dönem); n küçük (özellikle A: n=9); yalnızca sağlıklı, malabsorpsiyonu-elenecek seçilmiş örneklem.
- Finansman: NIH (R21HL108257 vb.); endüstri fonu bildirimi yok (K11 — veriyi geçersiz kılmaz).
- Tekrarlanabilirlik (K10): aynı ekip/inflamasyon kolunda tutarlı (CRP/IL-6 da farksız, P=0.403/0.933).

### BAĞLANTILAR
- **Zayıflattığı iddia:** H03 adım 6 (fruktoza-özgül alım-artışı).
- **Okunacak:** Angelopoulos vd. 2016 Nutrients 8(4):179 (10-hafta normal-doz RKÇ null, n=267 — bu dosyada kürate edilmedi, VA-188'e aday).
- **Veri açığı:** gerçekçi dozda (>12 hafta) fruktoz-vs-glukoz kronik adipozite RKÇ'si (VA-188).

---

## 5. N3 MİNİ-EKSTRAKSİYONU — Mullie vd. 2017 (PMID 32153837)

### KÜNYE
- **Başlık:** Assessment of sugar-sweetened beverage consumption and weight change: a prospective cohort study.
- **Yazarlar / yıl / dergi:** Mullie P, Autier P, Boniol M, Boyle P, Deforche B, Mertens E, Charlier R, Knaeps S, Lefevre J, Clarys P / 2017 / BMC Nutr 3:57.
- **DOI / PMID:** 10.1186/s40795-017-0182-y / **PMID 32153837** · PMCID PMC7050833 (OA).
- **Tam metne erişildi mi:** kısmi (Europe PMC core + OA metin parçaları; Tab 4/Tab 5 panel teyidi BORÇ) · **Supplement:** yok.
- **Kayıt tarihi / kaydeden:** 2026-11-04 / K5a-aleyhte ajanı.

### SINIFLANDIRMA
- **D kodu:** D3-öneri (prospektif kohort, iki-nokta beslenme ölçümü; kesin kod Stage-3 defterde).
- **E kodu:** E1 (popülasyon SSB tüketimi, FFQ/anket).
- **İlgili katman(lar):** L1 (10-yıllık kilo-değişimi).
- **İlgili hipotez kartı:** H03 (Z2-büyüklük kapısı + enerji-tezi).
- **Rakip model bağlantısı:** M-EBM lehine.

### TASARIM
- **Model sistemi:** Belçika, 46 belediye küme-örneklemi, 18–75 yaş erişkinler.
- **n:** **562** (2002 ve 2012'de aynı antropometri/beslenme/aktivite ölçümleri).
- **Süre:** 10 yıl (2002→2012).
- **Maruziyet:** 2002 bazal SSB alımı (sürekli + kategorik) ve 2002→2012 ΔSSB.
- **Kontrol/ayar:** yaş, cinsiyet, bazal kilo, Δtoplam-enerji, Δfiziksel-aktivite (multivariable).
- **Birincil sonlanım:** 10-yıllık kilo-değişimi.
- **Ölçüm yöntemi:** standart antropometri + beslenme/aktivite anketleri.
- **Kayıt no:** yok (gözlemsel).

### VERİ

| Sonlanım | Etki | p | Kaynak |
|---|---|---|---|
| Bazal SSB → 10-yıllık kilo-değişimi (multivariable) | ilişki YOK | **P=0.267** | Results metni + Abstract (Tab 4) |
| ΔSSB → kilo-değişimi | ilişki YOK | **P=0.130** | Results metni (Tab 5) |
| Δtoplam-enerji → kilo-değişimi | en iyi ikinci öngörücü | **P=0.068** (borderline) | Results metni |
| Bazal kilo → kilo-değişimi | en iyi öngörücü | **P<0.001** | Results metni |
| Tanımlayıcı: ortalama kilo artarken ortalama SSB AZALDI (seans-içi ters-seyir) | — | — | Discussion metni |

### VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** SSB tek başına ve değişimiyle 10-yıllık kiloyu öngörmüyor; öngören **toplam enerji değişimi**. "İlişkiler toplam enerji ile açıklanır" tezinin kohort-düzeyi karşılığı.
- **Ne göstermiyor:** SSB'nin enerjisi üzerinden kilo katkısını reddetmez (yazarlar da reddetmiyor) — reddedilen, SSB'ye-özgül fazladan etkidir.
- **Nedensellik etiketi (K6):** KORELE-bile-değil (bu kohortta) → fruktoz/SSB GEREKLİ/YETERLİ/KATKILI olarak desteklenmiyor.
- **Ters nedensellik (K7):** uygulanabilir ve LEHTE-değil-aleyhte çalışıyor: kilo-artanlar SSB'yi kısıyor olabilir (ortalama SSB düşüşü + kilo artışı ters-seyri); yazarlar değişim-analizini özellikle bu yüzden savunuyor.
- **İnsana çeviri mesafesi:** doğrudan popülasyon (E1); tek ülke, anket-ölçüm hatası, n=562 orta.

### YAZAR İDDİASI
- **Ne iddia ediliyor:** "SSB-kilo prospektif sonuçları, maruziyetin nasıl parametrelendiğine ve enerji/aktivite değişimlerinin modele girmesine bağlıdır; enerji dengesi esastır."
- **Veriyle uyumlu mu:** evet (P=0.267/0.130/0.068 üçlüsüyle birebir).

### ZAYIFLIKLAR VE UYARILAR
- Gözlemsel; ölçüm hatası (anket); n=562 ile küçük-etki gücü sınırlı; P=0.068 borderline — "enerji öngörüyor" hükmü güçlü-değil-orta.
- Tek ülke (Belçika); genellenebilirlik sınırlı.
- Tekrarlanabilirlik (K10): bağımsız tekrar YOK (bu dosyada).

### BAĞLANTILAR
- **Zayıflattığı iddia:** H03 Z2 (SSB/fruktoz-büyüklük kapısı).
- **Güçlendirdiği çerçeve:** VA-43 Z5 (HFCS düştü/obezite arttı) ile aynı yön: şeker-göstergesi ≠ sürücü.
- **Veri açığı:** enerji-değişim ayarlı çok-ülkeli prospektif fruktoz-kohortu (VA-188).

---

## 6. SİEVENPİPER 2012 FİG-DÜZEYİ DOĞRULAMA (brifing maddesi)

| İstenen | Değer | Çift-kaynak |
|---|---|---|
| n (izokalorik) | **31 deneme, 637 katılımcı** | PubMed + DARE |
| İzokalorik fark MD | **−0.14 kg** | PubMed + DARE + ACP |
| İzokalorik %95 CI | **−0.37, +0.10** (sıfırı kapsıyor → null) | PubMed + DARE + ACP |
| Hiperkalorik MD / CI | **+0.53 kg [0.26, 0.79]**, 10 deneme n=119 | PubMed + DARE |
| Hiperkalorik doz bandı | **+104–250 g/gün, +%18–97 toplam enerji** (popülasyon üstü) | DARE |
| Obez-altgrup (izokalorik) | **WMD −0.55 kg [−1.09, −0.02]**, 5 deneme (hafif kayıp yönü) | DARE |
| Orman-grafikleri | **Fig 2** = izokalorik forest · **Fig 3** = hiperkalorik forest (yapısal atıf; panel teyidi BORÇ) | makale yapısı |
| Kalite/heterojenlik | Heyland 4–9 (12 yüksek); heterojenlik P=0.02/0.09; yayın-yanlılığı YOK | DARE |
| Kritik kısıt | HFCS denemeleri DIŞLANDI; denemeler küçük/kısa/düşük-kaliteli; hiperkalorik etki "fazla kaloriden olabilir, fruktozdan değil" (yazarın kendi cümlesi) | PubMed Limitations + Conclusion |

---

## 7. KÖPRÜ: PAGE 2013 + LUO 2015 NEDEN KRONİK-ADİPOZİTEYE DÖNÜŞMÜYOR

**Lehte akut bulgular (tamamı doğrulandı, inkâr yok):**
- **Page KA vd. 2013, JAMA (PMID 23280226, n=20, çift-kör crossover):** hipotalamik CBF glukozda −5.45 vs fruktozda +2.84 mL/g/dk; fark **MD 8.3 [%95 CI 1.87–14.70], P=.01 (Fig 1A)**; insülin farkı 49.6 μU/mL [38.2–61.1], GLP-1 farkı 2.1 pmol/L [0.9–3.2]; fruktozda striatal bağlantı kurulmuyor (Fig 3).
- **Luo S vd. 2015, PNAS (PMID 25941364, n=24, çift-kör crossover):** fruktozda görsel-korteks + sol orbitofrontal reaktivite↑, açlık/yiyecek-isteği↑, anlık-ödül için paradan-vazgeçme↑.

**Dönüşmeme köprüsü (4 basamak):**
1. **Enerji-eşitlenince sinyal sönüyor (N1 + WHO-mirası):** Sievenpiper Fig 2 (MD −0.14 [−0.37, 0.10]) ve Te Morenga Fig 5 (MD +0.04 [−0.04, 0.13]) aynı hüküm — kalori sabitken akut tokluk/CBF farkının kilo-karşılığı YOK. Page'in CBF farkı, enerji-eşit koşulda adipoziteye çevrilemeyen bir ara-fenotiptir.
2. **Davranış basamağı deneysel null (N2):** Page/Luo "daha az tokluk → daha çok yeme" öngörür; Kuzma B bunu doğrudan test edip çürütüyor — 8-günlük ad-lib alım üç kolda da **%116 (P=0.880)**. Akut nöral fark, yeme-davranışına dönüşmüyor.
3. **Akut sinyalin kendisi keşifsel-sınırlı:** Page'in başlığı "exploratory analyses" diyor; **tüm-beyin doğrudan fruktoz-vs-glukoz kontrastı FWE-düzeltmesinden sonra ANLAMLI DEĞİL**; leptin/ghrelin farksız (Tab 2). Lehte dalganın bayrak-görseli (CBF farkı), en sıkı istatistik eşiğinde susuyor.
4. **Kohort/ekoloji aynı yönde (N3 + VA-43):** Mullie'de SSB-kilo ilişkisi enerji girince null (P=0.267/0.130); VA-43'te HFCS %37.5 düşerken obezite %30.5→%42.4 fırlıyor (r=−0.9703). Akut-beyin farkının popülasyon-karşılığı YOK.
- **Köprü hükmü:** Page/Luo adım 2–5'i (akut tokluk/CBF/ödül) destekler; **adım 6 (alım-artışı) Kuzma'da, adım 7 (kronik adipozite) Sievenpiper+Mullie+Te Morenga'da düşer.** Zincir 5→6 eşiğinde kopar — H03 kartındaki "en zayıf halka" tespitiyle birebir.

---

## 8. H03 VURUŞ HARİTASI (brifing maddesi)

| H03 hedefi | Vuran kayıt | Nasıl vuruyor |
|---|---|---|
| **Mekanizma-zinciri adım 6** (sonraki-öğünlerde alım artar — BOŞLUK) | N2 Kuzma (P=0.880 / P=0.462) | Boşluğu null ile dolduruyor: fruktoz-özgül alım-artışı YOK |
| **Mekanizma-zinciri adım 7** (savunulan yağ kitlesi yükselir — BOŞLUK) | N1 Sievenpiper (MD −0.14 [−0.37, 0.10]) + Te Morenga (+0.04 [−0.04, 0.13]) | İzokalorik koşulda kronik-adipozite etkisi YOK |
| **Z2 büyüklük** (±, hedefe %37.5) | N3 Mullie (SSB P=0.267/0.130; Δenerji P=0.068) | Büyüklük kapısını SSB'den alıp toplam-enerjiye veriyor |
| **Z5 geri-döndürme** (−, r=−0.9703) | N3 tanımlayıcı ters-seyir + VA-43 | Aleyhte-yönü bağımsız kohortla kilitliyor |
| **Kol B (vazopressin) / Kol C (endojen fruktoz)** | VURMUYOR | Bu dosya Kol B/C'ye dokunmaz — aleyhte-dalga kapsamı dışı; H03 kartındaki açık-kapılar saklı |

---

## 9. SONUÇ + ÖZ-ELEŞTİRİ (§SONUÇ — adversarial dürüstlük)

**Sonuç:** "Fruktozun özgül etkisi yoktur; ilişkiler toplam enerji/matriks ile açıklanır" tezi, izokalorik-değişim (N1), davranış-basamağı RKÇ (N2) ve enerji-ayarlı kohort (N3) olmak üzere üç bağımsız tasarımda aynı yönde destek buluyor; Page/Luo akut bulgularının kronik-adipoziteye dönüşmediği köprü (§7) kapalı. H03'ün metabolik-kilo yolu izokalorik koşulda çürük; kalan canlı iddia yalnızca hiperkalorik-alım-kolaylaştırıcılıktır (M-UPF belirteci).

**Öz-eleştiri (bu dosyayı zayıflatan 4 nokta):**
1. N1'in tam-metni okunamadı (ücretli) — Fig 2/3 panel teyidi borç; hüküm DARE ikincil ekstraksiyonuna dayanıyor.
2. N2 8-günlük — kronik-adipoziteye (adım 7) doğrudan hüküm veremez; N1'e zincirleme muhtaç.
3. N3'te Δenerji P=0.068 borderline ve n=562 orta — "enerji sürüklüyor" hükmü güçlü-değil-orta; ters-nedensellik (K7) tamamen dışlanamaz.
4. Normal-doz 10-hafta RKÇ'si (Angelopoulos 2016, n=267) bu dosyada kürate edilmedi — VA-188'e bırakıldı; dosya bu yüzden "kapanış" değil "dalga"dır.

---

## 10. BAĞLANTILAR

- **Zayıflattığı:** H03 adım 6, adım 7, Z2 (Z5'i VA-43 ile birlikte kilitler).
- **Dokunmadığı:** H03 adım 2–5 (Page/Luo akut bulguları geçerli), Kol B/C, G03 n-of-1 öngörüsü.
- **Kaynak-madenciliği:** Angelopoulos vd. 2016 (Nutrients 8(4):179) → VA-188 adayı; Chiavaroli/Wang derlemeleri → izokalorik-trigliserit kolu.
- **Veri açığı:** VA-188 (fruktoz-spesifik biyobelirteç + izokalorik/hiperkalorik RKÇ + prospektif kilo/yağ + H01/UPF ayarı) — bu dosya VA-188'in "izokalorik null" hücresini doldurur.
