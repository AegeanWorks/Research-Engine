# ÇALIŞMA KAYDI — Dunford & Popkin 2017, ABD yetişkin atıştırma enerjisi 1977→2012 + zamanlama-kohort karşılaştırması

> VA-168 zamanlama-kohortu (kahvaltı/atıştırma) + NHANES-öğün Figür-düzeyi taraması (T413). Birincil Figür-seri: Dunford 2017 (tam metin PMC).
> Karşılaştırma-kohortu sayıları mevcut kayıtlardan (tekrar okumadan alıntı değil, dosya-no ile bağlı): Ritchie 2012 NGHS prospektif + Kant 2015 pencere + Popkin 2010 EO.
> **Kural K1:** VERİ sayıları tam metin Tablo 1 + Fig 1–3 + Suppl Fig S1'den; abstracttan sayı alınmadı.

---

## KÜNYE
- **Başlık:** Disparities in Snacking Trends in US Adults over a 35 Year Period from 1977 to 2012
- **Yazarlar / yıl / dergi:** Dunford EK, Popkin BM / 2017 / Nutrients 9(8):809
- **DOI / PMID:** 10.3390/nu9080809 / PMID 28749436 (PMCID PMC5579603; Europe PMC core-kayıt ile doğrulandı)
- **Tam metne erişildi mi:** evet (PMC açık erişim CC-BY; Methods §2 + Tablo 1 + Fig 1–3 + Suppl Fig S1 + Discussion sınırlamaları doğrulandı; 2026-11-06)
- **Supplement okundu mu:** evet (kısmi — Fig S1 ırk-içecek/yiyecek eğrileri + Tab S1 örneklem + Tab S2 2009–12 kaynak sıralaması metinden tarandı; PDF eki ayrıca indirilmedi)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / va168-zamanlama

## SINIFLANDIRMA
- **D kodu:** D9 (8 dalgalı tekrarlı-kesitsel ulusal zaman serisi; NFCS/CSFII/NHANES; maruziyet öz-bildirime dayalı → D3z tavanı geçerli)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gözlenen popülasyon aralığı (0–~3 atıştırma/gün; ~130–580 kcal/gün atıştırma) ; insanda ölçülen aralık = aynı seriler ; oran = 1 kat (gözlemsel, doz verilmedi)
- **İlgili katman(lar):** L1 (popülasyon fenotipi / alım örüntüsü + zaman serisi)
- **İlgili hipotez kartı/kartları:** H07 (öğün sıklığı/atıştırma/yeme-penceresi sürücüsü — bu kayıt yargılamaz, sayı verir)
- **Rakip model bağlantısı:** M-EBM (alım tarafı: atıştırma enerjisi × kaynak kompozisyonu); M-CIRC'e pencere bağlamı yalnızca karşılaştırmada (bu seri pencere ölçmedi)

