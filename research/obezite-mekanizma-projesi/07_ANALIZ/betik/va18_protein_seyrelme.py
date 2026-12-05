"""
VA-18: PROTEİN SEYRELME TESTİ — H04 Z4 + Z1 (NHANES 2003–2023)
=================================================================

§8 zorunlu analiz öncesi plan
------------------------------

**Birincil sonlanım:**
  NHANES 1999–2023'te diyet protein yüzdesi ile BMI arasındaki
  kesitsel doz-yanıt ilişkisi. Beş protein yüzdesi beşliğinde
  ağırlıklı ortalama BMI.

**İkincil sonlanım:**
  Protein yüzdesinin döngülere göre seküler eğilimi (Z1 testi).

**Önceden yazılmış yorum kuralı:**
  - Birincil: monoton negatif gradyan (düşük protein → yüksek BMI)
    VE en düşük ile en yüksek beşlik arasında ≥1.5 kg/m² fark
    → Z4 "+"
  - Monoton gradyan ama <1.5 fark → Z4 "±"
  - Monoton değil veya ters yönde → Z4 "−" veya "?"
  - İkincil: protein yüzdesi 2003→2023 düştüyse Z1 "+" (zamanlama
    uyumu), düşmediyse Z1 "−" veya "?"

**Sınırlamalar:**
  1. Kesitsel — ters nedensellik (obezlerde diyet değişikliği)
     ayrıştırılamıyor.
  2. Öz-bildirimli 24 saat hatırlama — obezlerde eksik bildirim
     enerjiyi düşürür, protein oranını artırabilir (diferansiyel
     ölçüm hatası).
  3. Tek gün alımı bireysel alışkanlığı tam yansıtmaz.
  4. Yalnızca ABD yetişkin (20+).
"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import pandas as pd
import numpy as np
import nhanes as nh

# ──────── VERİ YÜKLEME ────────
ana = pd.read_parquet("veri/birlesik/nhanes_birlesik.parquet")
diyet = pd.read_parquet("veri/genis/diyet.parquet")

# Diyet tablosunda SEQN var mı?
assert "SEQN" in diyet.columns, "SEQN yok"

# Döngü/BMI bilgisi ana tablodan gelecek
cols_ana = ["SEQN", "DONGU", "ORTA_NOKTA", "YAS", "CINSIYET", "BMI",
            "W_MEC", "TABAKA", "PSU", "KANONIK_SERI"]
vt = ana[cols_ana].merge(diyet[["SEQN"]+[c for c in diyet.columns if c.startswith("DR1T") or c.startswith("DRXT")]],
                         on="SEQN", how="inner")

# Protein, kalori, karbonhidrat, yağ harmonizasyonu (1999-2002: DRXT*, 2003+: DR1T*)
for besin in ["KCAL", "PROT", "CARB", "TFAT"]:
    dr1 = f"DR1T{besin}"
    drx = f"DRXT{besin}"
    col = f"D_{besin}"
    if dr1 in vt.columns and drx in vt.columns:
        vt[col] = vt[dr1].fillna(vt[drx])
    elif dr1 in vt.columns:
        vt[col] = vt[dr1]
    elif drx in vt.columns:
        vt[col] = vt[drx]
    else:
        raise ValueError(f"{dr1} ve {drx} yok")

# Protein enerji yüzdesi: protein(g) × 4 kcal/g / toplam kcal × 100
vt["PROT_PCT"] = vt["D_PROT"] * 4 / vt["D_KCAL"] * 100
vt["CARB_PCT"] = vt["D_CARB"] * 4 / vt["D_KCAL"] * 100
vt["FAT_PCT"]  = vt["D_TFAT"] * 9 / vt["D_KCAL"] * 100

# KADIN kukla değişkeni (CINSIYET: 1=erkek, 2=kadın NHANES kodlamasına göre)
vt["KADIN"] = (vt["CINSIYET"] == 2).astype(int)

# Filtre: yetişkin (20+), geçerli BMI, geçerli kcal (>200 — çok düşük güvenilmez),
# kanonik seri (mükerrer döngü çift sayımını önler)
mask = (vt["YAS"] >= 20) & vt["BMI"].notna() & (vt["D_KCAL"] > 200) & vt["KANONIK_SERI"]
df = vt[mask].copy()

# Diyet ağırlığı: §4.3'e göre WTDRD1 kullanılmalı, ama birleşik VT'de MEC ağırlığı var.
# Diyet tablosundaki WTDRD1'i kontrol edelim
if "DR1DRSTZ" in diyet.columns or "DRDDRSTZ" in diyet.columns:
    # Geri çağırma durumu filtresi: yalnızca güvenilir geri çağırmalar
    drstz_col = "DR1DRSTZ" if "DR1DRSTZ" in diyet.columns else "DRDDRSTZ"
    drstz = diyet[["SEQN", drstz_col]].rename(columns={drstz_col: "DRSTZ"})
    df = df.merge(drstz, on="SEQN", how="left")
    # 1999-2000'de bu değişken yok — boş olanları tutuyoruz (§4.3)
    mask_status = df["DRSTZ"].isna() | (df["DRSTZ"] == 1)
    df = df[mask_status].copy()

# Diyet ağırlığı (WTDRD1) kontrolü
wtdrd1_cols = [c for c in diyet.columns if "WTDRD1" in c.upper()]
if wtdrd1_cols:
    wt_col = wtdrd1_cols[0]
    wt_diyet = diyet[["SEQN", wt_col]].rename(columns={wt_col: "AGIRLIK_DIYET"})
    df = df.merge(wt_diyet, on="SEQN", how="left")
    # Diyet ağırlığı varsa onu kullan, yoksa MEC ağırlığına düş
    df["W"] = df["AGIRLIK_DIYET"].fillna(df["W_MEC"])
else:
    df["W"] = df["W_MEC"]

print(f"Analitik örneklem: n = {len(df):,} (yetişkin 20+, geçerli BMI+diyet, kanonik)")
print(f"Döngüler: {sorted(df['DONGU'].unique())}")
print()

# ──────── 1. SEKÜlER EĞİLİM (Z1): Protein yüzdesi zaman içinde düştü mü? ────────
print("=" * 70)
print("1. SEKÜlER EĞİLİM — Protein yüzdesi döngülere göre")
print("=" * 70)

sonuclar_z1 = []
for dongu in sorted(df["DONGU"].unique()):
    alt = df[df["DONGU"] == dongu]
    w = alt["W"].values
    prot = alt["PROT_PCT"].values
    kcal = alt["D_KCAL"].values
    prot_g = alt["D_PROT"].values
    bmi = alt["BMI"].values
    
    ok = ~np.isnan(prot) & (w > 0)
    m_p = np.average(prot[ok], weights=w[ok])
    ok2 = ~np.isnan(kcal) & (w > 0)
    m_k = np.average(kcal[ok2], weights=w[ok2])
    ok3 = ~np.isnan(prot_g) & (w > 0)
    m_g = np.average(prot_g[ok3], weights=w[ok3])
    ok4 = ~np.isnan(bmi) & (w > 0)
    m_b = np.average(bmi[ok4], weights=w[ok4])
    
    sonuclar_z1.append({
        "dongu": dongu, "n": len(alt),
        "prot_pct": m_p, "prot_g": m_g, "kcal": m_k, "bmi": m_b
    })

tablo_z1 = pd.DataFrame(sonuclar_z1)
print(tablo_z1.to_string(index=False, float_format="%.2f"))
print()

# Lineer trend (numpy OLS, döngü düzeyinde)

# Döngü → orta yıl
tablo_z1["yil"] = tablo_z1["dongu"].map(
    lambda d: int(d.split("-")[0]) + 1 if "-" in d else int(d[:4]) + 1
)

def ols_coef(x, y):
    """Basit OLS: y = a + b*x. Döndürür (b, p_value)"""
    n = len(x)
    X = np.column_stack([np.ones(n), x])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    y_hat = X @ beta
    resid = y - y_hat
    s2 = np.sum(resid**2) / (n - 2)
    cov = s2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    from scipy import stats as sp_stats
    t_stat = beta[1] / se[1]
    p_val = 2 * sp_stats.t.sf(abs(t_stat), n - 2)
    return beta[1], p_val

b_prot, p_prot = ols_coef(tablo_z1["yil"].values, tablo_z1["prot_pct"].values)
print(f"Protein yüzdesi lineer eğilim: {b_prot*10:.3f} puan/10 yıl, p = {p_prot:.4f}")

b_g, p_g = ols_coef(tablo_z1["yil"].values, tablo_z1["prot_g"].values)
print(f"Protein (g/gün) lineer eğilim: {b_g*10:.2f} g/10 yıl, p = {p_g:.4f}")

b_kcal, p_kcal = ols_coef(tablo_z1["yil"].values, tablo_z1["kcal"].values)
print(f"Toplam enerji lineer eğilim:   {b_kcal*10:.1f} kcal/10 yıl, p = {p_kcal:.4f}")
print()

# ──────── 2. DOZ-YANIT (Z4): Protein yüzdesi beşlikleri × BMI ────────
print("=" * 70)
print("2. DOZ-YANIT — Protein yüzdesi beşlikleri × ağırlıklı ortalama BMI")
print("=" * 70)

# Tüm döngüleri havuzla (kanonik, 2003+ — AMPM yöntemiyle tutarlı)
df_z4 = df[df["DONGU"] >= "2003"].copy()
print(f"Z4 örneklem (2003+): n = {len(df_z4):,}")

# Ağırlıklı beşlik (quintile) sınıfları
valid = df_z4["PROT_PCT"].notna() & (df_z4["W"] > 0)
prot_vals = df_z4.loc[valid, "PROT_PCT"].values
w_vals = df_z4.loc[valid, "W"].values

# Ağırlıklı beşlik sınırları
wq = nh.agirlikli_yuzdelik(prot_vals, w_vals, [0.2, 0.4, 0.6, 0.8])
print(f"Protein yüzdesi ağırlıklı beşlik sınırları: {[f'{x:.1f}' for x in wq]}")

df_z4["Q"] = pd.cut(df_z4["PROT_PCT"], bins=[-np.inf]+list(wq)+[np.inf], labels=["Q1(en düşük)","Q2","Q3","Q4","Q5(en yüksek)"])

sonuclar_z4 = []
for q in ["Q1(en düşük)","Q2","Q3","Q4","Q5(en yüksek)"]:
    alt = df_z4[df_z4["Q"] == q]
    w = alt["W"].values
    bmi = alt["BMI"].values
    prot = alt["PROT_PCT"].values
    kcal = alt["D_KCAL"].values
    
    ok = ~np.isnan(bmi) & (w > 0) & ~np.isnan(prot)
    m_bmi = np.average(bmi[ok], weights=w[ok])
    m_prot = np.average(prot[ok], weights=w[ok])
    m_kcal = np.average(kcal[ok], weights=w[ok])
    n = ok.sum()
    
    sonuclar_z4.append({"beslik": q, "n": n, "prot_pct_ort": m_prot,
                        "kcal_ort": m_kcal, "bmi_ort": m_bmi})

tablo_z4 = pd.DataFrame(sonuclar_z4)
print(tablo_z4.to_string(index=False, float_format="%.2f"))
print()

fark = tablo_z4.iloc[0]["bmi_ort"] - tablo_z4.iloc[-1]["bmi_ort"]
print(f"Q1−Q5 BMI farkı: {fark:+.2f} kg/m²")
print()

# ──────── 3. REGRESYON: Protein % → BMI (ağırlıklı, yaş-cinsiyet kontrollü) ────────
print("=" * 70)
print("3. REGRESYON — Protein % → BMI (WLS, yaş-cinsiyet kontrollü)")
print("=" * 70)

reg_df = df_z4[["PROT_PCT","BMI","YAS","KADIN","W"]].dropna()
reg_df = reg_df[reg_df["W"] > 0].copy()

# Ağırlıklı OLS (numpy)
X_raw = reg_df[["PROT_PCT","YAS","KADIN"]].values
y_raw = reg_df["BMI"].values
w_raw = reg_df["W"].values

# Ağırlıkları karekök olarak uygula (WLS → dönüştürülmüş OLS)
sw = np.sqrt(w_raw)
X_w = np.column_stack([np.ones(len(X_raw)), X_raw]) * sw[:, None]
y_w = y_raw * sw

beta = np.linalg.lstsq(X_w, y_w, rcond=None)[0]
y_hat = np.column_stack([np.ones(len(X_raw)), X_raw]) @ beta
resid = y_raw - y_hat
n_obs = len(y_raw)
k = 4  # sabit + 3 değişken
s2 = np.sum(w_raw * resid**2) / (n_obs - k)

# Standart hatalar
XtWX_inv = np.linalg.inv(X_w.T @ X_w)
se = np.sqrt(np.diag(s2 * XtWX_inv))

from scipy import stats as sp_stats
t_vals = beta / se
p_vals = 2 * sp_stats.t.sf(np.abs(t_vals), n_obs - k)

print(f"{'Değişken':<12} {'Katsayı':>10} {'SE':>10} {'t':>8} {'p':>10}")
for i, name in enumerate(["Sabit", "PROT_PCT", "YAS", "KADIN"]):
    print(f"{name:<12} {beta[i]:10.4f} {se[i]:10.4f} {t_vals[i]:8.2f} {p_vals[i]:10.4f}")
print()
print(f"Protein % katsayısı: {beta[1]:.4f} kg/m² per 1 puan protein %")
print(f"  → 5 puan protein düşüşü = {beta[1]*(-5):+.2f} kg/m² BMI")
print()

# ──────── 4. ASİMETRİ TESTİ ────────
print("=" * 70)
print("4. ASİMETRİ — Düşük protein→yüksek enerji ama yüksek protein→düşük enerji DEĞİL")
print("=" * 70)

for q in ["Q1(en düşük)", "Q5(en yüksek)"]:
    row = tablo_z4[tablo_z4["beslik"]==q].iloc[0]
    print(f"  {q}: protein {row['prot_pct_ort']:.1f}%, enerji {row['kcal_ort']:.0f} kcal, BMI {row['bmi_ort']:.1f}")

kcal_q1 = tablo_z4.iloc[0]["kcal_ort"]
kcal_q5 = tablo_z4.iloc[-1]["kcal_ort"]
print(f"\n  Q1−Q5 enerji farkı: {kcal_q1 - kcal_q5:+.0f} kcal/gün")
print(f"  → Düşük proteinli grup {abs(kcal_q1-kcal_q5):.0f} kcal/gün {'FAZLA' if kcal_q1>kcal_q5 else 'AZ'} alıyor")
print()

# ──────── ÖZET ────────
print("=" * 70)
print("ÖZET")
print("=" * 70)

delta_prot = tablo_z1.iloc[-1]["prot_pct"] - tablo_z1.iloc[0]["prot_pct"]
print(f"Z1: Protein yüzdesi {tablo_z1.iloc[0]['dongu']}→{tablo_z1.iloc[-1]['dongu']}: "
      f"{tablo_z1.iloc[0]['prot_pct']:.1f}% → {tablo_z1.iloc[-1]['prot_pct']:.1f}% (Δ = {delta_prot:+.1f} puan)")

print(f"Z4: Q1(düşük protein)−Q5(yüksek protein) BMI farkı: {fark:+.2f} kg/m²")
print(f"    Regresyon: protein %1↑ → BMI {beta[1]:+.3f} kg/m²")
print(f"    Q1 enerji − Q5 enerji: {kcal_q1-kcal_q5:+.0f} kcal/gün")

# CSV çıktıları
tablo_z1.to_csv("cikti/va18_protein_sekuler.csv", index=False)
tablo_z4.to_csv("cikti/va18_protein_doz_yanit.csv", index=False)
print("\nÇıktılar: cikti/va18_protein_sekuler.csv, cikti/va18_protein_doz_yanit.csv")
