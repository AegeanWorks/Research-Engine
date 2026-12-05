# T288-K5b ZAMAN-UYUMSUZLUK AVI KAYDI (Europe PMC REST + web, damga: 2026-11-04)

> Tur: T288 (VA-167 arz porsiyon tarihleme) · Dalga: K5b ALEHTE (arz-artışı obeziteden SONRA başladı / çakışmıyor)
> SORGU: `TITLE_ABS:(obesity) AND TITLE_ABS:(onset OR breakpoint OR take-off OR timing) AND TITLE_ABS:(supply OR availability OR portion)`
> Europe PMC hitCount (2026-11-04, resultType=core, pageSize=10): **300** — sorgu seçici değil (relevance sıralı ilk 10 kaydın tamamı fals-pozitif: örn. 2026 diyabet/preeklampsi kayıtları); bu yüzden başlık-düzeyi daraltılmış sorgularla (`TITLE:"..."` + `obesity AND "food energy supply"`) ayırt edici 3 kaynak elle seçildi:
> `TITLE_ABS:obesity AND TITLE_ABS:"portion size"` → 327 · `TITLE_ABS:obesity AND TITLE_ABS:"food supply"` → 320 · `obesity AND "food energy supply" AND body weight` → 39.
> Seçim ölçütü: aynı ülkede/nüfusta obezite zaman serisi + arz/porsiyon zaman serisini FİGÜR düzeyinde veren, kırılma-yılı karşılaştırılabilir kayıtlar; dürüstlük için en güçlü LEHTE çakışma kaydı da yazıldı (gizlenmedi).
> KURAL: sayılar Fig/Tab tam-metinlerden; abstract'tan sayı alınmadı. D/E + K6 + K7 her kayıtta işaretli.

---

## KAYIT 1/3 — Barclay & Brand-Miller 2011, Avustralya Paradoksu (ALEHTE, birincil)

