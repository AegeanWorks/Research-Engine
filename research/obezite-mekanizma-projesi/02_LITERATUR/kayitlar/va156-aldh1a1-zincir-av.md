# VA-156 ALDH1A1 / RALDH × tanycyte / hipotalamus / PNN / C4S in-vivo zincir — tek arama kaydı

## KÜNYE
- Kayıt tarihi: 2026-11-04
- Kaydeden: VA-156 zincir
- Kayıt türü: AV (arama-veri) — tek arama-dizesi görevi
- Dil: Türkçe
- Dosya: `02_LITERATUR/kayitlar/va156-aldh1a1-zincir-av.md`

## SINIFLANDIRMA
- Sınıf: D (literatür tarama) + E (eleme / ayıklama)
- Katman: ALDH1A1 / RALDH × tanycyte / hipotalamus / PNN / C4S in-vivo zinciri
- H31 bağı: Eksen-2 / tanycytic atRA restorasyon kolu için aday taraması; bu kayıt tek başına H31 iddiası üretmez
- Rakip: Yok (bu kayıtta rakip eleme yapılmadı; yıkım-vs-restorasyon ayrımı aşağıda tutuldu)
- Kapsam-dışı: Defter / ledger / Z-skoru / sentez — dokunulmadı

## TASARIM
- Kaynak: Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`)
- Sorgu-dizesi (birebir):
  ```
  TITLE_ABS:(ALDH1A1 OR RALDH1 OR "retinaldehyde dehydrogenase") AND TITLE_ABS:(tanycyte OR hypothalamus OR "perineuronal net" OR aggrecan OR "chondroitin sulfate")
  ```
- Parametre: `format=json&pageSize=25&resultType=core`, `synonym=false`
- Tarama tarihi: 2026-11-04
- Dönen: 8 kayıt (`hitCount: 8`)
- Dahil (Fig/Tab düzeyinde reversal-üçlüsü taşıyan): 0
- Eleme kuralı:
  - Figür/supplement, asla abstract (K1). Abstract yazar-iddiasıdır, veri değildir.
  - YIKIM≠RESTORASYON: Agrekan/PNN-yıkım çalışması reversal-kanıtı değildir; yıkım-bulgusu ayrı satırda tutulur, reversal-sütununa taşınmaz. Bu sorguda yıkım-satırı da çıkmadı.
  - OMURGA KİLİDİ: T239/T240 omurga makaleleri (Stoney-2016, Wagner-2006, Flannery-agrekan, ChABC-rebound, VA-152-kombinasyon) YENİDEN OKUNMADI; zincir onlara varırsa mevcut iddia-no'ya bağlanır, yeniden çıkarım yazılmaz. Bu kayıtta omurga-eşleşme not edildi, yeniden çıkarım yapılmadı.
  - Erişilemeyen bulgu TASLAKTIR (iddia üretmez) + K12f tavanı uygulanır.
  - K8 mutlak + baz zorunludur: baz-skar + izlem-skar + ağırlık-deltası üçlüsü yoksa reversal kaydı düşülmez.

## VERİ

### Sorgu-iz
- REST ile doğrulandı; dönen 8 kaydın kaynak/ID/DOI/PMID listesi REST gövdesinden alındı.
- PMID doğrulama: 7 MED kaydı Europe PMC REST `id` alanı ile doğrulandı; 1 PPR preprint kaydında PMID yok.
- Geri çekilme notu: REST `retracted/isRetracted` alanları + `pubTypeList` tarandı; 8 kayıtta da geri çekilme işareti yok (`n/a`, `pubType` içinde retraction yok).

### Aday tablosu (Fig/Tab düzeyi)
| # | ID (kaynak) | Yıl | Başlık (kısa) | Reversal-üçlüsü (baz-skar + izlem-skar + ağırlık-deltası) | Fig/Tab çıkarımı | Durum |
|---|---|---|---|---|---|---|
| 1 | PPR1226638 (PPR, DOI:10.64898/2026.02.02.699227, PMID yok) | 2026 | Astrocytes mediate a positive feedback loop for oxytocin | Yok | Fig bakılmadı | TASLAK — preprint, abstract-dışı çıkarım yok |
| 2 | 37938884 (MED, DOI:10.1002/cne.25555) | 2024 | Regulation of circulating thyroid hormone levels by hypothalamic tanycytes... (derleme) | Yok | Fig bakılmadı | TASLAK — derleme, reversal üçlüsü taşımaz |
| 3 | 26527258 (MED, PMCID:PMC4949630) | 2016 | Thyroid hormone activation of retinoic acid synthesis in hypothalamic tanycytes | Yok (bu kayıtta aranmadı — OMURGA KİLİDİ) | Yeniden okunmadı / yeniden çıkarım yok | OMURGA (Stoney-2016 kolu) — mevcut iddia-no'ya bırakıldı |
| 4 | 22681644 (MED) | 2012 | Photoperiodic expression of two RALDH enzymes... | Yok | Fig bakılmadı | TASLAK — abstract düzeyinde PNN/C4S/skar/ağırlık yok |
| 5 | 32703165 (MED, PMCID:PMC7376931) | 2020 | Identification of candidate genes... broiler hypothalamus | Yok | Fig bakılmadı | TASLAK — büyüme-hızı transkriptomi, PNN/C4S yok |
| 6 | 23193184 (MED, PMCID:PMC3581207) | 2013 | Fenretinide treatment prevents diet-induced obesity... | Yok (DIO-önleme var, C4S-skar-reversal üçlüsü yok) | Fig bakılmadı | TASLAK — abstract düzeyinde skar/PNN/C4S yok |
| 7 | 30406127 (MED, PMCID:PMC6204183) | 2018 | Transcriptomic Changes in Broiler Chicken Hypothalamus... | Yok | Fig bakılmadı | TASLAK — gelişim transkriptomi, PNN/C4S yok |
| 8 | 22210746 (MED) | 2012 | Photoperiod regulates vitamin A and Wnt... F344 rats | Yok | Fig bakılmadı | TASLAK — fotoperiyot/RA ekseni, PNN/C4S yok |

Not: İkinci kol eşleşmesi (`tanycyte OR hypothalamus OR ...`) pratikte hep `hypothalamus/tanycyte` üzerinden geldi; `perineuronal net / aggrecan / chondroitin sulfate` terimi başlık-özet düzeyinde bu 8 kayıtta yakalanamadı.

### Dağılım
- Toplam 8: preprint 1, derleme 1, broyler transkriptomi 2, fotoperiyot/RALDH/tanycyte 3 (biri omurga), fenretinid-DIO 1.
- In-vivo C4S-reversal üçlüsünü taşıyan: 0/8.
- Yıkım-satırı (ayrı tutulacak): 0/8 — bu sorguda agrekan/PNN-yıkım bulgusu da çıkmadı, reversal-sütununa taşınan yok.

### K8 + K4 + zaman + dropout
- K8 (mutlak + baz): Karşılanmadı. Hiçbir adayda Fig/Tab düzeyinde mutlak baz-skar + izlem-skar + ağırlık-deltası çıkarılmadı; abstract sayıları K8 yerine konmadı.
- K4: Değerlendirilemedi — Fig düzeyinde kohort/kol sayımı yapılmadı (erişim yok).
- Zaman: Reversal zaman-dizisi (baz → izlem aralığı) çıkarılamadı; aday yok.
- Dropout: Bildirilebilir dropout yok (aday yok).

## VERİDEN ÇIKARDIĞIMIZ (K6 + K7 + çeviri)
- K6 (veri-sınıfı): Bu sorgu-iz `bulunamadı` sınıfındadır — in-vivo C4S-reversal üçlüsü yok.
- K7 (çeviri-sınırı): Abstract → mekanizma çevirisi yapılmadı (K1). Tam-metin Fig/supplement erişilmeden ALDH1A1-indüksiyon → tanycytic atRA → AgRP C4S-skar reversal zinciri kurulamaz.
- Çeviri: VA-156 için bu tek dizeden Fig-düzeyinde zincir kanıtı çıkmaz; sonuç `sorgu-iz + bulunamadı` kaydıdır. TASLAK ötesi iddia üretilmedi; K12f tavanı uygulandı.

## YAZAR İDDİASI (ayrı — veri değildir, K1)
- Abstract düzeyinde geçen yazar-iddiaları Fig kanıtı sayılmadı; aşağıdakiler yalnızca iz sürmek içindir:
  - 26527258: TH → tanycyte Raldh1 hızlı indüksiyonu + RA-artışı önerisi (OMURGA — yeniden çıkarım yok).
  - 22681644 / 22210746: Fotoperiyotla RALDH1/RA değişimi + proliferasyon ilişkisi önerisi.
  - 23193184: Fenretinidin DIO-önleme + retinoid-homeostaz gen-değişimi önerisi (RALDH1-KO dahil).
  - PPR1226638: Astrosit Aldh1a1 → RA → oksitosin pozitif-geribildirim önerisi (preprint).
  - 37938884: Tanycyte/Dio2-Dio3/retinoid-sinyal fotoperiyot-derlemesi.
  - 32703165 / 30406127: Broyler hipotalamusunda ALDH1A1 dahil oreksijenik/büyüme transkript-ilişkisi önerisi.
- Bu iddiaların hiçbiri reversal-üçlüsü değildir ve reversal-sütununa taşınmadı.

## ZAYIFLIKLAR
- Tam-metin Fig/supplement erişimi yok — tüm adaylar TASLAK; K1 gereği abstracttan çıkarım yasak.
- Sorgu yalnızca TITLE_ABS taradı; tam-metin PNN/C4S geçen kayıtlar bu dizeyle yakalanamaz.
- Preprint (PPR1226638) hakem denetiminden geçmemiş.
- Derleme (37938884) birincil reversal-kanıtı olamaz.
- Broyler çalışmaları tür/kontekst dışı; DIO-fenretinid çalışması skar/PNN içermiyor.
- Geri çekilme taraması REST alanlarıyla sınırlı; tam editör-notu taraması yapılmadı.

## BAĞLANTILAR (veri açığı)
- Veri açığı: ALDH1A1/RALDH × tanycyte/hipotalamus/PNN/C4S in-vivo zincirinde bu sorgu-dizesiyle reversal-üçlüsü (baz-skar + izlem-skar + ağırlık-deltası) taşıyan aday BULUNAMADI.
- YIKIM≠RESTORASYON: Yıkım-satırı çıkmadı; reversal-sütunu boş bırakıldı, taşıma yapılmadı.
- OMURGA KİLİDİ: 26527258 (Stoney-2016 kolu) ve fotoperiyot-RALDH hattı (22681644/22210746, Wagner-2006 ekseni) yeniden okunmadı; mevcut T239/T240 iddia-nolarına dokunulmadı, yeniden çıkarım yazılmadı.
- Sonraki iz (bu kayıtta yapılmadı): Farklı dizeler / tam-metin PNN-C4S-ChABC kesişimi ayrı kayıt ister; bu dosya yalnızca yukarıdaki tek sorgu-izi kapsar.
