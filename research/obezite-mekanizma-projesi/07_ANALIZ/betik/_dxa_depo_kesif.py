"""VA-22 hazırlığı: DXA visseral/subkutan değişkenleri — kapsam, birim, dağılım."""
import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"
BIRLESIK = nh.KOK / "veri" / "birlesik"

vu = pd.read_parquet(GENIS / "vucut.parquet")
print(f"vucut: {vu.shape[0]:,} × {vu.shape[1]}")

HEDEF = ["DXXVFATM", "DXXVFATV", "DXXVFATA", "DXXSATM", "DXXSATV", "DXXSATA",
         "DXXTATM", "DXXTATV", "DXXANFM", "DXXANLM", "DXXGYFM", "DXXGYLM",
         "DXXAGRAT", "DXXAPFAT", "DXXGPFAT", "DXXAGST"]

print("\n=== DEPO DEĞİŞKENLERİ ===")
for c in HEDEF:
    if c not in vu.columns:
        print(f"  {c:10s} — tabloda yok"); continue
    g = vu[c].notna()
    if not g.any():
        print(f"  {c:10s} — hep boş"); continue
    d = sorted(vu.loc[g, "DONGU"].unique())
    s = vu.loc[g, c]
    print(f"  {c:10s} n={int(g.sum()):>6,}  {d[0]} → {d[-1]} ({len(d)} döngü)  "
          f"medyan={s.median():9.1f}  IQR=[{s.quantile(.25):.0f}, {s.quantile(.75):.0f}]  "
          f"maks={s.max():.0f}")

# Durum bayrağı (geçerli tarama)
for c in ("DXXAGST", "DXAFMRST", "DXASPNST"):
    if c in vu.columns and vu[c].notna().any():
        print(f"\n  {c} dağılımı: {vu[c].value_counts().head(5).to_dict()}")

# Çekirdekle birleştir
vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                     columns=["SEQN", "DONGU", "BMI", "YAS", "CINSIYET", "GEBE",
                              "W_MEC", "DXA_YAG_G", "DXA_YAG_PCT", "KANONIK_SERI"])
m = vt.merge(vu[["SEQN"] + [c for c in HEDEF if c in vu.columns]], on="SEQN", how="inner")
a = m[(m.YAS >= 20) & (m.YAS <= 74) & (m.GEBE != 1) & m.BMI.notna()
      & m.DXXVFATM.notna() & m.DXXSATM.notna()]
print(f"\n=== ANALİTİK ÖRNEKLEM ===")
print(f"  n={len(a):,}   döngüler: {sorted(a.DONGU.unique())}")
print(f"  visseral medyan {a.DXXVFATM.median():.0f} g   subkutan medyan {a.DXXSATM.median():.0f} g")
print(f"  V/S oranı medyan: {(a.DXXVFATM / a.DXXSATM).median():.3f}")

print("\n  BMI dilimine göre (ham, ağırlıksız):")
print(f"  {'BMI':>10s} {'n':>6s} {'VİS ort':>9s} {'VİS SD':>8s} {'SUB ort':>9s} {'SUB SD':>8s} {'V/S':>6s}")
for ad, (lo, hi) in {"<25": (0, 25), "25-30": (25, 30), "30-35": (30, 35),
                     "35-40": (35, 40), "≥40": (40, 100)}.items():
    g = a[(a.BMI >= lo) & (a.BMI < hi)]
    if len(g) < 50:
        continue
    print(f"  {ad:>10s} {len(g):>6,} {g.DXXVFATM.mean():>9.0f} {g.DXXVFATM.std():>8.0f} "
          f"{g.DXXSATM.mean():>9.0f} {g.DXXSATM.std():>8.0f} "
          f"{(g.DXXVFATM / g.DXXSATM).median():>6.3f}")
