# VA-155 Ekspresyon-Vekil + Metodoloji-Tavanı (tek tarama, iki kol)

## KÜNYE (2026-11-04 / VA-155 vekil)
- Kapsam: VA-155 altoturumu için TEK arama-dizesi görevi; iki kol: (1) ekspresyon-vekil, (2) metodoloji-tavanı.
- Kural: K1; K8. Her satırda geçerli tavanlar: mRNA≠sülfasyon (mRNA≠sülfasyon tavanı) ve WFA≠C4S (WFA≠C4S tavanı).
- Yöntem: Web + atlas-portalları (Allen Brain Map / ABC Atlas, HypoMap/HYPOMAP, MERFISH tanımları). T239/T240 omurgası yeniden okundu; erişilemeyen bulgu TASLAK + K12f yazıldı.
- Not: Bu kayıt yalnızca vekil-haritalama ve metodoloji sınırıdır; FONKSİYON iddiası YOKTUR.

## SINIFLANDIRMA
- Tür: Ekspresyon-vekil (proxy-haritalama) + metodoloji-tavanı kaydı.
- Düzey: mRNA sinyali sülfasyon tavanını kapatmaz; WFA sinyali C4S kimliğini kapatmaz.
- K1 uygulaması: Doğrudan AgRP-küme ko-ekspresyon sayımı portalda doğrulanmadan "var/yok" kapatılmaz; doğrulanamayan hücre TASLAK + K12f.
- K8 uygulaması: Beddows-tipi WFA yorumuna tavan uygulanır; WFA değişimi C4S değişimi olarak yazılmaz.

## TASARIM (iki-kol)
- KOL-1 Ekspresyon-vekil: MERFISH/snRNA-veritabanlarında (Allen Brain Map ABC Atlas, HypoMap, hypothalamus-atlas/HYPOMAP) CHST11 / CHST15 / ARSB / UGT8 AgRP-küme-ekspresyonu var mı? Proxy-harita; FONKSİYON-DEĞİL. mRNA≠sülfasyon tavanı her satırda açık yazılır.
- KOL-2 Metodoloji-tavanı: WFA-vs-C4S-antikor (2B6/4C3 klonları)-vs-disakkarit-MS karşılaştırma çalışmaları; WFA'nın C4S-özgüllük-sınırı Fig-sayı ile; Beddows-WFA-yorumuna uygulanan tavan. WFA≠C4S tavanı her satırda açık yazılır.

## VERİ

### Tablo 1 — KOL-1: AgRP ekspresyon-vekil (mRNA≠sülfasyon tavanı her satırda geçerli)
| Gen (rol) | Kaynak / portal | AgRP bulgusu (yalnızca vekil) | Tavan (mRNA≠sülfasyon) |
|---|---|---|---|
| CHST11 (C4ST-1; 4-O-sülfasyon) | Belmont-Rausch vd., Mol Metab 2025 (PMID 41371441): FGF1-remisyon snRNA-seq; AgRP transkriptomunda Dsel + Chst11 "CS/DS GAG sentezinde" anılıyor | AgRP bağlamında Chst11 mRNA anması VAR (proxy); AgRP-küme yüzdesi bu taramada sayılamadı | mRNA≠sülfasyon: mRNA varlığı C4S sülfasyon tavanını kapatmaz; enzim aktivitesi/PAPS/sülfataz dengesi bilinmiyor |
| CHST11 | Allen Brain Cell Atlas (ABC Atlas; ~4M MERFISH hücresi, 500-gen paneli; 500 gen Zhang vd. 1000-gen panelinin alt kümesi) + Yao vd. taksonomisi | Bu taramada AgRP-küme × CHST11 doğrudan sorgu açılamadı → TASLAK + K12f | mRNA≠sülfasyon: portal sorgusu bile açılsa sonuç yalnızca vekil kalır |
| CHST15 / ARSB / UGT8 | HypoMap (Steuernagel vd. Nat Metab 2022; 384.925 hücre, 17 veri-seti + 36.626 nucSeq; CellxGene) ve insan HYPOMAP (spatio-cellular; ~2.000 transkript/hücre, 291 küme, tek AgRP kümesi — Takács vd. bioRxiv 2025.08.19.671088) | Bu taramada AgRP-küme × CHST15/ARSB/UGT8 doğrudan sayımı açılamadı → TASLAK + K12f | mRNA≠sülfasyon: ARSB (sülfataz) ve UGT8 (galaktosiltransferaz) mRNA'sı tek başına sülfasyon yönünü vermez |
| CHST11/CHST15/ARSB/UGT8 | Allen ISH + HypoMap bölge-anotasyonu (cocoframer; Lein vd. 2006 referanslı) | Bölge-anotasyonu mevcut ancak AgRP-küme-özgü dört-gen paneli bu taramada çıkarılamadı → TASLAK + K12f | mRNA≠sülfasyon: bölge sinyali AgRP kimliği ve sülfasyon tavanı değildir |

