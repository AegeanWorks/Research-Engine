# VA-04 · KÜRESEL PANEL: DAĞILIM GENİŞLEMESİ EVRENSEL Mİ? — ANALİZ RAPORU

**Tarih:** 2026-09-21 · **Kanıt kodu:** D9/E1 (ekolojik, ülke düzeyi, modellenmiş tahminler)
**Veri:** WHO GHO (NCD-RisC tahminleri) — 202 ülke × cinsiyet × yıl 1975–2024 · FAOSTAT Gıda Denge Tabloları — 188 ülke × yıl 1961–2023 · Panel: **7 770 ülke-yıl, 184 ülke**
**Betikler:** [kuresel_panel_kur.py](betik/kuresel_panel_kur.py) · [va04](betik/va04_kuresel_dispersiyon.py) · [va04b](betik/va04b_lognormal_kontrol.py) · [va04c](betik/va04c_q3_lognormal.py)

---

## 0. KAYNAK TARAMASI — ne bulundu, ne bulunamadı

| Kaynak | Durum | Not |
|---|---|---|
| **WHO GHO API** | ✅ açık | NCD-RisC'in ülke tahminlerini taşıyor: ortalama BMI, ≥25, ≥30, <18.5 |
| **FAOSTAT FBS** | ✅ açık, toplu zip | 1961–2013 tarihsel + 2010+ yeni metodoloji; ISO3 yok → M49 ile eşlendi |
| **OWID** | ✅ açık | WHO/NCD-RisC'in aynası; kullanılmadı (kaynağa gidildi) |
| NCD-RisC doğrudan | ✗ WAF (421) | ≥35/≥40 prevalansları burada; WHO'da yok |
| **NHANES III lab.dat** | ✅ açık, 58 MB | 1988–94 serum — **henüz işlenmedi** → VA-05 |
| IAEA DLW veri tabanı | ✗ başvuru gerekli | H32 kaynağı; erişilemez |
| UK Biobank, MESA, Framingham, CHNS, KNHANES | ✗ kayıt/başvuru | Tam açık değil |

## 1. YÖNTEM — ve önceden koyulan kontrolün ne yakaladığı

**Soru (Q3, birincil):** [VA-02](VA02-RAPOR.md)'nin ABD bulgusu — üst kuyruk medyandan 2–3 kat hızlı, dağılım genişliyor — **küresel mi?**

Ülke düzeyi mikroveri yok; ama her ülke-yıl için ortalama μ ve prevalans (≥25, ≥30) var. Bunlardan dağılım SD'si **türetilebilir** — eğer dağılım şekli için bir varsayım yapılırsa.

**Önceden yazılan kontrol:** Türetilmiş σ, ABD'de NHANES ham σ'yı ([VA-02](VA02-RAPOR.md)) izlemeli. İzlemiyorsa yöntem geçersiz.

| Deneme | Varsayım | ABD Δσ 1980→2016 (türetilmiş) | NHANES ham | Karar |
|---|---|---|---|---|
| **1 (va04)** | Normal; σ = (30−μ)/Φ⁻¹(1−P30) | **−0.30** (4.10→3.80) | **+2.2** | **ÇÖKTÜ** — μ eşiğe yaklaşırken sağ çarpıklık normal yaklaşımı kırıyor |
| **2 (va04b)** | Lognormal; μ + P25 + P30 birlikte, en küçük kareler | **+2.23** (4.45→6.68) | **+2.2** | **GEÇTİ** — yön ve büyüklük birebir |

ABD kontrolü, lognormal türetilmiş σ için yıl yıl:

| Yıl | σ_LN | NHANES ham σ | medyan_LN | NHANES ham medyan |
|---|---|---|---|---|
| 1980 | 4.45 | ≈4.9 | 24.8 | ≈24.5 |
| 1990 | 5.35 | ≈5.7 | 25.7 | ≈25.5 |
| 2000 | 6.24 | ≈6.4 | 26.8 | ≈26.9 |
| 2010 | 6.54 | ≈6.8 | 27.8 | ≈27.7 |
| 2016 | 6.68 | ≈7.1 | 28.2 | ≈28.3 |