## KÜNYE
- **Başlık:** The Australian Paradox: a substantial decline in sugars intake over the same timeframe that overweight and obesity have increased
- **Yazarlar / yıl / dergi:** Barclay AW, Brand-Miller J / 2011 / Nutrients 3(4):491–504
- **DOI / PMID:** 10.3390/nu3040491 / PMID:22254107 (PMCID:PMC3257688)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin; Fig1–7 + sonuç metni sayıları)
- **Supplement okundu mu:** hayır (düzeltme notları PMC'de kayıtlı — 2011 düzeltmesi + 2014 corrigendum — içerikleri okunmadı, sayılara etkisi bilinmiyor)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T288-K5b

## SINIFLANDIRMA
- **D kodu:** D9 (ekolojik / zaman serisi korelasyonu — Z1 zamanlama sorusu için değerli, nedensellik için değil)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = kişi-başı görünür şeker arzı (FAO food balance + ABS + endüstri satış verisi); insanda ölçülmüş bireysel alım aralığı ile karşılaştırma yapılamadı (tabak-israfı, ithal işlenmiş gıda kör noktaları) → oran hesaplanamaz
- **İlgili katman(lar):** L1 (popülasyon enerji arzı → alım tarafı) + L10 (gıda çevresi/arz bağlamı)
- **İlgili hipotez kartı/kartları:** H-arz (K5b: arz-artışı → obezite; ALEHTE dalga kaydı)
- **Rakip model bağlantısı:** M-EBM'in şeker-arz kolunu zayıflatır (arz ↓ iken obezite ↑); toplam-enerji koluna nötr (yazarlar yağ-arzı artışına işaret eder)

## TASARIM
- **Model sistemi:** insan popülasyonu, ekolojik zaman serisi; Avustralya (birincil) + karşılaştırma UK + USA; yetişkin + çocuk
- **n:** ülke-düzeyi seriler (FAO 1980–2003; obezite serileri 1980–2008 arası anketler); bireysel n/a · **biyolojik replikat** n/a / teknik replikat n/a
- **Süre:** 1980–2003 (FAO arz) + 1980–2008 (obezite prevalansı); içecek satış 1994–2006; çocuk alım 1983/1985–1995–2007
- **Maruziyet / müdahale:** yok (gözlemsel); izlenen: kişi-başı rafine sükroz + toplam nutritif tatlandırıcı arzı, şekerli içecek satışları
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ülke-içi zaman kontrolü + UK/USA dış karşılaştırma (randomize değil)
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** yok (K9: ekolojik tarama, ön-kayıt yok; sonlanım kayması riski var — çok sayıda alt-seri)
- **Ölçüm yöntemi:** FAO apparent consumption (kg/kapita/yıl); AIHW Risk Factor serileri + NNS + NHS (BMI ≥30 yetişkin; çocuk ≥95. persentil); AC Nielsen tarama + içecek endüstrisi satış hacmi
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; ekolojik, sonlanım seti analiz-sırasında genişletilmiş görünüyor)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Avustralya obezite prevalansı, 1980 → 2007-08 | 1980 baz seri (Fig1A-B) | yetişkin %62 fazla-kilolu/obez (15 milyon); çocuk %23 (5 milyon) | ~3 kat artış | ~+%200 | CI/p raporlanmamış (ekolojik) | Fig1A-B + sonuç metni §3.1 |
| Rafine sükroz arzı (kg/kapita/yıl), 1980 → 2003 — AUS | 1980 baz (Fig2A) | −11 kg | −11 kg | −%23 | n/a | Fig2A + §3.2 metni |
| Rafine sükroz arzı — UK / USA | 1980 baz (Fig2B-C) | UK −4 kg / USA −7 kg | — | −%10 / −%20 | n/a | Fig2B-C + §3.2 metni |
| Toplam nutritif tatlandırıcı — AUS / UK / USA | 1980 baz | AUS −9 kg (−25 g/gün); UK −2 kg (−6 g/gün); USA +13 kg (+37 g/gün, HFCS +22 kg/＋%138) | — | −%16 / −%5 / ＋%23 | n/a | Fig2 + §3.2 metni |
| Şekerli içecek satış (L/kapita), 2002 → 2006 AUS | 2002 baz | −64 milyon L (toplam); 129→125 mL/gün/kişi (2004→2006; 1994: 96) | −64 ML | ~−%10 (içecek payı) | n/a | Fig5A-B + §3.3 metni |
| Gazlı içecekten gelen şeker, 2002 → 2006 | 2002 baz | −12.402 ton (~600 g/kişi/yıl) | −12.402 ton | — | n/a | Fig6 + §3.3 metni |
| Diyet/düşük-joule içecek, 1994 → 2006 | 41 mL/gün/kişi | 82 mL/gün/kişi (1997–2006 +%34) | +41 mL/gün | ~2 kat | n/a | §3.3 metni |
| Çocuk şekerli-içecek tüketici % + ortalama alım, 1995 → 2007 | 1995 baz (Fig7) | 16–18y: −%33 (278 g); 2–3y: −%55 (26 g); tüm yaşlarda düşüş (8–11y medyan hariç sabit) | yaşa göre −%6…−%55 | — | n/a | Fig7A-C + §3.4 metni |

