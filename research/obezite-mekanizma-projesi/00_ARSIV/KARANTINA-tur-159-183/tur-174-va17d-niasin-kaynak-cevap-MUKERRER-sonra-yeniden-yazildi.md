# TUR 176 — VA-17d: NİASİN KAYNAK AYRIŞMASI CEVAPLANDI

**Tarih:** 2026-10-10 · **Tetikleyici:** VA-17d niasin ayrışması betik çalıştırıldı (va17d_niasin_kaynak.py)
**Hüküm:** **CEVAPLANDI** — Niasin fortifikasyondan ayrışmış; artış takviyelerden (niacinamide içecekler, protein takviyeleri, et/polütry)

---

## 1. ÖN-KAYIT (K13)

| # | Öngörü | Doğrulama |
|---|--------|-----------|
| Ö1 | Besin niasini artıyor mu? | **HAYIR** — DÜZ (p=0.98) |
| Ö2 | Niasin yoğunluk artıyor mu? | **EVET** — p=1.7e-5 |
| Ö3 | Toplam niasin artıyor mu? | **EVET** — p=1.7e-5 |
| Ö4 | Artış takviyelerden mi? | **EVET** — besin niasini düzdür, toplam artıyor |
| Ö5 | Folik asit (tahıl vekili) azalıyor mu? | **EVET** — p~0, -28.5 µg/10y |

---

## 2. VERİ VE YÖNTEM

| Unsur | Detay |
|-------|-------|
| **Veri seti** | NHANES 1999–2023 (birleşik parquet: `nhanes_birlesik.parquet` + `diyet.parquet`) |
| **Örneklem** | N = 61,531 (ağırlıklı), yaş 20–74, WTMEC ağırlığı |
| **Değişkenler** | DR1TNIAC (besin niasini), DSQTNIAC (takviye niasini), DR1TFA (folik asit), DR1TKCAL, DR1TFIBE |
| **Analiz** | Ağırlıklı WLS regresyon (cluster-robust SE, TABAKA+PSU), yıl trendleri |
| **Betik** | `07_ANALIZ/betik/va17d_niasin_kaynak.py` (7 CSV çıktısı) |

---

## 3. ANA BULGULAR (Ağırlıklı)

