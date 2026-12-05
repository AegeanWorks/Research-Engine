# ÇALIŞMA KAYDI — VA-160 H2RA-reçete-trendi + kilo-izlemi (Figür düzeyinde, reçete-verisi + kilo-kohortu)

> T406 VA-160 · Şablon `99_SABLONLAR/calisma-kaydi.md` ile üretildi.
> KURAL K1: Aşağıdaki VERİ bölümündeki TÜM sayılar tam-metin Fig/Tab metninden alınmıştır; abstract cümlesi veri değildir ve VERİ'ye alınmamıştır.
> Kural disiplini: ledger/Z/sentez yazılmaz; chunk/INDEX/peer/trap dosyasına dokunulmadı.

---

## KÜNYE
- **Başlık (birleşik kayıt):** H2RA reçete-trendi (Kanada 1996–2019) + kilo-izlemi (NHANES yetişkin kesitsel + pediatrik NAFLD retrospektif kohort) — Figür düzeyinde tarama.
- **Birincil reçete kaynağı:** Levy AR, Stock D, Paterson JM, Tamim H, Chateau D, Quail J, Ronksley PE, Carney G, Reynier P, Targownik L; CNODES Investigators / 2023 / CMAJ Open 11(6):E1033–E1040
- **DOI / PMID / PMCID (reçete):** 10.9778/cmajo.20220131 / 37935487 / PMC10635705 (Europe PMC ile doğrulandı, 2026-11-06)
- **Kilo-kohortu 1 (yetişkin):** Ratliff JC, Barber JA, Palmese LB, Reutenauer EL, Tek C / 2010 / Obesity (Silver Spring) 18(12):2398–2400
- **DOI / PMID / PMCID (kilo-1):** 10.1038/oby.2010.176 / 20706200 / PMC3221329 (doğrulandı, 2026-11-06)
- **Kilo-kohortu 2 (pediatrik, H2 içeren):** Saad M, Syed S, Ilyas M, Gashev AA / 2020 / Children (Basel) 7(12):305
- **DOI / PMID / PMCID (kilo-2):** 10.3390/children7120305 / 33348647 / PMC7766201 (doğrulandı, 2026-11-06)
- **Tam metne erişildi mi:** evet (üçü de açık-erişim tam metin; Fig/Tab okundu) / hayır değil
- **Supplement okundu mu:** hayır (Levy'de yalnızca hakem-yorumu eki; veri eki yok; Ratliff/Saad'da ek yok)
- **Kayıt tarihi / kaydeden:** 2026-11-06 / T406 VA-160 reçete+kilo altoturumu

## SINIFLANDIRMA
- **D kodu:** D9 (reçete-trendi bloğu: seri kesitsel ilaç-kullanım taraması, ekolojik seri) + D3z (kilo blokları: Ratliff kesitsel NHANES + Saad retrospektif kohort, öz-bildirim/EMR maruziyet; biyobelirteç yok) — blok-bazında etiketlendi, tek koda indirgenmedi
- **E kodu:** E1 (reçete bloğu: DDD = klinik maruziyetin kendisi, 300 mg/gün ranitidin WHO-DDD; maruziyet doğrudan ölçülmüş) · kilo blokları E4 (ilaç doz-kan düzeyi yok; Ratliff'te dozaj verisi yok, Saad'da doz-yanıt yok) · **Gerekçe:** kullanılan doz = Levy'de tablet-gücü×adet/DDD formülüyle kümülatif DDD; Ratliff'te doz bilinmiyor; Saad'da süre var (medyan 12,5 ay) doz yok; insanda ölçülen aralık = reçete DDD'si; oran = reçete için 1 kat (özdeş), kilo için hesaplanamaz
- **İlgili katman(lar):** L1 (vücut ağırlığı/BMI enerji-akışı sonlanımı) + L7 (GERD/asit-baskılama GI bağlamı) + L8 (ilaç-maruliyet/kseno-biyotik düğümü)
- **İlgili hipotez kartı/kartları:** H02 (histamin/H2, T243) · Ç-34 (infant H2RA–BMI notu bu kayda taşınmadı, yalnızca atıf)
- **Rakip model bağlantısı:** M-MB (mikrobiyota/asit-baskılama aracılığı) + M-EBM (alım/harcama zemini; diyet+lifi ko-maruziyeti) — nedensellik için değil, karıştırıcı ekseni olarak

