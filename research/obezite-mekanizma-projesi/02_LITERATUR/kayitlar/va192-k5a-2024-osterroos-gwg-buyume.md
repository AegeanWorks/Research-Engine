# ÇALIŞMA KAYDI — Österroos 2024, maternal GWG → infant BMI z (doğum) + 18. aya kadar büyüme ve 4y riski (Uppsala kayıt kohortu, n=30.197)

> Kural K1: VERİ bölümü Tablo 3–4 ayarlı OR'ları + Tablo 1/S8 baz sayılarıyla dolduruldu (HAM → KADEME-1 merdiveni).
> Sorgu damgası: 2026-11-04 · Europe PMC REST: TITLE_ABS:(infant OR baby OR offspring) AND TITLE_ABS:(obesity OR overweight OR adiposity) AND TITLE_ABS:(maternal) AND TITLE_ABS:(positive OR higher OR increased OR "dose-response").

---

## KÜNYE
- **Başlık:** Maternal body mass index, gestational weight gain, and early childhood growth: A register-based cohort study.
- **Yazarlar / yıl / dergi:** Österroos A, Lindström L, Wikman P, Forslund A, Wikström AK, Sundström Poromaa I, Ahlsson F / 2024 / Acta Obstet Gynecol Scand 103(11):2171–2182
- **DOI / PMID:** 10.1111/aogs.14961 / PMID 39231783 (PMCID PMC11502434; Europe PMC ile doğrulandı 2026-11-04)
- **Tam metne erişildi mi:** evet (PMC açık erişim; Figür 1–2 + Tablo 1–4 okundu)
- **Supplement okundu mu:** evet (Tablo S1–S8 + Figür S1 DAG; Europe PMC hasSuppl Y — büyüme beta katsayıları Tab S3–S7'de)
- **Kayıt tarihi / kaydeden:** 2026-11-04 / va192-k5a (counter-evidence alt-oturumu)

## SINIFLANDIRMA
- **D kodu:** D0 (gözlemsel kayıt-kohortu; 15 BMI-GWG grubu, doz/müdahale basamağı yok)
- **E kodu:** E1 · **Gerekçe:** kullanılan doz = yok (gözlemsel) ; maruziyet erken-gebelik kilosu ebe-ölçümü (<13. hafta; boy kısmen öz-bildirim) + doğumhane kilosu ; sonlanım eğitimli hemşire ölçümü (doğum + 18ay/3/4/5y) ve İsveç referans z + IOTF ; oran = N/A kat
- **İlgili katman(lar):** L1 (fenotip: infant BMI z + 4y OWOB) + L9 (gelişimsel pencere: doğum → 18ay → 5y)
- **İlgili hipotez kartı/kartları:** atanmadı (ana oturum atar)
- **Rakip model bağlantısı:** M-DEV (test edilen: maternal BMI + GWG intrauterin ortamı → erken büyüme programlaması)

## TASARIM
- **Model sistemi:** insan popülasyonu; Uppsala County Mother and Child Cohort (UCMC), Uppsala Üniversite Hastanesi 2000–2015 term doğumları; çocukların ~%51'i erkek
- **n:** toplam 30.197 anne-çocuk çifti (Figür 1 eleği: preterm/postterm 6.861 + çoğul 937 + BMI/GWG eksik 18.757 + outlier 48 + birth-z eksik 131 + preeklampsi 58 + doğum-ülkesi eksik 11 dışlandı); en büyük grup NA (normal+adequate) 8.014 (%26.6); izlem: doğum 30.179 → 5y 16.711 (Tab S2); 4y OWOB analizi alt-kümesi Tab S8; **biyolojik replikat** yok / teknik replikat yok
- **Süre:** kayıt-kohortu; maruziyet (erken gebelik + gebelik-boyu) → sonlanımlar (doğum, 18ay, 3, 4, 5y BMI z + 4y OWOB)
- **Maruziyet / müdahale:** erken-gebelik maternal BMI (WHO: <18.5 / 18.5–24.9 / 25–29.9 / obez-1 / obez-2-3) × GWG (IOM 2009: inadequate / adequate / excessive) = 15 grup; müdahale yok
- **Kontrol grubu / kontrol diyeti / çözücü kontrolü:** normal kilolu + adequate GWG (ana referans); obez-stratum içi analizlerde obez-adequate referansları ayrıca
- **Randomizasyon:** yok · **Körleme:** ölçüm standardize, analiz kör değil (belirtilmemiş)
- **Birincil sonlanım (önceden belirlenmiş):** BMI z yörüngesi (doğum→18ay→3→4→5y, linear mixed) + 4y OWOB riski (lojistik; IOTF: erkek ≥17.52 / kız ≥17.36 kg/m²)
- **Ölçüm yöntemi:** erken kilo ebe-ölçümü, boy öz-bildirim/ebe-ölçümü; doğum kilosu ebe/hemşire; izlem çocuk-sağlığı hemşiresi ölçümü (±2 ay penceresi); İsveç referans z-skoru
- **Kayıt (registry) no ve protokol uyumu:** yok (gözlemsel; K9 sonlanım kayması dışlanamaz ama outcome tanımları metot bölümünde sabit)

### Tasarım kontrol listesi
Hayvan çalışması ise (§3.3): uygulanamaz (insan kohortu)
Hücre çalışması ise (§3.4): uygulanamaz (insan kohortu)

## VERİ  ⟵ *sayılar buraya; yorum yok*

| Sonlanım | HAM (unadjusted OR) | KADEME-1 aOR [%95 CI] (DAG seti) | Kaynak (Fig/Tab) |
|---|---|---|---|
| 4y OWOB genel | %14.7 (2.605; Tab S8) | — | Tab S8 |
| NA referans 4y OWOB | 524/(4.340+524) ≈ %10.8 | referans 1.0 | Tab 3 |
| Normal + excessive vs NA | 1.19 [1.04–1.38] | **1.17 [1.01–1.36]** | Tab 3 |
| Normal + inadequate vs NA | 0.92 [0.80–1.07] | 0.91 [0.78–1.06] (null) | Tab 3 |
| Overweight + excessive vs NA | 2.04 [1.79–2.32] | **2.04 [1.78–2.33]** | Tab 3 |
| Overweight + excessive vs overweight-adequate (stratum-içi) | 1.29 [1.07–1.55] | **1.25 [1.04–1.51]** | Tab 4 |
| Overweight + inadequate vs overweight-adequate | 1.08 [0.78–1.49] | 1.00 [0.71–1.39] (null) | Tab 4 |
| Obez-1 + excessive vs NA | 2.98 [2.51–3.53] | **2.88 [2.40–3.44]** | Tab 3 |
| Obez-2-3 + excessive vs NA | 4.76 [3.73–6.06] | **4.38 [3.37–5.67]** | Tab 3 |
| Obez-1 excessive vs obez-1 adequate (stratum-içi) | 1.27 [0.94–1.71] | 1.33 [0.96–1.85] (null, tavan) | Tab 4 |
| Obez-2-3 excessive vs obez-2-3 adequate | 0.80–0.86 bandı | 1.12 [0.74–1.70] (null, tavan) | Tab 4 (kesik satır; metinle doğrulandı) |
| Infant BMI z @doğum — GWG etkisi (ayarlı) | — (z-ölçeği) | GWG inadequate → daha düşük, excessive → daha yüksek z (confounder-bağımsız; Figür 2 yönü) | Fig 2 + Tab S3–S7 + sonuç metni |
| Büyüme 18ay-sonrası — maternal BMI etkisi | — | Underweight'te 18ay-sonrası düşüş; overweight/obezde 18ay-sonrası artış (GWG'den bağımsız; Figür 2) | Fig 2 + sonuç metni |

