# VA-155 Hipotalamik C4S Spatial-Sülfasyon Haritası — tek arama-dizesi (coğrafya)

## KÜNYE
- **Kayıt tarihi / kaydeden:** 2026-11-04 / VA-155 coğrafya
- **Kapsam:** TEK arama-dizesi görevi; hipotalamik C4S spatial-sülfasyon haritası var mı? AgRP-spesifik-C4S üçlüsü (anti-C4S-antikor/MS + karşılaştırıcı-çekirdek + kantitasyon) Fig/Tab düzeyinde arandı.
- **Kurallar:** Figür/supplement, asla abstract (K1). K8 mutlak + baz + karşılaştırıcı. Erişilemeyen bulgu TASLAK (iddia üretmez) + K12f tavanı. WFA≠C4S: yalnız-WFA haritası C4S-sütununa taşınmadı.
- **Omurga kilidi:** T239/T240 omurga makaleleri (Beddows-WFA, Alonge-tandem-MS, bulk-sülfasyon, ChABC-rebound) YENİDEN OKUNMADI; zincir onlara varırsa mevcut iddia-no'ya bağlandı, yeni çıkarım yazılmadı.

## SINIFLANDIRMA
- **D kodu:** D1 (deneysel hayvan; bu kayıtta hüküm Aalling 2026 Fig'lerine dayanır; diğer 3 isabet coğrafya/erişim nedeniyle TASLAK + K12f, D-hükmü vermez).
- **E kodu:** E2 · **Gerekçe:** doz = Aalling'de tek icv FGF1 3 µg vs vehikül (pair-fed); insanda ölçülen aralık = yok; oran = hesaplanamaz (tek doz, doz-yanıt yok).
- **İlgili katman(lar):** L1/L2 (hipotalamik matriks/PNN coğrafyası; C4S-sülfasyon kodu katmanı BOŞ — harita bulunamadı).
- **İlgili hipotez kartı/kartları:** H31 (AgRP C4S coğrafyası; VA-155 altoturumu).
- **Rakip model bağlantısı:** M-EBM içinde matriks/PNN kolu; bu kayıt model testi değil, coğrafya-varlık taramasıdır.

## TASARIM
- **Sorgu (Europe PMC REST):** `TITLE_ABS:("chondroitin sulfate" OR "perineuronal net" OR aggrecan OR CHST11 OR CHST15) AND TITLE_ABS:(hypothalamus OR AgRP OR arcuate) AND TITLE_ABS:(mapping OR spatial OR distribution OR "single-cell" OR "single-nucleus")`
- **Tarihler:** Sorgu çalıştırma 2026-11-04; Europe PMC `resultType=core`, `pageSize=25`.
- **Dönen / dahil:** dönen = 4 (hitCount=4); dahil Fig/Tab düzeyinde taranan = 4; AgRP-spesifik-C4S üçlüsünü taşıyan = 0 (bulunamadı).
  - 41371441 (Aalling vd. Mol Metab 2026; DOI 10.1016/j.molmet.2025.102300) — OA, fullTextXML okundu.
  - 24561092 (Pócsai-Kálmán Neurosci Lett 2014) — OA:N, inEPMC:N, hasSuppl:N; tam-metin yok → TASLAK + K12f.
  - 15261112 (Miyata vd. Brain Res 2004) — OA:N, inEPMC:N; tam-metin yok, coğrafya SON → TASLAK + K12f.
  - 12379262 (Yuan vd. Neuroscience 2002) — OA:N, inEPMC:N; coğrafya dentat-girus → TASLAK + K12f (hipotalamik değil).
- **PMID doğrulama (Europe PMC REST):** `TITLE_ABS...` sorgusu hitCount=4 döndü; `EXT_ID:41371441 AND SRC:MED` → hitCount=1 (PMCID PMC12808567, isOpenAccess=Y, hasSuppl=Y, hasPDF=Y); `EXT_ID:24561092 OR EXT_ID:15261112 OR EXT_ID:12379262` → hitCount=3, her biri hitCount=1 ile teyitli. pubTypeList dördünde de `Journal Article` (+ Research Support ibareleri); `Retraction` / `Retracted Publication` tipi YOK; geri-çekilme notu arandı — Europe PMC kaydında geri-çekilme işareti bulunamadı.
- **Omurga zinciri:** Aalling fullTextXML refs içinde Beddows 2024 (PMID 39294371) ve Alonge 2020 (PMID 32895577) atıfları görüldü (bib17/bib18); OMURGA KİLİDİ gereği bu makaleler açılmadı, Fig-sayı taşınmadı; mevcut iddia-no'lara bağlandı (bkz. BAĞLANTILAR).

## VERİ ⟵ *sayılar buraya; yorum yok; abstract-taşınmadı (K1)*

| Aday (PMID) | Fig/Tab (okunan) | AgRP-spesifik-C4S üçlüsü (antikor/MS + karşılaştırıcı-çekirdek + kantitasyon) | WFA-satırı (ayrı; C4S-sütununa taşınmaz) |
|---|---|---|---|
| Aalling vd. 2026, PMID 41371441 (OA; PMC12808567 fullTextXML okundu) | Fig 5A (Molecular Cartography MBH, Lep-ob/ob, icv FGF1 vs vehikül pair-fed, ~28.000 hücre, D5) + Fig 5B-C (dorsal AgRP-altküme konumu, FGF1-zenginleştirilmiş durum en-dorsalde, p<0.001) + Fig 5D + Supp Table 5 (PNN-gen modülleri) + Supp Fig 9 (WFA) + Methods WFA-protokolü | YOK (bulunamadı): anti-C4S klonu (2H6/LY111/MC21C/4C3/CS-56) Fig'de YOK; tandem-MS/disakkarit-MS (0S/4S/6S) Fig'de YOK; karşılaştırıcı-çekirdek (PVN/VMH/DMH) C4S-kantitasyonu YOK. Yalnızca transkript: M4_Trpc5 modülünde `Ptprz1` (fosfakan) + `Dsel` + `Chst11` (CS/DS GAG sentezi) anması; `Acan` M10_Vgf modülünde (FGF1 ile baskılanmış). mRNA≠sülfasyon tavanı geçerli. | WFA-satırı (yalnız-WFA, C4S-kanıtı DEĞİL): Methods — 1:1000 biotin-WFA (Sigma L-1516, "PNN CS-GAGs") + streptavidin-647, ARC MFI; Sonuç-metin: FGF1-ob vs Veh-ob ARC rostro-kaudal WFA+ PNN'de 1.6-kat artış (Supp Fig 9; doku D4, 3 µg FGF1). Mutlak MFI ortalaması sayı-tablo olarak taşınmadı → Fig-borcu (K8 eksik). WFA≠C4S kuralı: bu satır C4S-sütununa taşınmadı. |
| Pócsai-Kálmán 2014, PMID 24561092 (erişim YOK) | Fig/Tab açılamadı (isOpenAccess=N, inEPMC=N, hasSuppl=N) → TASLAK + K12f; abstract-taşınmadı (K1) | TASLAK + K12f (iddia üretmez): aggrecan-İHK "yalnızca arkuat nöronları" + WFA-lektin CVO-haritası abstract-cümlesidir; AgRP-kimliği, anti-C4S, MS, karşılaştırıcı-kantitasyon Fig-düzeyinde doğrulanamadı | TASLAK + K12f: WFA/lektikan örtüşmesi abstract-cümlesi; Fig-sayısı yok; C4S-sütununa taşınmadı |
| Miyata vd. 2004, PMID 15261112 (erişim YOK + coğrafya-dışı) | Fig/Tab açılamadı (isOpenAccess=N, inEPMC=N) → TASLAK + K12f; abstract-taşınmadı (K1) | TASLAK + K12f: sistem SON (supraoptik), AVP-hücre çevresi 6B4-fosfakan/RPTPbeta PNN; ARC/AgRP DEĞİL; C4S-sülfasyon haritası Fig-düzeyinde doğrulanamadı | — (bu adayda WFA-Fig taşınmadı) |
| Yuan vd. 2002, PMID 12379262 (coğrafya-dışı) | Fig/Tab açılamadı (isOpenAccess=N, inEPMC=N) → TASLAK + K12f; abstract-taşınmadı (K1) | TASLAK + K12f: sistem dentat-girus/brevikan ADAMTS-kesimi; hipotalamus/ARC/AgRP haritası DEĞİL | — |

- **Dağılım ölçüsü:** Aalling Fig 5B-C konumsal p<0.001 raporlu; MFI/Supp Fig 9 SD/SEM bu kayda sayı-tablo olarak taşınmadı (Fig-borcu) ← *(SEM ise SD'ye çevir: SD = SEM × √n — bu kayda çevrilmiş sayı taşınmadı)*. Diğer 3 adayda dağılım taşınmadı (TASLAK + K12f).
- **Baz değer ve mutlak ölçek (K8):** K8 KAPATILAMADI. Aalling WFA-kolu: baz MFI (Veh-ob) mutlak ortalaması + n/ROI tanımı sayı-tablo olarak taşınmadı; yalnızca metin-cümlesi "1.6-kat artış" var. C4S-kolu: baz C4S-kütlesi (µg/mg) veya disakkarit-%4S ve karşılaştırıcı-çekirdek bazı HİÇ YOK (üçlü bulunamadı). Diğer adaylarda baz YOK (TASLAK + K12f).
- **Doz-yanıt (K4):** Ölçülmedi. Aalling tek doz (3 µg icv FGF1) + vehikül; monotoniklik değerlendirilemez. C4S-dozu YOK.
- **Zaman seyri:** Aalling — icv D4 kan-glukozu düşüşü + WFA-dokusu D4; spatial D5; snRNA D5 + D14. C4S-zaman seyrisi YOK (üçlü bulunamadı). Diğer adaylarda zaman taşınmadı (TASLAK + K12f).
- **Dropout / kayıp veri:** Aalling ~28.000 hücre segmentasyonu; kayıp-ele-alımı/eleme-kriteri bu kayda taşınmadı (Fig-borcu). Diğer adaylarda bildirim taşınmadı (TASLAK + K12f).
- **Raporlanan ama tabloda olmayan:** Aalling Supp Table 5 (gen-modül üyeliği) + Supp Fig 5/6/7 atıfları sayı-tablo olarak taşınmadı; WFA MFI mutlakları grafik-borcu; Chst11/Dsel/Ptprz1 kat-değişim sayıları taşınmadı.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu sorgu-izde hipotalamik C4S spatial-sülfasyon haritası BULUNAMADI. En yakın isabet (Aalling 2026 Fig 5 + Supp Fig 9) AgRP-altküme coğrafyası (dorsal FGF1-duyarlı küme, p<0.001) + transkript-düzey PNN-sinyali (Chst11/Dsel/Ptprz1) + genel CS-GAG WFA-artışı (1.6-kat metin-cümlesi) verir; AMA AgRP-spesifik-C4S üçlüsünü (antikor/MS + karşılaştırıcı-çekirdek + kantitasyon) vermez.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (i) Dorsal AgRP konumu ≠ C4S-sülfasyon haritası; (ii) Chst11/Dsel mRNA anması ≠ C4S kapasitesi (mRNA≠sülfasyon tavanı); (iii) WFA-artışı ≠ C4S-artışı (WFA≠C4S kuralı; WFA-satırı ayrı tutuldu, C4S-sütununa taşınmadı); (iv) Pócsai/Miyata/Yuan isabetleri AgRP-C4S haritası değildir (coğrafya-dışı veya Fig-doğrulanamaz).
- **Nedensellik etiketi (K6):** TEST-YOK (C4S-coğrafya nedensellik sorusu bu sorgu-izde test edilmedi; Aalling FGF1→WFA kolu C4S-kolu değildir).
- **Ters nedensellik kontrolü (K7):** Uygulanmadı; C4S-üçlüsü olmadığı için ayrıştırıcı veri yok.
- **İnsana çeviri mesafesi:** Büyük — fare MBH (Lep-ob/ob, icv FGF1) → insan hipotalamusu; WFA-sinyali → C4S-kodu çevrilemez (MS yok).

## YAZAR İDDİASI ⟵ *ayrı tutulur, veri değildir*
- Aalling vd.: FGF1 icv Lep-ob/ob'da bir AgRP-altkümesini daha az-aktif WT-benzeri duruma kaydırır; spatial olarak bu küme dorsaldir; astrosit/oligodendrosit-AgRP etkileşimleri + PNN-bileşeni fosfakan rol oynar; FGF1 ARC'de PNN-oluşumunu artırır (abstract/Discussion cümleleri; Fig-sayıları yukarıdaki VERİ-satırıyla sınırlıdır).
- Pócsai/Miyata/Yuan yazar-cümleleri bu kayda VERİ olarak taşınmadı (tam-metin yok + K1; TASLAK + K12f).
- Bu kaydın iddiası YOKTUR (bulunamadı + tavan kaydıdır).

## ZAYIFLIKLAR
- Aalling WFA-kolunda mutlak MFI + n/ROI + eşik-tanımı sayı-tablo olarak taşınmadı → Fig-borcu (K8 açık).
- Chst11/Dsel/Ptprz1 kat-değişimleri + Supp Table 5 sayıları taşınmadı → Fig-borcu.
- 3 isabet tam-metinsiz (OA:N, inEPMC:N, hasSuppl:N) → TASLAK + K12f (K1: abstract'tan sayı taşınmadı).
- Sorgu yalnızca TITLE_ABS kesişimidir; başlık-dışı C4S-haritaları bu izde yakalanamaz (kapsam-sınırı).
- T239/T240 omurgası kilitli olduğu için Beddows/Alonge/bulk/ChABC kollarıyla Fig-düzeyinde çapraz-kantitasyon bu kayda yazılmadı.

## BAĞLANTILAR
- **Omurga:** T239/T240 (Beddows-WFA, Alonge-tandem-MS, bulk-sülfasyon, ChABC-rebound) — yeniden-okuma YOK; zincir bu omurgaya varırsa mevcut iddia-no'ya bağlanır.
- **VA-155 zinciri:** Ekspresyon-vekil + metodoloji-tavanı kaydı (`va155-ekspresyon-metodoloji-tavani.md`) ile birlikte okunur; bu kayıt coğrafya-koludur.
- **Açtığı veri açığı:** Hipotalamik AgRP-spesifik-C4S spatial-sülfasyon haritası (anti-C4S-klon + ChABC-kontrollü stub ve/veya LC-MS/MS disakkarit + karşılaştırıcı-çekirdek + kantitasyon) bu sorgu-izde BULUNAMADI — sorgu-iz + "bulunamadı" kaydı olarak bırakıldı; aday tasarım bu kayıt dışındadır.