- **Dağılım ölçüsü:** belirtilmemiş (ekolojik seri noktaları; SEM/SD yok)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) 1980 baz yılları Fig2'de seri-başı; mutlak ölçek kg/kapita/yıl + mL/gün/kişi olarak raporlu
- **Doz–yanıt (K4):** doz seviyesi yok (gözlemsel); yön ters (arz ↓, obezite ↑)
- **Zaman seyri:** arz düşüşü 1980–2003 monoton; obezite artışı aynı pencerede monoton → 23 yıllık ters-yön ayrışma
- **Etki büyüklüğü (standardize):** n/a (ekolojik)
- **Dropout / kayıp veri:** n/a; ancak yetişkin bireysel alım verisi 1995 sonrası yok (en güncel ulusal veri 15 yıl eski — yazar beyanı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig1 panel eğrileri sayısal tablo olarak verilmemiş; "3 kat" metin beyanı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Avustralya'da 1980–2003 penceresinde şeker-arz eğrisi (rafine −%23, toplam tatlandırıcı −%16) ile obezite eğrisi (~3×) ters yönlüdür; 2002–2006'da şekerli-içecek satış düşüşü de obezite artışıyla çakışır. K5b'nin "arz-artışı önceledi/sürükledi" öngörüsüyle Avustralya verisi uyumsuzdur (zaman-uyumsuzluk + yön-uyumsuzluğu).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** şeker-azaltmanın obeziteyi *artırdığını* göstermez (yazarların "literal interpretation" şakası nedensel okunamaz); toplam-enerji/yağ arzını dışlamaz (WHO analizi: AUS enerji-arz artışı neredeyse tamamen yağdan — Discussion).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** D9 ekolojik; nedensel yön belirsiz, tek başına mekanizma kurmaz; ancak Z1-zamanlama sorusunda K5b aleyhine kayıt değeri taşır.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — kısmen ayrıştırıcı · obezitenin geçmiş FAO arz muhasebesini (üretim+stok+ithalat−ihracat−yem/tohum/israf) aynı pencerede ters etkilemesi beklenmez (bireysel ters-yol yok, arz serisi antropometriden bağımsız ölçülüyor); uzun-vadede talep→arz çekişi mümkün, AMA arz DÜŞERKEN obezite YÜKSELDİĞİNDEN talep-çekişi bile uyumsuzluğu açıklayamaz → K5b aleyhine yorum güçlenir.
- **İnsana çeviri mesafesi:** çeviri yok (doğrudan insan popülasyon verisi); ancak apparent-consumption ↔ gerçek alım mesafesi var (israf/ithal-işlenmiş kör nokta).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Australian Paradox … efforts to reduce sugar intake may reduce consumption but may not reduce the prevalence of obesity" (AHA şeker-kılavuzlarına itiraz dahil).
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** ekolojik ters-ilişki Fig2+Fig5 ile uyumlu; ama "şeker-azaltma obeziteyi düşürmez" politika-önermesi bireysel-nedensel sıçrama (yazarlar ekolojik-yanılgı uyarısını kendileri yazar).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** ekolojik yanılgı (grup↔birey); Rikkers vd. 2013 itirazı (PMID:23866719 — ithal işlenmiş gıdadaki şeker + düşük-yanıtlı anketler → arz küçümsenmiş olabilir); FAO apparent-consumption tabak-israfını düşmez (mutlak düzey şişer, ama DÜŞÜŞ yönünü bozmaz); endüstri satış verisi bağımsız denetimsiz; yetişkin alım verisi 1995'te donuk.
- **İstatistik sorunları:** CI/p yok; çoklu alt-seri (Fig1–7) ön-kayıtsız → K9 riski; Fig1 sayısal tablo değil.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** AWB GI-kitap serisi ortak-yazarı + kâr-amacı-gütmeyen GI programı danışmanı; JBM GI-test servisi yöneticisi (makalede beyanlı).
- **Tekrarlanabilirlik (K10):** kısmen var — Barclay & Brand-Miller 2013 güncellemesi (PMID:24079329) ilave-şeker serileriyle paradoksun sürdüğünü raporladı; bağımsız grup (Rikkers) yönteme kısmen itiraz etti.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** K5b-ALEHTE zaman-uyumsuzluk (T288; arz-kırılması ∥ obezite-kırılması çakışmıyor, Avustralya 1980–2003)
- **Bu çalışmanın zayıflattığı iddia(lar):** "şeker-arz artışı obezite kırılmasını önceledi/sürükledi" (M-EBM şeker kolu)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Rikkers vd. 2013 (PMID:23866719); Barclay & Brand-Miller 2013 update (PMID:24079329); Silventoinen vd. 2004 WHO-MONICA (PMID:15007395, yazar-atıf ref 32)
- **Açtığı veri açığı:** Avustralya 1995-sonrası bireysel yetişkin alım serisi + ithal-işlenmiş şeker düzeltmeli arz serisi ile teyit

---

## KAYIT 2/3 — Young & Nestle 2002, ABD porsiyon büyümesi (LEHTE ÇAKIŞMA — gizlenmedi)

## KÜNYE
- **Başlık:** The contribution of expanding portion sizes to the US obesity epidemic
- **Yazarlar / yıl / dergi:** Young LR, Nestle M / 2002 / Am J Public Health 92(2):246–249
- **DOI / PMID:** 10.2105/ajph.92.2.246 / PMID:11818300 (PMCID:PMC1447051)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin; Fig1–2 + tartışma metni sayıları)
- **Supplement okundu mu:** hayır (dönem makalesi, supplement yok; Fig1–2 + metin kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T288-K5b

## SINIFLANDIRMA
- **D kodu:** D9 (pazar-ürünü kesitsel ölçüm + tarihsel seri; ekolojik zamanlama)
- **E kodu:** E4 · **Gerekçe:** kullanılan doz = pazar porsiyon ağırlığı (g/ürün); insanda ölçülmüş öğün-alım aralığıyla bireysel eşleştirme yok → oran hesaplanamaz
- **İlgili katman(lar):** L1 (porsiyon → öğün enerji alımı) + L10 (gıda çevresi: porsiyon normu)
- **İlgili hipotez kartı/kartları:** H-arz (K5b; porsiyon kolu — LEHTE yön)
- **Rakip model bağlantısı:** M-EBM'i destekler (pasif aşırı-tüketim: büyük porsiyon → +kcal); K5b ile aynı yön

## TASARIM
- **Model sistemi:** ABD pazarı hazır-gıda örnekleri (paket-etiket + üretici + doğrudan tartım, kalibreli terazi); tarihsel boyutlar üretici/trade-yayın/menü/yemek-kitabı arşivinden (n=181 tarihli ürün)
- **n:** güncel tartım örnekleri (her gıdada ≥2 örnek) + 181 tarihlenmiş ürün girişi · **biyolojik replikat** n/a / teknik replikat ≥2 tartım
- **Süre:** tarihsel pencere ~1950'ler–2001; kırılma-analizi 1970–1999 (Fig2)
- **Maruziyet / müdahale:** yok (gözlemsel); izlenen: porsiyon ağırlığı + USDA/FDA standartlarına oran
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** USDA gıda-piramidi + FDA etiket standart porsiyonları (beyaz dilim ekmek hariç hepsi aşıldı)
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** yok (K9: betimsel anket; ön-kayıt yok)
- **Ölçüm yöntemi:** Sysco dijital porsiyon terazisi + etiket/üretici beyanı doğrulaması; standartlarla % fark (Fig1)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok; betimsel)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Porsiyon-USDA farkı (güncel pazar) | USDA standart porsiyon | kurabiye +%700; makarna +%480; muffin +%333; biftek +%224; bagel +%195 | — | +%195…+%700 | n/a | Fig1 |
| Tarihsel büyüme (patates/hamburger/soda) | ilk piyasaya çıkış boyu | güncel boy | 2–5 kat | +%100…+%400 | n/a | sonuç metni §3 |
| Yeni-büyük porsiyon girişleri (n=181), 1970–1999 | 1970'ler: büyüme başladı | 1980'ler: keskin artış; 1990'lar: sürüyor | — | — | n/a | Fig2 |
| ABD diyet alımı, 1977–78 → 1994–96 | baz anket | +200 kcal/gün/kişi | +200 kcal/gün | — | n/a (anket) | giriş metni (ref 6–7) |
| ABD gıda-arz enerjisi, 1970'ler → 1990'lar | 1970'ler baz (USDA ERS) | +500 kcal/gün/kişi | +500 kcal/gün | — | n/a | giriş metni (ref 8) |

