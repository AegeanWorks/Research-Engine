# ÇALIŞMA KAYDI — Sanghvi 2015, NIDDK modeliyle bireysel ΔEI validasyonu (VA-197 T298-K5b lehte)

> Kaynak: `99_SABLONLAR/calisma-kaydi.md` formatında. K1: VERİ sayılarla dolu.
> Tur: VA-197 (tirzepatid plato / kesinti taraması) · Soru S01-16 T298-K5b · TERS-ADVERSARİAL brifing: aleyhte-ekseni dengelemek için plato-mekaniği lehine EN GÜÇLÜ Fig-düzeyli kanıt; zayıf/ikincil kaynakla dönen av yeniden-brifinglenir.
> Hedef: Hall-tipi enerji-modelinin bireysel-düzeyde plato-öncülü (ΔEI) öngördüğünü iddia eden en güçlü kayıt (P3/Hall-2024 grup-ortalama tavanına karşı-test).
> Kural: figürler + tablolar kanıt, abstract okuması hüküm değil; tam-metinsize Fig-borcu yazılır, sayı uydurulmaz. **Aleyhte-bulgular bu kayda yazılmadı (onlar K5'te).**

---

## ARAMA KÜNYESİ (VA-197 T298-K5b, 2026-11-04)

- **Tam sorgu dizesi (tek, değiştirilmeden — görev dizesi):**
  `AUTH:"Hall KD" AND TITLE_ABS:(validation AND "energy intake")`
- **Tarih damgası:** 2026-11-04
- **Filtre:** `FIRST_PDATE:[2000-01-01 TO 2026-12-31]` (2000–2026)
- **Veritabanı + uç:** Europe PMC REST `search?query=<yukarıdaki>&format=json&pageSize=25&resultType=core`
- **hitCount:** **2** (filtreli sorgunun gerçek sayısı; `resultType=core`, 2026-11-04)
- **Tarama:** 2/2 başlık + özet tarandı. **On-topic isabet: 1.** R2 (Hall 2013 çocukluk-büyüme modeli, PMID 24349967 / PMCID PMC3857695) büyüme/obezite-gelişim modelidir, yetişkin plato/ΔEI sorusu dışı → bu kayda açılmadı.
- **Tekrar-üretim URL'si (GET):**
  `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH%3A%22Hall%20KD%22%20AND%20TITLE_ABS%3A%28validation%20AND%20%22energy%20intake%22%29%20AND%20FIRST_PDATE%3A%5B2000-01-01%20TO%202026-12-31%5D&format=json&pageSize=25&resultType=core`
  (`hitCount=2`, 2026-11-04, `resultType=core`)
- **Bu kaydın seçimi:** Dizgeye tam uyan, tam-metni açık, Fig/Tab-seviyesi bireysel-düzey sayı taşıyan en güçlü lehte aday **Sanghvi vd. 2015 (PMID 26040640, PMCID PMC4515869)** — NIDDK Hall-modelinin 140 kişilik 2-yıllık CALERIE kısıtlamasında DLW/DXA altın-standardına karşı bireysel ΔEI validasyonu (Fig 1 bireysel örnek + Fig 2 ortalama + Fig 3 bireysel-dağılım + Tablo 1 aralık-bazında bireysel uyum). Bu, P3/Hall-2024'ün "grup-ortalama tavanı"na karşı bireysel-düzey karşı-testin Fig-taşıyıcısıdır.
- **Defter/kart/tura/INDEX'e yazılmadı** — çıktı yalnızca bu dosyadır.

---

## KÜNYE
- **Başlık:** Validation of an inexpensive and accurate mathematical method to measure long-term changes in free-living energy intake
- **Yazarlar / yıl / dergi:** Sanghvi A, Redman LM, Martin CK, Ravussin E, Hall KD / 2015 / Am J Clin Nutr 102(2):353–358
- **DOI / PMID:** 10.3945/ajcn.115.111070 / PMID 26040640 · PMCID PMC4515869 (NIHMS; CALERIE NCT00427193 verisi)
- **Tam metne erişildi mi:** evet (NCBI PMC4515869 tam metin + Fig 1–3 + Tablo 1 + Methods denklemleri metin-içi okundu; 2026-11-04. Not: aynı PMCID için Europe PMC `fullTextXML` ucu 2026-11-04'te HTTP 500 döndürdü; aynı içerik NCBI PMC üzerinden okundu — sayıların tamamı ana-metin Fig/Tab'larındandır)
- **Supplement okundu mu:** hayır — Supplemental Materials + Supplemental Table 1 + MATLAB kodu bu tura çekilmedi → **Fig-borcu** (belirsizlik-yayılımı hesabı, fiziksek-aktivite duyarlılığı ve aralık-içi ağırlık-ölçüm sıklığı detayı; sayı uydurulmadı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-197 turu (T298-K5b)

## SINIFLANDIRMA
- **D kodu:** D1 (insan RKÇ verisinin model-validasyonu; serbest-yaşam; kilo tartıyla + EE DLW ile + vücut-enerji-deposu DXA ile objektif; 2 yıla yayılmış tekrarlı ölçüm)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = ~%25 kalori kısıtlaması reçetesi (CALERIE protokolü) ; insanda ölçülen aralık = aynı serbest-yaşam kısıtlaması (gözlenen ΔEI −480〜−171 kcal/gün bandında) ; oran = 1 kat (reçete-içi)
- **İlgili katman(lar):** L1 (enerji dengesi — ΔEI/ΔES/EE kapanışı), L10 (model — NIDDK Hall-modeli bireysel validasyonu)
- **İlgili hipotez kartı/kartları:** S01.16 (döngü-bitişi: plato-vs-bırakma; bu kayıt LEHTE/plato-mekaniği kanadı); S01.6 (platonun mekanik öncülü: Hall-tipi modelin bireysel ΔEI zemini; VA-197 karşı-testi P3/Hall-2024'e karşı)
- **Rakip model bağlantısı:** M-EBM (lehte — Hall-tipi enerji-dengesi modelinin bireysel-düzey ΔEI kestirimi; başka rakip model test edilmedi)

## TASARIM
- **Model sistemi:** insan yetişkin, serbest-yaşam; CALERIE 2-yıllık kalori-kısıtlaması kohortu (erkek + kadın, 21–51 yaş, bazal BMI 21–29 kg/m²; obez-olmayan gönüllüler); başlangıç demografisi + tekrarlı tartı NIDDK model girdisi, DLW/DXA intake-balance referansı
- **n:** toplam **140** (2-yıllık CR'ye giren); aralık-bazında ΔEI hesaplanabilen **135** (0–26. hf) / **125** (26–52. hf) / **117** (52–78. hf) / **115** (78–104. hf); tam-verili **112** (2-yıl tamamı, Fig 2A ortalaması); **biyolojik replikat** 140 katılımcı / teknik replikat yok (DLW: her noktada ~1–2 haftalık ortalama; DXA: bazalde 2×, 6. ayda 2×, 12/18/24. aylarda 1×)
- **Süre:** 2 yıl (104 hafta); 4 analiz aralığı (0–26 / 26–52 / 52–78 / 78–104. haftalar); tartı ayları 1, 3, 6, 9, 12, 18, 24; DLW bazal (2×) + 6/12/18/24. aylar; DXA bazal (2×) + 6. ay (2×) + 12/18/24. aylar
- **Maruziyet / müdahale:** ~%25 kalori kısıtlaması reçetesi + psikolog/diyetisyen uyum-danışmanlığı (enerji-gereksinimi bazal çift-DLW ile kuruldu); bu kaydın TEST ETTİĞİ maruziyet DEĞİL reçete — test edilen, NIDDK modelinin tartıdan hesapladığı ΔEI'nin DLW/DXA ΔEI'yi tutturmasıdır
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** CALERIE ana tasarımında kontrol kolu mevcut; ancak bu validasyon **yalnızca CR-kolundaki ΔEI uyumuna** bakar (kontrol-kolu VERİ'ye girmedi)
- **Randomizasyon:** var (kaynak CALERIE RKÇ) · **Körleme:** katılımcı yok (diyet) / uygulayıcı yok / analiz belirtilmemiş
- **Birincil sonlanım (önceden belirlenmiş):** Model-ΔEI vs DLW/DXA-ΔEI uyumu (ortalama fark + bireysel RMS sapma + uyum-sınırları + korelasyon; 4 aralıkta ayrı; paired 2-yönlü t-testi, eşik <0,05)
- **Ölçüm yöntemi:** kilo = tartı (model girdisi + intake-balance bileşeni); EE = DLW (aralıklı, aralar enterpolasyonlu); vücut-enerji-deposu değişimi = DXA yağ-kütlesi + yağsız-kütle (enerji-yoğunluklarıyla ağırlıklandırılmış); model = NIDDK lineerleştirilmiş tartı-dinamiği (parametreler fit EDİLMEDİ, önceden sabit)
- **Kayıt (registry) no ve protokol uyumu:** (K9) NCT00427193 (CALERIE); bu validasyonun ayrı ön-kaydı yok — keşifsel-validasyon değil, protokol-verisinin ikincil-kullanımı; sonlanım-kayması yok (uyum-sonlanımı baştan tanımlı)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- uygulanamaz (insan RKÇ verisi)

Hücre çalışması ise (§3.4):
- uygulanamaz (insan RKÇ verisi)

_(Bu kayıt insan validasyonudur; yukarıdaki iki blok uygulanamaz — şablon bütünlüğü için boş bırakıldı.)_

## VERİ  ⟵ *sayılar buraya; yorum yok* (yalnız LEHTE/bireysel-ΔEI uyumu; grup-ortalama-tavan yorumu ve aleyhte-hüküm YOK — bkz. K5)

| Sonlanım | DLW/DXA referansı (ort ± dağılım) | NIDDK model (ort ± dağılım) | Mutlak fark (model−referans) | p (paired, 2-yönlü) | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|
| 0–26. hf ΔEI (kcal/gün, n=135) | −480 ± 203 | −455 ± 14 | +25 | 0,14 (NS) | **Tablo 1** |
| 26–52. hf ΔEI (kcal/gün, n=125) | −274 ± 19 | −257 ± 11 | +17 | 0,34 (NS) | **Tablo 1** |
| 52–78. hf ΔEI (kcal/gün, n=117) | −224 ± 21 | −203 ± 10 | +21 | 0,32 (NS) | **Tablo 1** |
| 78–104. hf ΔEI (kcal/gün, n=115) | −208 ± 22 | −171 ± 10 | +37 | 0,11 (NS) | **Tablo 1** |
| Ortalama-bant özeti (4 aralık) | — | model ortalaması referanstan sistematik küçük, fark **<40 kcal/gün** (tüm aralıklarda) | +17〜+37 | tamamı NS | **Results-metni + Tablo 1 + Fig 2B** |

| Bireysel-uyum sonlanımı | Sayı | Kaynak (Fig/Tab) |
|---|---|---|
| Tüm-aralıklar genel bireysel RMS sapma (model vs DLW/DXA) | **215 kcal/gün** | **Results-metni + Tablo 1 dipnotu** |
| 0–26. hf bireysel RMS / uyum-sınırları / Pearson r / Spearman-düzeltilmiş rs | **191** / **(−348, 397)** / **0,57\* (0,45–0,68)** / **0,69 (0,54–0,82)** | **Tablo 1** |
| 26–52. hf bireysel RMS / sınırlar / r / rs | **199** / **(−373, 407)** / **0,41\* (0,25–0,54)** / **0,59 (0,36–0,78)** | **Tablo 1** |
| 52–78. hf bireysel RMS / sınırlar / r / rs | **227** / **(−424, 466)** / **0,24\*\* (0,06–0,41)** / **0,36 (0,09–0,60)** | **Tablo 1** |
| 78–104. hf bireysel RMS / sınırlar / r / rs | **246** / **(−442, 514)** / **0,19\*\*\* (0–0,36)** / **0,28 (0–0,54)** | **Tablo 1** |
| Dağılım: bireysel ΔEI-noktalarının çoğunun referansa uzaklığı (tüm-aralık havuzu) | **çoğu ≤132 kcal/gün içinde; dörtte-üçü ≤250 kcal/gün içinde** | **Results-metni + Fig 3A** |
| Dağılım: kişi-başı ortalanmış ΔEI uzaklığı (4-aralık ortalaması) | **çoğu ≤158 kcal/gün içinde; dörtte-üçü ≤230 kcal/gün içinde** | **Results-metni + Fig 3B** |
| Fig 1 bireysel-örnek (66-kg, 45-yaş kadın, 2-yıllık CR) | tartı-girdisi (Fig 1A kutular) → ΔEI-seyri (Fig 1B): model-siyah-nokta + gri-%95-CI bandı ile DLW/DXA-yatay-çizgi + kesikli-%95-CI **örtüşüyor**; her iki yöntemin %95-CI'sı **birkaç-yüz kcal/gün genişliğinde** | **Fig 1A–B + Results-metni** |
| Fig 2 ortalama-seyir (n=112 tam-verili) | Fig 2A: ortalama-tartı-seyri (kutular, ort ± SEM); Fig 2B: ortalama-ΔEI (model vs DLW/DXA, %95-CI), 4 aralıkta **fark NS** | **Fig 2A–B + Tablo 1** |
| Model-içi lineer parametreler (tartıdan ΔEI'ye; fit EDİLMEDİ) | ρ = **8840 ± 450 kcal/kg**; ε = **25,8 ± 1,0 kcal/kg/gün** (başlangıç yaş/cinsiyet/boy + varsayılan PAL ~1,6 ile kişi-başı hesaplandı) | **Methods-metni** |
| Bazal-demografi varsayımı | PAL ~**1,6** (serbest-yaşam varsayımı); Δδ (aktivite-değişimi) = **0** varsayıldı | **Methods-metni + Tablo 1-model-notu** |

- **Dağılım ölçüsü:** Tablo 1 hücreleri ort ± SEM (yazar beyanı "Mean ± SEM (all such values)"); bireysel-uyum satırlarında RMS + uyum-sınırları (ort-fark ± 1,96×SD) + Pearson-r (%95-CI) + Spearman-düzeltilmiş-rs (%95-CI); Fig 1B/2B bantları %95-CI (SEM-değil; çeviri gerekmedi)
- **Baz değer (baseline) ve mutlak ölçek (K8):** analiz-seti 21–51 yaş, BMI 21–29; enerji-gereksinimi bazal çift-DLW ile kuruldu; ΔEI mutlak-kayıp bandı −480〜−171 kcal/gün (üstteki tablo); mutlak-EI-seyri bu kaydın VERİ'si değil (model yalnızca ΔEI kestirir — bazal-mutlak için bazal-DLW gerekir, Methods-uyarısı)
- **Doz–yanıt (K4):** bu kaydın VERİ'sine girmez — tek-reçete (~%25 CR); doz-kolu yok; aralık-bazında ΔEI-azalması zaman-seyridir, doz-seyrİ değildir
- **Zaman seyri:** ΔEI-en-büyük düşüş 0–26. hf'te (−480/−455), sonra kademeli sönümlenme (−274/−257 → −224/−203 → −208/−171); tartı-girdisi ayları 1/3/6/9/12/18/24 (Fig 1A/2A)
- **Etki büyüklüğü (standardize):** hesaplanmadı (uyum-sorusu ham-kcal bandında yanıtlandı; r/rs Tablo 1'de)
- **Dropout / kayıp veri:** 140 giren → 135/125/117/115 aralık-bazında (eksik-DLW/DXA/tartı aralığı analiz-dışı); 112 tam-verili (Fig 2A); kayıp-veri ele alımı (imputasyon) bu validasyonda raporlanmadı
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1A tartı-noktaları + Fig 1B ΔEI-bant-örtüşmesi (sayı Tablo-dışı, yukarıda metin-hükmüyle); Fig 3A/3B frekans + kümülatif-% eğrileri (eşik-sayıları Results-metninde: 132/250 ve 158/230); DLW-CV (%5) + DXA-CV (%1) belirsizlik-varsayımları ile Supplemental-belirsizlik-yayılımı **borç** (Supplement okunmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz — lehte-kanat; aleyhte-hüküm K5'te)
- **Ne gösteriyor (lehte):** Hall-tipi NIDDK modeli, yalnızca tartı + başlangıç-demografisiyle, 2-yıllık serbest-yaşam kısıtlamasında DLW/DXA-ΔEI'yi **aralık-ortalamasında <40 kcal/gün farkla ve 4/4 aralıkta NS-farkla** tutturuyor (Fig 2B + Tablo 1). Bireysel-düzeyde: genel RMS **215 kcal/gün**, erken-aralıkta r=0,57/rs=0,69 ile başlayıp zamanla azalan ama anlamlı kalan korelasyon, ve bireysel-noktaların çoğunun ≤132 (kişi-ortalamasında ≤158) bandında toplanması (Fig 3A–B + Tablo 1). Fig 1'deki tekil-örnekte (66-kg, 45-yaş) model-bandıyla DLW/DXA-bandının örtüşmesi, bireysel ΔEI-kestiriminin **ölçüm-belirsizliği içinde mümkün** olduğunu Fig-düzeyinde gösteriyor. VA-197 okuması: **plato-mekaniğinin bireysel-ΔEI-zemini Hall-tipi modelle kurulabilir** — P3/Hall-2024'ün grup-ortalama tavanına karşı bireysel karşı-testin en güçlü Fig-taşıyıcısı budur (tartıdan bireysel alım-sapması okunabilir).
- **Ne göstermiyor (sık yapılan aşırı-okuma — kapsam-notu, aleyhte-hüküm değil):** Bu çalışma plato-ZAMANInı doğrudan kestirmez; kestirdiği ΔEI-uyumudur (plato-zamanı, bu ΔEI-zemini üzerine kurulan ileri-simülasyonun işidir). Mutlak-EI-seyri göstermez (bazal-DLW gerekir). Obez-aralıkta (BMI ≥30) ayrıca doğrulanmış sayılmaz (örneklem BMI 21–29). Fiziksel-aktivite-değişimi (Δδ=0) varsayımı bireyde ek-hata taşıyabilir (yazarın Methods-uyarısı; Supplement-borcu).
- **Nedensellik etiketi (K6):** KATKILI (validasyon; manipülasyon CALERIE-reçetesinden gelir, model-katsayıları fit edilmedi) · **Gerekçe:** model parametreleri ΔEI-verisine uydurulmadı; uyum bağımsız-referansa (DLW/DXA) karşı ölçüldü; bireysel-nedensellik (tartı→ΔEI) yöntem-belirsizliği bandında kuruldu
- **Ters nedensellik kontrolü (K7):** uygulanabilir (ΔEI-öncülü → sonraki-tartı; zaman-önceliği doğru; DLW/DXA-araları enterpolasyonlu) ; ayrıştırıcı veri var — kısmen (tartı-sıklığı + DLW/DXA-ara-noktaları; aralık-içi EE enterpolasyonu Supplement-borcu)
- **İnsana çeviri mesafesi:** doğrudan insan, gerçekçi-kısıtlama (E1); AMA non-obez CALERIE-örneklemi (BMI 21–29) tirzepatid-platosuna veya obez-platosuna birebir taşınamaz; 2-yıllık pencere 24-ay-ötesi plato-projeksiyonunu kapsamaz

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** Tartı + başlangıç-demografisiyle çalışan model, DLW/DXA-yöntemiyle karşılaştırılabilir doğrulukta, ucuz ΔEI-kestirimi verir (ortalama <40 kcal/gün fark; bireysel RMS 215; çoğu ≤132/158 bandında); DLW/DXA-yönteminin de bireyde ılımlı-kesinlikte olduğu (her iki bandın birkaç-yüz kcal/gün genişliği); modelin geriye-dönük ve mobil-sağlıkla gerçek-zamanlı kullanılabileceği; obez-örneklemde ayrıca doğrulanması gerektiği.
- **Veriyle uyumlu mu:** evet (lehte-kısmı) · **Fark nerede:** Yazarın "karşılaştırılabilir" hükmü ortalama-bandına aittir; bireysel-bandın genişliği (RMS 215, uyum-sınırları ~800–1000 genişliği) VERİ'de açıkça durur ve yazarca "bireyde dikkatli-yorum" uyarısıyla taşınır — bu kayıt yazarın lehte-hükmünü (bireysel-zemin kurulabilir) devralır, obez-genellemesini devralmaz (yazarın kendi kapsam-dışı notu).

## ZAYIFLIKLAR VE UYARILAR (teknik-notlar; zayıflatma-hükmü bu dosyada verilmez — bkz. K5)
- **Metodolojik sorunlar:** Örneklem non-obez (BMI 21–29) — obez-plato bağlamına doğrudan taşınamaz (yazarın Discussion-uyarısı). Fiziksel-aktivite-değişimi Δδ=0 varsayıldı (bireyde ek-hata; yazar hipotezi: ivmeölçer/nabızla iyileşir — Supplement-borcu). DLW aralık-araları enterpolasyonlu (ölçülmeyen haftalar önce/sonra ortalaması). DXA enerji-deposu-değişiminde yanlılık taşıyabilir (yazar-tartışması). Mutlak-EI için bazal-DLW gerekir (model yalnızca ΔEI verir).
- **İstatistik sorunları:** Aralık-bazında n-erimesi (135→115; Fig 2A 112 tam-verili); çoklu-aralık karşılaştırmasında düzeltme belirtilmedi (4 paired-testi; tamamı NS). Korelasyon zamanla sönümleniyor (r 0,57→0,19; rs 0,69→0,28) — sayı Tablo 1'de, yorumu K5'e bırakıldı. Bireysel-CI hesabı Supplemental-belirsizlik-yayılımına dayanır (**borç**).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH-intramural (NIDDK) + NORC P30DK072476; CALERIE U01-ödülleri; KDH'nin vücut-ağırlığı-yönetiminde model-kullanımına ilişkin ABD-patent-başvurusu (yazar-beyanlı); diğer yazarlar çıkar-çatışması beyan etmedi.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar var — bu turda okunmadı (modelin kontrollü-beslenme + Biggest-Loser + farmakoterapi verilerindeki önceki tutarlılıkları yazar-atıflı: Ref 11/14/16; ayrı kayıt ister). MATLAB-kodu Supplement'te (borç).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** S01.16-lehte: "Hall-tipi NIDDK modeli tartıdan bireysel ΔEI-zemini kurar (ortalama <40 kcal/gün; bireysel RMS 215; çoğu ≤132/158)" — plato-mekaniğinin bireysel-öncül kolu (Fig 1–3 + Tablo 1); S01.6-lehte: "bireysel alım-sapması tartıdan okunabilir" (VA-197 karşı-testi P3-tavanına karşı). İddia-no Stage-3'te ana-oturum alır.
- **Bu çalışmanın zayıflattığı iddia(lar):** — (bu kayıt lehte-kanattır; zayıflatma-hükmü bu dosyada verilmez — aleyhte için bkz. K5 ve T296-K5b [BMI/bel-null] + P3/Hall-2024 grup-ortalama-tavanı)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Polidori vd. 2016 Obesity (PMID 27804272 / PMCID PMC5108589, kP≈95 orantılı-geri-bildirim + Fig 2 orantılı-vs-integral + Fig 3 yaşam-tarzı-plato ayrışımı — plato-mekaniğinin tamamlayıcı lehte-kaydı, AYRI kayıt ister); Thomas vd. 2014 AJCN (uyum-modeli plato-etkisi, Ref 17 — AYRI kayıt ister); Hall 2011 Lancet (NIDDK-model çekirdeği, Ref 16 — D0-köprü değil, ayrı kayıt ister); Supplement (belirsizlik-yayılımı + MATLAB — borç-kapatma)
- **Açtığı veri açığı:** VA-197 (obez + tirzepatid-platosunda tartı→ΔEI bireysel-validasyonu [DLW/DXA-eşli] + <%5-eşik duyarlılığı + aktivite-ölçümlü Δδ-kapatma + 24-ay-ötesi plato-zamanı bireysel-dağılımı — bu kayıt kapatmadı, zemini kurdu)

---

## TEKRAR-ÜRETİM

```
GET https://www.ebi.ac.uk/europepmc/webservices/rest/search
  ?query=AUTH:"Hall KD" AND TITLE_ABS:(validation AND "energy intake")
         AND FIRST_PDATE:[2000-01-01 TO 2026-12-31]
  &format=json&pageSize=25&resultType=core
# hitCount=2 (2026-11-04, resultType=core)
# 2/2 baslik+ozet tarandi: R1 Sanghvi 2015 on-topic (PMID 26040640 / PMCID PMC4515869, bu kayit);
#   R2 Hall 2013 cocukluk-buyume modeli konu-disi (PMID 24349967), kayit acilmadi

GET https://pmc.ncbi.nlm.nih.gov/articles/PMC4515869/
# Sanghvi A et al., Am J Clin Nutr 2015;102(2):353-358 · PMID 26040640 · PMCID PMC4515869
# Fig 1 (bireysel-ornek 66-kg/45-yas: tarti-girdisi + DeltaEI-bant-ortusmesi)
#   + Fig 2A-B (n=112 ortalama-seyir + ortalama-DeltaEI NS-farki)
#   + Fig 3A-B (bireysel-RMS dagilimlari: 132/250 ve 158/230 esikleri)
#   + Tablo 1 (4-aralik: ort-fark/p + RMS/sinirlar + r/rs) bu kayda alindi (LEHTE)
# Supplement (belirsizlik-yayilimi + Tablo S1 + MATLAB) BORC — sayi uydurulmadi
# Europe PMC fullTextXML ayni PMCID icin 2026-11-04'te HTTP 500 verdi; sayilar NCBI PMC tam-metinden alindi
```
