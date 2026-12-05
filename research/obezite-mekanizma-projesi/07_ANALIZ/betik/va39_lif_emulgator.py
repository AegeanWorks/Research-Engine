"""
VA-39: LİF (BAĞIRSAK ZIRHI) × BMI DOZ-YANIT TESTİ + 
       EMÜLGATÖR COĞRAFİ GRADYAN (Z3) TESTİ
==============================================================

§8 zorunlu analiz öncesi plan
------------------------------

**Birincil sonlanım 1 (Z4 — Lif koruması):**
  NHANES 2003–2023'te diyet lifi yoğunluğu (g/1000 kcal) ile BMI
  arasındaki kesitsel doz-yanıt ilişkisi. Beş lif yoğunluğu
  beşliğinde ağırlıklı ortalama BMI.

**Birincil sonlanım 2 (Z3 — Emülgatör coğrafi gradyan):**
  Open Food Facts'ten 6 ülkedeki Polisorbat 80 ve CMC kullanım
  oranı ile o ülkelerin NCD-RisC obezite prevalansı korelasyonu.

**Önceden yazılmış yorum kuralı:**
  - Lif: monoton negatif gradyan (yüksek lif → düşük BMI)
    VE en düşük ile en yüksek beşlik arasında ≥1.0 kg/m² fark
    → Z4 "+"
  - Emülgatör: Pearson r > 0.7 → Z3 "+"

**Sınırlamalar:**
  1. Kesitsel — ters nedensellik mümkün
  2. Öz-bildirimli 24 saat hatırlama
  3. Open Food Facts: ürün sayısı ≠ tüketim miktarı
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import pandas as pd
import numpy as np
import nhanes as nh

# ══════════════════════════════════════════════════════════════════
# BÖLÜM 1: LİF × BMI DOZ-YANIT (Z4)
# ══════════════════════════════════════════════════════════════════

ana = pd.read_parquet("veri/birlesik/nhanes_birlesik.parquet")
diyet = pd.read_parquet("veri/genis/diyet.parquet")

cols_ana = ["SEQN", "YAS", "CINSIYET", "BMI", "W_MEC", "PSU", "TABAKA"]
ana_s = ana[cols_ana].dropna(subset=["BMI", "W_MEC"])

# Diyet: toplam kcal, lif, protein, şeker
diyet_cols = ["SEQN", "DONGU", "ORTA_NOKTA"]
for c in ["DR1TKCAL", "DR1TFIBE", "DR1TPROT", "DR1TSUGR", "DR1TCARB", "DR1TFAT"]:
    if c in diyet.columns:
        diyet_cols.append(c)

diyet_s = diyet[diyet_cols].copy()
diyet_s = diyet_s.dropna(subset=["DR1TKCAL", "DR1TFIBE"])
diyet_s = diyet_s[diyet_s.DR1TKCAL > 500]

# Lif yoğunluğu (g/1000 kcal)
diyet_s["LIF_YOGUNLUK"] = diyet_s["DR1TFIBE"] / diyet_s["DR1TKCAL"] * 1000

df = ana_s.merge(diyet_s, on="SEQN", how="inner")

# 2003+ (AMPM sonrası)
AMPM_ONCESI = ["1999-2000", "2001-2002"]
df = df[~df.DONGU.isin(AMPM_ONCESI)]

print("=" * 70)
print("VA-39: LİF (BAĞIRSAK ZIRHI) × BMI DOZ-YANIT + EMÜLGATÖR Z3")
print("=" * 70)
print(f"\nAnalitik n: {len(df):,}")

# Lif yoğunluğu beşlikleri
df["LIF_Q"] = pd.qcut(df["LIF_YOGUNLUK"], 5, labels=False) + 1

print("\n" + "=" * 70)
print("BİRİNCİL 1 — Z4: BMI × Lif Yoğunluğu Beşlikleri")
print("=" * 70)

for q in range(1, 6):
    mask = df["LIF_Q"] == q
    sub = df[mask]
    w = sub["W_MEC"]
    w_sum = w.sum()
    if w_sum == 0:
        continue
    bmi_w = np.average(sub["BMI"], weights=w)
    lif_w = np.average(sub["LIF_YOGUNLUK"], weights=w)
    kcal_w = np.average(sub["DR1TKCAL"], weights=w)
    n = len(sub)
    print(f"   Q{q}   n={n:>6}   lif/1000kcal={lif_w:>6.2f}   "
          f"ağ.BMI={bmi_w:>6.2f}   ağ.kcal={kcal_w:>6.0f}")

# WLS regresyon
import statsmodels.api as sm

X = df[["LIF_YOGUNLUK", "DR1TKCAL"]].copy()
X["YAS"] = df["YAS"]
X["KADIN"] = (df["CINSIYET"] == 2).astype(int)
X = sm.add_constant(X)
y = df["BMI"]
w = df["W_MEC"]

model = sm.WLS(y, X, weights=w).fit()
print(f"\n  WLS Regresyon (BMI ~ Lif + kcal + Yaş + Kadın):")
print(f"  Lif katsayısı = {model.params['LIF_YOGUNLUK']:.4f}  "
      f"p = {model.pvalues['LIF_YOGUNLUK']:.6f}")
print(f"  kcal katsayısı = {model.params['DR1TKCAL']:.6f}  "
      f"p = {model.pvalues['DR1TKCAL']:.6f}")

# ══════════════════════════════════════════════════════════════════
# BÖLÜM 2: EMÜLGATÖR × OBEZİTE COĞRAFİ GRADYAN (Z3)
# ══════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("BİRİNCİL 2 — Z3: Emülgatör Kullanımı × Obezite Prevalansı (Ülke)")
print("=" * 70)

# Open Food Facts emülgatör verisini yükle
off_path = nh.KOK / "veri" / "dis2" / "off_katki_oran.parquet"
if off_path.exists():
    off = pd.read_parquet(off_path)
    
    # Hedef emülgatörler
    emulgatörler = ["en:e433", "en:e466", "en:e471"]  # P80, CMC, mono/digliseritler
    
    em_df = off[off["katki_kodu"].isin(emulgatörler)].copy()
    
    # Ülke bazında toplam emülgatör oranı
    em_country = em_df.groupby("ulke").agg(
        emulgator_oran=("oran_bin", "sum"),
    ).reset_index()
    
    # NCD-RisC obezite verisini yükle (2022 yetişkin kadın prevalansı)
    ncd_path = nh.KOK / "veri" / "dis" / "ncdrisc_yas_kadin.parquet"
    if ncd_path.exists():
        ncd = pd.read_parquet(ncd_path)
        ob_col = "Prevalence of BMI>=30 kg/m² (obesity)"
        ncd_latest = ncd[ncd["Year"] == 2022].groupby("Country/Region/World")[ob_col].mean().reset_index()
        
        # Ülke eşleştirme
        ulke_map = {
            "united-states": "United States of America",
            "france": "France",
            "germany": "Germany",
            "united-kingdom": "United Kingdom",
            "spain": "Spain",
            "turkey": "Turkiye"
        }
        
        em_country["ncdrisc_name"] = em_country["ulke"].map(ulke_map)
        
        # Birleştir
        merged = em_country.merge(ncd_latest, left_on="ncdrisc_name", right_on="Country/Region/World", how="inner")
        
        print(f"\n  Kullanılan obezite göstergesi: {ob_col} (2022 ortalama)")
        print(f"\n  {'Ülke':<20} {'Emülgatör(‰)':<15} {'Obezite(%)':<15}")
        print("  " + "-" * 50)
        for _, row in merged.sort_values("emulgator_oran", ascending=False).iterrows():
            print(f"  {row['ulke']:<20} {row['emulgator_oran']:>10.2f}     {row[ob_col]*100:>10.1f}%")
        
        # Korelasyon
        from scipy import stats
        if len(merged) >= 4:
            r, p = stats.pearsonr(merged["emulgator_oran"], merged[ob_col])
            print(f"\n  Tüm 6 Ülke: Pearson r = {r:.4f}   p = {p:.4f}   n = {len(merged)}")
            
            # Batı ülkeleri (5 ülke)
            west = merged[merged["ulke"] != "turkey"]
            r_w, p_w = stats.pearsonr(west["emulgator_oran"], west[ob_col])
            print(f"  5 Batı Ülkesi: Pearson r = {r_w:.4f}   p = {p_w:.4f}   n = {len(west)}")
    else:
        print("  ⚠ NCD-RisC verisi bulunamadı")
else:
    print("  ⚠ Open Food Facts verisi bulunamadı")

# ══════════════════════════════════════════════════════════════════
# BÖLÜM 3: LİF SEKÜLERİ EĞİLİMİ (Z1)
# ══════════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("İKİNCİL — Z1: Lif Yoğunluğunun Seküler Eğilimi (2003-2023)")
print("=" * 70)

for d in sorted(df.DONGU.unique()):
    sub = df[df.DONGU == d]
    w = sub["W_MEC"]
    if w.sum() == 0:
        continue
    lif_w = np.average(sub["LIF_YOGUNLUK"], weights=w)
    bmi_w = np.average(sub["BMI"], weights=w)
    n = len(sub)
    print(f"  {d:<18} n={n:>5}   lif/1000kcal={lif_w:.2f}   BMI={bmi_w:.2f}")

# Seküler eğilim
X2 = sm.add_constant(df[["ORTA_NOKTA", "YAS"]].assign(KADIN=(df.CINSIYET == 2).astype(int)))
y2 = df["LIF_YOGUNLUK"]
mod2 = sm.WLS(y2, X2, weights=df["W_MEC"]).fit()
slope = mod2.params["ORTA_NOKTA"]
pval = mod2.pvalues["ORTA_NOKTA"]
baseline = df["LIF_YOGUNLUK"].mean()
pct_10y = slope * 10 / baseline * 100
print(f"\n  Eğilim: {pct_10y:+.2f} %/10 yıl   p={pval:.4f}")

# Çıktı
out = df.groupby("LIF_Q").apply(
    lambda g: pd.Series({
        "n": len(g),
        "lif_yogunluk": np.average(g["LIF_YOGUNLUK"], weights=g["W_MEC"]),
        "bmi": np.average(g["BMI"], weights=g["W_MEC"]),
        "kcal": np.average(g["DR1TKCAL"], weights=g["W_MEC"]),
    })
).reset_index()

out_path = pathlib.Path("cikti/va39_lif_emulgator.csv")
out.to_csv(out_path, index=False)
print(f"\nÇıktı: {out_path.resolve()}")