## TASARIM
- **Model sistemi (Blok A — reçete):** insan popülasyonu; Kanada 6 eyalet (NS, ON, MB, SK, AB, BC); ≥65 yaş (6 eyalet) + 18–64 yaş (MB/SK/BC tam, AB kısmi); toplum-eczanesi reçete-dispans kayıtları (CNODES dağıtık ağı) + IQVIA OTC-satış (2015–2019)
- **Model sistemi (Blok B1 — Ratliff):** insan popülasyonu; ABD NHANES 2005–2006, ≥18 yaş yetişkin; reçeteli H1-antihistaminik kullananlar vs yaş-cinsiyet eşleşmiş kontroller
- **Model sistemi (Blok B2 — Saad):** insan popülasyonu; tek-merkez pediatrik gastroenteroloji (Driscoll, Corpus Christi); obezite + pediatrik NAFLD tanılı Hispanik çocuklar 8–19 yaş; AH-kullanan vs AH-naif
- **n:** Blok A: 24 yılda ≥65 yaşta 2,4 milyon ranitidin + 0,7 milyon diğer-H2RA reçetesi; <65 yaşta 1,7 milyon ranitidin + 0,6 milyon diğer-H2RA reçetesi (kişi-reçete sayımı, Tablo 1 metni) ; Blok B1: toplam 867 (268 H1-kullanıcı: 174K+94E; 599 kontrol: 401K+198E) ; Blok B2: toplam 32 (13 AH: 10 H1 %76,9 + 3 H2 %23,1; 19 kontrol) — tamamı Hispanik (32/32 %100)
- **Süre:** Blok A: 1996–2019, 5 takvim-dönemi (1996–1999 4-yıl + 2000–2004/2005–2009/2010–2014/2015–2019 5-yıl); Blok B1: kesitsel (2005–2006 NHANES, izlem yok); Blok B2: retrospektif izlem, AH-süre aralığı 3–64 ay (medyan 12,5 ay, ortalama 19,3 ay); başlangıç-BMI = AH-başlangıcına en-yakın kayıt, bitiş-BMI = kesilme-tarihine en-yakın kayıt
- **Maruziyet / müdahale:** Blok A: ranitidin (ATC A02BA02) vs diğer-H2RA (famotidin/simetidin/nizatidin, ATC A02BA03/01/04; tablet/kapsül/sıvı; enjektabl hariç); OTC ranitidin ayrı (IQVIA); Blok B1: reçeteli H1 (setirizin %50 + feksofenadin %37, dozaj yok); Blok B2: AH-kayıt (difenhidramin/hidroksizin/setirizin/loratadin + famotidin/ranitidin; H1/H2 ayrımı Tablo 1'de var, doz-yanıt yok)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** Blok A: kontrol kolu yok (seri kesitsel prevalans; standart payda = Statistics Canada yaş-cinsiyet nüfusu; 2016 Kanada referansıyla direkt standardizasyon); Blok B1: yaş-cinsiyet eşleşmiş AH-kullanmayan kontrol; Blok B2: AH-naif kontrol (aynı klinikte obezite+NAFLD, başlangıç-BMI persentil/z eşdeğer)
- **Randomizasyon:** yok (üç blok da gözlemsel) · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (ölçümler: eczane-kayıt + standart tartı/boy + HPLC-dışı EMR/kayıt; körleme uygulanamaz)
- **Birincil sonlanım (önceden belirlenmiş):** Blok A: dönem-prevalansı (/100 popülasyon) + kümülatif DDD (2015–2019); Blok B1: ağırlık/BMI/bel-çevresi/insülin (kesitsel fark) + fazla-kilolu OR; Blok B2: yıllık BMI-değişimi (%/yıl), BMI-persentil-değişimi (/yıl), BMI-z-değişimi (/yıl) + metabolik panel (TG/glukoz/HDL/LDL/ALT/AST)
- **Ölçüm yöntemi:** Blok A: eczane-dispans talebi (ödeme-onaylı kayıt; tutarlılık-kontrollü) + IQVIA perakende-satış projeksiyonu; Blok B1: standart tartı + boy + bel-çevresi (sağ ilyak-kret üstü yatay) + açlık glukoz (hekzokinaz) + insülin (immünoassay) + lipidler; Blok B2: EMR-büyüme-eğrisi BMI + persentil/z (CDC) + EMR-ilaç-listesi (eklenme/çıkarılma tarihi) + açlık paneli
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok — üçü de registry-öncesi/registry-dışı gözlemsel tasarım; sonlanım-kayması değerlendirilemez (protokol kaydı yok)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan reçete/kohort — liste uygulanmaz.)

## VERİ  ⟵ *sayılar yalnızca tam-metin Fig/Tab/metinden; yorum yok*

### Blok A — Reçete-verisi (Levy 2023, CMAJ Open; Fig1/Fig2/Tablo-1-metin)

