# ÇALIŞMA KAYDI — Zhernakova 2016, LifeLines-DEEP popülasyon-metagenomiği (126 faktör, BMI cüce-etki)

> Kural K1: VERİ bölümü Fig 1–4 + Fig S1–S13 ve Tab S1–S19 (metin-içi atıflar) sayılarıyla dolduruldu (Fig + supplement okundu).
> Sorgu damgası: 2026-11-04 · Europe PMC REST: TITLE_ABS:(microbiota OR microbiome) AND TITLE_ABS:(obesity OR BMI) AND TITLE_ABS:(confounding OR diet OR antibiotic) (+ web doğrulaması)

---

## KÜNYE
- **Başlık:** Population-based metagenomics analysis reveals markers for gut microbiome composition and diversity.
- **Yazarlar / yıl / dergi:** Zhernakova A, Kurilshikov A, Bonder MJ, Tigchelaar EF, Schirmer M, Vatanen T, Mujagic Z, Vich Vila A, Falony G, Vieira-Silva S, Wang J, Imhann F ve ark. / 2016 / Science 352(6285):565–569
- **DOI / PMID:** 10.1126/science.aad3369 / PMID 27126040 (PMCID PMC5240844 yazar-makalesi; Europe PMC ile doğrulandı 2026-11-04, inPMC=Y, inEPMC=Y)
- **Tam metne erişildi mi:** evet (PMC5240844; Fig 1–4 + Metot okundu)
- **Supplement okundu mu:** evet (Fig S1–S13 + Tab S1–S19: 207-faktör listesi, korelasyon-yapısı, replikasyon-tabloları, CgA-validasyonu, PPI-duyarlılığı Fig S12, SCFA Fig S13 atıfları alındı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va166-k5b (aleyhte-kanıt alt-oturumu)

## SINIFLANDIRMA
- **D kodu:** (öneri) D3 — insan, popülasyon-kohortu (LifeLines-DEEP, n=1135), objektif shotgun-metagenomik biyobelirteci (kesitsel) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = insan fekal/diyet/ilaç aralığının kendisi (gözlemsel; müdahale yok) ; insanda ölçülen aralık = aynı ; oran = ~1 kat
- **İlgili katman(lar):** L7 (mikrobiyota: MGS kompozisyon/diversite/gen-zenginliği/COG/yolak) + L1 (fenotip: BMI, lipidler, HbA1c) + L8 (ilaç: antibiyotik/PPI/metformin/statin/laksatif)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar — VA-166 mikrobiyota-obezite nedensellik adayı; aleyhte)
- **Rakip model bağlantısı:** M-MB (test edilen: kompozisyon/diversitenin belirleyicileri) + M-EBM (alternatif: diyet/enerji-açıklaması — 63 diyet-faktörüyle dışlanmaya çalışıldı)