> Normal varsayımıyla Q3 "σ, ülkelerin %58.6'sında arttı" demişti — **yanlış bir yöntemden çıkan anlamsız bir sayı**. Kontrol olmasaydı rapor edilecekti. GUIDELINE §8 madde 3'ün değeri tam olarak bu.

## 2. Q3 — SONUÇ: GENİŞLEME KÜRESEL

**1980 → 2016, ortalama BMI'sı >0.5 artan 186 ülke** (190'ın 186'sı):

| Ölçü | Sonuç |
|---|---|
| **σ artan ülke** | **%86.0** |
| CV (göreli dispersiyon) artan | %68.8 — çoğunda **yalnızca ölçek değil** |
| Δσ medyan | **+0.94** [IQR +0.37, +1.75] |
| Δσ/Δμ medyan | 0.32 [0.13, 0.60] — ABD **0.60** (üst çeyrek) |
| (ortalama − medyan) artan | %79 — sağ çarpıklık artıyor |

**Önceden yazılan yorum kuralı:** >%80 → *"genişleme küresel epideminin biçimi; VA-02 genelleşir"*. **%86 → kural karşılandı.**

### Başlangıç BMI'ye göre gradyan — pozitif geri besleme imzası

| 1980 BMI üçlüsü | n | σ↑ | CV↑ | Δσ med | Δμ med | Δσ/Δμ med |
|---|---|---|---|---|---|---|
| Düşük | 62 | %82 | %58 | +0.74 | +3.40 | 0.22 |
| Orta | 62 | %82 | %65 | +0.96 | +3.45 | 0.28 |
| **Yüksek** | 62 | **%94** | **%84** | **+1.09** | +2.40 | **0.53** |

> 1980'de zaten ağır olan ülkelerde ortalama **daha az** arttı ama dağılım **daha çok** genişledi. Genişleme, adipozite arttıkça **hızlanıyor**. Bu, [VA-02 §7](VA02-RAPOR.md)'de aday olarak yazılan **pozitif geri besleme** sınıfının ülkeler-arası imzası.

### İstisnalar — açıklanması gereken

σ **azalan** ülkeler (n≈26): Solomon Adaları, Papua Yeni Gine, Bosna, Umman, Moldova, **Güney Kore**, Burundi, Cibuti. Kore dikkat çekici: BMI 21.2→23.8, ama σ **−0.65** — rijit kaymaya en yakın büyük ülke. Doğu Asya'nın ayrı bir desen izleyip izlemediği → VA-04d.
Uç genişleyenler: Saint Lucia (Δσ +12.8 — sınır değer, ihtiyatla), Eswatini, Jamaika, Güney Afrika — Karayip ve Güney Afrika.

## 3. Q2 — GIDA ARZI DEĞİŞİMİ BMI DEĞİŞİMİNİ ÖNGÖRMÜYOR

Ülke düzeyi Δ(1980→2013), n=139:

| Maruziyet Δ | r ile ΔBMI | r ile Δσ |
|---|---|---|
| Alkol kcal | **+0.29** | +0.04 |
| Toplam kcal | +0.25 | 0.00 |
| Toplam protein g | +0.23 | +0.07 |
| Hayvansal yağ kcal | +0.18 | −0.04 |
| **Şeker & tatlandırıcı kcal** | **+0.13** | **−0.06** |
| **Bitkisel yağ kcal** | **−0.07** | **−0.08** |

Çok değişkenli (standardize, HC1): ΔBMI için **yalnızca alkol** anlamlı (β*=+0.24, p=0.010), R²=0.16. **Δσ için hiçbir gıda kalemi anlamlı değil** (R²=0.09); tek öngörücü **başlangıç BMI** (β*=+0.31, p=0.002).