## TASARIM
- **Model sistemi:** ABD sivil-kurumsal-dışı hanehalkı; ≥19 yaş yetişkinler
- **n:** toplam 74.291 (8 anket toplamı; dalga-n Tab S1'de; analiz-ağırlıklı) ; grup başına yok (sürekli/kategorik trend) ; **biyolojik replikat** yok (kesitsel dalgalar) / teknik replikat yok
- **Süre:** 1977–78 (NFCS) → 1989–91 (CSFII) → 1994–96/1997–98 (CSFII) → 2003–04/2005–06 (NHANES) → 2009–10/2011–12 (NHANES); ~35 yıl, 5 rapor-dönemi
- **Maruziyet / müdahale:** takvim dönemi (gözlemsel; müdahale yok)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** yok (dönem karşılaştırması; survey-ağırlıklı; ırk/yaş/eğitim/gelir tabakalı)
- **Randomizasyon:** yok · **Körleme:** geçerli değil
- **Birincil sonlanım (önceden belirlenmiş):** kişi-başı atıştırma enerjisi (kcal/gün) + atıştırma olay/gün + atıştıran % + kaynak-kompozisyon (yiyecek/içecek UNC-CH 107 grup)
- **Ölçüm yöntemi:** ilk-gün tek 24-saat geri çağırma (görüşmeci-yönetimli; NFCS: 1 recall + 2 günlük kayıt; CSFII 94–96: 2 ayrı-gün recall; NHANES 2003–12: AMPM bilgisayar-destekli; yöntem-kayması dönemle karışık — ZAYIFLIKLAR'da). Yalnızca 1. gün kullanıldı (USDA önerisi).
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 yok)

### Tasarım kontrol listesi
- İnsan gözlemsel çalışması; hayvan/hücre listeleri geçerli değil.

## TANIM (bu kaydın ASIL VERİSİ — öğün/atıştırma + eşik/içecek kuralı)
- **Atıştırma = katılımcı-öz-tanımı:** ankette yeme olayı için sorulan isim esas. Atıştırma sayılan etiketler: `snack`, `botana`, `bebida`, `bocadillo`, `tentempie` + yemek/kahve-içecek molası (food/coffee-beverage break). Kahvaltı/öğle/akşam etiketleri atıştırma DIŞI.
- **Kahvaltı ayrımı bu seride YOK:** kahvaltı-atlama sıklığı, kahvaltı saati ve pencere (ilk–son epizot) ÖLÇÜLMEDİ. Kahvaltı-tanımı için kohort karşılaştırması kullanılır (aşağıda): Ritchie 2012'de ≥%15 günlük-kcal = öğün (araştırmacı-kuralı, öz-tanım değil); Kant 2015'te katılımcı-etiketi (kahvaltı/öğle/akşam = ana öğün).
- **Birleştirme kuralı:** raporda 15/30-dk birleştirme kuralı YAZMIYOR (Popkin 2010'daki 15-dk atıştırma / 30-dk öğün kuralı burada tekrarlanmadı — yöntem-karşılaştırmasında dikkate alınmalı).
- **Eşik:** kcal eşiği YOK (≥1 kcal fiilen; su-dahilliği raporda ayrıştırılmadı; Murakami ≥50 kcal / ≥210 kJ eşikleriyle birebir değil).
- **İçecek kuralı:** içecek-tek-başına olaylar DAHİL (SSB, süt, kahve-çay, alkol ayrı UNC-CH gruplarında; alkol atıştırma-içinde raporlandı).
- **Zaman-çözünürlük:** pencere/saat ölçümü YOK (Kant 2015'teki 12.0–13.2 sa pencere bu seride yok — bu kayıt pencere eğimi vermez).

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım (Tablo 1, kişi-başı) | 1977–78 | 2003–06 (tepe) | 2009–12 | Uç-uç fark (77→12) | p (vs 2009–12) | Kaynak |
|---|---|---|---|---|---|---|
| Atıştırma olay/gün, 19–29 yaş | 1.1 | 2.2 | 2.2 | **+1.1** | <0.01 (d işareti) | Tab 1 |
| Atıştırma kcal/gün, 19–29 yaş | 262 | 582 | 516 | **+254** | <0.01 | Tab 1 |
| Atıştıran %, 19–29 yaş | 60 | 86 | 85 | **+25 puan** | <0.01 | Tab 1 |
| Atıştıran-içi kcal/gün, 19–29 | 439 | 675 | 607 | **+168** | <0.01 | Tab 1 |
| Atıştırma olay/gün, 30–59 yaş | 1.1 | 2.4 | 2.3 | **+1.2** | <0.01 | Tab 1 |
| Atıştırma kcal/gün, 30–59 yaş | 208 | 497 | 484 | **+276** | <0.01 | Tab 1 |
| Atıştıran %, 30–59 yaş | 61 | 88 | 87 | **+26 puan** | <0.01 | Tab 1 |
| Atıştıran-içi kcal/gün, 30–59 | 344 | 566 | 554 | **+210** | <0.01 | Tab 1 |
| Atıştırma olay/gün, 60+ yaş | 0.8 | 2.1 | 2.1 | **+1.3** | <0.01 | Tab 1 |
| Atıştırma kcal/gün, 60+ yaş | 135 | 342 | 347 | **+212 (düşüş YOK)** | <0.01 | Tab 1 |
| Atıştıran %, 60+ yaş | 50 | 87 | 85 | **+35 puan** | <0.01 | Tab 1 |
| Atıştırma kcal/gün, Hispanik | 167 | 405 | 418 | **+251 (2006-sonrası artış süren TEK grup)** | <0.01 | Tab 1 + §3.3 |
| Atıştırma kcal/gün, NH-White | 217 | 483 | 462 | **+245** | <0.01 | Tab 1 |
| Atıştırma kcal/gün, NH-Black | 131 | 542 | 515 | **+384 (en düşükten en yükseğe)** | <0.01 | Tab 1 + §3.3 |
| Atıştırma kcal/gün, Other-race | 204 | 408 | 385 | **+181** | <0.01 | Tab 1 |
| Atıştırma olay/gün, NH-Black | 0.6 | 2.0 | 2.1 | **+1.5** | <0.01 | Tab 1 |
| Atıştıran-içi kcal/gün, NH-Black (09–12) | — | 643 (03–06) | 629 | en-yüksek ırk (bir sonraki gruptan +102) | <0.01 | Tab 1 metni |

| Kaynak-kompozisyon (Fig düzeyinde) | Örüntü | Sayı | p | Kaynak |
|---|---|---|---|---|
| Tuzlu-atıştırmalık kcal (tüm gruplar 77→12) | artış | yön (Fig 1b) | <0.01 | Fig 1b + metin |
| Tatlılar (desserts+sweets) 77→94–98 artış sonra hafif düşüş | tepe 90'lar | >160 kcal/gün NH-Black (09–12) vs Other-race 106 | <0.01 | Suppl Fig S1c + §3.4 |
| SSB atıştırma-kcal 77–78→94–98 artış → 98→09–12 düşüş | ters-U | NH-Black her dalgada en yüksek; tepe 2003–06 **76 kcal/gün** | <0.01 (77–78 hariç) | Suppl Fig S1a + Abstract |
| Tuzlu-atıştırmalık ırk-sırası 03–06 ve 09–12 | NH-Black en yüksek | yön | <0.01 | Suppl Fig S1b |
| Tahıl-bazlı tatlılar 09–12 tüm ırklarda #1 kaynak; ilk-6 kaynağın %60'ı tuzlu/tatlı/SSB | kompozisyon | oran | — | Tab S2 + §3.4 |
| İçecek-atıştırma 77→12 hafif artış; yiyecek-atıştırma tüm ırklarda >%50 artış | ayrışma | yön | <0.01 (yiyecek) | Fig 3a–b + §3.3 |

- **Dağılım ölçüsü:** ortalama (kişi-başı ağırlıklı); SD/SE Tablo 1'de VERİLMEDİ (bireysel yayılım yok — grup karşılaştırması Bonferroni-düzeltmeli ANOVA/t-test, eşik p≤0.01)
- **Baz değer (K8) ve mutlak ölçek:** yetişkin bazı 1977–78'de 0.6–1.1 olay/gün, 131–262 kcal/gün, %38–61 atıştıran — artışlar bu bazın üzerine; 2009–12 mutlak düzey ~385–516 kcal/gün (~2.1–2.3 olay/gün, %83–88 atıştıran)
- **Doz–yanıt (K4):** doz yok (dönem); eğri şekli: 1977→2003–06 monoton artış + 2006→2012 plato/hafif düşüş (Hispanik hariç; 60+ yaşta düşüş yok) — ters-U/plato
- **Zaman seyri / dönüm noktası:** tepe 2003–06 (çoğu yaş/ırk grubunda); 2006–12 düşüş yalnızca 19–29 yaşta anlamlı (Tab 1); SSB düşüşü 1998→2012, yiyecek-artışı sürüyor
- **Etki büyüklüğü (standardize):** hesaplanmadı (survey-ağırlıklı ortalamalar; ham mikro-veri yok)
- **Dropout / kayıp veri:** kesitsel dalgalar; yanıt-oran eğrisi raporda yok; yalnızca 1. gün recall kullanıldı (2. gün telefon-recall dışarıda)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1a içecek-kaynak çubukları (SSB+alkol 2006-tepeli, süt/kahve-çay düz), Fig 1b yiyecek-kaynak çubukları (süt/meyve-sebze 09–12 > 77–78; et-balık düşüş), Fig 2 ırk-toplam eğrileri, Fig 3a–b içecek/yiyecek ırk-ayrışması, Suppl Fig S1a–c ırk×kaynak eğrileri (sayılar metinden alındı; Fig-içi piksel okuma yapılmadı)

### ZAMANLAMA-KOHORT BAĞLAMI (kahvaltı/atıştırma prospektif — bu serinin test edemediği yön)
- Bu seri nedensellik kuramaz (tekrarlı-kesitsel; BMI/adipozite sonlanımı YOK). Yön için mevcut prospektif kayıtlar (dosya-no ile, sayı tekrarı değil sayı-bağı):
- Ritchie 2012 NGHS kız-adölesan 10-yıl (kayıt `va168-2012-ritchie-yeme-sikligi.md` Tab 3): toplam-sıklık 1–3/gün BMI-değişimi +7.83±0.37 vs >6/gün +6.54±0.30 (fark −1.29, overall p=0.013); WC +12.49±0.86 vs +10.26±0.72 cm (p=0.036) — **ters-yönlü** (seyrek-yiyen daha fazla artar).
- El Alam 2026 obez-klinik kesitsel-null (kayıt `va168-k5a-2026-elalam-ogun-sikligi-null.md`): yağ% SFM 47.1±7.0 vs 3LM 46.1±7.0 (fark +1.0 puan, ANOVA p=0.604, η²=0.003) — null.
- Cowan 2020 NHANES-tanım-null (kayıt `va168-k5b-2020-cowan-nhanes-tanim.md` Tab 3–5): 4 tanımda sıklık BMI-kategorisinde farklı DEĞİL; OR'lar P<0.001 eşiğinde TÜMÜ null — tanım-eseri uyarısı.
- Kant 2015 pencere-serisi (kayıt `va168-2015-kant-yeme-penceresi.md` Tab 5): pencere erkek 13.2→12.6 sa (−0.6), kadın 12.5→12.0 sa (−0.5), Ptrend<0.0001 — bu serideki sıklık-artışı pencere-kısalmasıyla birlikte okunmalı (iki uçtan sıkışma: kahvaltı +18/+22 dk gecikme, akşam-sonrası −38/−41 dk).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Katılımcı-öz-tanımıyla ABD yetişkin atıştırma enerjisi 1977→2012 ~2 katına çıktı (NH-Black 131→515 kcal/gün ile en düşükten en yükseğe geçti; tepe 2003–06'da 542–582 kcal/gün). Artışı taşıyan tuzlu + tatlılar (sürekli ↑) ve SSB (ters-U, 2006-sonrası ↓); 2009–12'de #1 kaynak tahıl-bazlı tatlılar. 2006→2012'de toplam-atıştırma platosu/hafif düşüşü var (Hispanik ve 60+ hariç).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Obeziteye nedensellik kurmaz (adipozite sonlanımı yok; kohort/yaş/dönem ayrışmadı; birey-içi değişim yok). "Sıklık arttı → obezite arttı" okunamaz: aynı dönemde prospektif kohort ters-yönlü (Ritchie), NHANES-tanım serisi null (Cowan), klinik kesit null (El Alam). Pencere/saat ölçülmedi (aralığı pencereye çevirme).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** tekrarlı-kesitsel dönem karşılaştırması; AMPM-duyarlılığı + öz-tanım kayması dönemle karışık; adipozite-modeli yok
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet = takvim dönemi; birey-yönü yok)
- **İnsana çeviri mesafesi:** doğrudan insan popülasyonu; evren ABD yerleşik hanehalkı ≥19 (kurumsal nüfus yok); tek-gün recall kişi-içi değişkenliği yumuşatmaz

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Atıştırma ABD diyetinin önemli bileşeni olmaya devam ediyor; atıştırmalıklar (SSB, tatlılar, tuzlu) kılavuz-önerisine aykırı; NH-Black dezavantajı endişe verici; gelecek müdaveleler bu grupları hedeflemeli; son düşüşün sürüp sürmeyeceği izlenmeli."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** enerji-artışı + kompozisyon + ırk-makası Tablo 1/Fig 1–3 ile uyumlu; ancak "kılavuz-dışı → müdahale hedefi" çıkarımı bu veride TEST EDİLMEDİ (adipozite/sağlık sonlanımı yok; yazar da ileri-çalışma çağrısı yapar); İspanyolca-etiket çok-anlamlılığı ve öz-tanım kayması Discussion'da itiraf edilir

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** D9/D3z tavanı (öz-bildirim; enerji-düşük-bildirimi obezitede daha fazla — eğim yukarı-yanlı olabilir); 1977–78'de 1 görüşme+öz-kayıt vs sonra AMPM (1994'te çok-geçişli yöntem atıştırmayı daha fazla yakalar — erken-artışın bir kısmı yöntem-eseri olabilir; yazar kabul eder); köprü-anketi yok; FNDDS-beslenme-kompozisyon assay-değişimleri UNC-CH 107-grup eşlemesiyle yumuşatıldı ama kalıntı var; İspanyolca `bebida/botana` çok-anlamlılığı Hispanik-atıştırmayı şişirebilir (yazar-itirafı); yalnızca 1. gün recall (2. gün telefon-recall dışarıda); kahvaltı-atlama/pencere/saat ölçülmedi.
- **İstatistik sorunları:** Tablo 1'de dağılım (SD/SE) YOK (bireysel yayılım gizli); çoklu karşılaştırma Bonferroni-düzeltmeli (yeterli); Fig-içi sayılar metinden alındı (piksel-okuma yok); gelir/eğitim-farkı NS (güç-sorunu dışlanmadı).
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Robert Wood Johnson Foundation + NIH R01DK098072/DK56350 + CPC P2C HD050924; NHMRC Early Career Fellowship (beyanlı; çıkar çatışması yok beyanı).
- **Tekrarlanabilirlik (K10):** Piernas & Popkin 2010 (yetişkin +0.97 olay, %18→%24 enerji) ve Kant & Graubard 2015 (atıştırma-enerji payı erkek %20→%23, kadın %18→%23) yön-uyumlu; çocuk-serisi Dunford & Popkin 2018 (1977→2014 tuzlu 2-kat, SSB NH-Black artışı) aynı-grup bağımsız-uyumlu; 2006-sonrası düşüş Ng et al. 2014 diyet-dönüm-noktası ile uyumlu.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defteri yazılmaz)
- **Bu çalışmanın zayıflattığı iddia(lar):** "atıştırma-sıklığı tek-başına obezite-öncülüdür" iddiası bu seriyle KURULAMAZ (adipozite-modeli yok) ve prospektif-kohort aleyhte-verisiyle (Ritchie ters-yön p=0.013/0.036; Cowan 4-tanım null; El Alam η²≈0.003 null) sınırlandırılmalı — taşınan-yük sıklık-değil kompozisyon/porsiyon (tuzlu/tatlı/SSB) + tanım-bandında.
- **T252/T281 omurga ile ilişki:** omurgayı TEKRAR OKUMADAN alıntılıyoruz; bu kayıt omurgaya YENİ kesit ekler: (i) 35-yıllık ırk-tabakalı atıştırma-enerji serisi (Tab 1: NH-Black 131→515 kcal/gün makası; tepe 2003–06), (ii) kaynak-kompozisyon Fig-düzeyi (Fig 1a–b + Suppl S1a–c: SSB ters-U + tuzlu/tatlı sürekli-artış; 09–12 #1 tahıl-tatlısı), (iii) 2006–12 plato/düşüş dönüm-noktası (yalnız 19–29 yaşta anlamlı) — Popkin 2010 (+1 EO) ve Kant 2015 (düz toplam-EO + pencere −30/−36 dk) ile birlikte okunmalı: olay-sayısı ↑ ama pencere daralıyor, enerji-yükü kompozisyonda.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Piernas & Popkin 2010 J Nutr (PMID 19955403, yetişkin 1977→2006); Dunford & Popkin 2018 Pediatr Obes (PMID 28508580, çocuk 1977→2014 tamamlayıcısı); Kant & Graubard 2006 AJCN (bu serinin selefi — omurga kapsıyor olabilir, ana oturum karar verir); Croce et al. 2023 J Acad Nutr Diet (PMID 35809782, NHANES 2007–18 okul-öncesi sıklık/boyut — kohort-tamamlayıcı aday)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı sentez ekibince) — aynı-tanımlı NHANES 2013-sonrası atıştırma-enerji devam-serisi bu kayıtta YOK; kahvaltı-atlama prospektif-BMI serisi bu kayıtta YOK (Ritchie-tamamlayıcı erkek/erişkin tekrarı gerekli); içecek-dahil/hariç duyarlılık-tablosu yok; ATUS-zaman-kullanım çapraz-doğrulaması yok