- **Dağılım ölçüsü:** belirtilmemiş (betimsel)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) baz = çıkış-dönemi ürün boyu + USDA/FDA standartları (mutlak g ve % fark raporlu)
- **Doz–yanıt (K4):** yok (gözlemsel)
- **Zaman seyri:** porsiyon-kırılması 1970'ler (başlangıç) → 1980'ler (keskin) → 1990'lar (sürme)
- **Etki büyüklüğü (standardize):** n/a
- **Dropout / kayıp veri:** n/a (arşiv taraması; eksik-tarihli ürünler Fig2 dışı)
- **Raporlanan ama tabloda olmayan veriler:** Fig2 giriş-sayımı yıllık tablo olarak verilmemiş

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** ABD'de porsiyon-kırılma takvimi (1970'ler-başlangıç / 1980'ler-keskin) ile obezite-kırılması (1976–1980) ve arz-kırılması (+500 kcal arz, +200 kcal alım) AYNI pencerede çakışır. Bu kayıt K5b ALEHTE tezine karşıdır ve gizlenmemiştir.
- **Ne göstermiyor:** porsiyon-büyümesinin obeziteyi *başlattığını* göstermez (eşzamanlılık ≠ öncelik; yazarlar da yazar).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ekolojik eşzamanlılık; yön belirsiz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — ayrıştırıcı veri YOK · talep↔arz çift-yönlü (büyük porsiyon pazar-yanıtı da olabilir, sürücü de); yazarlar alternatifi açık yazar: "ölçülemeyecek kadar küçük aktivite düşüşü gibi dış faktör" (Discussion).
- **İnsana çeviri mesafesi:** doğrudan ABD pazarı + NHANES dönemi; bireysel nedensellik için RKÇ gerekir (T288-L2 kaydı bu kolu taşır).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "Marketplace food portions have increased … parallel with increasing body weights" + "trend toward larger portion sizes has occurred in parallel with other increases — in the availability of energy in the US food supply, in dietary intake of energy, and in the prevalence of overweight and obesity."
- **Veriyle uyumlu mu:** evet (eşzamanlılık Fig2 + arz/alım sayılarıyla uyumlu) · **Fark nerede:** yazarlar nedensel dil kullanmaz, "could suggest causal, could reflect external factor" diye iki yönü de yazar — veri-iddaa aralığı dar.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** arşiv-tabanlı tarihlendirme (seçim/hatırlama yanlılığı); porsiyon = arz-vekil, alım-değil; aktivite tarafı ölçülmemiş.
- **İstatistik sorunları:** test yok, CI yok; Fig2 ham giriş-sayımı (normalizasyonsuz).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NYU burs/dekanlık hibesi (beyanlı); çıkar çatışması beyanı yok.
- **Tekrarlanabilirlik (K10):** var — Young & Nestle 2021 güncellemesi (yazar-atıf zinciri; "5 kata kadar büyük boylar sürüyor" — bu kayda okunmadı, madencilik notu).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** K5b-LEHTE çakışma (ABD: porsiyon ∥ arz ∥ alım ∥ obezite, 1970'ler–1980'ler)
- **Bu çalışmanın zayıflattığı iddia(lar):** K5b-ALEHTE evrensellik ("her yerde uyumsuzluk") — ABD karşı-örnektir
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Young tez 2000 (ref 25, yöntem detayı); Harnack vd. 2000 temporal-trends (ref 20); Putnam & Allshouse ERS bülten 965 (ref 8, +500 kcal kaynağı)
- **Açtığı veri açığı:** ABD porsiyon-serisinin NHANES obezite-kırılmasıyla joinpoint-karşılaştırması (yıl-çifti kesinleştirme)