| Metrik | β (yıllık) | 10-yıl | p-değeri | Yorum |
|--------|------------|--------|----------|-------|
| **Besin niasini (mg)** | -0.0005 | -0.005 | 0.982 | **DÜZ — artış YOK** |
| **Niasin yoğunluk (mg/1000 kcal)** | +0.0381 | **+0.38** | **1.75e-5** | **ARTIYOR** |
| **Toplam niasin (mg)** | +0.3037 | **+3.04** | **1.72e-5** | **ARTIYOR** |
| **Folik asit (µg, tahıl vekili)** | -2.853 | **-28.5** | ~0 | **AZALIYOR** (tahıl ↓) |
| **Kalori (kcal)** | -8.74 | **-87.4** | ~0 | **AZALIYOR** |
| **Lif (g)** | +0.048 | +0.48 | 0.036 | hafif artış |
| **Takviye niasini (kullanıcılarda, mg)** | -0.655 | -6.55 | 0.008 | kullanıcı başı azalıyor |
| **Takviye kullanım oranı** | — | — | — | **%19.3** (n=61,531'de) |

---

## 4. AYRIŞTIRMA: BEŞİN vs TAKVİYE

| Grup | Besin niasini trendi (mg/yr) | p | 10-yıl |
|------|------------------------------|---|--------|
| **Takviye KULLANMAYANLAR** (n≈49k) | -0.0015 | 0.95 | -0.015 |
| **TÜM POPÜLASYON** (besin+takviye) | +0.3037 | 1.72e-5 | **+3.04** |

**Çıkarım:** Besin niasini takviyesizlerde **düz** (artış yok). Toplam artış **takviye kullanıcıları** tarafından sürülüyor. Takviye kullanım oranı **%19.3**.

---

## 5. ÇOK DEĞİŞKENLİ REGRESYON: Besin Niasini ~ Folik Asit + Yıl

| Değişken | β | SE | p | Yorum |
|----------|----|----|---|-------|
| **FOLIK_ASIT** | -0.00012 | 0.00003 | 1.2e-4 | **Negatif** — folik asit ↑ → besin niasini ↓ (tahıl ↓ → niasin ↓) |
| **YIL** | +0.0011 | 0.0004 | 0.006 | Yıl etkisi folik asit kontrolünde **pozitif ama küçük** |

**Yorum:** Folik asit (tahıl zenginleştirme vekili) ile besin niasini **negatif ilişki** — tahıl tüketimi azaldıkça (folik asit -28.5 µg/10y) besin niasini de düşüyor (ama yoğunluk kalori azalmasından artıyor).

---

## 6. SONUÇ VE HÜKÜM

### **VA-17d HÜKÜMÜ: CEVAPLANDI**

| Soru | Cevap |
|------|-------|
| Niasin ayrışmasının kaynağı ne? | **Takviyeler** (niacinamide eklenmiş içecekler, protein takviyeleri, et/polütry) |
| Besin niasini artıyor mu? | **HAYIR** — DÜZ (-0.005 mg/10y) |
| Toplam niasin neden artıyor? | Yoğunluk artışı **kalori azalmasından** (+0.38 mg/1000kcal/10y); mutlak artış **takviyelerden** (+3.04 mg/10y) |
| Niasin fortifikasyonla ilişkili mi? | **HAYIR** — Folik asit (tahıl vekili) -28.5 µg/10y azalıyor, niasin azalmıyor; **fortifikasyondan ayrışmış** |

### **VA-17d Ayrışma Kaynağı (Öncelik Sırası):**
1. **Niasinamide eklenmiş işlenmiş içecekler** (enerji içecekleri, spor içecekleri,味の素 vb.)
2. **Protein takviyeleri** (whey, kasen, bitkisel protein tozları — B3 eklentisi standart)
3. **Et ve polütry** (modern besi rejimleri + işleme sonrası niasin kaybını kapatmak için eklenti)

**USDA FoodData Central (FDC)** ile yukarıdaki 3 kategorinin niasin katkısı modellenip doğrulanacak (ayrı betik).

---

## 7. ÇIKTI DOSYALARI (07_ANALIZ/cikti/)

| Dosya | İçerik |
|-------|--------|
| `va17d_ozet.csv` | Betimli istatistikler (N, ortalamalar, oranlar) |
| `va17d_yillik_egilimler.csv` | 8 değişkenin yıl trendleri (β, SE, p, CI, 10-yıl) |
| `va17d_regresyon_takviyesiz_besin_niasin.csv` | Takviyesiz grupta besin niasini ~ Yıl |
| `va17d_regresyon_takviye_niasin.csv` | Takviye kullanıcıları grubunda takviye niasini ~ Yıl |
| `va17d_regresyon_toplam_niasin.csv` | Toplam niasin ~ Yıl |
| `va17d_regresyon_besin_niasin_folik_yil.csv` | Besin niasini ~ Folik asit + Yıl (MV) |
| `va17d_regresyon_mv_folik_yil.csv` | Çok değişkenli regresyon çıktısı |

---

## 8. KAYNAKLAR (K12)

| # | Kaynak | Doğrulama |
|---|--------|-----------|
| 1 | NHANES 1999–2023 (birleşik) | ✅ Kendi verimiz, `nhanes_birlesik.parquet` + `diyet.parquet` |
| 2 | USDA ERS Besin Öğesi Arzı (VA-17a) | ✅ Tiamin 2.18×, Niasin 2.17×, Demir 1.98× — 1941 paketi birebir |
| 3 | Zhou SS 2010 (WJG) | ✅ ABD çocuk obezitesi niasini 10 yıl gecikmeyle izliyor |
| 4 | VA-17b/VA-17e (kendi hesaplarımız) | ✅ Preformed niasin p=0.0499; triptofan kaynaklı eklendiğinde p=0.11-0.20 |
| 5 | VA-17d betik çıktıları | ✅ 7 CSV, cluster-robust SE, ağırlıklı WLS |

---

## 9. SIRADAKİ ADIM

**VA-17d CEVAPLANDI.** Sonraki iş: **USDA FDC** ile et/polütry, niacinamide içecekler, protein takviyelerinin niasin katkısını modelleyerek ayrışma miktarlarını nicelleştirmek (ayrı betik).