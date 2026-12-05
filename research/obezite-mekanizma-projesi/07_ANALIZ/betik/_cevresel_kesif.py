"""Çevresel tabloda: hangi analit, hangi ağırlık, hangi döngüler? (VA-21 hazırlığı)"""
import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"
df = pd.read_parquet(GENIS / "cevresel.parquet")
print(f"cevresel: {df.shape[0]:,} × {df.shape[1]}")

print("\n=== AĞIRLIK SÜTUNLARI (WT ile başlayan) ===")
agir = sorted(c for c in df.columns if c.startswith("WT"))
for c in agir:
    g = df[c].notna()
    if not g.any():
        continue
    d = sorted(df.loc[g, "DONGU"].unique())
    print(f"  {c:12s} geçerli {int(g.sum()):>7,}   {d[0]} → {d[-1]}  ({len(d)} döngü)")

print("\n=== ANAHTAR ANALİTLER ===")
GRUP = {
    "Ftalat (DEHP)":   ["URXMHP", "URXMOH", "URXMHH", "URXECP", "URXMC1"],
    "Ftalat (diğer)":  ["URXMEP", "URXMBP", "URXMZP", "URXMIB", "URXMHBP", "URXMNP"],
    "Fenoller":        ["URXBPH", "URXTRS", "URXBP3", "URXPPB", "URXMPB", "URXBUP"],
    "PFAS":            ["LBXPFOA", "LBXPFOS", "LBXPFHS", "LBXPFNA"],
    "Metal (kan)":     ["LBXBPB", "LBXBCD", "LBXTHG", "LBXBSE", "LBXBMN"],
    "Tiroid bloke":    ["URXUCL", "URXNO3", "URXSCN", "URXUIO"],
    "Kreatinin":       ["URXUCR"],
}
for grup, kols in GRUP.items():
    print(f"\n  {grup}")
    for c in kols:
        if c not in df.columns:
            print(f"    {c:10s} — tabloda yok"); continue
        g = df[c].notna()
        if not g.any():
            print(f"    {c:10s} — hep boş"); continue
        d = sorted(df.loc[g, "DONGU"].unique())
        print(f"    {c:10s} {int(g.sum()):>7,}  {d[0]} → {d[-1]}  ({len(d)} döngü)  "
              f"medyan {df.loc[g, c].median():.3f}")