| Sonlanım | Kontrol / payda | Maruziyet | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Kümülatif reçete (24 yıl, ≥65) | payda: eyalet yaş-cins nüfusu (StatCan) | ranitidin 2,4 milyon reçete; diğer-H2RA 0,7 milyon reçete | — | ranitidin ~3,4 kat diğer-H2RA | CI yok (betimsel) | Tam-metin Sonuç §1 (Tablo 1 metni) |
| Kümülatif reçete (24 yıl, <65; MB/SK/BC+AB) | aynı payda | ranitidin 1,7 milyon; diğer-H2RA 0,6 milyon | — | ranitidin ~2,8 kat diğer-H2RA | CI yok | Tam-metin Sonuç §1 |
| Dönem-prevalansı ≥65, 1996–1999 (ranitidin) | /100 popülasyon | NS %33; ON %30; MB %18; SK %26; AB %17; BC %11 | eyalet-aralığı 22 puan | NS ≈ 3,0 kat BC | CI yok | Abstract+Sonuç (Tablo 1) |
| Dönem-prevalansı eğilimi ≥65 | pik 1996–1999 veya 2000–2004 | son-dönem (2015–2019) pike göre %40–60 daha-düşük (BC hariç daha-küçük düşüş) | — | −%40 – −%60 | CI yok | Fig1 (6 panel: NS/ON/MB/SK/AB/BC) |
| Dönem-prevalansı eğilimi <65 | aynı Fig1 | SK hafif-azalış; MB/BC stabil | — | ~0 (stabil) | CI yok | Fig1 |
| Cinsiyet-farkı ≥65 | erkek prevalansı (baz) | kadın prevalansı medyan %16 yüksek (IQR %13–%27) | — | +1,16 kat | CI yok | Fig1 + metin |
| Cinsiyet-farkı <65 | erkek prevalansı (baz) | kadın prevalansı medyan %50 yüksek (IQR %37–%70) | — | +1,50 kat | CI yok | Fig1 + metin |
| Kümülatif maruziyet 2015–2019 | 6 eyalet reçeteli + OTC | ≥142 milyon DDD/yıl reçeteli ranitidin (minimum-tahmin; hastane + devlet-dışı-ödeyici hariç; NS/ON <65 için %24,5 OTC-oranıyla ekstrapole) | — | — | CI yok | Fig2 + metin |
| İlaç-ayrımı (ranitidin vs diğer) | diğer-H2RA | ilk-2 dönemde BC hariç ranitidin ≈3 kat diğer-H2RA; BC'de diğer-H2RA ≈2 kat ranitidin (referans-fiyat + jenerik-simetidin politikası) | — | ~3 kat | CI yok | Sonuç §2 + Tartışma (Tett/Yu/policy notu) |
| OTC-paylaşımı | reçeteli | famotidin 1996'dan, ranitidin 1997'den, simetidin 1998'den OTC (nizatidin hiç OTC değil); IQVIA 2015–2019 OTC-DDD Fig2'de ayrı bar | — | — | — | Yöntem + Fig2 lejantı |

- **Dağılım ölçüsü:** prevalanslar standardize-oran (CI yok, betimsel); cinsiyet-farkı medyan + IQR (dağılım IQR ile verilmiş) ← *SD/SEM yok; çeviri yok*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) payda StatCan nüfusu; referans 2016-Kanada standardizasyonu; ilk-dönem mutlak prevalanslar yukarıda (/100); DDD mutlak-yıllık (≥142M DDD/yıl) + DDD-tanımı 300 mg/gün ranitidin (WHO)
- **Doz–yanıt (K4):** değerlendirilemez — dönem-prevalansı doz-merdiveni değildir; kümülatif-DDD maruziyet-miktarıdır ama kilo-sonlanımıyla eşlenmemiş
- **Zaman seyri:** 5 dönem (1996–1999 → 2015–2019); pik ilk-2 dönemde, sonra düşüş; <65'te stabilite Fig1'de paralel-cinsiyet eğrileriyle
- **Etki büyüklüğü (standardize):** hesaplanmadı (betimsel seri; güç hesabı yok)
- **Dropout / kayıp veri:** uygulanamaz (kayıt-tabanlı); ancak kapsama-kaybı var: NS/ON'da <65 devlet-kapsamı yok + 4 eyalet/3 bölge yok + IQVIA OTC-eksikliği + hastane-dispansı hariç → sistematik *alt-tahmin* (Limitasyon §)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig1 cinsiyet-paralelliği (kadın>erkek her-panelde); Fig2 eyalet-barları (ON ≥65'te en-yüksek, <65'te BC en-yüksek — metin cümlesi, sayı Tablo'da)

### Blok B1 — Kilo-kohortu yetişkin (Ratliff 2010, NHANES 2005–2006; Tablo 1 + metin)

