# T292 / VA-180 — L1 DALGASI: UPF→MPF TEORİK-İKAME (izokalorik-substitüsyon modellemeleri)

> **Tur:** T292 (VA-180-tanımlama) · **Dalga:** L1 · **Kayıt tarihi:** 2026-11-04 · **Kaydeden:** T292-L1 işçisi
> **Kural:** Figürler + Tablo + Supplement esastır; abstract veri değildir. Aşağıdaki VERİ bölümlerindeki her sayı bir Fig/Tab/Supplement hücresine bağlıdır. Yazar cümleleri yalnızca "YAZAR İDDİASI" bölümündedir. Enerji-ayarında sıfırlanan katsayı bulgudur, aynen yazılır.
> **Şablon:** `99_SABLONLAR/calisma-kaydi.md` okundu (VERİ-sayıları olmadan kayıt tamamlanmaz ilkesi uygulandı).

## ARAMA KAYDI (tekrarlanabilir)

- **Veritabanı:** Europe PMC REST (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`) + web tamamlayıcı tarama
- **Sorgu (Europe PMC, aynen):** `TITLE_ABS:(ultra-processed) AND TITLE_ABS:(substitution OR substitute OR replacement) AND TITLE_ABS:(obesity OR weight OR BMI)`
- **Tarih damgası:** 2026-11-04
- **Dönen sonuç (hitCount):** **25** (resultType=core, pageSize=100; sıralama Europe PMC varsayılan relevance)
- **Filtre / seçim:** UPF→MPF yönünde teorik-ikame katsayısı üreten tasarımlar öncelikli (g-formula / izokalorik-substitüsyon / kompozisyonel-substitüsyon modelleri); her kayda ikame-katsayısı (%-başına delta + CI) + enerji-ayarı durumu + tutarlılık/pozitivite varsayımının yazılıp yazılmadığı. En ayırt edici 2 birincil çalışma tam Fig-ekstraksiyonu; 1 kayıt abstract-only olduğu için **taslak** (iddia üretmez); 2 kayıt bağlam/madencilik.
- **Seçilenler:** (1) Yao vd. 2024 Obesity — POUNDS Lost izokalorik-substitüsyon (PMID 38932724, PMCID PMC11212670); (2) de Fragas Hinnig vd. 2026 eClinicalMedicine — UK Biobank kompozisyonel-substitüsyon (PMID 42433276, PMCID PMC13351747)

---

## ADAYLAR (relevans sırasıyla)

### R1. Yao vd. 2024 Obesity — izokalorik-substitüsyon, enerji-kısıtlı RCT kohortu (ÇEKİRDEK KAYIT)
- **Başlık:** Isocaloric replacement of ultraprocessed foods was associated with greater weight loss in the POUNDS Lost trial.
- **PMID:** 38932724 · **DOI:** 10.1002/oby.24044 · **Dergi:** Obesity (Silver Spring) 2024;32(7):1281–1289 (PMCID PMC11212670)
- **Tasarım:** POUNDS Lost 2-yıllık enerji-kısıtlı RCT'sinin sekonder prospektif analizi (n=356; DXA alt-örneklem n=309); maruziyet NOVA %kcal (24-saatlik hatırlatma, taban + 6. ay); NOVA3 sabit tutularak %10kcal UPF→NOVA1+2 substitüsyon modeli.
- **İkame katsayısı:** VAR (Tablo 2, Model 2 — aşağıda).
- **Enerji-ayarı:** baz modelde YOK-anlamlı değil → Model 1'de total-kcal + reçete-uyum + sigara eklenince anlamlı (detay M1'de).
- **Tutarlılık/pozitivite:** yazılmadı (metinde "consistency/positivity/g-formula" geçmiyor; parametrik lineer substitüsyon, varsayım tartışması yok).
- **Neden R1:** T292'nin aradığı enerji-bağımsız UPF bileşenine en doğrudan test; enerji-kısıtlı + diyetisyen-danışmanlıklı kohortta, enerji-uyum ayarlı fark.

### R2. de Fragas Hinnig vd. 2026 eClinicalMedicine — kompozisyonel-substitüsyon, UK Biobank prospektif kohort (ÇEKİRDEK KAYIT)
- **Başlık:** The association of plant or animal food origin and processing level with BMI and waist circumference: a prospective cohort study of the UK Biobank.
- **PMID:** 42433276 · **DOI:** 10.1016/j.eclinm.2026.104050 · **Dergi:** eClinicalMedicine 2026;97 (PMCID PMC13351747)
- **Tasarım:** UK Biobank prospektif kohort n=17.374 (40–69 yaş; 2–5 tekrarlı 24-saatlik hatırlatma, 2009–2012; takip 2012–2019, ort 5,3 yıl); bitki/hayvan × UPF/non-UPF %enerji kompozisyonu; sonlanım ≥%5 ve ≥%10 BMI/WC artışı (Cox, yaş zaman-ölçeği); 4. grup referanslı göreli-substitüsyon (Fig 2).
- **İkame katsayısı:** VAR (Tablo 3 sürekli-%10 HR'ler + Fig 2 yön — Fig 2 nokta-tahminleri figür-görseli-only, transkribe edilmedi).
- **Enerji-ayarı:** ana modelde total-kcal YOK (maruziyet %enerji — kompozisyonel, doğası gereği enerji-standardize); duyarlılık (ii) gram-% + total-kcal ayarlı → tutarlı (Supp Tablo S3); duyarlılık (i) besin-öğesi (serbest-şeker/doymuş-yağ/sodyum/lif) ayarında total-UPF→≥%10 BMI anlamlılığı KAYBOLDU (Supp Tablo S4).
- **Tutarlılık/pozitivite:** bu terimlerle yazılmadı; ancak model-bağımlılık uyarısı YAZILDI (Discussion: "substitution analysis is inherently model-dependent ... not ... directly observable substitution effect"; Methods: tahminler "modelin kuruluş biçiminden doğan göreli kompozisyon farklarıdır").
- **Neden R2:** VA-180'e ikinci cephe: bitki-kaynaklı non-UPF ↔ UPF ikamesi; enerji-standardize + besin-öğesi-ayar duyarlılığıyla enerji-bağımsızlık iddiasının sınırını çizer.

### R3. Chen vd. 2026 NMCD — CHILD kohort simüle-substitüsyon (TASLAK — abstract-only, iddia üretmez)
- **Başlık:** Substituting ultra-processed food intake with minimally processed foods is associated with lower diastolic blood pressure in children.
- **PMID:** 41629180 · **DOI:** 10.1016/j.numecd.2026.104570 · **Dergi:** Nutr Metab Cardiovasc Dis 2026;36(5):104570
- **Tasarım (abstract-düzeyi):** CHILD kohortu n=1408; 3 yaş UPF %44,3 enerji; 8 yaş KB; simüle-substitüsyon %10 UPF→MPF; BMI aracılığı ~%27.
- **Tam metne erişildi mi:** hayır (abonelik; Europe PMC `isOpenAccess:N, inPMC:N`) → yalnızca abstract → kayıt **taslak**, Fig-sayısı YAZILMADI, iddia üretmez.
- **Neden R3:** Başlık-düzeyinde T292-ikame; tam-metne erişimde Stage-3'e borç (Fig/Tab + enerji-ayarı + tutarlılık/pozitivite).

### R4. Cordova vd. 2021 Clin Nutr — EPIC çok-uluslu kohort (BAĞLAM, ikame-katsayısı yok)
- **Başlık:** Consumption of ultra-processed foods associated with weight gain and obesity in adults: A multi-national cohort study.
- **PMID:** 34455267 · **DOI:** 10.1016/j.clnu.2021.08.009
- **Not:** Substitüsyon modeli YOK; sonuç cümlesi ikameyi öneriyor (Discussion) ama katsayı üretmiyor → VA-180'e katsayı taşımaz; yalnızca R1–R2'nin kohort-arka-planı + kaynak madenciliği.

### R5. Habibi vd. 2022 Nutrients — besin-öğesi simülasyonu (BAĞLAM, ağırlık sonlanımı yok)
- **Başlık:** Modelling the Impact of Reducing Ultra-Processed Foods Based on the NOVA Classification in Australian Women of Reproductive Age.
- **PMID:** 35406131 · **DOI:** 10.3390/nu14071518 (PMCID PMC9003044)
- **Not:** UPF-%50 azaltma → enerji −%22 simülasyonu; ağırlık/adipozite sonlanımı YOK → VA-180'e katsayı taşımaz; diyet-kompozisyon mekaniği için bağlam.

### Hariç (kural gereği, kayıt açılmadı)
- Houshialsadat vd. 2026 JAHA (PMID 42960735): soya-UPF ikame RCT **protokolü** (rationale/design) — sonuç Fig/Tab yok.
- Arriati vd. 2026 Lancet Reg Health Am (PMID 42763481): GBD hastalık-yükü sistematik analizi — ikame modeli yok.
- Ayakkabı/protez kayıtları (PMID 27265055, 12791151, 12828375, 15621230, 15348255, 11505423, 21575556): TITLE_ABS "replacement" eşleşmesi (eklem-protezi) — S01-dışı; TITLE_ABS tuzağı olarak not edildi.
- Peng vd. 2025 (PMID 40362782, psoriazis), Marsola vd. 2026 (PMID 41920191, besin-talebi niyeti), Erlich vd. 2026 STEM (PMID 41978089, SSB→süt protokolü), Berden vd. 2025 (PMID 40931427, çevresel etki), Kliemann vd. 2023 (PMID 36889863, kanser), Amat-Camposo vd. 2024 (PMID 37929855), He vd. 2023 (PMID 37674441, KOAH), Mohr vd. 2020 (PMID 32824408, termik-yanıt crossover), Venn vd. 2017 (PMID 27652992): ikame-katsayısı + obezite-sonlanımı birlikte yok.

---

## FİGÜR-SEVİYESİ MİNİ-EKSTRAKSİYON (yalnız top 2; abstract değil, tam-metin)

### M1. R1 — Yao vd. 2024 (PMID 38932724, PMCID PMC11212670) — Tablo 1 + Tablo 2 + Fig 1 + Methods

#### KÜNYE
- **Başlık:** Isocaloric replacement of ultraprocessed foods was associated with greater weight loss in the POUNDS Lost trial.
- **Yazarlar / yıl / dergi:** Yao Q, de Araujo CD, Juul F, Champagne CM, Bray GA, Sacks FM, Vadiveloo MK / 2024 / Obesity (Silver Spring), 32(7):1281–1289
- **DOI / PMID:** 10.1002/oby.24044 / PMID 38932724 (PMCID PMC11212670)
- **Tam metne erişildi mi:** evet (PMC açık erişim yazar-kopyası)
- **Supplement okundu mu:** evet (Supplemental Table 1 — DXA-tam vs DXA-eksik alt-grup karşılaştırması; metin-içi atıfla birlikte)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T292-L1

#### SINIFLANDIRMA
- **D kodu:** D3z (insan, gözlemsel, öz-bildirim maruziyeti — 24-saatlik hatırlatma NOVA %kcal; maruziyet kontrastı randomize DEĞİL; ebeveyn deneme RCT ama ikame-tahmini kohort-içi gözlemsel) · **Not:** sonlanımlar objektif ölçüldü (tartı + DXA), bu D3z'yi güçlendirir ama D1 yapmaz.
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gözlenen diyet kompozisyonu (%kcal NOVA payları; bazal NOVA4 %53,3 → 6. ay %47,5); insanda ölçülen aralık = serbest-yaşam/deneme-içi gerçek UPF payı; oran ≈ 1 kat.
- **İlgili katman(lar):** L1 (ağırlık/adipozite sonlanımı)
- **İlgili hipotez kartı/kartları:** H01 (VA-180 killer-question: enerji-bağımsız UPF bileşeni var mı)
- **Rakip model bağlantısı:** M-UPF + M-EBM (enerji-aracılı yol) + M-CIM (insülin-yanıt yolu, Fig 2 mekanizma-şeması)

#### TASARIM
- **Model sistemi:** insan; fazla-kilolu/obez yetişkin (BMI 25–40 kayıt kriteri); ort yaş Tablo 1'e göre 52,3 (SD 8,8) — Results-metni 53,2 yazıyor [sic — tutarsızlık aşağıda]; %54,8 kadın; %84,6 beyaz; %58,2 hiç-sigara-içmemiş
- **n:** toplam 356 ; DXA alt-örneklem 309 (vücut-yağ/gövde-yağ yalnızca n=309) ; **biyolojik replikat** 356 / teknik replikat —
- **Süre:** 6 ay (taban → 6. ay değişimi); 750-kcal-açıklı reçete + diyetisyen danışmanlığı altında
- **Maruziyet / müdahale:** reçete DEĞİL — gözlenen NOVA1+2 %kcal payı (müdahale kolu değil, kompozisyon kontrastı); NOVA3 %kcal sabit tutularak %10kcal UPF→NOVA1+2 teorik ikamesi
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi kontrast (ikame modelinde NOVA3 sabit; 4 diyet kolu kovaryat olarak ayarlı)
- **Randomizasyon:** maruziyet için yok (ebeveyn deneme randomize, ikame-değişkeni gözlemsel) · **Körleme:** uygulanamaz (ikame modellemesi)
- **Birincil sonlanım (önceden belirlenmiş):** 6. ay ağırlık + %vücut-yağı + gövde-yağı + bel-çevresi değişimi (sekonder analiz; kayıt no NCT00072995 ebeveyn denemeye ait)
- **Ölçüm yöntemi:** ağırlık kalibre-hastane-tartısı (2 gün ortalaması); vücut kompozisyonu DXA (Hologic QDR 4500A, açlık-sonrası); bel-çevresi inelastik mezura (iliak-kret +4 cm); diyet 5-gün kayıt (taban) + 3 ardışık-olmayan 24-saatlik hatırlatma (6. ay)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — ebeveyn NCT00072995; sekonder-analiz ön-kayıtı raporlanmadı; sonlanım-kayması değerlendirilemedi)

#### VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Taban NOVA1+2 payı (%kcal) | 30,1 ± 14,5 | 6. ay: 37,4 ± 15,5 | Δ +7,3 ± 18,7 | — | p<0,0001 (metin) | Tablo 1 |
| Taban NOVA4 payı (%kcal) | 53,3 ± 16,8 | 6. ay: 47,5 ± 14,2 | Δ −5,8 ± 20,0 | — | p<0,0001 (metin) | Tablo 1 |
| Taban NOVA3 payı (%kcal) | 16,7 ± 11,3 | 6. ay: 15,1 ± 10,9 | Δ −1,6 ± 14,8 | — | p=0,05 (metin) | Tablo 1 |
| 6-ay ağırlık değişimi (kohort ort) | taban 94,2 ± 16,0 kg → 87,1 ± 16,0 kg | — | Δ −7,0 ± 5,7 kg | — | — | Tablo 1 |
| 6-ay bel-çevresi değişimi (kohort ort) | taban 104,8 ± 13,2 → 97,5 ± 13,2 cm | — | Δ −7,3 ± 6,3 cm | — | — | Tablo 1 |
| 6-ay %vücut-yağı değişimi (n=309) | taban 36,9 ± 6,9 → 34,0 ± 7,7 | — | Δ −3,0 ± 2,8 | — | — | Tablo 1 |
| 6-ay gövde-yağı değişimi (n=309) | — | — | Δ −3,8 ± 3,8 | — | — | Tablo 1 |
| İkame: ağırlık, %10kcal (baz model) | — | β −0,36 kg | — | — | %95 CI [−0,79, 0,07]; p=0,10 (n.s.) | Tablo 2 + Results |
| İkame: ağırlık, %10kcal (Model 1) | — | β −0,52 kg | — | — | %95 CI [−0,96, −0,09]; p=0,02 | Tablo 2 + Results |
| İkame: ağırlık, %10kcal (Model 2) | — | β −0,51 kg | — | — | %95 CI [−0,93, −0,09]; p=0,02 | Tablo 2 + Results |
| İkame: %vücut-yağı, %10kcal (Model 2) | — | β −2,76 | — | — | %95 CI [−5,10, −0,43]; p=0,02 (baz: −1,77 [−4,13, 0,58] p=0,14) | Tablo 2 + Results |
| İkame: gövde-yağı %, %10kcal (Model 2) | — | β −3,85 | — | — | %95 CI [−7,01, −0,70]; p=0,02 (baz: −2,55 [−5,72, 0,61] p=0,11) | Tablo 2 + Results |
| İkame: bel-çevresi, %10kcal (Model 2) | — | β −0,46 cm | — | — | %95 CI [−0,95, 0,03]; p=0,07 (n.s.; Model 1: −0,47 [−0,97, 0,02] p=0,06) | Tablo 2 + Results |
| Tertil: ağırlık Δ, T3 vs T1 | T1 (NOVA1+2 %20,7): −5,32 kg | T3 (NOVA1+2 %54,7): −8,33 kg | −3,01 kg (T3−T1) | — | p<0,001 | Fig 1A + Results |
| Tertil: %vücut-yağı Δ, T3 vs T1 | T1: −2,11 | T3: −3,83 | — | — | p=0,052 (n.s.) | Fig 1B + Results |
| Tertil: gövde-yağı Δ, T3 vs T1 | T1: −2,81 | T3: −4,76 | — | — | p=0,101 (n.s.) | Fig 1C + Results |
| Tertil: bel-çevresi Δ, T3 vs T1 | T1: −5,39 cm | T3: −8,88 cm | — | — | p=0,060 (n.s.) | Fig 1D + Results |

- **Dağılım ölçüsü:** Tablo 1 ort ± SD; Tablo 2 β + %95 CI; SEM→SD çevrimi gerekmedi.
- **Baz değer (baseline) ve mutlak ölçek:** (K8) tüm baz + 6. ay mutlak değerleri tabloda; yalnızca-% değişim kullanılmadı.
- **Doz–yanıt (K4):** tek ikame-düzeyi (%10kcal) + tertil-karşılaştırması (T1 %20,7 / T2 %36,9 / T3 %54,7); monotonik-eğim testi raporlanmadı — kısmi.
- **Zaman seyri:** taban→6. ay; ara-nokta yok.
- **Etki büyüklüğü (standardize):** raporlanmadı; ham β + CI kaydedildi. (Yazarın "marjinal/küçük" nitelemesi iddia sayıldı, veri sayılmadı.)
- **Dropout / kayıp veri:** DXA-eksik n=47; eksik-grup daha AZ kilo/bel kaybetti (Supplemental Table 1 + Results) → etki-büyüklüğünde yukarı-yanlı tahmin riski; ITT/per-protocol ifadesi yok.
- **Enerji-ayarı durumu (T292-özel):** baz model (yaş/ırk/cinsiyet/diyet-kolu + 6. ay NOVA3-kcal sabit) → TÜM sonlanımlar n.s.; Model 1 (+ total-kcal + reçete-açık-uyumu + sigara) → ağırlık/vücut-yağı/gövde-yağı anlamlı; Model 2 (+ taban-ağırlık) → yön/büyüklük esasen değişmedi. Yani katsayı **enerji-ayarlıdır** ve anlamlılığı enerji-uyum kontrolüne BAĞIMLIDIR (enerji-ayarında sıfırlanma yok; tersine enerji-ayarsız modelde null).
- **Tutarlılık/pozitivite varsayımı yazılmış mı:** HAYIR (metinde geçmiyor; varsayım tartışması yok).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 ayarlı-ortalamalar ± SE barlı (sayısal hücreler Results-metninde verildi, yukarıda); Fig 2 mekanizma-şeması (veri değil, hipotez-şeması).

#### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Enerji-kısıtlı + danışmanlıklı kohortta, total-enerji ve reçete-uyumu sabitken %10kcal UPF→NOVA1+2 ikamesi 6. ayda −0,51 kg ağırlık, −2,76 %vücut-yağı, −3,85 gövde-yağı farkıyla ilişkili (Tablo 2 Model 2); tertil ucu T3−T1 −3,01 kg (Fig 1A, p<0,001).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** randomize-maruziyet YOK → nedensel ikame-etkisi kurulamaz; bel-çevresi ikame-katsayısı null (p=0,07); DXA-eksiklerin daha az kaybetmesi etkiyi şişiriyor olabilir; baz-model null'luğu katsayının kovaryat-seçimine duyarlı olduğunu gösterir (kırılganlık).
- **Nedensellik etiketi (K6):** KATKILI · **Gerekçe:** enerji-kısıtlı RCT kohortunda enerji-uyum ayarlı diferansiyel kayıp ölçüldü; ancak maruziyet randomize değil ve baz-model null → YETERLİ/GEREKLİ kurulamaz.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — EVET, ayrıştırıcı veri YOK: kilo-vermede başarılı olanların daha az-UPF raporlaması/seçmesi dışlanmadı (raporlama-yanlılığı + öz-seçim açık).
- **İnsana çeviri mesafesi:** doz gerçekçi (E1); bağlam enerji-kısıtlı deneme + danışmanlık (serbest-yaşama genelleme sınırlı; yazarlar da homojen-popülasyon uyarısı verdi).

#### YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** izokalorik-substitüsyonun enerji-kısıtlaması altında daha büyük kayıpla ilişkili olduğu; bunun UPF'nin enerji-alımından BAĞIMSIZ niteliklerine (mikrobiyom/matris kayması, glisemik-yanıt/insülin) işaret ettiği; etkinin "marjinal ama mekanistik olarak önemli" olduğu.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** enerji-bağımsızlık çıkarımı, total-kcal + uyum ayarına dayanır (tasarım-gücü), ancak maruziyet-randomizasyonu ve baz-model null'luğu + DXA-seçim-yanlılığı bu köprüyü zayıflatır; yazarlar "marginal" kaydını düştü.

#### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** maruziyet öz-bildirim (24-saatlik hatırlatma, ölçüm-hatası; yazarlar "diferansiyel değil" varsaydı); NOVA sınıflaması karışık-yemek ayrıştırmasına dayanır; tek-ülke homojen popülasyon (%85 beyaz, eğitimli).
- **İstatistik sorunları:** baz-modelde TÜM katsayılar n.s. → anlamlılık kovaryat-eklemesine bağımlı (kırılganlık); Tablo 1 yaş ortalaması (52,3±8,8) Results-metniyle (53,2) tutarsız [sic]; Tablo 2 baz-model bel-çevresi satırında basılı CI [−0,08, 0,17] nokta-tahmini (−0,32) kapsamıyor [sic — baskı/derleme hatası; metin-değerleri esas alındı].
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** ebeveyn POUNDS Lost: NHLBI HL073286 + GCRC RR-02635; mevcut analiz fon almadı beyanı; çıkar-çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıt tarihinde taranmadı — "aranmadı".

#### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** H01/VA-180 enerji-bağımsız bileşen kolu (enerji-ayarlı katsayı ≠ 0) — iddia-defteri satır no işlenmedi (bu tur yalnızca kayıt üretti).
- **Bu çalışmanın zayıflattığı iddia(lar):** "ikame-etkisi enerji-ayarından bağımsız olarak sağlamdır" iddiası — baz-model null'luğu + DXA-seçim-yanlılığı bu iddiayı zayıflatır.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** Hall vd. 2019 Cell Metab (ad-lib UPF→+500 kcal/gün, +0,9 kg/2-hafta — nedensel-enerji kanalı); ELSA-Brasil (%15 UPF→≥1,68 kg/yıl risk +%27); NutriNet-Santé (%10 UPF→BMI +0,21).
- **Açtığı veri açığı:** randomize UPF→MPF ikame denemesi (maruziyet-randomizasyonlu, enerji-eşlenmiş) — VA-180'in tanımlayıcı-tasarım borcu.

---

### M2. R2 — de Fragas Hinnig vd. 2026 (PMID 42433276, PMCID PMC13351747) — Tablo 2 + Tablo 3 + Fig 2 + Methods

#### KÜNYE
- **Başlık:** The association of plant or animal food origin and processing level with BMI and waist circumference: a prospective cohort study of the UK Biobank.
- **Yazarlar / yıl / dergi:** de Fragas Hinnig P, Forjaz Grassi AG, Chang K, Vamos EP, Levy RB, Rauber F / 2026 / eClinicalMedicine, 97
- **DOI / PMID:** 10.1016/j.eclinm.2026.104050 / PMID 42433276 (PMCID PMC13351747)
- **Tam metne erişildi mi:** evet (PMC açık erişim)
- **Supplement okundu mu:** kısmen (metin-içi Supp Tablo S3/S4/S5/S6/S7 atıflarıyla birlikte; S-tablo hücre-değerleri figür-görseli/transkript-dışı kaldığı için bu kayda sayı TAŞINMADI — yalnızca yön kaydı)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / T292-L1

#### SINIFLANDIRMA
- **D kodu:** D3z (insan, prospektif kohort, öz-bildirim maruziyeti — 2–5 tekrarlı web-24-saatlik hatırlatma; sonlanım ölçülmüş BMI/WC)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = gözlenen diyet kompozisyonu (%enerji payları; bitki-non-UPF ort %30,1±11,4); insanda ölçülmüş aralık; oran ≈ 1 kat.
- **İlgili katman(lar):** L1 (BMI/WC artışı)
- **İlgili hipotez kartı/kartları:** H01 (VA-180 killer-question)
- **Rakip model bağlantısı:** M-UPF + M-EBM (enerji-aracılı yol)

#### TASARIM
- **Model sistemi:** insan; UK Biobank 40–69 yaş; n=17.374; %52,3 kadın; taban-yaş ort 56,1 (SD 7,4)
- **n:** toplam 17.374 ; ≥%5 BMI-artışı vakaları 2.477 (/14.897 vaka-dışı); ≥%10 BMI 737 (/16.637); ≥%5 WC 4.567 (/12.807); ≥%10 WC 1.908 (/15.466) ; **biyolojik replikat** 17.374 / teknik replikat —
- **Süre:** ort 5,3 yıl takip (diyet 2009–2012; sonlanım 2012–2019); sonlanım ilk-gözlenen-artışa göre (zamanlama heterojenliği — yazar-uyarısı)
- **Maruziyet / müdahale:** %enerji kompozisyonu (bitki-non-UPF / bitki-UPF / hayvan-non-UPF / hayvan-UPF); substitüsyon: 3 grup modele + 4. grup referans → %10-puan ikame HR'si (Fig 2)
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** kohort-içi kompozisyon kontrastı (referans = bitki-non-UPF)
- **Randomizasyon:** yok (gözlemsel) · **Körleme:** uygulanamaz
- **Birincil sonlanım (önceden belirlenmiş):** tabandan ≥%5 ve ≥%10 BMI/WC artışı (ayrı sonlanımlar)
- **Ölçüm yöntemi:** diyet web-24-saatlik hatırlatma (≥2 gün); BMI/WC değerlendirme-merkezi ölçümü; Cox (yaş zaman-ölçeği)
- **Kayıt (registry) no ve protokol uyumu:** (K9 — kohort protokolü; post-hoc duyarlılık (v–vi: BMI≥40 ve diyabet-dışlama) hakem-sürecinde eklendi — kayıtlandı)

#### VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Kohort kompozisyonu: bitki-non-UPF (%enerji) | ort 30,1 ± 11,4 (Q1 %16,2 → Q4 %46,0) | — | — | — | — | Tablo 2 + Tablo 1 |
| Kohort kompozisyonu: hayvan-non-UPF (%enerji) | ort 21,2 ± 8,4 | — | — | — | — | Tablo 2 |
| ≥%5 BMI-artışı, bitki-non-UPF sürekli-%10 HR | Q1 ref 1 → Q4 0,69 (0,62–0,78) | sürekli HR 0,89 | — | −%11 risk | %95 CI 0,85–0,92; p-trend<0,001 | Tablo 3 |
| ≥%5 BMI-artışı, bitki-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,34 (1,20–1,50) | sürekli HR 1,10 | — | +%10 risk | %95 CI 1,06–1,13; p-trend<0,001 | Tablo 3 |
| ≥%5 BMI-artışı, total-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,37 (1,23–1,54) | sürekli HR 1,10 | — | +%10 risk | %95 CI 1,07–1,13; p-trend<0,001 | Tablo 3 |
| ≥%10 BMI-artışı, bitki-non-UPF sürekli-%10 HR | Q1 ref 1 → Q4 0,63 (0,51–0,77) | sürekli HR 0,85 | — | −%15 risk | %95 CI 0,80–0,91; p-trend<0,001 | Tablo 3 |
| ≥%10 BMI-artışı, bitki-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,44 (1,17–1,77) | sürekli HR 1,13 | — | +%13 risk | %95 CI 1,07–1,19; p-trend<0,001 | Tablo 3 |
| ≥%10 BMI-artışı, total-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,53 (1,24–1,88) | sürekli HR 1,13 | — | +%13 risk | %95 CI 1,07–1,20; p-trend<0,001 | Tablo 3 |
| ≥%5 WC-artışı, bitki-non-UPF sürekli-%10 HR | Q1 ref 1 → Q4 0,74 (0,68–0,81) | sürekli HR 0,90 | — | −%10 risk | %95 CI 0,88–0,93; p-trend<0,001 | Tablo 3 |
| ≥%5 WC-artışı, bitki-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,37 (1,25–1,49) | sürekli HR 1,09 | — | +%9 risk | %95 CI 1,06–1,11; p-trend<0,001 | Tablo 3 |
| ≥%5 WC-artışı, total-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,36 (1,25–1,49) | sürekli HR 1,09 | — | +%9 risk | %95 CI 1,06–1,11; p-trend<0,001 | Tablo 3 |
| ≥%10 WC-artışı, bitki-non-UPF sürekli-%10 HR | Q1 ref 1 → Q4 0,62 (0,54–0,72) | sürekli HR 0,85 | — | −%15 risk | %95 CI 0,82–0,89; p-trend<0,001 | Tablo 3 |
| ≥%10 WC-artışı, bitki-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,54 (1,34–1,75) | sürekli HR 1,13 | — | +%13 risk | %95 CI 1,09–1,17; p-trend<0,001 | Tablo 3 |
| ≥%10 WC-artışı, total-UPF sürekli-%10 HR | Q1 ref 1 → Q4 1,48 (1,30–1,70) | sürekli HR 1,13 | — | +%13 risk | %95 CI 1,09–1,17; p-trend<0,001 | Tablo 3 |
| Substitüsyon Fig 2 (%10-puan bitki-non-UPF ↔ 3 grup) | — | yön: 4 sonlanımda da risk-azalışı | — | — | nokta-HR'ler figür-görseli-only (transkribe edilmedi) | Fig 2 + Results-metni |

- **Dağılım ölçüsü:** Tablo 2 ort ± SD; Tablo 3 HR + %95 CI; SEM→SD çevrimi gerekmedi.
- **Baz değer (baseline) ve mutlak ölçek:** (K8) vaka/vaka-dışı n'leri + Q-kesimleri (%16,3–%45,2 bitki-non-UPF) tabloda; eşik-tabanlı (≥%5/≥%10) tanımın taban-bağımlı heterojenliği yazar-uyarılı.
- **Doz–yanıt (K4):** 4 çeyrek + sürekli-%10; p-trend tüm satırlarda <0,001 (total-bitki hariç: ≥%5 BMI p=0,916; ≥%10 BMI p=0,635) — monotonik, total-bitki NULL.
- **Zaman seyri:** ilk-gözlenen-artış; kesin zamanlama bilinmiyor (yazar-sınırlaması).
- **Etki büyüklüğü (standardize):** raporlanmadı; HR + CI kaydedildi.
- **Dropout / kayıp veri:** tekrarlı-ölçüm tutarlılığı sınırlı; vücut-yağı-doğrudan-ölçümü analize alınmadı (yazar-sınırlaması).
- **Enerji-ayarı durumu (T292-özel):** ana model total-kcal AYARSIZ (maruziyet %enerji — kompozisyonel); Tablo 3 dipnot-kovaryatlar: yaş-zaman-ölçeği + cinsiyet/etnisite/taban-BMI-WC/fiziksel-aktivite/sigara/yoksunluk/bölge. Duyarlılık (ii) gram-% + total-kcal → ana-bulguyla tutarlı (Supp Tablo S3, yön-kaydı). Duyarlılık (i) +serbest-şeker/doymuş-yağ/sodyum/lif → benzer, ANCAK total-UPF→≥%10 BMI anlamlılığını KAYBETTİ (Supp Tablo S4) — enerji-ayarında sıfırlanan katsayı budur (bulgu olarak yazıldı; hücre-değeri supp-görselde kaldığı için sayı taşınmadı).
- **Tutarlılık/pozitivite varsayımı yazılmış mı:** bu terimlerle HAYIR; ancak model-bağımlılık uyarısı EVET (Discussion + Methods — yukarıda R2'de aynen).
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 2 substitüsyon nokta-HR + CI-barları (görsel-only; sayı transkribe edilmedi — kural gereği tahmin yazılmadı).

#### VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** %10-enerji bitki-non-UPF artışı ≥%5 BMI-artış HR 0,89 (0,85–0,92), ≥%10 BMI HR 0,85 (0,80–0,91); ayna-görüntü bitki-UPF HR 1,10/1,13; Q4-uçları daha keskin (Tablo 3). Substitüsyon-yönü (Fig 2) 4 sonlanımda da koruma-yönlü.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Fig 2'den nokta-HR okunamaz (görsel-only) → "ikame-etkisi = X" sayısı bu kayıttan kurulamaz; besin-öğesi-ayarında total-UPF→≥%10 BMI null'laşması, etkinin besin-kompozisyonundan ayrıştırılamadığını gösterir (VA-180'e doğrudan darbe).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** gözlemsel kohort; maruziyet-randomizasyonu yok; etki-büyüklüğü HR-düzeyinde ve besin-öğesi-ayarına duyarlı.
- **Ters nedensellik kontrolü (K7):** uygulanabilir — KISMEN: düşük-kalorili-diyet beyan edenler dışlandı (%2,8, Supp Tablo S5 tutarlı); ancak taban-BMI/WC ayarına rağmen öz-seçim/rezidüel-karıştırma dışlanmadı.
- **İnsana çeviri mesafesi:** doz gerçekçi (E1); popülasyon UK-orta-yaş (genelleme uyarılı); içecek-alkol sınıflaması duyarlılıkla temizlendi (Supp Tablo S6 tutarlı).

#### YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** bitki-kaynaklı non-UPF'nin koruyucu, bitki-UPF'nin risk-artırıcı olduğu; herhangi-UPF→bitki-non-UPF ikamesinin riski tutarlı düşürdüğü; kılavuzların "bitkisel" değil "minimal-işlenmiş-bitkisel" vurgulaması gerektiği.
- **Veriyle uyumlu mu:** kısmen · **Fark nerede:** Fig 2 sayısal-HR'siz yön-iddiası + besin-öğesi-ayarında total-UPF null'laşması, "işleme-düzeyi" çıkarımını zayıflatır (besin-kompozisyonu alternatifi açık).

#### ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** maruziyet öz-bildirim (web-24-saatlik); sonlanım ilk-gözlenen-artış (zamanlama bilinmiyor); doğrudan-vücut-yağı yok; bira/şarap bitki-non-UPF'te (%6 enerji — duyarlılıkla temizlendi).
- **İstatistik sorunları:** eşik-tabanlı sonlanım (≥%5/≥%10) taban-bağımlı heterojenlik; substitüsyon parametrik-kompozisyonel (yazar-uyarılı); post-hoc dışlamalar (v–vi) hakem-sürecinde eklendi.
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** çıkar-çatışması yok beyanı.
- **Tekrarlanabilirlik (K10):** bağımsız tekrar bu kayıt tarihinde taranmadı — "aranmadı".

#### BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** H01/VA-180 kompozisyon-kolu (bitki-non-UPF ↔ UPF ayrışması) — iddia-defteri satır no işlenmedi.
- **Bu çalışmanın zayıflattığı iddia(lar):** "UPF-etkisi besin-kompozisyonundan bağımsızdır" iddiası — Supp Tablo S4 null'laşması bu iddiayı zayıflatır.
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** yazar-atıflı önceki UK-Biobank köken/işleme çalışmaları (ref 13, 15) + substitüsyon-parametrizasyon öncülleri (ref 15, 36).
- **Açtığı veri açığı:** enerji + besin-öğesi-çift-ayarlı, ön-kayıtlı substitüsyon katsayısı (nokta-HR + CI, Fig/Tab-hücreli) — VA-180'in tanım-borcu.

---

## VA-180 SENTEZİ (T292 killer-question: enerji-bağımsız UPF bileşenini tanımlayan tasarım var mı?)

| Soru | Yao 2024 (R1) | UKB 2026 (R2) |
|---|---|---|
| İkame-katsayısı (%-başına + CI) | %10kcal → −0,51 kg [−0,93,−0,09]; −2,76 [−5,10,−0,43]; −3,85 [−7,01,−0,70]; WC −0,46 [−0,95,0,03] n.s. (Tablo 2 Model 2) | %10-enerji bitki-non-UPF → HR 0,89/0,85 (BMI ≥%5/≥%10); 0,90/0,85 (WC) — Tablo 3; Fig 2 yön-korumalı (sayısız) |
| Enerji-ayarı durumu | Baz-model NULL → total-kcal+uyum-ayarlı ANLAMLI (katsayı enerji-ayarına bağımlı, sıfırlanma yok) | Ana-model %enerji (doğası-ayarlı); total-kcal-duyarlılık tutarlı; besin-öğesi-duyarlılıkta total-UPF→≥%10 BMI NULL (sıfırlanma VAR — bulgu) |
| Tutarlılık/pozitivite yazılmış mı | HAYIR | Terim-olarak HAYIR; model-bağımlılık uyarısı EVET |
| K6 / K7 | KATKILI / ters-nedensellik açık | KORELE / kısmi (düşük-kalorili-dışlama) |

- **VA-180 yanıtı (bu L1 dalgasından):** enerji-bağımsız UPF bileşenini TANIMLAYAN tasarım YOK. R1 enerji-ayarlı katsayı üretir ama maruziyet-randomizasyonsuz + baz-model-null + DXA-seçim-yanlı → tanımlayıcı-değil (T285-ayar-dayanıklılığı ve T288-temporallik sorularından ayrı tutuldu). R2'nin besin-öğesi-duyarlılık-null'u, bileşenin işlemeye-özgü değil besin-kompozisyonu-aracılı olabileceğini gösterir. R3 (Chen) tam-metinde doğrulanırsa üçüncü cephe olur (Stage-3 borcu).
