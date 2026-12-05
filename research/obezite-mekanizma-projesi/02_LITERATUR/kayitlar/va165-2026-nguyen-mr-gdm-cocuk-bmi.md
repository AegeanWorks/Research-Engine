# ÇALIŞMA KAYDI — va165 Nguyen 2026, GDM/glisemi → 8–10y BMI: iki-örneklem MR null + maternal/offspring-ayrışımı

> Sorgu damgası: 2026-11-04 · Europe PMC REST + web: TITLE_ABS:("maternal obesity" OR "pre-pregnancy BMI" OR GDM OR "gestational diabetes") AND TITLE_ABS:(offspring) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(sibling OR "Mendelian" OR prospective)
> Bu kayıt sorgu-kümesinden seçildi (sayfa-1, hit #20); PMID/DOI Europe PMC core-kayıt ile doğrulandı (PMID 42116159 / PMCID PMC13330051).

---

## KÜNYE
- **Başlık:** Disentangling the relationship between intrauterine exposures and offspring growth in mid-childhood
- **Yazarlar / yıl / dergi:** Nguyen KM, Karimi R, Vaudel M, Havdahl A, Johansson S, Evans DM, Warrington NM / 2026 / BMC Medicine 24(1)
- **DOI / PMID:** 10.1186/s12916-026-04910-z / PMID 42116159 (PMCID PMC13330051; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y)
- **Tam metne erişildi mi:** evet (PMC13330051 fullTextXML; Fig 1–6 + Tablo 1 + metin okundu — sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** hayır (Additional file 2: Tablo S5a/S5b/S7/S9/S10 XLSX açılmadı; yalnızca ana-metin + Fig atıflarıyla alındı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va165 (maternal-obezite zaman-kapısı alt-ajanı, K5b genetik-karıştırma havuzu)

## SINIFLANDIRMA
- **D kodu:** (öneri) D5 — iki-örneklem MR + maternal/offspring-genetik-ayrıştırmalı MR + UKB-replikasyon (genetik-enstrümantal triangülasyon) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = genetik-yatkınlık birimi (GDM log-OR başına / glukoz mmol-L başına / doğum-ağırlığı SD başına) ; insanda ölçülen aralık = popülasyon-GWAS aralığı ; oran = ~1 kat (gözlemsel-enstrümantal)
- **İlgili katman(lar):** L1 (fenotip: 8–10y BMI + boy) + L9 (gelişimsel pencere: gebelik-komplikasyonu/doğum-fenotipi → mid-childhood)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar; aday H21)
- **Rakip model bağlantısı:** M-DEV (test edilen: GDM/hipertansiyon/preeklampsi/doğum-ağırlığı intrauterin-etkisi → çocukluk-BMI) + M-OBS (yöntem: pleiotropi/miras-karıştırması ayrışımı)

## TASARIM
- **Model sistemi:** insan popülasyonu; 26.301 genotipli anne-yavru çifti (ALSPAC + BiB + MoBa üç-kohortu) + replikasyon 3.885 UKB anne-yavru çifti; prospektif doğum-kohortları
- **n:** keşif 26.301 anne-yavru çifti; replikasyon 3.885 UKB çifti; maruziyet-GWAS N=50.404–898.130; sonlanım-GWAS N=131.279–210.248 (metin-aralığı) ; **biyolojik replikat** yok (gözlemsel-genetik) / teknik replikat yok
- **Süre:** maruziyet gebelik/doğum-fenotipi → sonlanım 8–10y BMI + boy
- **Maruziyet / müdahale:** genetik-enstrümanlar (P<5×10⁻⁸): gestasyonel-diyabet, gestasyonel-hipertansiyon, preeklampsi + doğum-ağırlığı/süresi/plasenta-ağırlığı; maternal-etki/offspring-etki ayrıştırmalı SNP-setleri (M-ALL/M-SPECIFIC/F-ALL/F-SPECIFIC); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** paternal doğum-ağırlığı allel-skoru negatif-kontrolü + maternal/offspring-allel-skoru ayrışımı (miras-karıştırma kontrolü); diyet kontrolü yok
- **Randomizasyon:** yok (Mendel-randomizasyonu enstrümantal) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok
- **Birincil sonlanım (önceden belirlenmiş):** 8–10y BMI-SDS + boy-SDS (SD-biriminde nedensel-beta)
- **Ölçüm yöntemi:** kohort antropometrisi (BMI/boy standardize) + GWAS-özet-istatistik IVW + duyarlılık-MR (Egger/medyan/mod)
- **Kayıt (registry) no ve protokol uyumu:** MR-protokolü; K9 ön-kayıt yok; heterojenite + MR-Egger-intercept pleiotropi-testli; marjinal-vs-koşullu SNP-sonlanım karşılaştırmalı

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan MR-triangülasyonu — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Kademe tanımı (bu kayıt):** ham-gözlemsel-merdiven YOK (MR-çalışması; kovaryat-ayarlı gözlemsel beta raporlanmıyor). Kademe-1 = IVW-birincil; kademe-2 = duyarlılık-MR (Egger/medyan/mod) + heterojenite/pleiotropi-testleri; kademe-3 = maternal/offspring-ayrıştırmalı + paternal-negatif-kontrol + UKB-replikasyon.

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| **GDM → 8–10y BMI (kademe-1 IVW): β** | — | **+0.03 SD (log-OR başına)** | — | — | **%95 CI −0.02–0.07 (null)** | **Fig 3 + Tablo S5a** |
| GDM → 8–10y boy (kademe-1 IVW): β | — | +0.05 SD | — | — | %95 CI 0.002–0.09 (sınırda) | Fig 3 + S5a |
| GDM → boy (kademe-2/3): | — | diğer-MR + UKB'de nulla-sönüyor | — | — | replikasyonsuz | metin + S5a |
| Gestasyonel-hipertansiyon → BMI: β | — | −0.03 SD (log-OR başına) | — | — | %95 CI −0.18–0.05 (null) | Fig 3 + S5a |
| Gestasyonel-hipertansiyon → boy: β | — | −0.04 SD | — | — | %95 CI −0.12–0.03 (null) | Fig 3 + S5a |
| Preeklampsi → BMI: β | — | −0.05 SD | — | — | %95 CI −0.14–0.04 (null) | Fig 3 + S5a |
| Preeklampsi → boy: β | — | +0.01 SD | — | — | %95 CI −0.07–0.09 (null) | Fig 3 + S5a |
| Doğum-ağırlığı → 8–10y BMI (F-ALL): β | — | +0.25 SD (SD başına) | — | — | %95 CI 0.16–0.33 | Fig 4 + S5b |
| Doğum-ağırlığı → 8–10y BMI (F-SPECIFIC): β | — | +0.25 SD | — | — | %95 CI 0.14–0.36 | Fig 4 + S5b |
| Doğum-ağırlığı → 8–10y boy (F-ALL): β | — | +0.41 SD | — | — | %95 CI 0.30–0.52 (heterojen) | Fig 4 + S5b |
| Özet-bulgu doğum-ağırlığı → BMI | — | β=+0.30 SD | — | — | %95 CI 0.21–0.40, pleiotropi-baskın | özet + metin |
| Özet-bulgu doğum-ağırlığı → boy | — | β=+0.45 SD | — | — | %95 CI 0.33–0.57, boy-uzunluğu + maternal-boy-aracılı | özet + metin |
| Maternal intrauterin-etki (doğum-ağırlığı/süre/plasenta üzerinden) → BMI | — | güçlü-kanıt YOK (M-ALL/M-SPECIFIC null) | — | — | Fig6 + S9 | Fig 6 + S9 |
| Paternal doğum-ağırlığı allel-skoru → yavru-boy (negatif-kontrol) | — | β=+0.001 SD | — | — | %95 CI −0.0013–0.0025 (null) | S10 + metin |
| Maternal allel-skoru → yavru-boy | — | β=+0.0005 SD | — | — | %95 CI −0.0014–0.0025 (null) | S10 + metin |
| Offspring allel-skoru → yavru-boy | — | β=−0.0008 SD | — | — | %95 CI −0.003–0.0015 (null) | S10 + metin |

- **Dağılım ölçüsü:** MR-beta %95 CI (IVW + duyarlılık); heterojenite-p + Egger-intercept (S-tabloları)
- **Baz değer (baseline) ve mutlak ölçek:** (K8) SD-birimli betalar; mutlak kg/m² dönüşümü raporlanmıyor
- **Doz–yanıt (K4):** lineer-IVW varsayımı; doz-seviyesi yok (tek-enstrüman-demeti)
- **Zaman seyri:** tek-sonlanım (8–10y); doğum→mid-childhood nedensel-pencere
- **Etki büyüklüğü (standardize):** GDM→BMI +0.03 SD (null, dar-CI); doğum-ağırlığı→BMI +0.25–0.30 SD (pleiotropi-baskın); doğum-ağırlığı→boy +0.41–0.45 SD
- **Dropout / kayıp veri:** GWAS-özet-düzeyi; UKB-replikasyon küçük (3.885, geniş-CI); marjinal-vs-koşullu SNP-analizi tutarlı (UKB marjinal-CI geniş)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3–6 orman-grafikleri (nokta + CI-bar); S5a/S5b/S7/S9/S10 sayısal-tabloları bu kayıtta kapalı (ana-metin alıntıları)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** GDM/glisemi-enstrümanları 8–10y BMI'da nulla-centrili dar-CI veriyor (+0.03 [−0.02–0.07]); gestasyonel-hipertansiyon/preeklampsi de null. Doğum-ağırlığı→BMI ilişkisi var (+0.25–0.30) ama yazar-ayrışımında pleiotropi-baskın; maternal-intrauterin-etki (süre/plasenta-yolu) null. Paternal-negatif-kontrol de null.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "GDM intrauterin-programlama yapmaz-kanıtlandı" göstermez — küçük-etki + geç-ergenlik-sonlanımı + güç-sınırı (UKB 3.885) kalır; boy-bulgusu (+0.05 [0.002–0.09]) duyarlılık/UKB'de sönüyor (kırılgan-sinyal).
- **Nedensellik etiketi (K6):** MR-NULL (öneri — ana oturum hükmeder) · **Gerekçe:** birincil-IVW + duyarlılık-MR + UKB-replikasyon + allel-skor-negatif-kontrolleri aynı-yönde null; doğum-ağırlığı→BMI pleiotropi-açıklamalı
- **Ters nedensellik kontrolü (K7):** tasarım-gereği ayrışık (germline-enstrüman; ters-yön olanaksız) + paternal-negatif-kontrol mevcut
- **İnsana çeviri mesafesi:** doğrudan insan-genetiği; evren Avrupa-köken GWAS + 3-kohort → diğer-kökenlere genelleme-sınırlı; SD-birimi klinik-eşiğe çevrilmemiş

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "GDM/hipertansiyon/preeklampsi/doğum-ağırlığı/süre/plasenta üzerinden intrauterin-maruziyetler 8–10y BMI/boyun ana-sürücüsü olası-değil; doğum-ağırlığı→boy ilişkisi iskeletsel-büyüme (boy-uzunluğu + maternal-boy) ile açıklanır, BMI-ilişkisi genetik-pleiotropi-baskındır."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar heterojenite (boy-analizi P=2.72×10⁻⁵) + UKB-sönümü + boy-uzunluğu-ayrışmazlığını açıkça yazıyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Avrupa-köken ağırlık; doğum-uzunluğu maternal/offspring-ayrıştırmasız (boy-aracılık çözümsüz); UKB-replikasyon küçük (3.885, geniş-CI); tek-zaman-sonlanımı (8–10y, ergenlik-sonrası bilinmez)
- **İstatistik sorunlar:** S-tabloları kapalı (bu kayıtta sayısal-duyarlılık tam-denetlenemedi); boy-analizinde heterojenite (P=2.72×10⁻⁵); GDM→boy sınırda-sinyali çoklu-test-kırılganı
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** makale-içi fon-bildirimi (tam-metin); yazar-beyanlı çıkar-çatışması notu
- **Tekrarlanabilirlik (K10):** UKB-içi-replikasyon mevcut (yön-tutarlı, güç-sınırlı); bağımsız-dış-tekrar bu kayıtta yok

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** GDM/glisemi → mid-childhood-BMI güçlü-intrauterin-etki iddiası: (i) GDM→BMI +0.03 [−0.02–0.07] (Fig3/S5a), (ii) maternal-intrauterin-etki null (Fig6/S9), (iii) paternal-negatif-kontrol null (S10)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Richmond MR-PRS serisi (ALSPAC+BiB maternal-BMI→adolesan-adiposite, tartışma-atfı); Tyrrell 2016 JAMA MR (maternal-BMI/glukoz→doğum-ağırlığı, sorgu-dışı tamamlayıcı); Warrington maternal/offspring-ayrıştırma yöntem-refi
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) doğum-uzunluğu-ayrıştırmalı + ergenlik-sonrası-BMI MR tekrarı gerekli

---

*Uyarı-işleme özeti (tahmin-başı): Gözlemsel ham-merdiven YOKTUR (saf-MR). Kademe-1 IVW (GDM→BMI +0.03 [−0.02–0.07] null), kademe-2 duyarlılık-MR + pleiotropi-testleri, kademe-3 maternal/offspring-ayrışımı + paternal-negatif-kontrol (tümü null, S10) + UKB-replikasyon. Doğum-ağırlığı→BMI +0.25–0.30 pleiotropi-baskın; nedensel-intrauterin okunmaz.*
