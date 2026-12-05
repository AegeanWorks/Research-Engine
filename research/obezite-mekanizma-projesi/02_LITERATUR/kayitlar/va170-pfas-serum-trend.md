# VA-170 PFAS SERUM-TRENDİ — TEK ARAMA-DİZESİ KAYDI

## KÜNYE
- **Kayıt:** `va170-pfas-serum-trend.md`
- **Tarih / tur:** 2026-11-04 / VA-170 trend (tek arama-dizesi görevi)
- **Kapsam:** PFAS serum-trendi + eklemli-seri varlığı taraması; defter/ledger/Z-skoru/senteze dokunulmadı
- **Atanmış sorgu (verbatim):** `TITLE_ABS:(PFAS OR "perfluoroalkyl" OR PFOA OR PFOS) AND TITLE_ABS:(trend OR "time series" OR NHANES OR serum) AND TITLE_ABS:(2000 OR 2010 OR 2020 OR decline OR decrease)`
- **Kaynak:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`), `resultType=core`, 2026-11-04
- **Dönen / isabit:** **492** (tam dize, `hitCount=492`); ilk 25 başlık/özet tarandı
- **Tam metne erişildi mi:** kısmi — REST özet + açık özetler erişildi; Pan 2024 tam-HTML (EuropePMC/MDPI) 403 → ilgili Fig/Tab sayıları websearch önbelleği + REST özetinden alındı → **TASLAK + K12f** bayraklı bölümler aşağıda işaretli
- **Supplement okundu mu:** hayır
- **Kaydeden:** VA-170 trend taraması

## SINIFLANDIRMA
- **D kodu:** D0 (tarama/kayıt; bu dosya etki tahmini üretmez; trend sayıları alıntıdır)
- **E kodu:** E4 (insan-serumunda ≥2-noktalı PFAS serisi VAR, ancak aynı-popülasyonda PFAS×adipozite joint-modeli YOK)
- **İlgili katman(lar):** L2 (maruziyet-trendi / serum biyomonitoring)
- **İlgili hipotez kartı/kartları:** H12 (PFAS ekseni)
- **Rakip model bağlantısı:** yok (maruziyet-trend kaydı; model testi değil)
- **K1:** Bu kayıt tek arama-dizesinin ürünüdür; dış kaynak eklenmedi, zincir genişletilmedi

## TASARIM
- **Model sistemi:** Literatür taraması; NHANES-tipi serum PFAS zaman-serisi + aynı-popülasyonda PFAS×adipozite eklemli-analiz arandı.
- **n:** Tarama n = 492 başlık/özet (ilk 25 tarandı); Fig/Tab düzeyine inen trend adayı = 2 (aşağıda).
- **Süre / dönem:** Sorguda tarih filtresi yok; aday dönemleri 1999–2000 → 2017–2018 ve 1999–2000 → 2017–Mart 2020.
- **Maruziyet / müdahale:** yok (gözlemsel tarama).
- **Kontrol grubu:** yok.
- **Randomizasyon / körleme:** uygulanamaz.
- **Birincil sonlanım (önceden belirlenmiş):** Botelho-tipi Fig-trend (PFOA/PFOS düşüş-% + dönem + n) + EKLEMLİ-analiz (aynı-popülasyonda PFAS×adipozite joint-model) var mı?
- **Ölçüm yöntemi:** Europe PMC REST `hitCount` + başlık/özet taraması; adaylarda PMID `EXT_ID` doğrulama + retraction (`PUB_TYPE:"Retraction"`) taraması; Fig/Tab dörtlü (matriks+yöntem+dönem+n) kontrolü.
- **Kayıt no / protokol uyumu:** VA-170; **T254 omurgası YENİDEN OKUNMADI** (zincir onlara varırsa mevcut iddia-no'ya bağlanır; bu turda ikinci iddia yazılmadı).
- **EKLEMLİ≠AYRI KURALI:** Ayrı-yayınlanan trendlerin yan-yana-konması eklemli-analiz DEĞİLDİR — eklemli-bulgu ayrı-satırda tutuldu (§VERİ son satır).

## VERİ
| Sorgu / kalem | Sayı | Kaynak |
|---|---|---|
| Tam dize (yukarıda) | **492 isabet** | Europe PMC REST, 2026-11-04, `resultType=core` |
| İlk-pencere taraması | 25 başlık/özet | aynı gün |
| Fig/Tab düzeyine inen serum-trend adayı | **2** | aşağıda (A1, A2) |
| Aynı-popülasyonda PFAS×adipozite joint-model adayı | **0 (bulunamadı)** | ayrı-satır, eklemli≠ayrı kuralı |

**A1 — Botelho-tipi omurga-trend (CDC NHANES referansı):**
- **Künye:** Botelho JC ve ark., Environ Res. 2025 Apr;270:120916. **PMID 39848516**, PMCID PMC12082571, DOI 10.1016/j.envres.2025.120916.
- **Doğrulama:** Europe PMC REST `EXT_ID:39848516` → `hitCount=1`, `inEPMC=Y`, `inPMC=Y`; kayıt statüsü `ppublish`; geri-çekme notu yok (kayıtta retraction bayrağı yok).
- **Tasarım/n/dönem:** NHANES ≥12 yaş, dokuz cycle 1999–2000 → 2017–Mart 2020; legacy PFAS (PFHxS/PFOS/PFOA/PFNA) serum GM serisi; Table 1 + Fig. S1.
- **K8 (mutlak + baz + dönem):** GM düşüş 1999–2000 → 2017–Mart 2020: **PFOS %87, PFOA %74, PFHxS %52**; PFNA 1999–2000 → 2009–2010 **%130 artış**, ardından 2009–2010 → 2017–Mart 2020 **%63 düşüş**, net 1999–2000 → 2017–Mart 2020 **%16 düşüş**. 2017–Mart 2020'de 12–19 yaş grubunun >%96'sında legacy PFAS ölçülebilir düzeyde.
- **Erişim:** REST özet erişildi; tam Fig sayıları özet + PMC kaydından (açık) — doğrudan iddia üretmez, alıntıdır.

**A2 — Komorbidite-altgrup trendi (Pan-tipi):**
- **Künye:** Pan J ve ark., Toxics. 2024;12(5):314. **PMID 38787093**, PMCID PMC11125848, DOI 10.3390/toxics12050314.
- **Doğrulama:** Europe PMC REST `EXT_ID:38787093` → `hitCount=1`, `inEPMC=Y`, `isOpenAccess=Y`; `PUB_TYPE:Retraction` sorgusu → `hitCount=0` (geri-çekme yok).
- **Tasarım/n/dönem:** NHANES 1999–2000 → 2017–2018 (dokuz cycle), ≥20 yaş, **n=13.887**; cinsiyet-yaş standardize GM; joinpoint log-lineer regresyon, AAPC + %95 GA; Fig. 1/Fig. 2 + Table 3 + Table S2/S3. **[TASLAK + K12f: tam-HTML 403 nedeniyle Fig sayıları REST özet + websearch önbelleğinden alıntıdır]**
- **K8 (mutlak + baz + dönem) [TASLAK + K12f]:** Tüm katılımcılarda standardize GM **PFOA 4,5 → 1,4 ng/mL** (AAPC −6,7; %95 GA −9,0/−4,3); **PFOS AAPC −8,8** (%95 GA −10,8/−6,7). Altgrup 1999–2000 → 2017–2018 düşüşleri: PFOA diyabet %68,3 (4,1→1,3), CKD %73,2 (4,1→1,1), hiperlipidemi %69,6 (4,6→1,4), CVD %76,0 (5,0→1,2), kanser %77,8 (5,4→1,2); PFOS diyabet %83,4 (27,1→4,5), CKD %87,1 (26,4→3,4), hiperlipidemi %82,9 (28,6→4,9), CVD %85,6 (29,9→4,3), kanser %84,6 (29,2→4,5). Erkek/sigara-içen/KBH-hiperlipidemi-KVH-kanser gruplarında düzey daha yüksek; PFOA'da diyabet+KBH, PFOS'ta diyabet ve KBH-olmayan grupta daha hızlı düşüş (pairwise).
- **Not:** Yazarlar açıkça "This is not an association analysis" der; BMI atfı: farklı BMI grupları arasında serum PFAS ve yarı-ömür farkına dair kanıt yok (atıf düzeyi, bu kayıtta test edilmedi).

**EKLEMLİ-satır (ayrı tutulur):**
- Aynı-popülasyonda PFAS×adipozite joint-model (aynı kohortta serum-trend + adipozite sonlanımını birlikte modelleyen analiz): **bu 25'lik pencerede 0; A1 ve A2'nin yan-yana-konması eklemli sayılmaz.**

## VERİDEN ÇIKARDIĞIMIZ
- **Ne gösteriyor:** Atanmış dize 492 dönüyor; Fig/Tab dörtlüsünü taşıyan **serum-trendi VAR**: A1 (1999–2000 → 2017–Mart 2020, PFOS %87 / PFOA %74) + A2 (1999–2000 → 2017–2018, n=13.887, PFOA 4,5→1,4 ng/mL, PFOS altgrup %83–87). Düşüş yönü iki bağımsız NHANES analizinde tutarlı.
- **Ne göstermiyor:** Aynı-popülasyonda PFAS×adipozite **eklemli-analiz YOK** (bu pencerede); trend varlığı maruziyet-azalışıdır, adipozite-etkisi demek değildir.
- **Nedensellik etiketi (K6):** Trend için `tanımlayıcı-seri`; adipozite etkisi için `hüküm yok` (joint-analiz yokluğunda K6 işletilemez).
- **Ters nedensellik (K7):** Trend kaydında uygulanamaz; komorbidite-altgrup farkları (A2) hastalık→PFAS (böbrek-atılım, ilaç, sağkalım) ters-yönünü dışlamaz — yazarlar da nedensellik kurmaz.
- **İnsana çeviri mesafesi:** NHANES tekrarlı-kesitsel; tek serum ölçümü uzun-dönem düşük-doz maruziyeti yaklaştırmasıdır; A2 yazarları mesleki/konut suyu etkisini dışlar.

## YAZAR İDDİASI
- **A1 (Botelho 2025):** Dört legacy PFAS GM'si %16–87 düştü; 2017–Mart 2020'de gençlerde saptanabilirlik sürüyor; NHANES verisi önceliklendirme/izleme için yararlıdır.
- **A2 (Pan 2024):** 1999–2000 → 2017–2018'de PFOA/PFOS düştü; komorbiditesi olanlarda düzey daha yüksek, düşüş-hızı altgruba göre değişiyor; çevresel kimyasalların kronik-hastalık başlangıcındaki rolü vurgulanır (asosiasyon analizi değildir).
- **Veriyle uyumlu mu:** Yön (% düşüşler + AAPC negatif + GA sıfırı dışlıyor) özet düzeyinde uyumlu; tam Fig doğrulaması K12f nedeniyle TASLAK bırakıldı.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik:** `TITLE_ABS` sorgusu tam-metinde geçen serileri kaçırır; Fig/Tab yalnızca 2 adayda kontrol edildi; A2 tam-HTML 403 → sayılar ikincil alıntıdır (**TASLAK + K12f**).
- **İstatistik:** `hitCount=492` sorgu-anlık izdir, gün-içi değişebilir; AAPC'ler yaş-cinsiyet standardize GM'e dayanır, ağırlıklandırma karmaşık-örneklem düzeltmelidir.
- **Komorbidite-altgrup:** Kesitsel altgrup farkı insidans demek değil; ters-nedensellik + sağkalım yanlılığı açık.
- **Finansman / çıkar çatışması (K11):** taranmadı (tek arama kaydı).
- **Tekrarlanabilirlik (K10):** Sorgu-dizesi + tarih + `hitCount` + PMID `EXT_ID` doğrulamaları verildi; Europe PMC REST ile tekrarlanabilir.
- **Omurga kilidi:** T254 yeniden okunmadı; zincir çakışırsa mevcut iddia-no'ya bağlanacaktır.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (taslak tarama; trend alıntısı iddia üretmez; VA-170 hükmü sentezde verilir).
- **Bu çalışmanın zayıflattığı iddia(lar):** yok.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** PMID 39848516 (Botelho 2025, Table 1/Fig. S1 tam GM serisi); PMID 38787093 (Pan 2024, Fig. 1/2 + Table 3/S2/S3 tam sayılar, K12f kalkınca doğrula).
- **Açtığı veri açığı:** VA-170 falsifikatörüne not: serum-trendi VAR (makas: PFOA ~%70–78, PFOS ~%83–87, dönem ~1999–2018/2020); aynı-popülasyonda PFAS×adipozite **eklemli-analiz YOK** (ayrı-satır). T254 omurgasına dokunulmadı.