> **[H02](../03_HIPOTEZLER/aday-mekanizma-envanteri.md) (bitkisel yağ) ve [H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md) (şeker) ülkeler-arası Z3 testini geçemedi.** Bitkisel yağ arzı artışı ile BMI artışı arasındaki korelasyon **negatif** (−0.07). Şeker +0.13, çok değişkenlide sıfır.
> **Ve dispersiyonu hiçbir gıda arzı değişimi öngörmüyor** — yalnızca ülkenin nereden başladığı. Bu, genişlemenin dışsal bir maruziyet gradyanından değil, **içsel bir dinamikten** geldiğine işaret ediyor.

**Sınırlamalar (önceden):** ekolojik; FAO arz ≠ alım; 33 yıllık kaba delta; gelişmişlikle karıştırıcı (zenginleşen ülkeler her şeyi aynı anda değiştirir); alkol korelasyonu muhtemelen gelişmişlik vekili.

## 4. Q1 — YENİDEN YORUMLANDI: KIRILMA KUYRUKTAYDI, ORTALAMADA DEĞİL

2 parçalı kırık çizgi, ortalama BMI serisi, 184 ülke: "kırılma" yılı medyanı **2001** [IQR 1994–2005]; hızlanma medyanı **0.74** — yani çoğu ülkede ikinci parça **daha yavaş** (plato). ABD: 2006, yavaşlama.

> Ortalama BMI'de 1980'lerde keskin kırılma **yok** — ne NCD-RisC'te ne ham NHANES'te (Tur 01: BMI 1976-80→1988-94 ~0.09/yıl, sonra ~0.12/yıl — düzgün). [Tur 01](../01_SORULAR/tur-01-cerceve.md)'deki 6.7× hızlanma **obezite prevalansındaydı** — eşik ölçüsü, kuyruğa duyarlı.
> **Kırılma, ortalamanın değil kuyruğun olayıydı.** VA-02'yle tam uyumlu: epidemi baştan beri bir dispersiyon fenomeni.

## 5. PROJEYE NE SÖYLÜYOR

1. **VA-02 genelleşti.** Genişleme ABD'ye özgü değil; 186 ülkenin %86'sında. **Küresel epideminin biçimi bu.**
2. **Pozitif geri besleme imzası ülkeler arasında da var:** ağır başlayan ülkeler daha çok genişliyor; dispersiyonu gıda arzı değil, başlangıç adipozitesi öngörüyor.
3. **H02 ve H03, Z3'te başarısız.** İki ana diyet adayı, ülkeler-arası gradyan testini geçemedi. Z3 skorları `−` (ekolojik uyarıyla).
4. **GUIDELINE Z7'ye ek:** aday sürücü, genişlemenin **küresel** ve **başlangıç adipozitesiyle orantılı** olduğunu açıklamalı.
5. **Metodolojik:** NCD-RisC modellenmiş prevalansları dağılım şekli bilgisi **taşıyor** — ama yalnızca lognormal + çoklu eşikle çıkarılabiliyor. Normal yaklaşım ABD'de tam ters sonuç veriyor.

## 6. SINIRLAMALAR

1. **D9 — ekolojik.** Ülke düzeyi; bireysel çıkarım yapılamaz.
2. **NCD-RisC tahminleri modellenmiş**, ham değil. Hiyerarşik düzgünleştirme ülke içi değişimi küçültebilir — ABD kontrolü bunun büyük olmadığını gösteriyor ama diğer ülkeler için garanti değil.
3. Lognormal varsayımı: ABD'de doğrulandı; farklı şekilli dağılımlarda (ör. bimodal) yanlı olabilir.
4. FAO arzı israf/atık düzeltmesiz; ülke içi dağılımı yok.
5. 1980 başlangıç noktası NCD-RisC'in 1975'ten ekstrapolasyonuna dayanıyor — erken yıllar en az güvenilir.
6. Δσ en yüksek 8'de küçük ada ülkeleri var (LCA Δσ=12.8) — modelin kararsız olduğu sınır değerler; oranlar bunları dışlasa da sonuç değişmiyor (%86 → medyan hesabı sağlam).