| Sonlanım | Kontrol (ort ± SD) | Müdahale H1-kullanıcı (ort ± SD) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Ağırlık erkek (kg) | 87,52 ± 19,83 (n=198) | 97,03 ± 24,40 (n=94) | +9,51 kg | +%10,9 | p<0,001 | Tablo 1 |
| Ağırlık kadın (kg) | 75,59 ± 23,82 (n=401) | 79,96 ± 21,07 (n=174) | +4,37 kg | +%5,8 | p=0,037 | Tablo 1 |
| BMI erkek (kg/m²) | 27,93 ± 5,56 | 30,87 ± 7,57 | +2,94 | +%10,5 | p<0,001 | Tablo 1 |
| BMI kadın (kg/m²) | 28,75 ± 8,77 | 30,49 ± 7,70 | +1,74 | +%6,1 | p=0,024 | Tablo 1 |
| Bel-çevresi erkek (cm) | 98,49 ± 14,31 | 106,47 ± 15,92 | +7,98 cm | +%8,1 | p<0,001 | Tablo 1 |
| Bel-çevresi kadın (cm) | 93,25 ± 17,90 | 96,81 ± 16,64 | +3,56 cm | +%3,8 | p=0,028 | Tablo 1 |
| İnsülin erkek (pmol/L) | 64,65 ± 60,23 | 113,52 ± 94,41 | +48,87 | +%75,6 | p<0,001 | Tablo 1 |
| İnsülin kadın (pmol/L) | 66,48 ± 64,10 | 66,68 ± 47,58 | +0,20 | ~0 | p=0,981 (ns) | Tablo 1 |
| Fazla-kilolu OR erkek | 1,00 (ref) | 1,70 | — | — | %95 GA 1,23–2,31 | Metin (lojistik) |
| Fazla-kilolu OR kadın | 1,00 (ref) | 1,21 | — | — | %95 GA 0,98–1,49 (ns-sınırda) | Metin |
| Fazla-kilolu OR (yaş+cinsiyet ayarlı) | 1,00 (ref) | 1,55 | — | — | %95 GA 1,04–2,31 | Metin |
| H1-ilaç dağılımı | — | setirizin %50 + feksofenadin %37 (geri-kalan diğer-H1; H2RA yok) | — | — | — | Metin |
| Glukoz/lipid (total/LDL/HDL/TG/ApoB) | fark yok (sayısal tabloda yok) | fark yok | ~0 | — | ns | Metin ("data not shown") |

