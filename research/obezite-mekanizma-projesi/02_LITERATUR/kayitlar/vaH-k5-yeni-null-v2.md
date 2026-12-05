# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/vaH-k5-yeni-null-v2.md` olarak kaydedildi.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

---

## KÜNYE
- **Başlık:** Genetic or pharmacological GHSR blockade has sexually dimorphic effects in rodents on a high-fat diet
- **Yazarlar / yıl / dergi:** Lékó AH, Gregory-Flores A, Marchette RCN, Gomez JL, Vendruscolo JCM, Repunte-Canonigo V, Choung V, Deschaine SL, Whiting KE, Jackson SN, Cornejo MP, Perello M, You ZB, Eckhaus M, Rasineni K, Janda KD, Zorman B, Sumazin P, Koob GF, Michaelides M, Sanna PP, Vendruscolo LF, Leggio L / 2024 / Commun Biol 7(1):632
- **DOI / PMID:** 10.1038/s42003-024-06303-5 / 38796563 (PMCID PMC11127961, OA CC-BY; önceki preprint PMID 37886546 / PMC10602167 değil)
- **Tam metne erişildi mi:** evet (PMC serbest tam-metin; Results + Fig 1–8 caption okundu)
- **Supplement okundu mu:** evet (Supplementary Information: Results + Fig S1–S14 + Table S1–S3 + Data S2–S10 atıfları Results-metin + Fig-caption üzerinden)
- **Kayıt tarihi / kaydeden:** 2026-11-07 / T461 VA-H-4 ADVERSARIAL

## SINIFLANDIRMA
- **D kodu:** D2-hayvan genetik (global GHSR-KO Wistar sıçan CRISPR/Cas9 + C57BL/6J fare farmakoloji kolu; GUIDELINES §3.1)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = yok (genetik blokaj kolunda; farmakoloji kolu santral-bolus ICV — E-hükmü genetik kola verilir, ICV-dozu insana çevrilemez, bkz. tavan) ; insanda ölçülen aralık = yok (mekanistik kemirgen); oran = hesaplanamaz
- **İlgili katman(lar):** L1 (ağırlık/adipozite) + L4 (ghrelin/GHSR) + L5 (BAT termogenez/RNA-seq) + L2 (beyin FDG-PET)
- **İlgili hipotez kartı/kartları:** vaH ghrelin-gereklilik kolu (K5) ; vaH T3-persist koluna doğrudan değil (BAT-telafisi yalnızca mekanistik yan-kol)
- **Rakip model bağlantısı:** yok (bu taramada kurulmadı; EBM/CIM hükmü bu kayıttan çıkarılmaz)