---

## KAYIT 3/3 — Vandevijvere vd. 2015, 69-ülke global arz–ağırlık (çapa/nüans)

## KÜNYE
- **Başlık:** Increased food energy supply as a major driver of the obesity epidemic: a global analysis
- **Yazarlar / yıl / dergi:** Vandevijvere S, Chow CC, Hall KD, Umali E, Swinburn BA / 2015 / Bull World Health Organ 93(7):446–456
- **DOI / PMID:** 10.2471/blt.14.150565 / PMID:26170502 (PMCID:PMC4490816)
- **Tam metne erişildi mi:** evet (PMC açık tam-metin; Tablo1 + Fig1–5 + sonuç metni)
- **Supplement okundu mu:** hayır (ek dosya yok; Tablo1 + Fig1–5 kullanıldı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T288-K5b

## SINIFLANDIRMA
- **D kodu:** D9 (69-ülke ekolojik çift-ölçüm karşılaştırması)
- **E kodu:** E4 · **Gerekçe:** kişi-başı FAO arzı (çiftlik/dağıtım kaybı düşülmüş, tabak-israfı düşülmemiş); bireysel alım biyobelirteci yok → oran hesaplanamaz
- **İlgili katman(lar):** L1 (popülasyon enerji arzı) + L10 (gıda-sistemi bağlamı)
- **İlgili hipotez kartı/kartları:** H-arz (K5b; global çapa — LEHTE ağırlıklı, azınlık-uyumsuzluklu)
- **Rakip model bağlantısı:** M-EBM'i global düzeyde destekler (arz-fazlası → alım-fazlası); 8/69 uyumsuz ülke K5b evrenselliğini sınırlar

## TASARIM
- **Model sistemi:** 24 yüksek + 27 orta + 18 düşük gelirli ülke; ergen/yetişkin ulusal-altulusal ölçülmüş ağırlık çift-anketleri (≥4 yıl aray, 1971–2010) + FAO food-balance arz serileri + IOM denklemleriyle gereksinim + Hall enerji-denge modeliyle gerekli-alım tahmini
- **n:** 69 ülke çifti (24'ünde >2 anket; en iyisi seçilmiş) · **biyolojik replikat** n/a
- **Süre:** anket-arası ort. 12 yıl (aralık 4–37 yıl)
- **Maruziyet / müdahale:** yok (gözlemsel); izlenen: Δarz (kJ/gün) vs Δağırlık + model-gerekli Δalım
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** ülke-içi zaman kontrolü; model-çizgisi referans (Fig1–5 nokta-çizgi)
- **Randomizasyon:** yok · **Körleme:** n/a
- **Birincil sonlanım (önceden belirlenmiş):** yok (K9: ikincil-veri sentezi, ön-kayıt yok)
- **Ölçüm yöntemi:** ölçülmüş ağırlık (anket raporları) + FAO kJ/gün/kapita + IOM gereksinim + Hall modeli (100 kJ/gün ≈ 1 kg; yarılanma ~1 yıl)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — yok)

### Tasarım kontrol listesi
Hayvan/hücre çalışması değil — uygulanmaz.

## VERİ

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ortak-artış ülkeleri | — | 56/69 ülke (%81) arz↑ + ağırlık↑ | — | %81 | korelasyon overall P=0.011; HIC P<0.001; diğer gruplar n.s. | Fig1 + sonuç metni |
| Arz-artışı model-gereğini aşanlar | model-gerekli Δalım | 45/56 ülkede Δarz > gerekli Δalım (%80) | — | %80 | — | Fig1–5 + metin |
| Uyumsuz-a (arz↓ + ağırlık↑), 5 ülke | — | Eritre −63; İzlanda −343; Malezya −481; Türkiye −602; Özbekistan −2615 kJ/gün | −63…−2615 kJ/gün | — | — | Tablo1 + Fig1 sol-üst + metin |
| Uyumsuz-b (arz↑ + ağırlık↓), 3 ülke | — | İran −5 g; G. Afrika −100 g; Ruanda −800 g (+674 kJ/gün arz) | — | — | — | sonuç metni + Tablo1 |
| Yetersiz-artış (sağ-üst ama çizgi-altı), 11 ülke | — | Benin, Şili, Dominik, Gabon, Hindistan, Endonezya, İrlanda, İtalya, Lübnan, Moritanya, Y. Zelanda | — | — | — | sonuç metni |
| İkili-düşüş, 5 ülke | — | Barbados, Burkina Faso, Kazakistan (−3778 kJ/gün, −0.9 kg/4y), Nijerya, İsviçre | — | — | — | Tablo1 + metin |

- **Dağılım ölçüsü:** ülke-noktası (dağılım ölçüsü n/a); baz-fazla arz 37 ülkede >2000 kJ/gün (Tablo1)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) Tablo1 ilk-anket arzı (kJ/gün) + "ilk-ankette fazla" sütunu; örn. ABD 12.770 +3.213 kJ/gün (1972→2004); Türkiye 15.531 −602 kJ/gün (1993→2003)
- **Doz–yanıt (K4):** doz seviyesi yok; Fig1'de Δarz–Δağırlık monoton-eğilimli saçılım (anlamlı korelasyon)
- **Zaman seyri:** ülke-bağımlı 4–37 yıl pencereler; kırılma-yılı analizi YOK (iki-nokta karşılaştırma — joinpoint değil)
- **Etki büyüklüğü (standardize):** n/a
- **Dropout / kayıp veri:** 83→69 ülke (8 kısa-aralık + 8 temsil-uyumsuz + 3 FAO-yok dışlandı); 36 çift yalnızca doğurgan-yaş kadın (temsil yarımlığı)
- **Raporlanan ama tabloda olmayan veriler:** Fig2–5 gelir-grubu panelleri sayısal tablo değil

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** global düzeyde arz–ağırlık birlikte-artışı baskın (56/69) ve HIC'de anlamlı (P<0.001) → K5b'yi globalde DESTEKLER (ALEHTE'ye karşı çapa). Ancak 8/69 (%12) ters-yön uyumsuzluk + 11/69 yetersiz-artış → "arz-artışı GEREKLİ-öncül" iddiasını sınırlar; K5b evrensel değildir. Türkiye uyumsuz-a grubundadır (−602 kJ/gün arz ∥ ağırlık artışı, 1993–2003).
- **Ne göstermiyor:** kırılma-ÖNCELİĞİ göstermez (iki-nokta tasarım; hangi eğrinin önce kırıldığı bilinemez — T288'in çekirdek sorusuna doğrudan cevap vermez).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** ekolojik; aktivite/israf/demografi karıştırıcıları yazarlarca kabul edildi.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — ayrıştırılmamış · ulusal arz serisi antropometriden bağımsız ölçülür (aynı-yıl bireysel ters-yol yok); ama uzun-vadede talep→arz ve aktivite-düşüşü→ağırlık yolları açık → nedensel okuma yapılamaz.
- **İnsana çeviri mesafesi:** doğrudan insan popülasyon verisi; model-fizyoloji varsayımı endüstriyel-ülke kalibrasyonlu (gelişmekte-olan için belirsiz — yazar beyanı).

## YAZAR İDDİASI
- **Abstract/Discussion'da ne iddia ediliyor:** "increases in food energy supply are sufficient to explain increases in average population body weight, especially in high-income countries."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** 45/56 yeterlilik + HIC anlamlılığı iddiayı taşır; ama 8 uyumsuz + 11 yetersiz ülke + aktivite-karıştırıcı kabulü "sufficient" dilini aşındırır (yazarlar RCT-olmazlığını kendileri not eder).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** iki-nokta tasarım (kırılma-tarihi yok); 36/69 çift yalnızca kadın; boy-verisi 13 ülkede komşu-ülke ikamesi; PAL varsayımı (HIC 1.4–1.6, diğer 1.6–1.9); FAO tabak-israfı + geçimlik-tarımı içermez.
- **İstatistik sorunları:** gelir-grubu alt-analizlerinde güç düşüklüğü (HIC-dışı n.s.); çoklu-seri ön-kayıtsız (K9).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** beyan bulunamadı (tam-metinde COI cümlesi yok).
- **Tekrarlanabilirlik (K10):** bilinmiyor (aynı 69-ülke setinin bağımsız tekrarı yok).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** K5b-LEHTE global çapa (HIC'de arz–ağırlık eş-artışı, P<0.001)
- **Bu çalışmanın zayıflattığı iddia(lar):** K5b-ALEHTE evrensellik ("hiçbir yerde arz öncelemedi") — 56/69 çakışma bunu reddeder; ALEHTE ülke-düzeyinde savunulabilir (8/69 + Avustralya-şeker)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hall enerji-denge modeli (ref 9); Silventoinen WHO-MONICA (ref 32); ABD ilçe-aktivite çalışması (ref 23)
- **Açtığı veri açığı:** ülke-serilerinde joinpoint kırılma-yılı karşılaştırması (arz-kırılma vs obezite-kırılma; T288 çekirdeği)

---

## TUR HÜKMÜ (T288-K5b)
- **Sonuç sayısı:** Europe PMC exact-sorgu 300 hit (seçici değil) → daraltılmış başlık-sorguları → **3 kayıt** (1 ALEHTE-birincil + 1 LEHTE-çakışma + 1 global-çapa).
- **Seçilen makaleler:** (1) Barclay & Brand-Miller 2011, Nutrients (PMID:22254107); (2) Young & Nestle 2002, Am J Public Health (PMID:11818300); (3) Vandevijvere vd. 2015, Bull WHO (PMID:26170502).
- **Çakışma/uyumsuzluk hükmü (yıl çiftleriyle):**
  - UYUMSUZLUK (ALEHTE): Avustralya 1980→2003 — rafine-şeker arzı −%23 ∥ obezite ~3×↑ (ters-yön); SSB 2002→2006 −64 ML ∥ obezite ↑.
  - ÇAKIŞMA (LEHTE, gizlenmedi): ABD — porsiyon-kırılması 1970'ler-başlangıç/1980'ler-keskin ∥ obezite-kırılması 1976–1980 ∥ arz +500 kcal/gün ∥ alım +200 kcal/gün.
  - GLOBAL ÇAPA: 56/69 ülke eş-artış (HIC P<0.001) LEHTE; 8/69 uyumsuz (Eritre, İzlanda, Malezya, Türkiye −602 kJ/gün 1993–2003, Özbekistan; + İran, G. Afrika, Ruanda) ALEHTE-azınlık.
- **K5b dalga-hükmü:** ALEHTE ülke-düzeyinde savunulabilir (en güçlü: Avustralya-şeker ters-yönü); evrensel değildir (ABD + global-HIC çakışması mevcuttur).