- **Dağılım ölçüsü:** ort ± SD (SEM değil) ← *çeviri gerekmez*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) kontrol mutlakları yukarıda (erkek 87,52 kg / 27,93 BMI; kadın 75,59 kg / 28,75 BMI); yaş-ort H1 46,9 vs kontrol 45,6; ırk H1 %80 NH-beyaz/%8 NH-siyah/%8 Hispanik/%4 diğer vs kontrol %72/%10/%13/%5
- **Doz–yanıt (K4):** değerlendirilemez — tek maruziyet (kullanıyor/kullanmıyor); dozaj ve süre NHANES 2005–2006'da yok (Yöntem'de beyan)
- **Zaman seyri:** yok (kesitsel; öncelik kurulamaz)
- **Etki büyüklüğü (standardize):** d-uydurulmadı (taslakta havuz-SD ile d hesaplanmadı — K1 disiplini)
- **Dropout / kayıp veri:** 268 kullanıcı + 599 eşleşmiş kontrol (tüm sonlanım-bileşenlerini tamamlayanlar; eksik-veri akışı tabloda yok)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** lipid/glukoz sayısalları yok ("data not shown" — VERİ'ye sayı alınmadı)

### Blok B2 — Kilo-kohortu pediatrik H2-içeren (Saad 2020, Children; Tablo 1 + Tablo 2)

| Sonlanım | Kontrol AH-naif (ort ± SEM) | Müdahale AH-kullanan (ort ± SEM) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Başlangıç BMI-persentili | 98,54 (SEM tabloda yok; ort) | 97,62 | −0,92 persentil | −%0,9 | p=0,099 (ns — baz-eşdeğerliği) | Metin §3.2 |
| Başlangıç BMI-z | 2,26 | 2,16 | −0,10 | −%4,4 | p=0,36 (ns) | Metin §3.2 |
| BMI-değişimi/yıl (%/yıl) | +4,57 ± 0,65 | +11,42 ± 3,86 | +6,85 puan | +2,5 kat | p=0,0444 | Tablo 2 |
| BMI-persentil-değişimi/yıl | −0,05 ± 0,07 (−0,055 metinde) | +1,17 ± 0,39 | +1,22 persentil/yıl | yön-tersinmesi | p=0,0008 | Tablo 2 |
| BMI-persentil-değişimi/yıl kadın | −0,085 ± 0,13 | +0,71 ± 0,14 | +0,795 | 8,3 kat (metin) | p=0,0007 | Tablo 2 |
| BMI-persentil-değişimi/yıl erkek | −0,021 ± 0,40 | +2,18 ± 0,60 | +2,20 | 103,8 kat (metin; baz ~0'a bölme artefaktı — mutlak fark esastır) | p=0,011 | Tablo 2 |
| BMI-z-değişimi/yıl | −0,01 ± 0,01 (−0,012 metinde) | +0,23 ± 0,08 | +0,24 | yön-tersinmesi | p=0,0016 | Tablo 2 |
| BMI-z-değişimi/yıl kadın | −0,027 ± 0,02 | +0,13 ± 0,02 | +0,157 | 4,8 kat (metin) | p=0,0004 | Tablo 2 |
| BMI-z-değişimi/yıl erkek | +0,0049 ± 0,08 | +0,44 ± 0,12 | +0,435 | 89,9 kat (metin; aynı artefakt) | p=0,018 | Tablo 2 |
| Total-kolesterol (mg/dL) | 170,59 ± 6,18 | 147,83 ± 8,11 | −22,76 | −%13,3 | p=0,0313 | Tablo 2 |
| LDL (mg/dL) | 102,35 ± 6,46 | 73,75 ± 6,74 | −28,60 | −%27,9 | p=0,0058 | Tablo 2 |
| HDL/TG/glukoz/AST/ALT | fark yok (HDL p=0,2239; TG p=0,9901; glukoz p=0,3986; AST p=0,2494; ALT p=0,1743) | — | ~0 | — | ns | Tablo 2 |

- **Dağılım ölçüsü:** ort ± SEM (SD değil) ← *SD'ye çevrilmedi; SEM olduğu not edildi*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) başlangıç persentil/z yukarıda eşdeğer (ns); yaş medyan AH 13 (ort 13,4, 8–18) vs kontrol 16 (ort 14,9, 10–19); AH-süre medyan 12,5 ay / ortalama 19,3 ay / aralık 3–64 ay
- **Doz–yanıt (K4):** değerlendirilemez — tek maruziyet (kullanıyor/kullanmıyor); süre-aralığı var ama süre-merdivenli sonuç yok; H1/H2 ayrımlı sonuç yok (n=10 H1 + n=3 H2 birleşik analiz)
- **Zaman seyri:** yıllık-normalize eğim (farklı izlem-süreleri /yıl'a bölünmüş); ara-nokta eğrisi yok
- **Etki büyüklüğü (standardize):** hesaplanmadı (n=13/19; güç yok)
- **Dropout / kayıp veri:** 37 adaydan 32 analiz (5 dışlama: viral otoimmün/SLE alternatif-tanı); EMR-eksiksiz beyanı; uyum (adherens) ölçülmedi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** H1/H2 ayrımlı eğim yok (yazarlar limitasyon olarak beyan eder — VERİ'ye uydurulmadı)

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:**
  - Reçete-trendi (Blok A, Fig1/Fig2): ranitidin Kanada'da 1996–2004'te pik yapıp sonra %40–60 düştü (<65'te stabil); kadın>erkek her-panelde paralel; 2015–2019'da hâlâ ≥142M DDD/yıl minimum-maruziyet var. Obezite-artışıyla aynı-yönlü eklemli-trend YOK (reçete düşerken obezite arttı; Z1-ters).
  - Kilo-kohortu (Blok B1+B2, Tablo-düzeyi): H1-antihistaminiklerde kesitsel kilo/BMI/bel artısı (erkekte +9,51 kg / +2,94 BMI; OR 1,55) ve pediatrik-AH'da yıllık persentil-eğimi (+1,17 vs −0,05/yıl) var. ANCAK B1 tamamen H1 (H2RA yok), B2 %76,9 H1 + yalnızca 3 H2 (famotidin/ranitidin) birleşik-analiz — H2RA'ya özgü kilo-etkisi İZOLE EDİLMEDİ.
  - Birlikte: reçete-verisi (H2RA düşüşü) + kilo-verisi (H1-pozitif, H2-bilinmiyor) aynı Fig/Tab'da eklemli-değil; AYRI-kaynaklardır. H2RA→kilo eklemli-trend kurulamadı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):**
  - Ratliff/Saad pozitifliği "H2RA kilo yapar" diye okunamaz (H1-ağırlıklı; H2 n=3; endikasyon/alternatif-tanı/aktivite-kısıtı ayrışmadı).
  - Levy düşüşü "H2RA çekilince obezite durdu" diye okunamaz (PPI-ikamesi + OTC-kayıp + ekolojik yanılgı; birey-düzeyde reçete→kilo bağı yok).
  - Başlangıç-eşdeğerliği (Saad p=0,099/0,36) nedensellik kurmaz (retrospektif, NAFLD-seçilimi, yaş-farkı 13 vs 16).
- **Nedensellik etiketi (K6):** KORELE (üç blok da gözlemsel; doz-merdiveni yok; ayrıştırıcı MR/negatif-kontrol yok) · **Gerekçe:** Blok A ekolojik seri (nedensellik için değil); B1 kesitsel (öncelik yok); B2 retrospektif (seçim + konfounder + H1/H2 karışımı)
- **Ters nedensellik kontrolü (K7):** uygulanabilir ve BOZUK — obezite→GERD→H2RA (Blok A) ve obezite/alerji/aktivite-kısıtı→AH (Blok B) ters-okları açık; ayrıştırıcı veri YOK (endikasyon-tabakalı tahmin hiçbir blokta yok; detay ENDİKASYON bölümünde)
- **İnsana çeviri mesafesi:** doğrudan insan verisi; ancak doz-köprüsü eksik (Ratliff doz yok; Saad doz yok; Levy DDD var ama kiloyla eşlenmemiş) — çeviri için endikasyon-ayarlı prospektif H2RA-kohortu gerekir (VA-160 açığı sürüyor)

## ENDİKASYON ELE ALIŞI (VA-160 zorunlu notu) — dolu
- **Blok A endikasyonu = GERD/ülser/asit-baskılama.** Reçete GERD şiddetiyle doğar; Barak-2002 iskeleti (D0, bu kayda veri değil): obezite→GERD 4 mekanizma (asit-duyarlılık↑, hiyatal-herni prevalansı↑, intra-abdominal-basınç/LES-bozulması, vagal-anormallik→safra/pankreatik-toksisite↑). Obezlerde H2RA-kullanım fazlalığı ilacın kilo-yapmasından DEĞİL, kilonun reçete-doğurmasından kaynaklanabilir (confounding-by-indication). Levy'de endikasyon-tabakası YOK (reçete + BMI aynı Fig/Tab'da yok) → K7 ayrıştırılamadı. PPI-ikamesi (1989-sonrası PPI'ların H2RA'yı dışlaması; BC referans-fiyat politikasında simetidin +379%/kısıtlı-H2RA −%55) reçete-trendini endikasyondan BAĞIMSIZ oynatır — trend×kilo eklemliliği ayrıca kırılır.
- **PPI negatif kontrolü YOK.** Üç blokta da H2RA-vs-PPI kilo-karşılaştırması yok (Yoshikawa/Lipp/Daniels'ta H2RA-kolu yok — T329 notu; bu kayda taşınmadı, yalnızca yokluk-notu). H2RA'ya özgüllük test edilmedi.
- **Blok B endikasyonu = alerji (B1) + NAFLD-kliniği (B2).** B1'de alerji-şiddeti/aktivite-kısıtı/sedasyon ayrışmadı (setirizin minor-sedatif; dozaj yok). B2'de NAFLD-seçilimi (tümü obez+NAFLD; genel-popülasyona genellenemez) + mevsimsel-alerji→dışarı-egzersiz-kısıtı ters-oku yazarlarca beyanlı limitasyon; H1/H2 ayrımı yapılmadı (3 H2 birleşik-analizde erimiş).
- **OTC-körlüğü her-iki-yönde:** Levy'de IQVIA OTC eksik + 1996-öncesi OTC-yokluğu + hastane hariç (sistematik alt-tahmin); Ratliff'te OTC-H1 kayıp (yazarlar %35–50 OTC-kullanımı not eder — gerçek-maruziyet büyük-eksik); Saad'da EMR-dışı OTC-kullanımı bilinmiyor (yazarlarca beyanlı). Reçete = maruziyet-vekilidir, maruziyetin kendisi değildir.
- **Famotidin/simetidin ayrımı KAPANMADI (T329-Ö5):** Levy diğer-3-H2RA'yı birleştirir (famotidin-ayrımlı prevalans Fig'de yok); Ratliff'te H2RA yok; Saad'da 3 H2 birleşik. VA-160 doz-kapısı (reçete-sayısı/DDD/süre-eşiği + ilaç-adı) bu kayıtla kurulamadı — tasarım-borcu açık.
- **Hüküm:** endikasyon-karışması tavanı bireysel-atfı öldürür (T329-Ö3 TUTTU). Bu kayıt reçete-trendi ile kilo-izlemini AYRI-kaynak olarak belgeler; EKLEMLİ (aynı Fig/Tab'da reçete×kilo) bulgu YOK.

## ALEYHTE-VERİ (K5 — adversarial brifing, dolu)
- **K5a (doz/maruziyet-köprüsüne vuran null):** Abernethy 1984 PK (PMID 6364798, TASLAK — bu kayda sayı alınmadı, yalnızca istikamet): obez (113 kg) vs normal (64 kg) simetidin IV tek-dozda yarı-ömür 2,23 vs 2,08 sa, Vd 120 vs 106, klirens 616 vs 579 mL/dk — fark yok, %IBW–Vd r=0,29 (yok). Fazla-kilo farmakokinetik-olarak inert → total-ağırlıkla doz-ölçekleyen H2RA-kilo okumasına ters. (Kayıt: `va160-k5a-1984-abernethy-simetidin-dagilim-null-taslak.md`)
- **K5b (kilo-sonlanımlı null + endikasyon-iskelesi):**
  - Rasmussen 1993 RKÇ (PMID 8388286, TASLAK): 8 hf simetidin-süspansiyon + 5 MJ diyet, −0,2 kg fark (5,7 vs 5,9 kg), %95 GA −2,0–+1,5, p=0,78 — NULL; körleme-bozuk (25/37 ve 26/30 doğru-tahmin şans-üstü).
  - Poyurovsky 2004 pilot RKÇ (PMID 15163444, TASLAK): famotidin 40 mg/gün + olanzapin-zeminde 6 hf, gruplar-arası +0,14 kg (4,8±3,2 vs 4,9±1,6), ns — NULL-eğilimli ama olanzapin-tavanı + n=7/kol güçsüzlüğüyle sınırlı.
  - Walan & Ström 1985 izlem (PMID 2861650, TASLAK): 3-yıl sürekli simetidin (400 mg gece/bid) kilo dahil metabolik-panelde kalsiyum-dışı anlamlı-fark yok (implied-null, n/sayı yok).
  - Barak 2002 derleme (PMID 12119661, D0 — veri değil): obezite→GERD 4-mekanizma + IBW-doz-notu — ters-nedensellik iskeleti (sayı-kilidi yok).
  - (Kayıtlar: `va160-1993-rasmussen-cimetidine-negatif.md`, `va160-2004-poyurovsky-famotidin-olanzapin.md`, `va160-k5b-1985-walan-asidite-null-taslak.md`, `va160-k5b-2002-barak-gerd-obezite-taslak.md`)
- **Bu kaydın PRO-görünümlü verisine karşı-okuma:** Ratliff-OR 1,55 ve Saad-eğimi H1-sinyalidir; H2RA'ya taşınması K5b-null'larla çelişir (Rasmussen-null + Poyurovsky-null-eğilim + Walan-implied-null). H1≠H2 ayrımı korunmalı: H1 santral-iştah ekseninde baskın (T243), H2 periferik/GI düğüm (iddia 956). Bu kayıt H2RA-kilo PRO'su DEĞİLDİR; H1-POZİTİF / H2-BİLİNMİYOR ayrımını Fig-düzeyinde kilitler.
- **Falsifikatör durumu (T329 §1):** ATEŞLENEMEDİ — doz-merdivenli H2RA-kohortu + famotidin-ayrımlı kilo-sonlanımı bu taramada da YOK (Ö1/Ö5 TUTTU). Aleyhte Fig-düzeyinde kurulamadı (taslak-null'lar Fig-doğrulamasız); PRO Fig-düzeyinde H2RA'ya özgü değil. VA-160 AÇIK kalır.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Levy vd. (2023) Discussion'da ne iddia ediliyor:** "Ranitidin 24 yılda milyonlarca Kanadalıya dispanse edildi (≥142M DDD/yıl); PPI'ların yükselişi H2RA'yı dışladı; cinsiyet-paralelliği GERD-epidemiyolojisine işaret eder; maruziyet-tahminleri kanser-sürveyansı ve NDMA-farmakoepidemiyolojisi için hedef-kitle sunar."
- **Ratliff vd. (2010) Discussion'da ne iddia ediliyor:** "Reçeteli-H1 kullanımı obezite/metabolik-sendrom prevalansına katkıda bulunuyor olabilir; sedasyon/enerji-harcaması-düşüşü veya insülin/leptin-sinyal-bozulması mekanizma adayıdır; nedensellik kurulmadı."
- **Saad vd. (2020) Discussion'da ne iddia ediliyor:** "AH-kullanımı BMI-persentil/z-artışıyla ilişkili; mezenterik-lenfatik-disfonksiyon (histamin-blokajı→lenf-akım-direnci) mekanizma adayı olabilir; retrospektif/OTC-kayıp/H1-H2-karışımı nedeniyle prospektif-ayrımlı çalışma gerekir."
- **Veriyle uyumu:** Levy-iddiası VERİyle uyumlu (betimsel; nedensellik iddiası yok) — evet. Ratliff/Saad-iddiaları mekanizma-kısmında VERİ-ötesi (sedasyon/lenfatik Hipotez; ölçülmedi) — kısmen (ilişki-verisi var, mekanizma-verisi yok). Bu kayıt yazar-mekanizmalarını doğrulamaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Blok A: ekolojik seri (birey-bağı yok); NS/ON <65 kapsama-yok; 4 eyalet/3 bölge yok; OTC/hastane-eksik (alt-tahmin); endikasyon/BMI-tabakası yok; ranitidin-ODAK (famotidin-ayrımı Fig'de yok). Blok B1: kesitsel (öncelik yok); doz/süre yok; OTC-kayıp; 2:1 kadın-ağırlığı (erkek-sinyali daha-güçlü ama n-küçük); atypical-antipsikotik-dışlama var ama alerji-şiddeti yok. Blok B2: retrospektif + NAFLD-seçilimi (genellenemez) + n=32/13 (kırılgan) + yaş-farkı (13 vs 16) + uyum-ölçülmedi + H1/H2-birleşik (H2 n=3) + başlangıç-persentili tavana-yakın (~98; tavan-artefaktı).
- **İstatistik sorunlar:** Blok A: CI/p yok (betimsel; inferens yok — doğru). Blok B1: çoklu-sonlanım düzeltmesiz; kadın-OR sınırda (0,98–1,49); bel-OR ns (0,98; 0,984–1,011). Blok B2: çoklu-altgrup (cinsiyet×persentil×z) düzeltmesiz; erkek-katları (~100 kat) baz~0-artefaktı (mutlak-fark esastır); SEM-barlar küçük-n'de dar-görünür.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** Levy: CNODES/CIHR (DSE-146021) + Targownik ilaç-danışmanlıkları (Janssen/AbbVie/Takeda/Merck/Pfizer/Roche/Sandoz/JAMP/Celltrion) — beyanlı. Ratliff: MH080048-02 (NIMH) — beyanlı; çıkar-çatışması yok beyanı. Saad: NIH 1R56DK099161 kısmi — beyanlı; çıkar-çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** Blok A: Tett-Avustralya/NS + Yu-Avustralya/Kore + Gunning-Kanada/ABD + Choi-Kore + Orayj-UK ile yön-tutarlı (ranitidin-düşüşü, H2RA→PPI-ikamesi) — tekrar VAR (yön). Blok B1: Visness-pediatrik-alerji (2009) + Saad-pediatrik (2020) ile yön-tutarlı (AH-pozitif) ama H1-özgüllüğü korunur. Blok B2: bağımsız-tekrar YOK (tek-merkez n=32).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (T406 kuralı: ledger/iddea-defteri yazılmaz; ana oturum işler)
- **Bu çalışmanın zayıflattığı iddia(lar):** yok (aynı kural)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Gunning 2023 (PMID 37269368, PMC10238237 — Kanada/ABD ranitidin-ikamesi ITS); Choi 2025 (PMID 39788691, PMC11824620 — Kore HIRA ITS, Fig1/Fig2 DDD); Orayj 2025 (PMID 40077005, PMC11898435 — UK segmente-regresyon, famotidin 57,56→303,31/100K); Stark 2019 (Gut, H2RA-infant-obezite Cox — tam-metin gerektirir, bu kayda sayı alınmadı); T329-erişim-borçları (1998 PMID 9822940 + 2000 PMID 11208394 tam-metinleri)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — ana oturum işler; bu kayıt yazmaz) endikasyon-ayarlı prospektif yetişkin-H2RA→kilo kohortu (H2RA vs H1RA vs PPI, reçete-öncesi-BMI + GERD-şiddeti + antibiyotik-eşleşmesi, 1–5 yıl BMI-değişimi, famotidin/simetidin-ayrımlı, doz-merdivenli) + OTC-kapsamlı maruziyet + aynı-kaynakta reçete×kilo eklemli-Fig

## SON NOT (arama-damgası — ana oturum denetimi için)
- Europe PMC REST + web, 2026-11-06: Levy EXT_ID:37935487 hitCount=1; Ratliff EXT_ID:20706200 hitCount=1; Saad EXT_ID:33348647 hitCount=1. Geri-çekme bayrağı üçünde de yok (Europe PMC + web).
- Abstract-sayıları VERİ'ye alınmadı (K1). Stark-2019 ve 1993-BMJ-çifti sayıları bu kayda alınmadı (tam-metin Fig-doğrulaması bu turda yapılmadı; ilgili taslak-kayıtlara bak).
