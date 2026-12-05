# 07_ANALIZ — İSTATİSTİKSEL ANALİZ ORTAMI

Ham veriden kendi hesabımızı yapmak için. **Yayımlanmış özet tablolar yalnızca doğrulama içindir** (GUIDELINE K1).

---

## Kurulum

```
python -m pip install pandas numpy scipy statsmodels pyreadstat matplotlib requests
```

Doğrulanmış sürümler (2026-09-21): pandas 3.0.6 · numpy 2.5.3 · scipy 1.18.1 · statsmodels 0.15.0 · pyreadstat 1.3.6

## Düzen

```
07_ANALIZ/
├── README.md              ← bu dosya
├── VA02-RAPOR.md          ← tamamlanan analizlerin raporları
├── betik/
│   ├── nhanes.py          ← indirme + yükleme + ağırlıklı istatistik modülü
│   ├── va02_bmi_dagilim.py
│   └── va02b_duyarlilik.py
├── veri/ham/              ← indirilen XPT dosyaları (tekrar indirilmez)
└── cikti/
    ├── indirme-kaydi.csv  ← her indirme: URL, tarih, bayt, SHA256
    └── *.csv              ← analiz çıktıları
```

## `nhanes.py` — ne sağlıyor

| Fonksiyon | İş |
|---|---|
| `DONGULER` | 12 sürekli NHANES döngüsü (1999-2000 … 2021-2023), orta nokta yıllarıyla |
| `indir(temel, dongu)` | XPT indirir, önbelleğe alır, **SHA256 ile kaydeder**. Dosya yoksa `None` döner (hata değil) |
| `yukle(temel, dongu)` | İndirip DataFrame verir. Windows-1252 etiket baytları için kodlama geri düşüşü var |
| `yukle_hepsi(temel)` | Tüm döngüler için indirip birleştirir |
| `agirlikli_yuzdelik(x, w, q)` | Ağırlıklı yüzdelik (Hmisc::wtd.quantile uyumlu) |
| `agirlikli_ortalama`, `agirlikli_moment` | Ağırlıklı ortalama, varyans, çarpıklık, basıklık |
| `tabakali_bootstrap_gd(...)` | Tabaka içinde PSU yeniden örneklemeli GA |

**Kullanım:**
```python
import nhanes as nh
d   = nh.DONGU_ADI["2017-2018"]
bmx = nh.yukle("BMX", d)                 # tek döngü
hepsi = nh.yukle_hepsi("BMX")            # tüm döngüler birleşik
p = nh.agirlikli_yuzdelik(bmx.BMXBMI, w, [.05, .5, .95])
```

## Veri kaynağı — doğrulanmış URL deseni

```
https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{YIL}/DataFiles/{DOSYA}.xpt
```

⚠ `/Nchs/Nhanes/{YIL}-{YIL2}/{DOSYA}.XPT` deseni **çalışmıyor** — HTTP 200 döner ama ~20 KB'lık hata sayfası verir. Modül `MIN_BAYT = 50_000` eşiğiyle bunu yakalar.

**Sık kullanılan dosyalar:** `DEMO` (demografi + ağırlıklar) · `BMX` (antropometri) · `DXX` (DXA vücut kompozisyonu) · `BIOPRO` (biyokimya) · `GLU`/`INS` (glukoz, insülin) · `TRIGLY`, `HDL` · `SLQ` (uyku) · `PAQ` (aktivite) · `DR1TOT`/`DR2TOT` (diyet hatırlaması) · `RXQ_RX` (reçeteli ilaç)

## Analiz disiplini (GUIDELINE §8 — bağlayıcı)

1. **Analiz planı veri işlenmeden yazılır** ve betiğin başına docstring olarak sabitlenir.
2. **Birincil sonlanım tek** ve önceden belirlenir. İkincil olanlar ayrı işaretlenir.
3. **Yorum kuralı önceden yazılır** (hangi sonuç neyi gösterir).
4. **Durdurma kuralı** belirlenir — sonuca göre döngü/filtre eklenip çıkarılmaz.
5. Her çıktı CSV olarak yazılır; rapor ayrı `.md` dosyasında.
6. **Sınırlamalar dürüstçe listelenir** (VA02-RAPOR §8 örnek).

## Tasarım uyarısı

NHANES karmaşık tabakalı çok aşamalı bir tasarımdır. Bu ortam:
- **Nokta tahminlerinde** ağırlıkları doğru kullanır (WTMEC2YR / WTMECPRP) → kesin
- **Güven aralıklarında** tabakalı bootstrap kullanır → **yaklaşık**; Taylor linearizasyonunun tam karşılığı değil, genelde hafif dar

