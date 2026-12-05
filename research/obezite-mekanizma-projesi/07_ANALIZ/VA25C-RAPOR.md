# VA-25c: Uzlaştırma — Bizim VA-25 (osmolalite → BMI, pozitif) ile harici bir ajanın VA-01'i (null) neden ayrışıyor?

**Durum:** ✅ Tamamlandı — **VA-25'in "osmolalite → BMI" pillar'ı geri çekildi** (zayıf, kırılgan, özgül olmayan bir ilişkiye indirildi)
**Tarih:** 2026-10-03
**Betik:** [`va25c_uzlastirma.py`](betik/va25c_uzlastirma.py) (plan + K13 öngörüleri docstring'de, veri görülmeden yazıldı) · teşhis: [`_lbxsossi_olcum_mu_hesap_mi.py`](betik/_lbxsossi_olcum_mu_hesap_mi.py)
**Çıktı:** [`cikti/va25c_uzlastirma.csv`](cikti/va25c_uzlastirma.csv)
**Tetikleyen:** Kullanıcının paylaştığı ikinci bir ajan çalışması — [github.com/Aegean-E/ObesityResearch](https://github.com/Aegean-E/ObesityResearch), `analysis/VA01-REPORT.md` (değerlendirmesi: [Tur 23](../01_SORULAR/tur-23-harici-ajan-obesityresearch.md))

---

## 0. Cevap

Harici ajanın VA-01'i (NHANES 2013-14 + 2017-18, 20-59 yaş, n=5.107): hesaplanmış ozmolarite — etkin (2Na+Glu/18) ve üre (BUN/2.8) olarak ayrıştırılmış — **ne DXA yağ %'sini ne BMI'ı yordamıyor**. Bizim VA-25'imiz aynı türden bir değişkenle BMI'ı pozitif yordamıştı (β=0.042, eGFR+HbA1c ayarlı).

**İki sonuç birlikte doğru, ve bizim sonucumuz pillar olarak savunulamaz:**

1. **Bizim veri hattımız onların sonucunu ~~birebir~~ yakından replike ediyor** (döngü J, DXA yağ%: etkin β=−0.0478 [−0.126, +0.031], p=0.231, n=2.119 — onlarınki −0.048 [−0.127, +0.030], p=0.23, n=2.119). ~~İki bağımsız hat aynı sayıyı veriyor~~ — ikisi için de güçlü bir doğrulama.

   > **Düzeltme (2026-10-03, aynı gün):** "Birebir" yalnızca J döngüsünün etkin terimi için doğruydu. Onların raporundaki dört terimin hepsiyle karşılaştırma:
   >
   > | Döngü | Terim | Onlar (VA-01) | Biz (M6) | Fark / SE |
   > |---|---|---|---|---|
   > | J | Etkin | −0.048 [−0.127, 0.030], p=0.23, n=2.119 | −0.0478 [−0.126, 0.030], p=0.231, n=2.119 | ≈0 |
   > | J | Üre | −0.183 [−0.399, 0.034], p=0.098 | −0.2017 [−0.413, 0.010], p=0.062 | 0.17 |
   > | H | Etkin | −0.010 [−0.075, 0.055], p=0.76, n=2.988 | −0.0055 [−0.074, 0.063], p=0.875, n=2.987 | 0.13 |
   > | H | Üre | −0.078 [−0.350, 0.194], p=0.57 | −0.0814 [−0.353, 0.190], p=0.556 | 0.02 |
   >
   > Dört terimin dördü de iki hatta null ve aynı işaretli; farklar ≤0.2 SE — **sonuç değişmiyor, yalnızca "birebir" kelimesi fazlaydı.** J'de n aynı olduğu halde üre katsayısının 0.02 farklı çıkması bir ortak değişken kodlama farkına (eGFR'nin kreatinin kaynağı veya etnisite kategorileri gibi) işaret ediyor; H'de 1 katılımcı fark var. İkisi de **izlenmedi**.
2. **Bizim pozitif ilişkimiz gerçek ama minik ve kırılgan:** standardize etki ≈ 0.02-0.03 SD (osmolalitenin 1 SD'si başına ~0.2 BMI birimi); 60-74 yaşı çıkarınca küçülüyor, **DXA ölçülmüş alt örneklemde hem BMI hem yağ% için tamamen kayboluyor**, tek döngülerde yok, ve çift sayım düzeltildikten sonra diyet sodyumu/kalori ayarında **anlamlılığını kaybediyor (p=0.078)**.

## 1. Önce bir olgu düzeltmesi: LBXSOSSI ÖLÇÜLMÜŞ DEĞİL, HESAPLANMIŞ

Önceki bir turda VA-25'in "doğrudan ölçülmüş serum osmolalitesi (donma noktası)" kullandığını yazmıştım — **doğrulamadan**. Harici ajan "NHANES'te ozmometri yok" diyordu. Ampirik test (8 BIOPRO dosyası, 2005-2020):

| Dosya | n | r (2Na+G/18+B/2.8) | Artık ort. | **Artık SD** | Tamsayı oranı |
|---|---|---|---|---|---|
| BIOPRO_D | 6.434 | 0.9978 | −10.45 | **0.43** | 1.000 |
| BIOPRO_E | 6.375 | 0.9977 | −10.50 | **0.45** | 1.000 |
| BIOPRO_F | 6.860 | 0.9853 | −10.59 | **0.87** | 1.000 |
| BIOPRO_G | 5.974 | 0.9976 | −10.46 | **0.43** | 1.000 |
| BIOPRO_H | 6.553 | 0.9977 | −10.57 | **0.42** | 1.000 |
| BIOPRO_I | 6.254 | 0.9914 | −10.91 | **0.66** | 1.000 |
| BIOPRO_J | 5.901 | 0.9982 | −10.65 | **0.48** | 1.000 |
| P_BIOPRO | 9.473 | 0.9980 | −10.68 | **0.46** | 1.000 |

Gerçek bir ozmometre ölçümünün ozmolal açığı popülasyonda birkaç mOsm SD taşır; burada artık **yuvarlama düzeyinde**. Sabit −10.5 kayma, klinik Dorwart-Chalmers formülüyle (1.86·Na + Glu/18 + BUN/2.8 + 9; r=0.986-0.999) uyumlu. **Sonuç: LBXSOSSI laboratuvar tarafından Na, glukoz ve BUN'dan hesaplanmış bir değerdir. Harici ajan haklıydı, ben yanılmıştım.** Bundan böyle bu değişken "hesaplanmış osmolalite/ozmolarite" olarak adlandırılmalı. Bu ayrıca [iddia 22](../02_LITERATUR/iddia-defteri.md)'deki "ozmometre de aynı geçişte değişmiş" yorumunu düzeltiyor: 2017'deki +3 mOsm sıçrama, sodyumdaki +1.5'in formül üzerinden (×2) aktarılmasıdır.

## 2. Ayrıca bulunan bir kod hatası: çift sayım

VA-25'in yükleyicisi hem `BIOPRO_J` hem `P_BIOPRO`'yu birleştiriyor ve `KANONIK_SERI` filtresi uygulamıyor. CDC, 2017-Mar2020 (`P_`) dosyalarında 2017-2018 katılımcılarına yeni SEQN atadığı için ([iddia 38](../02_LITERATUR/iddia-defteri.md)), bu kişiler **iki kez** sayılıyordu: **örneklem 37.785 → 33.543 (4.242 mükerrer kayıt)**. Bu hata VA-23'te de var, VA-27'de yok — sistemik denetim: [DUZELTME-2026-10-03](DUZELTME-2026-10-03.md).

## 3. Uzlaştırma modelleri

Tüm modeller WLS, PSU-küme robust SE; temel ayar yaş + cinsiyet + eGFR + HbA1c. "Std" = BMI-SD (veya yağ%-SD) başına, maruziyet-SD başına standardize katsayı.

| Model | Terim | β [%95 GA] | p | n | Std |
|---|---|---|---|---|---|
| M0a VA-25 replikasyonu (çift sayım dahil) | Osm | +0.0419 [0.019, 0.065] | 0.0003 | 37.710 | 0.030 |
| **M0b çift sayımsız** | Osm | **+0.0392** [0.017, 0.062] | **0.0007** | 33.475 | 0.027 |
| M1 bileşenler | Na | +0.0475 [−0.000, 0.095] | 0.052 | 33.476 | 0.015 |
| | Glukoz | +0.0110 [0.006, 0.016] | 1.5×10⁻⁵ | | **0.053** |
| | BUN | +0.0290 [0.003, 0.055] | 0.031 | | 0.020 |
| M1b ayrıştırma | Etkin | +0.0314 | 0.009 | 33.476 | 0.021 |
| | Üre | +0.0820 | 0.030 | | 0.021 |
| M2 + etnisite | Osm | +0.0437 | 0.0001 | 33.475 | 0.031 |
| M3 20-59 + etnisite | Osm | +0.0292 [0.004, 0.054] | 0.023 | 24.782 | 0.019 |
| M3b | Etkin | +0.0216 [−0.004, 0.047] | 0.10 | | 0.014 |
| M5 VA-01 spec, BMI, döngü H | Etkin | +0.0424 | 0.26 | 3.540 | 0.025 |
| M5 VA-01 spec, BMI, döngü J | Etkin | −0.0397 | 0.34 | 2.941 | −0.027 |
| M6 VA-01 spec, DXA yağ%, döngü H | Etkin | −0.0055 | 0.88 | 2.987 | −0.003 |
| **M6 VA-01 spec, DXA yağ%, döngü J** | Etkin | **−0.0478** [−0.126, 0.031] | **0.23** | **2.119** | −0.029 |
| **M7 DXA yağ%, tüm DXA döngüleri havuzu, 20-59** | Osm | **+0.0134** [−0.024, 0.051] | **0.48** | **10.914** | 0.007 |
| M7b | Etkin | +0.0248 | 0.19 | | 0.012 |
| | Üre | −0.1469 [−0.263, −0.031] | 0.013 | | −0.026 |
| **M8 AYNI DXA örneklemi, sonuç BMI** | Osm | **−0.0181** [−0.054, 0.017] | **0.32** | 10.914 | −0.012 |
| M8c yağsız kütle indeksi | Etkin | −0.0161 | 0.059 | | −0.020 |
| M8d yağ kütle indeksi | Etkin | +0.0039 | 0.74 | | 0.004 |
| M9 BMI, kadın | Osm | +0.0519 [0.016, 0.088] | 0.005 | 17.013 | 0.034 |
| M9 BMI, erkek | Osm | +0.0271 [0.002, 0.052] | 0.036 | 16.462 | 0.021 |
| M9b DXA yağ%, kadın / erkek | Osm | +0.0289 / −0.0070 | 0.29 / 0.77 | 5.429 / 5.485 | |
| **M10 Bolhuis modeli, çift sayımsız (+diyet Na + kalori)** | Osm | **+0.0231** [−0.003, 0.049] | **0.078** | 25.089 | 0.016 |
| | **Diyet sodyumu** | +0.0003 | **2.8×10⁻¹⁰** | | **0.085** |
| M10b + etnisite | Osm | +0.0259 [0.000, 0.051] | 0.047 | 25.089 | 0.017 |
| | Diyet sodyumu | +0.0004 | 5.9×10⁻¹⁷ | | **0.104** |

## 4. K13 öngörü karnesi (yanlış çıkanlar kalıcı kayıt)

| # | Öngörü | Sonuç |
|---|---|---|
| P1 | Çift sayımı kaldırmak noktasal tahmini az değiştirir, SE büyür | ✅ 0.0419→0.0392, p 0.0003→0.0007 |
| P2 | Na null/negatif; sinyal BUN + glukozda | ❌ **kısmen yanlış** — tam ayarlı modelde Na sınırda pozitif (p=0.052); en güçlü standardize bileşen glukoz, BUN ikinci |
| P3 | Etnisite katsayıyı küçültür | ❌ **yanlış** — hafifçe büyüttü (0.039→0.044) |
| P4 | 20-59'a kısıtlamak küçültür | ✅ 0.044→0.029; etkin bileşen anlamlılığını kaybediyor (p=0.10) |
| P5 | VA-01'in spesifikasyonu bizim hattımızda null çıkar | ✅ ~~**birebir replikasyon**~~ **yakın replikasyon** — 4 terimin 4'ü null ve aynı işaretli, farklar ≤0.2 SE (J etkin raporlanan hassasiyette aynı: −0.0478, p=0.231, n=2.119; bkz. §0 düzeltme notu) |
| P6 | Standardize büyüklük VA-01'in güven sınırı civarında | ✅ bizim 0.027 SD vs onların üst sınırı +0.019/+0.027 SD |
| P7 | *(sonradan eklendi, K13 açısından zayıf)* Aynı DXA örnekleminde BMI pozitif kalırsa kaynak sonuçtur | BMI de null → ayrışma **örneklem/yaş/güç** kaynaklı, "BMI vs yağ" farkı değil |
| P8 | Cinsiyet asimetrisi yok | ✅ kadın 0.052 vs erkek 0.027, GA'lar örtüşüyor (yaklaşık fark testi z≈1.1, p≈0.27); DXA'da ikisi de null |
| P9 | Bolhuis modeli çift sayımsızda p büyür, sınırda anlamlılık kaybolabilir | ✅ p 0.019→0.078 |

## 5. Yorum

- **Osmolalite → BMI ilişkisi pooled 20-74 örneklemde gerçek ama minik** (std ≈0.027; osmolalitenin 1 SD'si ≈ 0.2 BMI birimi) ve **özgül değil**: en güçlü bileşeni glukoz (HbA1c'nin yakalayamadığı tokluk glukozu — disglisemi karıştırıcısı), sonra BUN (etkisiz ozmol — protein alımı/böbrek); sodyum sınırda.
- **Sağlamlık testlerinin üçünü geçemiyor:** DXA ölçülmüş alt örneklemde (n=10.914) ne BMI ne yağ% ile ilişki var; tek döngülerde yok; çift sayımsız diyet sodyumu+kalori ayarında anlamlı değil (p=0.078; etnisiteyle p=0.047 sınırda).
- **Diyet sodyumu ise güçlü ve sağlam** (std 0.085-0.104, p<10⁻⁹) — harici ajanın guide §2.6/C-04'ündeki öngörüyle uyumlu: sodyum-adipozite ilişkisinin canlı açıklaması **palatabilite/pasif aşırı tüketim** (Bolhuis 2016), plazma osmolaritesi değil.
- **DXA örneklem kısıtı:** DXA masası en ağır bireyleri dışlıyor ([VA-22](VA22-RAPOR.md)) — DXA alt örneklemindeki null'ın bir kısmı üst kuyruğun kesilmesinden olabilir. Bu, sonucu "ilişki DXA'da kesinlikle yok"tan "ilişki, en ağır bireyler dışlandığında tespit edilemiyor"a yumuşatıyor; pillar olarak kullanılabilirliğini değiştirmiyor.
- **Cinsiyet:** [iddia 67](../02_LITERATUR/iddia-defteri.md)'nin öncülü ("projenin analizlerinde kadınlarda sistematik olarak daha güçlü ilişki") ilk kez doğrudan test edildi ve **desteklenmedi**. O öncül, kadınların daha yüksek obezite *prevalansını* (VA-01b) daha güçlü bir osmolalite *ilişkisiyle* karıştırıyordu — iddia 67 düşürüldü.

## 6. Karar

**VA-25'in "osmolalite BMI'ı bağımsız yordar" pillar'ı geri çekildi.** Kayıt "hesaplanmış osmolalite ile BMI arasında, pooled örneklemde minik, özgül olmayan, sağlamlık testlerine dayanmayan bir ilişki" olarak düşürüldü. **Ozmotik/vazopressin mekanizmasının adipozite için popülasyon kanıtı olarak kullanılamaz.** Etkilenen yerler: [VA25-RAPOR](VA25-RAPOR.md), [two-axis-synthesis.tex](../06_MAKALELER/two-axis-synthesis.tex) (Eksen 2), iddia 22/67/69 — hepsi [DUZELTME-2026-10-03](DUZELTME-2026-10-03.md)'te listelendi.
