# VA-186 Oksilipin × Prospektif-Adipozite Taraması (L2)

> Kapsam notu: Bu dosyada YALNIZCA aşağıdaki TEK arama-dizesi çalıştırıldı. Başka iş yapılmadı; deftere/ledger'a, Z-skoruna, senteze, iddiaya, INDEX'e DOKUNULMADI. Omurga yeniden okunmadı. Sayı UYDURULMADI (K1); abstract VERİ sayılmaz. Figür+supplement düzeyi arandı; Fig-açılışı yapılmadığı için kayıt TASLAK'tır.

## KÜNYE
- **Kayıt:** `02_LITERATUR/kayitlar/va186-oksilipin-prospektif.md`
- **Tarih / tur:** 2026-11-04 / VA-186 L2 (akı/oksilipin-prospektif)
- **Soru (operasyonel):** LA-akısı ölçülmüş (serum-LA/OXLAM/9-HODE/13-HODE/4-HNE), sonlanımı kilo/BMI/yağ-değişimi olan ileriye-dönük izlem (kesitsel DEĞİL)
- **Verilen tek dize (aynen, görev metni):**
```
TITLE_ABS:(("oxylipin" OR OXLAM OR "9-HODE" OR "13-HODE" OR "4-HNE") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial))
```
- **Çağrıda kullanılan eşdeğer (iç-içe TITLE_ABS düzeltmesi, tek çağrı):**
```
TITLE_ABS:(oxylipin OR OXLAM OR "9-HODE" OR "13-HODE" OR "4-HNE") AND TITLE_ABS:(weight OR BMI OR obesity OR adiposity) AND TITLE_ABS:(prospective OR cohort OR randomized OR trial)
```
- **Veritabanı:** Europe PMC REST (`resultType=lite`, `pageSize=100`, tek çağrı)
- **Endpoint:** `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS:(oxylipin%20OR%20OXLAM%20OR%20%229-HODE%22%20OR%20%2213-HODE%22%20OR%20%224-HNE%22)%20AND%20TITLE_ABS:(weight%20OR%20BMI%20OR%20obesity%20OR%20adiposity)%20AND%20TITLE_ABS:(prospective%20OR%20cohort%20OR%20randomized%20OR%20trial)&format=json&pageSize=100&resultType=lite`
- **Dönen / isabet:** `hitCount: 40` (2026-11-04 damgalı; sayfa 1'de 40 kayıt dilimlendi)
- **Tam metne erişildi mi:** hayır (yalnızca REST `core` özet + açık-erişim özet düzeyi; Fig/supplement açılmadı → bu kayıt **TASLAK**, iddia üretmez)
- **Supplement okundu mu:** hayır
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T349-VA-186-L2 swarm işçisi

## SINIFLANDIRMA
- **D kodu:** D4 (arama-kaydı tavanı; kohort/RKÇ ayrımı bu dosyada hükme bağlanmaz)
- **E kodu:** E3 (protokol teyitsiz)
- **İlgili katman(lar):** L1 (enerji dengesi / adipozite), L5 (lipid medyatörleri)
- **İlgili hipotez kartı/kartları:** VA-186 (LA-akısı/oksilipin + prospektif-adipozite)
- **Rakip model bağlantısı:** M-LA (LA-sürücü adayı)
- **Tavanlar (bu turda uygulandı):**
  - **YÖN-TAVANI:** kesitsel/prevalent obezite-oksilipin farkı ≠ prospektif kanıt; kilo-kaybı-SONUCU oksilipin değişimi (reverse) akı→adipozite nedeni DEĞİL; ayrı satırda tutulur.
  - **OXLAM-TAVANI:** peroksidasyon-ürünü (OXLAM/9-HODE/13-HODE/4-HNE) tek-kaynak nedensel-köprü DEĞİL; non-LA-n-6 (DGLA/AA) ayrımı yapılır.
  - **Stok-tavanı:** adipoz-LA-yüzdesi maruziyet-kanıtı DEĞİL (bu taramanın konusu değil; ayrı satır).

## TASARIM
- **Model sistemi:** literatür taraması; hedef: insan prospektif kohort / RKÇ (bazal oksilipin-akısı → izlemde kilo/BMI/yağ-değişimi)
- **n:** 40 hit (başlık/özet düzeyi tarandı); Fig/Tab üçlüsünü (maruziyet-türü + izlem-süresi + adipozite-sonlanımı) taşıyan **prospektif akı→adipozite Fig-kaydı: 0**
- **Süre:** tarama-anlık (2026-11-04)
- **Maruziyet / müdahale:** yok (gözlemsel tarama)
- **Ölçüm yöntemi:** Europe PMC REST `resultType=lite/core` + `EXT_ID:` ile PMID doğrulama; geri-çekilme bayrağı taraması
- **Birincil sonlanım (tarama):** bazal OXLAM/9-HODE/13-HODE/4-HNE → ileriye-dönük kilo/BMI/yağ-değişimi Fig/Tab sayısı (mutlak + baseline)

### Tasarım kontrol listesi
- [x] Kesitsel ≠ prospektif ayrıldı (YÖN-TAVANI)
- [x] Reverse (kilo-kaybı → oksilipin) ayrı satırda tutuldu
- [x] Non-LA-n-6 (DGLA-oxylipin) ayrıldı (OXLAM-TAVANI / K5b)
- [ ] Tam-metin Fig/supplement açıldı — HAYIR (bu yüzden TASLAK)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Fig-düzeyi prospektif akı→adipozite sayısı: YOK (explicit prospective-YOK).**

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bazal OXLAM/9-HODE/13-HODE/4-HNE → izlemde kilo/BMI/yağ-değişimi (Fig/Tab, mutlak + baseline) | — | — | — | — | — | YOK (40 hitte Fig-düzeyi üçlü tamamlanmadı) |

- **Dağılım ölçüsü:** — (VERİ yok)
- **Baz değer (baseline) ve mutlak ölçek (K8):** — (VERİ yok; abstract ortalamaları VERİ sayılmaz)
- **Doz–yanıt (K4):** — (VERİ yok)
- **Zaman seyri:** — (VERİ yok)
- **Etki büyüklüğü (standardize):** — (VERİ yok)
- **Dropout / kayıp veri:** — (tarama-düzeyi; kohort-kayıpları bu dosyada çıkarılmadı)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** YOK

### V0. PMID doğrulama (Europe PMC REST, 2026-11-04; geri-çekilme taraması)
- Çekirdek adaylar `EXT_ID:` ile doğrulandı: 36030799 (MED, inEPMC=Y/inPMC=Y), 38101315 (MED, inEPMC=N), 42115484 (MED, inEPMC=Y/inPMC=Y), 29385065 (MED, inEPMC=Y/inPMC=Y), 24127338 (MED, inEPMC=N).
- Taranan çekirdek kayıtlarda `isRetracted` / geri-çekilme bayrağı görülmedi (REST `commentCorrectionList` taraması).
- Geri kalan 35 hit başlık/özet düzeyinde elendi (aşağıda); tam-metin retraction taraması yapılmadı.

### V1. Eleme matrisi (40 hit, başlık/özet düzeyi; Fig açılmadı)
- **Kesitsel / prevalent (YÖN-TAVANI ile elendi, prospektif DEĞİL):**
  - 42115484 Yadav-2026 HFpEF (n=90, 61 obez %67.8): obezite-prevalansı ↔ oksilipin (abstract OR'lar; sonlanım insidans DEĞİL).
  - 35933054 Lara-Guzmán-2022 (overweight/obez): diyet-antioksidan ↔ idrar-oksilipin (kesitsel).
  - 27973561 Okemoto-2016 (idrar lipidomu × BMI): kesitsel sınıflandırma.
  - 39134219 Wang-2024 (COPD-PH lipidomik): kesitsel lipidomik.
- **Reverse (kilo-kaybı → oksilipin; akı→adipozite DEĞİL, ayrı satır):**
  - 38101315 Jiménez-2024 Clin Nutr (116 ciddi-obez + 63 kontrol ~2:1; 44 eşleştirilmiş sleeve 1-yıl): LOX→COX kayması (özet düzeyi; kilo-öngörü katsayısı YOK).
- **Yanlış sonlanım (oksilipin SONLANIM, adipozite DEĞİL):**
  - 38081585 Cofán-2024 (ceviz 2-yıl → serum-oksilipin); 34293124 Pauls-2021 (ALA/DHA → oksilipin/adiponektin); 35247847 Fisk-2022 (omega-3 → adipoz-inflamasyon); 33097936 Gabbs-2021 (ALA/DHA → plazma-oksilipin kinetiği); 35349683 Al-Shaer-2022 (marine-yağ → SPM); 35883832 Arcusa-2022 (nutrasötik → idrar-oksilipin); 37239856 Csader-2023 (HIIT → adipoz-gen, oksilipin DEĞİŞMEDİ); 36907552 Walker-2023 (omega-3 → trigliserid-yanıtı).
- **Yanlış maruziyet / non-LA penceresi (OXLAM-TAVANI / K5b):**
  - 29385065 Alexandre-2018 (preterm anne-sütü lipidomu → taburculuk kilo-Z; DGLA-oxylipin DAHA-DÜŞÜK hızlı-büyüyende; non-LA-n-6, preterm-penceresi).
  - 36030799 Villar-2022 INTERBIO-21st (maternal metabolom → fetal-abdominal + 2-y adipozite; 5-HETE + 11 oksilipin-bağlı PC; geniş metabolom, OXLAM-spesifik öngörü katsayısı YOK).
- **Protokol / hayvan / alakasız (üçlü yok):**
  - 34051428 Rodway-2021 OXBIO protokol (sonuç yok); hayvan: 42360465, 41309422, 41883159, 41515173, 38811794, 36144189, 32198711, 17513143; enfeksiyon/gebelik/renal: 40599490/PPR992478, 40765483, 42581193, 39913660, 38262546, 41361349, 32652034, 30382270, 31467875, 36698469, 23595524, 29699812.
  - 24127338 Strassburg-2014 (çift-kör randomize crossover, yağ-şeki; 2/4-sa postprandiyal oksilipin; lean-obez farkı YOK; kilo-izlemi YOK).

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Bu TEK-dizede Fig-düzeyinde prospektif akı→adipozite sayısı YOKTUR (explicit prospective-YOK). Üçlüyü (bazal OXLAM/9-HODE/13-HODE/4-HNE + izlem-süresi + kilo/BMI/yağ-değişimi) Fig/Tab düzeyinde tamamlayan kayıt bulunamadı.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** (a) Kesitsel obez-oksilipin farkı (Yadav) akı-nedeni göstermez (YÖN-TAVANI). (b) Kilo-kaybı-sonucu oksilipin kayması (Jiménez LOX→COX) akının kilo-yaptığını göstermez (reverse). (c) Anne-sütü DGLA-oxylipin / maternal 5-HETE-PC sinyalleri LA-OXLAM köprüsü sayılmaz (non-LA + geniş-metabolom; OXLAM-TAVANI). (d) Akut postprandiyal HODE yükselmesi (Strassburg SFA-shake) kronik adipozite-öngörüsü değildir.
- **Nedensellik etiketi (K6):** HÜKÜMSÜZ / KURULAMAZ (prospektif Fig-öngörüsü yok; GEREKLİ/YETERLİ/KATKILI/İZİN VERİCİ verilemez; KORELE bile Fig-düzeyinde kurulamadı).
- **Ters nedensellik kontrolü (K7):** uygulanamaz (öngörü yok); ayrıştırıcı veri yok. Mevcut en yakın veri ters-yönlüdür (adipozite/kilo-kaybı → oksilipin profili), K7'yi kapatmaz, tersine YÖN-TAVANI'nı doğrular.
- **İnsana çeviri mesafesi:** — (VERİ yok; fetal/preterm pencereleri genel-popülasyona taşınamaz).

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Villar-2022 (PMID 36030799, abstract):** Erken-gebelik lipid-biyolojisi fetal-abdominal trajektori + 2-y büyüme/adipozite/görme/nörogelişim göstergesidir. 709 metabolit faltering-pozitif / 54 erken-hızlanma-pozitif; OR ~1.5 (faltering) ve ~0.6 reciprocal (erken-hızlanma); imza içinde 5-HETE + 11 oksilipin-bağlı PC. Veriyle uyum: bu turda Fig-açılmadı; OXLAM-spesifik mutlak öngörü sayısı VERİ sayılmaz.
- **Jiménez-2024 (PMID 38101315, abstract):** Ciddi-obezitede dolaşım yağ-asidi/oksilipin yüksek; kilo-kaybı yağ-asidini dengeledi ama oksilipin-profilini normalize etmedi (LOX 12-HETE/11-HDoHE/14-HDoHE/12-HEPE baskın → 1-yılda COX TXB2/PGE2/PGD2/12-HHTrE kayması). Yön: kilo-kaybı-SONUCU; akı→kilo iddiası YOK.
- **Yadav-2026 (PMID 42115484, abstract):** HFpEF'te obezite düşük oksilipin-diol + yüksek PGE1-metabolitleri + pulmoner-hipertansiyon yüküyle ilişkili (arteryal 12,13-DiHOME OR 0.48 p=0.03 vb.). Kesitsel ilişki; prospektif kilo-öngörüsü DEĞİL.
- **Alexandre-2018 (PMID 29385065, abstract):** Hızlı-büyüyen preterm anne-sütünde daha fazla orta-zincir SFA/sfingomyelin/DGLA-PE, daha az oleik-TG + DGLA-oksilipin (n=15 yavaş −1.54±0.42 Z vs n=11 hızlı −0.48±0.19 Z). Preterm-penceresi; LA-OXLAM iddiası YOK.
- **Strassburg-2014 (PMID 24127338, abstract):** SFA-shake LA-kökenli HODE'leri güçlü artırdı; lean-obez farkı YOK (2/4-sa). Akut yanıt; adipozite-öngörüsü YOK.
- **Veriyle uyum:** kısmen / hükümsüz — abstract-iddialar Fig-VERİ yerine konamaz (K1); hiçbiri operasyonel prospektif-LA-akısı tanımını karşılamaz.

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** Tek-dize TITLE_ABS OR-genişlemesi düşük-özgüllük (40 hitin çoğu yanlış-sonlanım/hayvan/protokol); sayfa-dışı Fig/Tab taraması yapılmadı; tam-metin/supplement açılmadı → yokluk-hükmü Fig-tavanlı DEĞİL, tarama-düzeyindedir.
- **İstatistik sorunları:** Fig-açılmadığı için güç/CI/çoklu-karşılaştırma değerlendirilemedi; abstract p/OR'lar VERİ sayılmadı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** bu turda teyit edilmedi.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar yok (prospektif-YOK olduğundan uygulanamaz).
- **Tavan-borcu:** Fig/supplement borcu AÇIK (TASLAK); kapatmak için: Villar supplement OXLAM-katsayı tablosu + Alexandre Fig lipid-türü + Jiménez Fig kilo-öngörü-katsayısı-yokluğu teyidi gerekir.

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** YOK (bu tarama iddia-defterine satır düşürmez; TASLAK).
- **Bu çalışmanın zayıflattığı iddia(lar):** YOK (prospective-YOK bir zayıflatma değil, kapsam-notudur; Ö2 ile uyumlu yönde ama Fig-tavanlı değil).
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Villar-2022 supplement (oksilipin-PC katsayı tablosu; PMID 36030799 / PMCID PMC9622423); Alexandre-2018 Fig lipid-tür tablosu (PMCID PMC5852740); Jiménez-2024 tam-metin (NCT05554224; bazal-oksilipin → kilo-kaybı-miktarı korelasyonu var mı teyidi); Strassburg-2014 tam-metin (HODE mutlak konsantrasyon + baseline).
- **Açtığı veri açığı:** VA-186 prospektif-akı Fig-borcu (bazal 9-/13-HODE/4-HNE + izlem kilo/BMI/yağ, mutlak + baseline, yetişkin genel-popülasyon).