Yayına gidecek bir sonuç R `survey` paketi veya SUDAAN ile doğrulanmalıdır.

## Tamamlanan analizler

| ID | Konu | Rapor | Sonuç |
|---|---|---|---|
| **VA-02** | BMI dağılımının şekli 1999–2023 | [VA02-RAPOR.md](VA02-RAPOR.md) | Rijit kayma **reddedildi**; R=2.15–3.40; zayıf uç sabit |
| **VA-02b** | Kırılma penceresi 1976-80 → 1988-94 | [VA02-RAPOR.md §B](VA02-RAPOR.md) | **R = 3.11 / 2.41** — kırılmanın kendisi de genişlemeydi |
| **VA-02e** | Kırılma öncesi 1971-74 → 1976-80 | [VA02-RAPOR.md §B.3b](VA02-RAPOR.md) | **Durağan** — Δ(p95−p5) = −0.09 [−0.69, +0.51]. İmza epidemiyle başladı |

**52 yıllık zincir tamamlandı:** NHANES I → II → III → sürekli, 4 arşiv formatı, n≈96 000 analitik. En zayıf %5: +1.2 BMI. En ağır %5: +9.9 BMI. **~8×.**

| **VA-03** | Serum biyobelirteçleri, sabit BMI'de seküler değişim | [VA03-RAPOR.md](VA03-RAPOR.md) | **Glisemi kötüleşti** (HbA1c +0.11 %/10y), **TG −17 %, CRP −19 %**; Na/ozmolalite/ürik asit **değişmedi**. **2017 analizör artefaktı** tespit edildi ve ayıklandı |
| **VA-04** | Küresel panel: WHO/NCD-RisC × FAOSTAT, 184 ülke | [VA04-RAPOR.md](VA04-RAPOR.md) | **Genişleme küresel** (186 ülkenin %86'sı), başlangıç adipozitesiyle orantılı; **hiçbir gıda arzı kalemi ne BMI ne dispersiyon değişimini öngörüyor**. Normal yaklaşım ABD kontrolünde çöktü, lognormal geçti |
| **VA-05** | NHANES III lab (1988–94) uzatması | [VA03-RAPOR.md §VA-05](VA03-RAPOR.md) | **HbA1c 1988→2016 kesintisiz +0.085 %/10y** — en sağlam serum bulgusu. Ürik asit 28 yıl düz. NHANES III→sürekli geçişi **ikinci analizör basamağı** |
| **VA-06** | Kilo döngüsü sayısı (WHQ225) × DXA, sabit BMI | [VA06-RAPOR.md](VA06-RAPOR.md) | **Dulloo imzası yok**: döngü sayısı yağ %'yi öngörmüyor (p=0.48). Çok döngü yapanlar 25 yaştan bu yana 2× fazla almış (yön belirsiz). Hall × Dulloo sentezi aşağı çekildi |
| **VA-04f** | Küresel Q2 + Dünya Bankası (GDP, kentleşme) | [VA04-RAPOR.md §6b](VA04-RAPOR.md) | Gıda arzı gelişmişlik kontrolünden sonra da **null**; dispersiyonu **hiçbir şey** öngörmüyor. GDP büyümesi ΔBMI ile negatif (doyma) |
| **VA-17b** | Niasin alım yoğunluğu ve özgüllük testi | [VA17B-RAPOR.md](VA17B-RAPOR.md) | Niasin +%1.57/10y artarken tiamin/folik asit düşmüştür. Nüfusun %34'ü UL toksik eşiğini aşmaktadır. |
| **VA-21** | Çevresel obezojenler (BPA, ftalat, metaller) | [VA21-RAPOR.md](VA21-RAPOR.md) | Toksinler 1999-2022'de %20-72 düşmüştür (Z1 ihlali) — dış toksin hipotezi elendi. |
| **VA-23** | H33 Gravitostat: KMY × Vücut yükü | [VA23-RAPOR.md](VA23-RAPOR.md) | Sabit ağırlıkta femur KMY %2.3/10y düşmektedir; mekanik yük sensörü zayıflamıştır. |
| **VA-38** | Tiroid, redüktif stres ve BMR sentezi | [VA38-RAPOR.md](VA38-RAPOR.md) | Osmolalite/sodyum T3'ü baskılamaz; GGT arttıkça T4→T3 artar. H32 BMR çöküşü çürütüldü. |
| **VA-39** | Lif (Bağırsak Zırhı) × BMI ve Emülgatör Gradyanı | [VA39-RAPOR.md](VA39-RAPOR.md) | 5 Batı ülkesinde emülgatör prevalansı ile obezite korelasyonu r=+0.90 (p=0.035). Lif yoğunluğu koruyucu kalkandır ($\beta = -0.14$, p<10⁻¹⁵). |
| **VA-40** | Düşük KH / Keto, Vücut Kompozisyonu (FFM), Lif Bariyeri ve Enflamasyon | [VA40-RAPOR.md](VA40-RAPOR.md) | VLC/Keto (<20% KH) grubunda lif yoğunluğu 4.01 g/1000 kcal'e çökmektedir (<5.0 eşiği). Sabit BMI'de KH kısıtlaması FFMI'yi azaltır ($\beta = -0.0057$, p<10⁻¹¹). hs-CRP'de lifin antienflamatuar etkisi KH kısıtlamasından 4.8 kat güçlüdür ($\beta = -0.0255$ vs $+0.0053$). Kilo döngüsü sıklığı arttıkça KH alımı düşmektedir ($\beta = -1.14\%$, p<10⁻²¹). |
| **VA-41** | Substrat Değişimi, Ürik Asit Retansiyonu, GGT, Barkholt Matriksi ve Protein Zırhı | [VA41-RAPOR.md](VA41-RAPOR.md) | KH kısıtlaması ürik asidi güçlü artırır ($\beta = -0.0053, p<10^{-21}$; ketoda 5.99 mg/dL). GGT ketoda %+39.7 tırmanır ($\beta = -0.0016, p<10^{-10}$). Barkholt 2019 doğrulandı: kalori kısıtlaması enflamasyonu söndürmez ($p<10^{-18}$), lif yoğunluğu yangıyı söndürür ($\beta = -0.0191, p<10^{-44}$). DXA'da Protein Zırhı etkileşimi anlamlıdır ($\beta = +0.0002, p=0.0465$); düşük KH'ta yüksek protein FFMI'yi korur (+0.28 kg/m²). Zayıflarda KH kısıtlaması LDL-C'yi dikleştirir (LMHR, p=0.031). |
| **VA-42** | Egzersiz Yoğunluğu (HIIT vs Yürüyüş), FLI, İnsülin Duyarlılığı ve Şeker/Lif | [VA42-RAPOR.md](VA42-RAPOR.md) | DXA yağ yüzdesini Vigorous egzersiz -%1.39 düşürürken ($p < 10^{-57}$), Moderate anlamsızdır ($p=0.118$). İskelet kası FFMI'yi Vigorous +0.385 kg/m² artırır ($p < 10^{-57}$), Moderate null ($p=0.071$). Bel çevresinde Vigorous 11.5x daha güçlüdür (-1.63 cm vs -0.14 cm). FLI karaciğer yağlanmasında Vigorous -10.10 puan düşüş sağlar ($p < 10^{-120}$). Şeker/lif oranı hs-CRP ($p<10^{-10}$) ve TG/HDL'yi ($p=0.0002$) artırır; diyet Na/K oranı sistolik tansiyonu yükseltir ($p<10^{-5}$). |
| **VA-43** | USDA ERS Şeker/Tatlandırıcı Serisi (1970–2017) ve Obezite Ayrışma Analizi | [VA43-RAPOR.md](VA43-RAPOR.md) | HFCS 1970–1999'da $1.5 \rightarrow 177.3\text{ kcal/gün}$ artmış ($r=+0.9238$); 1999–2017'de ise %37.5 düşmüştür ($177.3 \rightarrow 110.7\text{ kcal/gün}$). Obezite %30.5 $\rightarrow$ %42.4'e çıkarken $r = -0.9703$ ($p = 6.52 \times 10^{-12}$) ile Z5 kesin negatif çıkmıştır. SURMOUNT-1 yanıt dağılımı (<%10 kayıp = %16.5) analiz edilerek VA-04 ve VA-06 kapatılmıştır. |

**Ek NHANES modülleri (keşfedildi, erişilebilir, tümü 12 döngüde):** WHQ (kilo geçmişi — kullanıldı), PAQ (aktivite), RXQ_RX (reçete), DSQTOT (takviye), DR1TOT (diyet), BPX (kan basıncı), SLQ (uyku), DIQ, SMQ, MCQ. **Dış API'ler çalışıyor:** Dünya Bankası (kullanıldı), Eurostat EHIS, CDC BRFSS (Socrata).

## Küresel panel — `veri/kuresel/`

| Dosya | İçerik |
|---|---|
| `who_bmi.parquet` | WHO GHO (NCD-RisC): 202 ülke × cinsiyet × yıl 1975–2024; ortalama BMI, ≥25, ≥30, <18.5 |
| `who_bmi_lognormal.parquet` | + lognormal-türetilmiş σ ve medyan (ABD'de NHANES ham veriyle doğrulandı) |
| `fao_arz.parquet` | FAOSTAT FBS geniş: 188 ülke × yıl 1961–2023 × 15 kalem × 3 element |
| `panel.parquet` | **Birleşik: 7 770 ülke-yıl × 60** |

**Erişilemeyenler:** NCD-RisC doğrudan (WAF 421 — ≥35/≥40 prevalansları orada), IAEA DLW (başvuru), UK Biobank/MESA/Framingham/CHNS/KNHANES (kayıt).

**NHANES lab dönemleri (⚠ seküler analiz için):** 1988–94 (NHANES III, Hitachi) · 1999–2016 (Beckman) · 2017+ (Roche). Elektrolit, enzim, BUN her geçişte basamak yapıyor. **HbA1c (NGSP) ve TG/GGT dönemler arası tutarlı.** CRP 1988–94 kullanılamaz (tespit sınırı).

## Birleşik veri tabanı — `veri/birlesik/`

**`nhanes_birlesik.parquet`** — 128 809 kişi-döngü × 56 sütun, 12 döngü (1999–2023), tek harmonize tablo.

| Blok | Sütunlar |
|---|---|
| Tasarım | `SEQN DONGU ORTA_NOKTA TABAKA PSU W_MEC W_ACLIK` |
| Demografi | `CINSIYET YAS ETNIK GEBE YOKSULLUK_ORANI` |
| Antropometri | `BMI KILO BOY BEL BMI_SINIF` |
| DXA (1999–2006, 2011–18) | `DXA_YAG_G DXA_YAG_PCT DXA_YAGSIZ_G DXA_GOVDE_YAG_G DXA_GOVDE_YAG_PCT` |
| Biyokimya profili (BIOPRO) | `URIK_ASIT OZMOLALITE SODYUM POTASYUM KLORUR BIKARBONAT GLUKOZ_RASTGELE TG_RASTGELE KOL_RASTGELE ALT AST GGT ALP LDH ALBUMIN TOTAL_PROTEIN GLOBULIN BUN KREATININ BILIRUBIN KALSIYUM FOSFOR DEMIR` |
| Açlık alt örneklemi | `GLUKOZ_ACLIK INSULIN TG_ACLIK LDL HOMA_IR TG_HDL` |
| Lipid / inflamasyon / glisemi | `HDL TOTAL_KOL CRP_MGL CRP_KAYNAK HBA1C` |

**Harmonizasyon** ([degisken_sozlugu.csv](veri/birlesik/degisken_sozlugu.csv)): HDL üç ad (LBDHDL/LBXHDD/LBDHDD), CRP mg/dL×10→mg/L + hs-CRP, insülin GLU→INS dosya geçişi, TG 2021-23 adı LBXTLG, DXA çoklu imputasyonda `_MULT_==1`. Dosya adları **sorgulanarak** bulundu ([nhanes_dosya_haritasi.csv](cikti/nhanes_dosya_haritasi.csv)), hafızadan değil.

**Bilinen boşluklar (gerçek):** DXA 2007–10 ve 2021–23 yok; CRP 2011–14 ölçülmedi.

**⚠ Assay uyarısı:** 2017–18'de biyokimya analizörü değişti → elektrolitler/ozmolalite/ürik asitte basamak. **Seküler analizlerde 1999–2016 ile doğrula.** Glukoz (2005/07) ve insülin (2003–04) yöntem değişimleri için NHANES crosswalk denklemleri henüz uygulanmadı.

## `nhanes.py` — eski NHANES yükleyicileri

| Fonksiyon | Kaynak | Doğrulanmış ayrıntı |
|---|---|---|
| `nhanes3_yukle()` | `adult.dat` + `exam.dat` (sabit-genişlik) | BMPBMI 8888 sentinel → dışla; HSAGEU==2 (yıl); SDPPHASE faz |
| `nhanes2_yukle()` | tape 5301 | **Cinsiyet konum 55** (255 yanlış); kg×100 @412, cm×10 @418; gebelik yok |
| `nhanes1_yukle()` | tape 4111 | Ağırlık N1BM0176 (loc 1-65); kg×100 @260, cm×10 @266; gebelik yok |

## Sıradaki

| ID | İş |
|---|---|
| VA-02d | Yaşa standardizasyon (döngüler arası yaş yapısı kontrolü) |
| VA-03 | Hall dinamik modeli üzerinden enerji dengesizliği hesabı |
| VA-07 | Fruktoz maruziyetinin valide biyobelirteç taraması |