## TASARIM
- **Model sistemi:** sıçan: global GHSR-KO Wistar vs WT, her iki cinsiyet, 2–4 aylıktan 12 ay izlem; fare: WT C57BL/6J erkek+dişi (ICV ghrelin × ICV PF-5190457) + GHSR-KO erkek (binge-kontrolü)
- **n:** sıçan-erkek: WT-chow 6, KO-chow 7, WT-HFD 7, KO-HFD 8; sıçan-dişi: WT-chow 10, KO-chow 7, WT-HFD 6, KO-HFD 10; PET n=6/tedavi-grubu, n=12/genotip (Fig 3); fare ICV-ghrelin: erkek 9/9/14/14, dişi 5/5/9/9; binge: erkek vehicle 15 / PF 10, dişi 9/10; **biyolojik replikat** hayvan / teknik replikat RNA-seq kütüphane
- **Süre:** 12 ay HFD vs chow (sıçan; 2–4 aylıktan ~14–16 aylığa) + 50. haftada PET; fare ICV: 2-saat akut alım; binge: 4 gün × 2-saat HFD-maruziyeti
- **Maruziyet / müdahale:** genetik: global GHSR-delasyonu (var/yok) × diyet (chow %18 yağ 2.89 kcal/g vs HFD %60 yağ 5.24 kcal/g); farmakoloji: ICV PF-5190457 (GHSR invers-agonisti) + ICV ghrelin (santral-bolus, doz-klinik-çevrilemez)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** WT littermate + chow-kontrol; ICV vehicle-kontrolü; GHSR-KO farede PF-vehicle (hedef-spesifite kontrolü Fig 8c)
- **Randomizasyon:** belirtilmemiş (diyet-ataması) · **Körleme:** katılımcı — / uygulayıcı — / analiz — (PET SPM T-eşiği tanımlı; histoloji körlemesi metinde yok)
- **Birincil sonlanım (önceden belirlenmiş):** 12-aylık ağırlık + haftalık alım + karkas %yağ + interskapular-ısı + beyin-FDG + BAT/WAT RNA-seq + ICV-ghrelin alımı + binge-HFD alımı (kayıtlı protokol yok)
- **Ölçüm yöntemi:** tartı (haftada 2×) + alım (g) + yem-etkinliği (mg/kcal) + karkas tartımı (% vücut) + hepatik-TG + H&E + kızılötesi interskapular-ısı + [18F]FDG small-animal PET (SPM, T=1.72 p<0.05) + RNA-seq GSEA (MSigDB, FWER) + lipidomik MS + c-Fos-IF (arkuat) + GTT/ITT + terminal hormon-paneli
- **Kayıt (registry) no ve protokol uyumu:** (K9) kayıt bilgisi yok; hayvan-çalışması ön-kayıt yok; sonlanım-kayması değerlendirilemedi — tavan olarak açık

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3):
- [x] Kontrol diyeti eşleştirilmiş sentetik mi (chow değil) — chow (%18 yağ) + HFD (%60 yağ) tanımlı, kod-düzeyi; sükroz/nişasta eşleşmesi metinde tam değil
- [ ] Yağ kaynağı/kompozisyonu belirtilmiş — yalnızca %oran + kcal/g (kaynak metinde yok)
- [ ] Sükroz/nişasta eşlenmiş — tam-kompozisyon yok
- [ ] Termonötralite belirtilmiş — belirtilmemiş (sıçan 12-ay oda-sıcaklığı varsayımı)
- [ ] Işık döngüsü / besleme zamanı belirtilmiş — belirtilmemiş
- [ ] Barındırma (tekli/çoklu) belirtilmiş — belirtilmemiş
- [x] Her iki cinsiyet — var (ayrı Fig 1a-b erkek / 1c-d dişi; Fig 4a-b; Fig 7a-b)

