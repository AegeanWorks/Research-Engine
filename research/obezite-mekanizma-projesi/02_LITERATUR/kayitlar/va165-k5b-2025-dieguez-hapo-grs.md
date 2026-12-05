# ÇALIŞMA KAYDI ŞABLONU

> Kopya → `02_LITERATUR/kayitlar/yil-ilkyazar-anahtarkelime.md` olarak kaydet.
> **Kural K1:** Aşağıdaki "VERİ" bölümü sayılarla doldurulmadan kayıt tamamlanmış sayılmaz.
> Yazarın cümleleri yalnızca "YAZAR İDDİASI" bölümüne girer.

> Sorgu damgası: 2026-11-04 · Europe PMC REST + web: TITLE_ABS:("maternal obesity" OR GDM) AND TITLE_ABS:(offspring) AND TITLE_ABS:(genetic OR confounding OR "paternal") → 312 hit. Bu kayıt sorgu-kümesinden seçildi (sayfa-1, hit #61); PMID/DOI Europe PMC core-kayıt ile doğrulandı (PMID 40388117 / PMCID PMC12281978). K5b adversarial havuz kaydı.

---

## KÜNYE
- **Başlık:** In Utero Exposure to Maternal Hyperglycemia and Offspring Type 2 Diabetes Genetic Risk Score Are Independently Associated With Risk of Impaired Glucose Tolerance in Youth
- **Yazarlar / yıl / dergi:** Dieguez AC, Kuang A, Josefson JL, Scholtens DM, Lowe WL Jr, Hayes MG, Hivert MF / 2025 / Diabetes Care 48(8):1356–1360
- **DOI / PMID:** 10.2337/dc24-2891 / PMID 40388117 (PMCID PMC12281978; Europe PMC ile doğrulandı 2026-11-04, isOpenAccess=Y)
- **Tam metne erişildi mi:** evet (PMC12281978 fullTextXML; Abstract + Table 1–2 + Fig 1 + metin okundu — sayı alıntısı abstract'tan değil)
- **Supplement okundu mu:** evet sayılır (Supplementary Table 1 SNP-listesi + Table 3 etkileşim-testleri metin-içi atıflarıyla)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va165-k5b (counter-evidence subagent)

## SINIFLANDIRMA
- **D kodu:** (öneri) D4 — prospektif HAPO-FUS kohortu + ölçülmüş-gebelik-glisemisi + 1.150-SNP T2D poligenik-skor (PGS) ayrışımı (additif + etkileşim-testli) · Nihai kod ana oturum kararı
- **E kodu:** (öneri) E1 · **Gerekçe:** kullanılan doz = maternal sum-glukoz z-skoru (sürekli) + T2D-GRS z-skoru per-1-SD ; insanda ölçülen aralık = aynı (HAPO OGTT + TOPMed-impute GRS dağılımı) ; oran = ~1 kat (gözlemsel-genetik)
- **İlgili katman(lar):** L1 (fenotip: 10–14y OGTT glukoz + IGT/T2D + Matsuda/insülinogenik/dispozisyon) + L9 (gelişimsel pencere: ~28 hf OGTT → 10–14y)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: GDM/hiperglisemi intrauterin-programlama → yavru disgilisemisi) + M-OBS (yöntem: iletilen-T2D-duyarlılığı ile karıştırma-büyüklük kıyası)

## TASARIM
- **Model sistemi:** insan popülasyonu; HAPO Follow-Up Study (HAPO-FUS) prospektif çok-merkezli kohort; %51 erkek (metin-aralığı); 10–14y OGTT'ye çağrılan çocuklar
- **n:** toplam 3.444 genotipli çocuk (ortalama-yaş 11.4y); IGT 214 (%6.2) + T2D 7 (%0.20); GDM-maruz alt-grup 504 (347 alt-%75 + 157 üst-%75); **biyolojik replikat** yok (gözlemsel) / teknik replikat yok
- **Süre:** maruziyet ~28 hf gebelik OGTT (açlık/1s/2s glukoz z-toplamı + GDM ikili) → sonlanım 10–14y OGTT
- **Maruziyet / müdahale:** maternal sum-glukoz z-skoru (sürekli) + GDM (IADPSG); çocuk T2D-GRS (1.289 GWAS-SNP'ten 1.150'si mevcut, β-ağırlıklı additif, z-standardize; ≥75 persentil = yüksek-genetik-risk); müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** GDM-yok + alt-3-çeyrek GRS referans (Fig 1 dört-hücre); Model 1 vs Model 2 (maternal-BMI/yaş/parite ayarlaması) sönüm-merdiveni; diyet kontrolü yok
- **Randomizasyon:** yok · **Körleme:** katılımcı yok / uygulayıcı yok / analiz yok (DNA Gentra Puregene + TOPMed-Minimac4 impute; otoantikorla T1D dışlanmış)
- **Birincil sonlanım (önceden belirlenmiş):** çocuk IGT+T2D (ikili: 2s 140–199 IGT; açlık ≥126 ve/veya 2s ≥200 T2D) + sürekli OGTT glukozları (açlık/30dk/1s/2s/sum-z) + Matsuda/insülinogenik/dispozisyon
- **Ölçüm yöntemi:** gebelik + çocuk OGTT glukoz/C-peptid (açlık-sonrası); Matsuda (insülin-duyarlılığı) + insülinogenik (sekresyon) + dispozisyon (çarpım, log); lojistik/lineer regresyon (OR/β)
- **Kayıt (registry) no ve protokol uyumu:** gözlemsel kohort; K9 ön-kayıt yok; Model 1 (3 genetik-PC + merkez + yaş + cinsiyet) → Model 2 (Model 1 + maternal-BMI + maternal-yaş + parite); etkileşim-testli (Supplementary Table 3)

### Tasarım kontrol listesi
Hayvan çalışması değil; hücre çalışması değil. (İnsan prospektif kohort + PGS ayrışımı — §3.3/§3.4 uygulanmaz.)

## VERİ  ⟵ *sayılar buraya; yorum yok*

**Kademe tanımı (bu kayıt):** Kademe-1 = Model 1 (PC+merkez+yaş+cinsiyet); Kademe-2 = Model 2 (+ maternal-BMI/yaş/parite); Kademe-3 = dikotom-ayrışım (GDM × ≥75 persentil GRS, Fig 1) + sürekli-etkileşim testi (Supp Table 3).

| Sonlanım | Kontrol (ort ± dağılım) | Müdahale (ort ± dağılım) | Mutlak fark | % fark | CI / p | Kaynak (Fig/Tab) |
|---|---|---|---|---|---|---|
| Baz: çocuk glukozu (ort±SD) | açlık 90.5±6.9 mg/dL; 30dk 141.8±23.2; 1s 124.8±30.1; 2s 108.8±20.0 | Matsuda 32.3±13.4; sum-z 0.3±2.7; IGT %6.2 (214) | — | — | — | Table 1 + metin |
| **IGT+T2D: maternal glisemi (per-z, kademe-1/2)** | — | **Model 1 OR 1.11; Model 2 OR 1.12** | — | — | **1.05–1.17, p=4.27×10⁻⁴ / 1.05–1.19, p=4.04×10⁻⁴** | **Table 2** |
| **IGT+T2D: çocuk T2D-GRS (per-z, kademe-1/2)** | — | **Model 1 OR 1.36; Model 2 OR 1.35** | **GRS etkisi maternalin ~3 katı (log-OR 0.31 vs 0.10)** | — | **1.13–1.63, p=9.56×10⁻⁴ / 1.13–1.63, p=1.07×10⁻³** | **Table 2** |
| Açlık-glukoz β (mg/dL per-z) | maternal 0.25 / 0.26 | GRS 0.27 / 0.27 | GRS≈maternal | — | maternal p=8.08×10⁻⁸; GRS p=0.044 | Table 2 |
| 30-dk glukoz β | maternal 1.08 / 1.12 | GRS 2.00 / 2.00 | GRS 1.85× | — | maternal p=1.30×10⁻¹⁰; GRS p=4.73×10⁻⁵ | Table 2 |
| 1-s glukoz β | maternal 1.25 / 1.28 | GRS 3.50 / 3.51 | GRS 2.8× | — | maternal p=4.67×10⁻⁸; GRS p=1.35×10⁻⁷ | Table 2 |
| **2-s glukoz β** | **maternal 0.70 / 0.69** | **GRS 2.55 / 2.54** | **GRS 3.6×** | — | **maternal p=2.86×10⁻⁶; GRS p=4.57×10⁻⁹** | **Table 2** |
| Sum-glukoz-z β | maternal 0.15 / 0.16 | GRS 0.34 / 0.34 | GRS 2.1–2.3× | — | maternal p=1.01×10⁻¹⁴; GRS p=5.13×10⁻⁹ | Table 2 |
| Matsuda β | maternal −0.68 / −0.52 | GRS −1.18 / −1.19 | GRS 1.7–2.3× | — | maternal p=1.38×10⁻¹²; GRS p=2.80×10⁻⁵ | Table 2 |
| Dispozisyon (log) β | maternal −0.02 / −0.02 | GRS −0.07 / −0.07 | GRS 3.5× | — | maternal p=1.18×10⁻⁷; GRS p=1.12×10⁻⁷ | Table 2 |
| **İnsülinogenik-indeks β** | **maternal 0.00 (null)** | **GRS −0.01** | **yalnızca genetik sekresyon-bozukluğu** | — | **maternal p=0.53/0.075 (ns); GRS p=0.028/0.027** | **Table 2** |
| Fig 1 dikotom: GDM-yok+alt-GRS | 120/2.130 = %5.6 ref | — | — | — | — | Fig 1 + Abstract |
| Fig 1: GDM-yok+üst-GRS | 47/762 = %6.2 | +%0.5 puan vs ref | +%10 relatif | — | — | Fig 1 |
| Fig 1: GDM-var+alt-GRS | 29/347 = %8.4 | +%2.8 puan vs ref | +%49 relatif | — | — | Fig 1 |
| **Fig 1: GDM-var+üst-GRS** | — | **25/157 = %15.9** | **+%10.3 puan vs ref (2.8×)** | **+%184 relatif** | **P_interaction=0.06 (additif, Supp Table 3 tüm p>0.05)** | **Abstract + Fig 1** |
| Model 1→2 sönümü | OR/β'lar tutarlı (sönüm YOK) | maternal-BMI/yaş/parite eklenince değişmez | — | — | Table 2 | Table 2 |

- **Dağılım ölçüsü:** OR %95 CI (IGT+T2D lojistik) + β %95 CI (sürekli lineer) + p + etkileşim-p
- **Baz değer (baseline) ve mutlak ölçek:** (K8) referans-hücre %5.6 (120/2.130); sürekli mg/dL ve indeks birimleri Table 1'de
- **Doz–yanıt (K4):** sürekli-per-z lineer; dikotom GDM × ≥75 persentil additif-merdiven (5.6→6.2→8.4→15.9%)
- **Zaman seyri:** tek-sonlanım 10–14y (ortalama 11.4y); gebelik→ergenlik-öncesi pencere
- **Etki büyüklüğü (standardize):** per-z OR log-ölçeğinde GRS ~3× maternal; sürekli 2s-glukozda 3.6×, sum-z'de 2.1×, dispozisyonda 3.5×
- **Dropout / kayıp veri:** genotipli 3.444 analizi; kayıp/katılım yanlılığı yazar-limitinde (çok-merkezli HAPO-FUS)
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** Fig 1 dört-hücre barları (n/hücre metinde); Graphical Abstract additif-patern; Supp Table 1 1.150-SNP listesi bu kayıtta kapalı

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** Aynı-kohortta per-SD iletilen-T2D-yükü maternal-glisemi-etkisinin 2–3.6 katı büyüklükte (2s-glukoz 2.55 vs 0.70 mg/dL; sum-z 0.34 vs 0.15; OR 1.35–1.36 vs 1.11–1.12); insülin-sekresyon kusuru (insülinogenik −0.01) yalnızca GRS'te var, maternal-glisemide null. Fig 1'de en-yüksek-risk çift-maruz hücrede (%15.9) ama etkileşim yok (p=0.06, Supp Table 3 p>0.05) — bağımsız-additif.
- **Ne göstermiyor (sık yapılan aşırı-okuma):** "Maternal-hiperglisemi etkisizdir" göstermiyor — maternal sum-z tüm glukoz-sonlanımlarında bağımsız-anlamlı (p 10⁻⁴–10⁻¹⁴) ve Model 2'de sönmüyor; sonlanım glisemik (IGT), BMI-değil.
- **Nedensellik etiketi (K6):** KATKILI + GÜÇLÜ-KONFOUNDER (öneri — ana oturum hükmeder) · **Gerekçe:** maternal-etki var ama per-SD genetik-yük 2–3.6× daha büyük + sekresyon-yolu yalnızca-genetik; BMI-ilişkisine taşınırsa gözlemsel maternal-BMI→yavru-BMI ilişkisinin büyük-kısmı iletimle açıklanır
- **Ters nedensellik kontrolü (K7):** tasarım-gereği ayrışık (germline GRS; ters-yön olanaksız); maternal-BMI/yaş/parite ayarlaması sönüm-testli
- **İnsana çeviri mesafesi:** doğrudan insan; evren çok-merkezli HAPO (çeşitli-kökenli ama seçimli-follow-up) → genel-popülasyona taşıma-sınırlı; sonlanım IGT (BMI-değil, BMI'ya vekil-değil)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "Yüksek diyabet-genetik-riski ve intrauterin maternal-hiperglisemi-maruziyeti youth IGT+T2D ve glisemik/insülin-metabolizma ölçümleriyle bağımsız-additif-ilişkili."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok — yazar bağımsızlığı Model 1→2 tutarlılığı + etkileşimsizlikle (Supp Table 3) temellendiriyor; nedensel-dil kullanmıyor

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** T2D-GRS erişkin-GWAS ağırlıklı (pediatrik-etki spekülatif); maternal-GRS yok (maternal-iletim vs fetal-genotip ayrışmaz); tek-zaman gebelik-OGTT (~28 hf)
- **İstatistik sorunları:** Fig 1 üst-hücresi küçük (25/157, CI geniş); etkileşim p=0.06 sınırda (güç-sınırlı); T2D-olayı yalnızca 7 (IGT-sürümlü bileşik-sonlanım)
- **Finansman / çıkar çatışması (K11, veriyi geçersiz kılmaz):** ADA lisanslı; NIH/HAPO fonları (makale-içi beyan)
- **Tekrarlanabilirlik (K10):** bu kayıtta bağımsız-tekrar yok; yazar küçük-homojen pediatrik-GRS literatürüyle (62-SNP, n=356) güç-kıyası yapıyor

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (iddia-defteri satır no — yazılmaz; ana oturum hükmeder)
- **Bu çalışmanın zayıflattığı iddia(lar):** GDM/hiperglisemi → yavru-metabolik-risk salt-intrauterin-programlama iddiası: (i) per-z GRS maternalden 2–3.6× büyük (Table 2: 2s 2.55 vs 0.70; sum-z 0.34 vs 0.15; OR 1.36 vs 1.11), (ii) insülinogenik yalnızca-GRS (p=0.028 vs p=0.53), (iii) Model 2'de sönümsüzlük + etkileşimsizlik (Supp Table 3)
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** T2D-GGI multiancestry GWAS (ref 4, 1.289-SNP kaynağı); HAPO-FUS glisemi→IGT öncülleri (ref 11–12); Explo-ergen GRS çalışması (tartışma-atfı)
- **Açtığı veri açığı:** (`veri-aciklari.md` satırı — yazılmaz) maternal-GRS + fetal-GRS + paternal-GRS üçlü-ayrıştırmalı + BMI-sonlanımlı HAPO tekrarı gerekli