## 6b. VA-04f — GELİŞMİŞLİK KONTROLÜ (2026-09-22)

**Ek veri:** Dünya Bankası API — GDP/kişi (sabit 2015 USD), kentleşme %. n=127 ülke (FAO ∩ WHO ∩ WB, 1980 & 2013 tam). **Betik:** [va04f_gdp_kontrol.py](betik/va04f_gdp_kontrol.py)

| ΔBMI modeli | R² | Gıda kalemleri | Alkol | Gelişmişlik |
|---|---|---|---|---|
| Gıda yalnız | 0.17 | hepsi null | **+0.26** (p=0.008) | — |
| **+ gelişmişlik** | **0.32** | **hepsi null** (şeker +0.04, bitkisel yağ +0.11, toplam kcal −0.02) | +0.19 (p=0.04, zayıfladı) | **Δln GDP −0.25** (p=0.005) · lnGDP₁₉₈₀ −0.33 · kent₁₉₈₀ −0.32 · BMI₁₉₈₀ **+0.33** |
| Gelişmişlik yalnız | 0.24 | — | — | benzer |

| Δσ modeli | R² | Sonuç |
|---|---|---|
| + gelişmişlik | 0.15 | **Hiçbir gıda kalemi, hiçbir gelişmişlik değişkeni anlamlı değil.** BMI₁₉₈₀ +0.20 (p=0.08) tek sınırda |

> **Gıda arzı, gelişmişlik kontrolünden sonra da null.** Alkol etkisi yarıya iniyor (gelişmişlik vekiliymiş — kısmen). **Gelişmişlik şaşırtıcı yönde:** 1980–2013'te GDP'si daha çok büyüyen ülkeler **daha az** BMI artışı yaşamış; 1980'de zengin/kentli olanlar da daha az. Bu **doyma**: zaten ilerlemiş ülkeler tavana yakın. BMI₁₉₈₀ GDP kontrol edilince pozitife dönüyor (baskılama etkisi).
> **Dispersiyonu hâlâ hiçbir şey öngörmüyor** — ne gıda, ne GDP, ne kentleşme. Genişleme, ülkenin nereden başladığı dışında dışsal hiçbir değişkenle ilişkili değil. İçsel dinamik yorumu güçlendi.

## 7. AÇILAN İŞLER

| ID | İş |
|---|---|
| **VA-05** | NHANES III lab.dat (1988–94 serum) — VA-03'ü kırılma sonrası ilk on yıla uzatır. Dosya indirilebilir, altyapı hazır |
| VA-04d | Doğu Asya (KOR, JPN, CHN) neden farklı — rijit kayma mı? Cinsiyete göre tekrar |
| VA-04e | NCD-RisC ≥35/≥40 prevalansları (WAF aşılırsa) — lognormal varsayımından bağımsız kuyruk testi |
| VA-04f | Q2'yi gelişmişlik (GDP, kentleşme) kontrolüyle tekrar — Dünya Bankası API açık |

## 8. ÜRETİLEN DOSYALAR

| Dosya | İçerik |
|---|---|
| `veri/kuresel/who_bmi.parquet` | WHO GHO: 30 043 satır (ülke × cinsiyet × yıl) |
| `veri/kuresel/who_bmi_lognormal.parquet` | + lognormal σ ve medyan |
| `veri/kuresel/fao_arz.parquet` | FAOSTAT geniş: 10 020 ülke-yıl × 45 kalem |
| `veri/kuresel/panel.parquet` | **Birleşik panel: 7 770 ülke-yıl × 60** |
| `cikti/va04c_q3_lognormal_ulke.csv` | Ülke başına Δμ, Δσ, ΔCV, oran |
| `cikti/va04c_q2_ulke.csv` | Ülke başına arz Δ ve BMI/σ Δ |
| `cikti/va04_q1_kirilma.csv` | Kırık çizgi sonuçları |