Hücre çalışması ise (§3.4): uygulanamaz (in-vivo + RNA-seq; kültür kolu yok)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| ★ Erkek-ağırlık 12-ay (WT-HFD vs KO-HFD) | WT-HFD-baz | KO-HFD DÜŞÜK (korunmuş) | yön: ↓ | — | Genotip F1,24=7.66 p=0.011; HFD-altgrup p=0.017; Time F1.32,31.65=377.72 p<0.0001; Diyet F1,24=19.39 p=0.0002 | Fig 1a (n=6/7/7/8) |
| ★ Erkek-haftalık alım HFD | WT-HFD-baz | KO-HFD DÜŞÜK | yön: ↓ | — | Genotip F1,13=10.81 p=0.006; Time F1.934,25.14=6.609 p=0.005 | Fig 1b |
| ★ Dişi-ağırlık 12-ay (WT-HFD vs KO-HFD) | WT-HFD-baz | fark YOK (null) | 0 | 0 | Genotip NS; Diyet F1,29=6.734; Time×Diyet F1.59,46.04=12.947 p<0.001; HFD>chow 7–12.ay p<0.05 genotipten-bağımsız | Fig 1c (n=10/7/6/10) |
| ★ Dişi-haftalık alım HFD | WT-HFD-baz | fark YOK (null) | 0 | 0 | Genotip NS; yalnızca Time F2.653,37.14=3.986 p=0.018 | Fig 1d |
| Yem-etkinliği (mg/kcal, HFD) | baz | fark YOK | 0 | 0 | NS | Supp Fig S1 |
| Gonadal-WAT % (erkek) | WT-baz | KO DÜŞÜK | yön: ↓ | — | Genotip F1,24=6.489 p=0.018 | Supp Fig S4c |
| Gonadal-WAT % (dişi) + inguinal-WAT % (dişi) | baz | fark YOK | 0 | 0 | Genotip NS; Diyet-etkisi HFD↑ | Supp Fig S4c-e |
| Karaciğer-% + hepatik-TG | chow-baz | HFD↑ her iki genotipte; Genotip NS | 0 (genotip-farkı) | 0 | Diyet p; Genotip NS | Supp Table 1 + Supp Fig S5–S6 |
| ★ BAT-interskapular ısı (erkek) | WT-baz | KO YÜKSEK (diyatten-bağımsız) | yön: ↑ | — | Genotip F1,24=8.674 p=0.007 | Fig 4a (n=6/7/7/8) |
| ★ BAT-interskapular ısı (dişi) | baz | fark YOK (null) | 0 | 0 | NS | Fig 4b (n=10/6/7/10) |
| Beyin-FDG (erkek, HFD vs chow) | chow-baz | HFD DÜŞÜK her iki genotipte (WT-daha-etkilenmiş) | yön: ↓ | — | SPM T=1.72 p<0.05 | Fig 2a (n=6/grup) |
| Beyin-FDG (dişi, HFD vs chow) | chow-baz | WT-hafif↓; KO-belirgin↓ + bazı-alanlarda↑ (KO-daha-etkilenmiş) | yön: karışık | — | SPM T=1.72 p<0.05 | Fig 2b |
| Beyin-FDG (genotip-etkisi) | WT-baz | KO YÜKSEK (erkekte-güçlü, dişide-bölgesel↓ de var) | yön: ↑ (erkek) | — | SPM T=1.72 p<0.05 | Fig 3 (n=12/genotip) |
| ★ GTT (genotip-etkisi) | baz | fark YOK (null) | 0 | 0 | NS | Supp Fig S8 |
| ITT HFD-erkek | WT-HFD-baz | KO-hafif YÜKSEK-glukoz | yön: ↑ | — | p<0.05 (hafif) | Supp Fig S9 |
| Leptin-terminal | chow-baz | HFD YÜKSEK her iki genotipte | yön: ↑ | — | Diyet p; Genotip NS | Supp Fig S10j |
| BAT-RNA-seq (erkek HFD KO vs WT) | WT-HFD-baz | KO'da TCA/oks-fosforilasyon/e-transfer/β-oksidasyon/mitokondriyal/glikoliz/kas-programı YÜKSEK; WT'de ECM/kollajen YÜKSEK | yön | — | FWER p<0.05 (GSEA) | Fig 5a-d + Supp Data 2 |
| WAT-RNA-seq (erkek HFD KO vs WT) | WT-HFD-baz | WT'de inflamasyon↑; KO'da telomeraz-aktivitesi↑ | yön | — | NOM p<0.05 | Fig 6a-b + Supp Data 7–10 |
| ★ ICV-ghrelin alımı 2-saat (erkek, PF × ghrelin) | vehicle+ghrelin-baz | PF+ghrelin DÜŞÜK | yön: ↓ | — | İnteraksiyon F1,20=11.67 p=0.003; posthoc p<0.001; ghrelin-ana F1,22=41.72 p<0.0001 | Fig 7a (n=9/9/14/14) |
| ★ ICV-ghrelin alımı 2-saat (dişi, PF × ghrelin) | vehicle+ghrelin-baz | fark YOK (null, PF etkisiz) | 0 | 0 | İnteraksiyon NS; ghrelin-ana F1,12=28.27 p<0.001 | Fig 7b (n=5/5/9/9) |
| Arkuat c-Fos (ghrelin-sonrası PF) | vehicle+ghrelin-baz | PF DÜŞÜK (erkek p=0.003; dişi p<0.022) | yön: ↓ | — | p değerleri | Supp Fig S14a-b |
| Gece-alımı (PF vs vehicle) | baz | fark YOK | 0 | 0 | NS | Supp Fig S14c-d |
| Binge-HFD 2-saat (erkek WT, PF) | vehicle-baz | PF DÜŞÜK (2–4.gün) | yön: ↓ | — | Tedavi F1,23=20.86 p=0.0001; Time F3,63=4.391 p=0.007; İnteraksiyon F3,63=12.97 p<0.0001 | Fig 8a |
| Binge-HFD 2-saat (dişi WT, PF) | vehicle-baz | PF DÜŞÜK | yön: ↓ | — | Tedavi F1,17=10.18 p=0.005; Time F1.86,31.55=4.444 p=0.022 | Fig 8b |
| Binge-HFD (erkek GHSR-KO, PF) | baz | fark YOK + binge-indüksiyonu YOK | 0 | 0 | Time NS; Tedavi NS | Fig 8c |