- **Dağılım ölçüsü:** OR'lar %95 CI (lojistik); z-skorları beta %95 CI (linear mixed, Tab S3–S7) — bu kayıt hasar sayısını OR merdivenine dayandırır, beta detayları ekte
- **Baz değer (K8):** NA referans 4y OWOB ~%10.8; kohort geneli %14.7 — mutlak taban çift-haneli (OR şişmesi sınırlı)
- **Doz–yanıt (K4):** normal + overweight stratumlarında excessive > adequate ≈ inadequate (monoton); obez stratum-içinde tavan (excessive vs adequate null) — tavan-etkisi
- **Zaman seyri:** doğum → 18ay (GWG sürüklüyor) → 18ay-sonrası (maternal BMI devralıyor) → 4–5y (Figür 2)
- **Etki büyüklüğü (standardize):** normal-excessive +17% odds; overweight stratum-içi +25%; obezite ana-efekti 2.9–4.4 kat (NA referanslı)
- **Dropout / kayıp veri:** doğum 30.179 → 5y 16.711 (~%45 izlem kaybı; mixed model tekrarlı-ölçüm korelasyonunu hesaba katar); adjusted analizden eğitim-eksik 126 + sigara-eksik 2.083 dışlandı; 4y analizi Tab S8 alt-kümesi
- **Raporlanan ama tabloda olmayan / yalnızca figürden okunabilen veriler:** büyüme beta katsayıları Tab S3–S7'de (ek okundu; bu satır yön-özeti, sayı ekte); DAG Fig S1'de (ayar-seti gerekçesi)