### Tablo 2 — KOL-2: Metodoloji-tavanı (WFA≠C4S tavanı her satırda geçerli)
| Karşılaştırma | Kaynak + Fig | Bulgusu (tavan cümlesi) | Beddows-yorumuna uygulanan tavan (WFA≠C4S) |
|---|---|---|---|
| WFA bağlanma-kimyası: terminal+internal GalNAc; spesifik olarak sülfatsız O–O tipi tetrasakkarit | Härtig vd. 2022 Front Integr Neurosci (PMID 35431825), Nadanaka vd. 2020 atfı | WFA en yaygın PNN belirteci AMA sülfatsız O–O motifini tanır; bu, C4S-özgüllük iddiasını sınırlar | WFA≠C4S: WFA artışı/azalışı C4S artışı/azalışı olarak yazılmaz |
| WFL/WFA-vs-aggrecan-vs-LC-MS/MS disakkarit (0S, 4S/A, 6S/C, 2S6S/D, 4S6S/E): bölge/tür-farkı, tek-vs-çift-etiket uyumsuzluğu | Belliveau vd. 2024 Glycobiology (PMID 38995945; bioRxiv 2024.02.09.579711), LC-MS/MS + WFL + anti-aggrecan | Sülfasyon kodu ile WFL etiketi birebir gitmez; ELS WFL+ dansiteyi artırırken sülfasyon kodu değişmedi | WFA≠C4S: WFA dansitesi sülfasyon kodu yerine geçmez; MS olmadan C4S yorumu tavan-aşımıdır |
| ChABC sonrası WFA-kaybı + 2B6-kazancı (2B6 intakt CSPG'yi tanımaz; yalnızca ChABC/ACII/B sonrası C-4-S "stub" tanır) | Buffo vd. J Neurosci 2005 Fig 1F–G (Moon vd. 2001'e dayanır); 2B6 datasheet (Caterson 2012 atfı) | WFA ve 2B6 aynı şeyi ölçmez: WFA intakt GalNAc-ağı, 2B6 sindirim-sonrası neo-epitop | WFA≠C4S: ChABC-kontrolsüz WFA tek başına C4S kanıtı değildir; stub + MS gerekir |
| Nativ CS epitopları: CS-56/4C3/4D3/6C3/7D4; üç antijenik domain (bağlantı/iç-iplik/terminus); Swarm-tümör CS'sinde bazı epitoplar yok | Sorrell vd. 1993 Matrix; Deepa vd. 2007 Glycobiology (oktasakkarit-mikrodizin: CS-56/MO-225 A-D tetra; 2H6/LY111 hekza-minimum, C-C-A-C tercihi) | Antikor klonu (4C3 dahil) disakkarit-kompozisyonun yerine geçmez; sekans/konformasyon-seçicidir | WFA≠C4S: 4C3/CS-56 pozitifliği doğrudan %C4S okuması değildir; disakkarit-MS tavanı korur |
| Hipotalamus CSPG/PNN emsali (SON/PVN AVP/OXT; fosfakan/aggrecan/neurocan; aktivite-bağımlı yeniden-modelleme) | Miyata vd. 2002 Brain Res; 2004 Brain Res; Morita vd. 2010 Neuroscience | Hipotalamus PNN/CSPG varlığı emsaldir AMA ARC-AgRP C4S doğrudan kanıtı bu taramada yok → TASLAK + K12f | WFA≠C4S ve mRNA≠sülfasyon: emsal, AgRP-C4S kimliği değildir |

## VERİDEN ÇIKARDIĞIMIZ
- KOL-1: AgRP bağlamında Chst11 mRNA anması (Belmont-Rausch 2025) vekil-sinyaldir; mRNA≠sülfasyon tavanı nedeniyle C4S kapasitesi çıkarılamaz. Dört-gen AgRP-küme sayımı portalda doğrulanmadan kapatılamaz → TASLAK + K12f.
- KOL-2: WFA C4S-özgül değildir (sülfatsız O–O tercihi + bölge/tür uyumsuzluğu + stub-kimyası farkı); WFA≠C4S tavanı nedeniyle WFA değişimi yalnızca "WFA-sinyal değişimi" olarak yazılır.
- Birleşik tavan: mRNA paneli + WFA birlikte bile C4S sülfasyon kodunu vermez; disakkarit-MS (ChABC + LC-MS/MS/MALDI-TOF) olmadan C4S iddiası tavan-aşımıdır.

## YAZAR İDDİASI
- Härtig vd.: WFA en yaygın PNN belirtecidir (AMA bağlanma-kimyası O–O sülfatsız motifle sınırlıdır).
- Belliveau vd.: Sülfasyon kodu ile WFL/aggrecan etiketleri bölgeye/türe göre ayrışır; WFL dansitesi kodun yerine geçmez.
- Caterson/Moon çizgisi: 2B6 yalnızca sindirim-sonrası C-4-S stub tanır; intakt CSPG'yi tanımaz.
- Sorrell/Deepa çizgisi: Nativ CS antikorları (4C3/CS-56 dâhil) domain/sekans-seçicidir; MS-kompozisyonun yerine geçmez.
- Bu kaydın iddiası YOKTUR (vekil + tavan kaydıdır); yukarıdakiler kaynakların iddiasıdır.

## ZAYIFLIKLAR
- AgRP-küme × dört-gen doğrudan portal sayımı bu taramada açılamadı → TASLAK + K12f (K1).
- Nadanaka 2020 Fig-numarası bu taramada doğrulanamadı (Härtig 2022 atfı üzerinden) → TASLAK + K12f.
- Belliveau 2024 Fig-numarası (bölge × izomer etkileşimi) bu taramada sayfa-düzeyinde doğrulanamadı → TASLAK + K12f.
- ARC-AgRP'ye özgü ChABC + 2B6/3B3 + LC-MS/MS üçlüsü bu taramada bulunamadı → TASLAK + K12f.
- T239/T240 omurgası yeniden okundu; omurga-dışı sentez bu kayda sokulmadı.

## BAĞLANTILAR
- T239/T240 omurgası (yeniden-okuma zemini).
- VA-155 zinciri: ekspresyon-vekil tamamlanmadan fonksiyon/sentez adımına geçilmez.
- Sonraki tarama (bu kayıt dışındadır): portal sorgusu (ABC Atlas MapMyCells + HypoMap CellxGene + HYPOMAP) ile AgRP-küme dört-gen matrisi; ChABC + 2B6/3B3 + disakkarit-MS üçlüsüyle WFA tavanının kapatılması.