- **Dağılım ölçüsü:** mean ± SEM (tüm Fig-barları) ← *(SEM; SD'ye çeviri ham-n olmadan yapılmadı)*
- **Baz değer (baseline) ve mutlak ölçek:** (K8) diyet-bazı tanımlı (chow %18 yağ 2.89 kcal/g; HFD %60 yağ 5.24 kcal/g); mutlak g/gün, g-ağırlık, °C, AUC sayıları panel-grafiğindedir — sayı-tablo taşınmadı, hüküm F/p/n/yön düzeyindedir (Fig-borcu değil)
- **Doz–yanıt (K4):** yok (genetik var/yok; ICV-tek-bolus; monotonluk değerlendirilemez)
- **Zaman seyri:** erkek-farkı 2.aydan 12.aya korunmuş (Fig 1a); dişi-HFD>chow ayrışması yalnızca 7–12.ay (Fig 1c); PET 50.hafta; ICV-etki 2-saat penceresi
- **Etki büyüklüğü (standardize):** hesaplanmadı (yazar F/p verdi; havuz-SD ile d uydurulmadı)
- **Dropout / kayıp veri:** mortalite/kayıp raporlanmamış (12-ay uzun-izlemde borç); ITT/per-protocol uygulanamaz
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1/4/7/8 mutlak bar-yükseklikleri grafik-borne (F/p/n/yön taşındı); Supp Fig S7 beyin-alan detayları + S10–S11 hormon-paneli + S12–S13 lipidomik yön-düzeyinde

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** GHSR-delasyonu erkek-sıçanda DIO-koruması + alım-düşüşü + BAT-ısısı-yükselişi + BAT-oksidatif program verirken, dişide ağırlık-null + alım-null + BAT-ısısı-null veriyor; santral invers-agonist erkek-farede ghrelin-alımını kırarken dişide kırmıyor (c-Fos düşmesine rağmen davranış-null). Yani ghrelin-GHSR kolunun evrensel-gerekliliği bu-örneklemde TUTMUYOR — dişi-null + dişi-BAT-null aynı-hayvan-setinde.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "GHSR tamamen etkisiz" DEMEK DEĞİLDİR (erkek-koruma + erkek-BAT + binge-azalması her iki cinsiyette mevcut); "dişide GHSR yok" DEMEK DEĞİLDİR (dişi c-Fos PF-duyarlı, davranış duyarsız — devre-ayrışması); "EE-arttı" DEMEK DEĞİLDİR (toplam-EE ölçülmedi; yem-etkinliği-null Supp S1, ısı-tek-nokta); "insan-dişide geçersiz" DEMEK DEĞİLDİR (sıçan-Wistar 12-ay + fare-ICV, tür/doz-farkı).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** aleyhte-null: dişi-GHSR-KO'da HFD-ağırlık/alım/BAT-null + dişi-ICV-PF-davranış-null; erkek-koruma nedensel-kolda AMA evrensellik-kırık (cinsiyet-etkileşimi). GHSR→BAT-RNA-seq zinciri erkek-tek (Fig 5) + blokaj-spesifitesi KO-kontrolüyle (Fig 8c) kurulu AMA pair-fed/ovariectomy/estradiol-ayrıştırması YOK.
- **Ters nedensellik kontrolü (K7):** uygulanabilir ve ayrıştırıcı-veri VAR: GHSR-KO-erkekte alım↓ + BAT-programı↑ birlikte; dişide her ikisi de null + yem-etkinliği-null (Supp S1) → koruma alım-sürümlü, metabolik-hız-sürümlü değil.
- **İnsana çeviri mesafesi:** büyük — 12-ay sıçan-HFD + ICV-santral-bolus (sistemik-doz değil); RNA-seq erkek-tek; PET-beyin glukoz-insan-çevrilemez; PF-5190457 insan-tolere ama kilo-birincil-RKÇ bu-kayıtta YOK.

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "GHSR deletion protects against DIO and decreases food intake in male but not female rats; increases thermogenesis and brain glucose uptake in males; PF-5190457 attenuates ghrelin-induced intake only in males, reduces binge in both sexes; GHSR promising target for obesity."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yazar dimorfizmi gizlemiyor ("dramatic sexually dimorphic" + dişi-null Fig 1c-d/4b/7b açık); "thermogenesis↑" iddiası tek-nokta interskapular-ısı + erkek-tek RNA-seq'e dayanıyor (toplam-EE Fig'i YOK — yazar-sınırı korunmuş sayılır).

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** santral-bolus tavanı — PF-5190457 ICV (klinik oral-sistemik değil; BBB/geçiş çevrilemez); erkek-tek tavanı — BAT/WAT RNA-seq + lipidomik yalnızca erkek (Fig 5–6; dişi-mekanizma Fig'siz); yalnızca global-KO (gelişimsel-kompanzasyon; hücre-spesifik-Cre yok); termonötralite/barındırma/ışık-döngüsü yok (§3.3); randomizasyon/körleme belirtilmemiş; yağ-kaynağı/kompozisyonu kod-dışı yok.
- **İstatistik sorunlar:** çoklu-panelde (Fig 5–6 GSEA-dışı, S10 hormon-paneli, S7 beyin-alan) Fig-içi düzeltme kısmi (GSEA FWER/NOM dışında belirtilmemiş); küçük-alt-grup (fare-dişi vehicle+vehicle n=5; sıçan-dişi WT-HFD n=6); uzun-izlemde kayıp/mortalite raporlanmamış; ITT-hafif-ters-yön (Supp S9 KO>WT) güç-sınırlı.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** NIH intramural (NIDA/NIAAA) + beyan: çıkar-çatışması yok (makale-içi).
- **Tekrarlanabilirlik (K10):** bağımsız GHSR-KO-12-ay tekrarı bu-kayıt-dışı; iç-tekrar VAR: KO-spesifite Fig 8c (KO'da PF-etkisiz) + preprint→yayınlı tutarlılık (2023 preprint → 2024 Commun Biol aynı-yön).

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** yok (aleyhte-kayıt iddia üretmez)
- **Bu çalışmanın zayıflattığı iddia(lar):** vaH ghrelin-gereklilik evrensel-formu ("GHSR-blokajı DIO'yu önler") — dişi-null (Fig 1c-d + Fig 4b + Fig 7b) ile; erkek-tek-PRO okuması tavanlı — hüküm bu-kayıt-içidir, deftere taşınmadı
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Zallar vd. (GHSR-KO erkek-baz-fenotip, ref 26 — normal-diyet köken); Conde vd. 2022 Biomolecules PMID 36291579 (Kiss1-GHSR-KO dişi-DIO-direnç — dişi-null ile gerilim, okunacak); Silver vd. 2021 PMID 34060474 (dişi-GHSR-KO kortikosteron-obezite-null — yakınsama adayı); Xu vd. 2020 PMID 31927685 (RYGB kese-bağımsız + ghrelin-korelasyon-null — RYGB-kolu adayı, bu-kayıtta sayı-taşınmadı)
- **Açtığı veri açığı:** dişi-GHSR-KO BAT-RNA-seq + ovariectomy/estradiol-ayrıştırmalı DIO + sistemik (oral) PF-5190457 kilo-birincil dişi-RKÇ — bugün bu-sette YOK
- **YASAK-PMID dışlama kaydı:** 23056530, 24506870, 25878058, 36082078 (Liang 2022 RYGB-hipoghrelinemi — kullanılmadı), 36581316 (Wu POMC-Dio3 — kullanılmadı) tarama-dışı bırakıldı; bu-kayıt PMID 38796563 kullanır (yasak-listede YOK, 2024 ≥2020, Fig+Supplement düzeyinde)
- **Arama izi (ayrı-geçiş):** `ghrelin knockout RYGB body weight` → Liang 2022 eleme (YASAK 36082078) + Xu 2020 aday (Fig-ghrelin-null, bu-turda seçilmedi); `GHSR knockout diet-induced obesity` → Lékó 2024 SEÇİM ★ (dişi-null Fig-setli); `Dio3 hypothalamus BAT 18-week high-fat` → Wu hariç Fonseca 2022 BAT-D3KO + Chen 2021 Dio3os lehte-elenme (aleyhte-kriteri karşılamadı)

(End of file)