**AYAR MERDİVENİ (bu kayıt için):** HAM = Tablo 3–4 unadjusted OR → KADEME-1 = parite + maternal yaş + boy + eğitim + doğum ülkesi + gebelik 30–32. hafta sigarası (DAG Fig S1 minimal-yeterli set). Paternal BMI, genetik, postnatal beslenme/aktivite, SES-detayı YOK.

## VERİDEN ÇIKARDIĞIMIZ (bizim yorumumuz)
- **Ne gösteriyor:** GWG, confounder-ayarından sonra DOĞUMDAKİ infant BMI z ile ilişkili ve 18. aya kadar yörüngeyi sürüklüyor (Figür 2 + Tab S). Normal/overweight annelerde excessive GWG, adequate'e göre 4y OWOB riskini artırıyor (sırasıyla +17%, +25% stratum-içi). Obez annelerin çocukları GWG'den bağımsız zaten yüksek riskte (tavan).
- **Ne göstermiyor (sık yapılan aşırı-okuma):** Obez stratum-içinde "daha fazla GWG = daha fazla risk" GÖSTERİLMEDİ (1.33 ve 1.12 null) — tavan yanlış okunmamalı. Nedensellik göstermez (sibling/genetik tasarım yok; yazarlar sibling-literatürde 3y'de etkinin kaybolduğunu kendileri anıyor).
- **Nedensellik etiketi (K6):** KORELE · **Gerekçe:** kayıt-kohortu; paylaşılan genler/SES/postnatal çevre ayrıştırılmadı; tek-kademe DAG ayarı
- **Ters nedensellik kontrolü (K7):** uygulanabilir değil (maruziyet gebelikte; ancak preeklampsi-dışlama + boy öz-bildirim seçilimleri mümkün)
- **İnsana çeviri mesafesi:** doğrudan insan; evren Uppsala term-doğumlar 2000–2015 (preterm/postterm/çoğul/preeklampsi dışlandı — genelleme sınırlı)

## YAZAR İDDİASI  ⟵ *ayrı tutulur, veri değildir*
- **Abstract/Discussion'da ne iddia ediliyor:** "GWG affects infant birth size and growth until 18 months; maternal BMI more crucial beyond 18 months. Excessive GWG raises 4y OWOB in normal/overweight; obesity carries risk independent of GWG."
- **Veriyle uyumlu mu:** evet · **Fark nerede:** yok; sibling-null literatür alıntısı (3y) dürüstçe yazılmış, bu kaydın 18ay-etkisiyle çelişmez (zamanlama farkı)

## ZAYIFLIKLAR VE UYARILAR
- **Metodolojik sorunlar:** 18.757 çift BMI/GWG eksikliğiyle dışlandı (Tab S1: dışlananlar daha fazla sigara-içici + non-Nordic → seçim yanlılığı); boy kısmen öz-bildirim; IOTF-4y ile İsveç-z farklı metrikler; preeklampsi dışlama (n=58) genelleme daraltır
- **İstatistik sorunları:** obez-2-3 excessive hücresi küçük (adjusted 192/102 → CI geniş 3.37–5.67); 5y izlem %55; çoklu grup karşılaştırması düzeltmesiz; small-cell stratum-içi null'lar güç-sınırlı olabilir
- **Finansman / çıkar çatışması (K11):** Gillbergska stiftelsen (rol beyanı makalede; veriyi geçersiz kılmaz)
- **Tekrarlanabilirlik (K10):** Voerman bireysel-katılımcı meta-analiziyle yön-uyumlu (pre-BMI > GWG, GWG normal/overweight'te ek risk); bağımsız tekrar bu kayıtta yok

## BAĞLANTILAR
- **Bu çalışmanın desteklediği iddia(lar):** (ana oturum atar — iddia-defterine dokunulmadı)
- **Bu çalışmanın zayıflattığı iddia(lar):** —
- **Kaynak madenciliğinden çıkan, okunacak makaleler:** sibling-GWG 3y-null çalışmaları (ref 14) ; obesogenic-growth 0–3y çalışması (ref 15) ; BMI-stratumu GWG çalışmaları (ref 16–17) ; UCMC detay çalışması (ref 18)
- **Açtığı veri açığı:** sibling sabit-etkili + paternal ayarlı + preterm-dahil tasarım + postnatal beslenme/aktivite ayarlı izlem gereksinimi