## TASARIM
- **Model sistemi:** insan popülasyonu; Hollanda-kuzeyi genel-popülasyon (%93.7 ebeveyni-Hollanda-doğumlu), n=1135 (474 erkek / 661 kadın); düşük-antibiyotik-ülkesi bağlamı (İngiltere'nin yarısı, Belçika'nın üçte-biri)
- **n:** toplam 1135 (44 düşük-read-dışı sonrası; 1179→1135); 16S-replikasyon aynı-kişiler; CgA-validasyon bağımsız n=19 ; **biyolojik replikat** 1135 katılımcı / teknik replikat yok (ort 3.0 Gb ≈ 32.3M read/örnek; 1649 takson, 632 tür, 568874 UniRef-ailesi)
- **Süre:** kesitsel (tek dışkı-örneği/katılımcı)
- **Maruziyet / müdahale:** yok (gözlemsel); 207 faktör tarandı: 41 intrinsik + 39 öz-bildirim-hastalık + 44 ilaç-kategorisi + 5 sigara + 78 diyet-faktörü (Tab S1, Fig S1)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** muhafazakar alternatif = çok-değişkenli-düzeltme: yaş + cinsiyet + sekans-derinliği (tür/yolak testlerinde) + tüm-207-faktörün korelasyon-yapısı-düzeltmesi (bağımsız-ilişki: tür 128, yolak 215); PPI-duyarlılığı (95 kullanıcı-hariç tekrar, Fig S12); teknik-kontrol = tek-hat (izolasyon+işleme standardize) + 16S-çapraz-replikasyon
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (hesaplamalı; MetaPhlAn2.0 + HUMAnN/COG/MetaCyc; adonis + Spearman, FDR<0.1)
- **Birincil sonlanım (önceden belirlenmiş):** Bray-Curtis kompozisyon-mesafesi + Shannon-diversite + gen-zenginliği + COG-zenginliği ile 207 faktörün ilişkisi (FDR<0.1); 170 bol-tür (>%0.01 ve ≥10 kişi) + 215 MetaCyc-yolağı
- **Ölçüm yöntemi:** shotgun-MGS (HiSeq2000 PE) + 16S-replikasyon + kan (lipid/HbA1c/hücre-sayımı/sitokin) + dışkı-proteinleri (CgA/HBD-2/kalprotektin) + Bristol-dışkı-skoru + FFQ-diyet
- **Kayıt (registry) no ve protokol uyumu:** (K9) yok (gözlemsel kohort; LifeLines-DEEP UMCG M12.113965 etik-onaylı; sonlanım-kayması yok)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Pencere + doz birimi + endikasyon notu:** pencere = kesitsel (tek-örnek); doz birimi = 207 faktörün gözlenen-aralığı (BMI sürekli + ilaç-kullanıcı/e-harici + diyet-FFQ); endikasyon işleme = 39 hastalık ≥5-vaka eşiğiyle alındı; antibiyotik işleme = kullanım-kategorisi ayrıca modellendi (Hollanda-düşük-kullanım bağlamı + 2 Bifidobacterium-türü Tab S11); diyet işleme = 78 FFQ-faktörü + korelasyon-düzeltmesi (Tab S1–S2, S13–S14).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Bray-Curtis ile ilişkili faktör (FDR<0.1) | — | 126 faktör | — | — | birlikte açıklanan varyasyon %18.7 | Fig 3 + Tab S4 + Fig S8A (16S-replikasyon %90, Tab S5) |
| Shannon ile ilişkili faktör | — | 35 faktör | — | — | birlikte %13.7 (%80 replike Tab S7) | Tab S6 + Fig S8A |
| Gen-zenginliği ile ilişkili faktör | — | 31 faktör | — | — | birlikte %16.7 | Tab S8 |
| COG-zenginliği ile ilişkili faktör | — | 34 faktör | — | — | birlikte %18.8 | Tab S9 |
| CgA → kompozisyon-mesafesi | — | adonis R²=0.03 (en-güçlü tek-faktör) | — | %3 | düzeltilmiş p=0.0006 | Fig 4A + Tab S4 |
| CgA → Shannon | — | Spearman r=−0.22 | — | — | düzeltilmiş p=1.49×10⁻¹² | Tab S6 |
| CgA → gen-zenginliği | — | r=−0.23 | — | — | p=9.4×10⁻¹³ | Tab S8 |
| CgA → COG-zenginliği | — | r=−0.285 | — | — | p=2.53×10⁻²⁰ | Tab S9 |
| CgA-validasyon (bağımsız n=19, 16S) | — | kompozisyon-ilişkisi tekrar | — | — | p=0.0065 | Fig S10 |
| CgA-özel türler | — | 61 tür (toplam bolluğun ort %53'ü) | — | — | çok-değişkenli-düzeltme-sonrası | Fig 4C–D + Tab S13 |
| CgA-özel yolaklar | — | 40 MetaCyc-yolağı (profilin %34.6'sı) | — | — | — | Tab S14 |
| Düzeltme-öncesi tür-ilişkisi | — | 110 faktör × 125 tür = 485 ilişki (yaş/cinsiyet/derinlik-düzeltmeli) | — | — | FDR<0.1 | Tab S11 |
| Düzeltme-sonrası bağımsız tür-ilişkisi | — | 128 ilişki | — | — | korelasyon-yapısı-düzeltmeli (≈%74 hit elenir) | Tab S13 |
| Düzeltme-öncesi yolak-ilişkisi | — | 71 faktör × 176 yolak = 524 ilişki | — | — | FDR<0.1 | Tab S12 |
| Düzeltme-sonrası bağımsız yolak | — | 215 ilişki | — | — | — | Tab S14 |
| BMI → Rikenellaceae | yüksek-BMI ↔ düşük *Alistipes finegoldii* + *A. senegalensis* | lipidler ↔ *A. shahii* + *A. putredinis* (ayrı türler) | — | — | — | metin + Tab S11 |
| *A. shahii* → meyve + ekosistem | yüksek-meyve q=0.00027; richness-korelasyonu r=0.2 | — | — | düzeltilmiş p=3.96×10⁻¹¹ | Tab S11/S18 |
| Antibiyotik-etkisi | *Bifidobacterium* cinsinden 2 türde güçlü-azalma | — | — | — | Tab S11 |
| PPI (n=95) → 33 bakteriyel yolak | en-güçlü: 2,3-butanediol-biyosentezi q=5.3×10⁻¹⁴ | oral-mikrobiyom + kalprotektin-örtüşmesi (95-kullanıcı-hariç de sürer) | — | — | Tab S12 + Fig S12 |
| Metformin (n=15) → *E. coli*↑ + SCFA↑ | propiyonat Wilcoxon p=0.035 (n=24 alt-örnek: 15 kullanıcı/9 kullanmayan) | — | — | metin + Fig S13 |
| Kalprotektin-özel | 14 tür + 114 yolak (tüm-düzeltme-sonrası) | kalprotektin ↔ BMI/diyabet/statin/metformin/HbA1c/SBP pozitif; sebze/bitkisel-protein/çikolata/ekmek negatif | — | — | Tab S13–S14 + metin |
| Diyet (63 faktör, FDR<0.1) | şekerli-soda ↔ diversity-negatif (p=5×10⁻⁴); tam-yağlı-süt ↔ diversity-negatif; büttermilk ↔ diversity-pozitif (*Leuconostoc mesenteroides* q=9.1×10⁻⁴⁶, *Lactococcus lactis* q=2.5×10⁻⁸) | kahve/çay/kırmızı-şarap ↔ diversity-pozitif (*F. prausnitzii* kırmızı-şarapla) | — | — | Fig 3 + Tab S4/S6/S11 |
| KH-ilişkisi | total-KH ↔ *Bifidobacteria*↑ ama *Lactobacillus/Streptococcus/Roseburia*↓; *Prevotella*-ilişkisi YOK (önceki-raporun tersi) | — | — | — | metin |
| Taksonomik-ölçek (MGS vs 16S) | *Firmicutes* %63.7 / *Bacteroidetes* %8.1 benzer; *Actinobacteria* MGS %22.3 vs 16S %12.3 | okuma-%97.6 Bakteri / %2.2 Arkea | — | — | Fig 1–2 + Fig S3–S4 |

- **Dağılım ölçüsü:** adonis-R² + Spearman-r (düzeltilmiş-p'li); figürlerde PCoA-nokta-bulutları + bar-açıklanan-varyans; SEM değil — çeviri yok
- **Baz değer (baseline) ve mutlak ölçek:** (K8) kohort-tabanı Tab S1'de (Hollanda genel-popülasyonu; 207-faktör dağılımları Fig S1); mutlak-ölçek yukarıdaki R²/r/q değerleri (göreli-risk yok)
- **Doz–yanıt (K4):** tek-seviye-gözlem (kesitsel); monotonik-doz-grad yanı YOK — bunun yerine faktör-yükü gradyanı: 126 faktör toplamda ancak %18.7 (çoğu cüce-etkili; CgA tek-başına %3 ile zirve)
- **Zaman seyri:** uygulanamaz (kesitsel; nedensel-öncelik kurulamaz)
- **Etki büyüklüğü (standardize):** CgA r≈−0.22–−0.29 (orta-küçük); BMI-tür-ilişkileri Tab S11-düzeyinde (q-değerli ama R²-bazında küçük; BMI Fig 3-barında alt-sıralarda)
- **Dropout / kayıp veri:** 44 düşük-read-dışı (%3.7); kalan n=1135 tam-vaka; imputasyon yok
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 3 ısı-şeridi (her faktörün Shannon/gen/COG-korelasyon-yönü); Fig 4B CgA-korelat-ağı (HDL/meyve-sebze-negatif-kutuplu; TG/kalprotektin/dışkı-sıklığı/IBS-pozitif-kutuplu); Fig S8B diversite-zenginlik-örtüşme-Venn'i; Fig S11 *Methanobrevibacter smithii*-CgA-en-güçlü-tür

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** 1135-kişilik tek-hat MGS'de mikrobiyom-varyasyonunun %81.3'ü 207 faktörle DAHİ açıklanamıyor; açıklanan %18.7'nin zirvesi dışkı-CgA (%3) + dışkı-kıvamı/sıklığı + ilaçlar + diyet; BMI yalnızca 4 Rikenellaceae-türüne bağlı cüce-sinyal ve aynı türler meyve/ilaçla da bağlı; naif 485 tür-hitinin ~%74'ü korelasyon-düzeltmesinde buharlaşıyor.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "BMI mikrobiyomu etkilemez" göstermez — BMI-tür-ilişkisi VAR (Tab S11) ama nedensel-değil (kesitsel + aynı-türlerin diyet/ilaç-ortaklığı); "antibiyotik obezite-nedenidir" göstermez — antibiyotik-sinyali 2 Bifidobacterium-türüyle sınırlı ve Hollanda-düşük-kullanım bağlamında.
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kesitsel + yön-belirsiz (K7: obezite→mikrobiyom ters-yönü dışlanmadı; CHGA-SNP-negatifi Tab S15–S17 nedensel-köprü kurmaz, yalnızca genetik-CgA-yolunu kapatır); MR/longitudinal-ayrıştırıcı YOK
- **Ters nedensellik kontrolü (K7):** uygulanabilir — ayrıştırıcı veri YOK (tek-zaman; obezitenin diyeti/ilacı/dışkıyı değiştirip mikrobiyomu sürüklemesi dışlanmadı)
- **İnsana çeviri mesafesi:** doğrudan insan (aynı popülasyon-aralığı); evren Hollanda-kuzeyi + düşük-antibiyotik + tek-hat-işleme — yüksek-antibiyotik-ülkelere/farklı-hat-laboratuvarlara (Fig S4 uyarısı) çevrilemez

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "126 faktör topluca %18.7'yi açıklar; CgA en-güçlü-tek-faktör ve %53-bolluklu 61-türle özel-ilişkili → bağırsak-sağlığı-biyobelirteci adayı; diyet/ilaçla modüle-edilebilir hedefler (örn. meyve-*Alistipes*, PPI-yolakları, metformin-SCFA) ilginç; nedensellik için deney-gerekir."
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** CgA-büyüklüğü (%3, r≈−0.29) ve düzeltme-sonrası 128/215-bağımsız-ilişki veriyle uyumlu; ancak "modüle-edilebilir-hedef" dili kesitsel-korelasyondan güçlü (yazarlar "deney-gerekir" kaydını düşüyor — bu kayıt o kaydı korur)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** kesitsel-tek-örnek (gün-içi/günler-arası değişkenlik yok); FFQ-öz-bildirim-diyeti (D3z-zayıflığı diyet-kalemi için); 39 hastalık öz-bildirim (≥5-vaka eşiği, örn. kalp-krizi n=10); metformin n=15 / laksatif n=21 küçük-alt-grup; Hollanda-özgü-düşük-antibiyotik (genelleme-sınırlı); MGS↔diğer-çalışma-kıyaslanamazlığı yazar-beyanlı (Fig S4; farklı-hat = farklı-*Actinobacteria*/*Bacteroidetes*)
- **İstatistik sorunlar:** 207-faktör taraması (FDR<0.1 görece-liumlu eşik); 16S-replikasyon %90/%80 (tam-değil); CgA-validasyon n=19 küçük-bağımsız-set; korelasyon-yapısı-düzeltmesi model-bağımlı (başka-düzeltme farklı-128 verebilir)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** TiFN + NWO/ZonMW + ERC + FP7-METACARDIS (makalede beyanlı; çıkar-çatışması yok beyanı)
- **Tekrarlanabilirlik (K10):** aynı-kişilerde 16S-replikasyon %90 (güçlü-yan); bağımsız-kohort-tekrarı bu kayıtta yok (eş-zamanlı Flemish-Gut-Florası kardeş-çalışması ayrı-kayıt gerekir)

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** "Ayarlanmamış obez–mikrobiyom farkı intrinsik/nedenseldir" okumasını zayıflatır (naif-hitlerin ~%74'ü korelasyon-düzeltmesinde elenir + BMI-türleri diyet/ilaç-ortaklı + 63-diyet/19-ilaç-faktörü + CgA/dışkı-baskınlığı); "tek-çalışma B/F-veya-diversite-farkı yeter-kanıt" okumasını zayıflatır (Sze-kaydıyla birleşince: düzeltilmemiş-fark ≈ karıştırıcı-gölgesi)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Falony Flemish-Gut-Florası kardeş-analizi (PMID 27126039, 69-kovaryat + Bristol-odaklı); Fu ve ark. 16S-LifeLines-öncülü (Rikenellaceae-BMI/TG köprüsü, PMID Tab S-kaynaklı); metformin-mikrobiyom insan-takibi (yazar-atfı 29)
- **Açtığı veri açığı:** BMI→mikrobiyom yönünde MR + antibiyotik/PPI-kondisyonlu longitudinal-takip (bu kayıt tek-zamanlıdır) ve diyet-kontrollü-besleme-ward'ında BMI-tabakalı MGS (W-çalışması gerekir)
