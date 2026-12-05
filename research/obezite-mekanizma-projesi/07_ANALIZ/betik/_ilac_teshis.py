"""İlaç ve diyabet anketi değişkenlerinin döngü başına kapsamı (teşhis)."""
import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"

il = pd.read_parquet(GENIS / "ilac.parquet")
print("=" * 90)
print("İLAÇ TABLOSU — döngü başına ilaç ADI taşıyan sütunlar")
print("=" * 90)
adaylar = [c for c in il.columns if c.startswith("RXD") or c.startswith("RXQ") or "CODE" in c]
print(f"  aday sütunlar: {adaylar}\n")
print(f"  {'döngü':14s} {'satır':>8s} " + "".join(f"{c:>12s}" for c in ["RXDDRUG", "RXD240B", "RXDDRGID", "NHCODE", "RXDUSE"]))
for d, g in il.groupby("DONGU", observed=True):
    hucre = []
    for c in ["RXDDRUG", "RXD240B", "RXDDRGID", "NHCODE", "RXDUSE"]:
        hucre.append(f"{g[c].notna().sum():>12,}" if c in g.columns else f"{'yok':>12s}")
    print(f"  {d:14s} {len(g):>8,} " + "".join(hucre))

print("\n  RXD240B örnek değerler (1999-2006 döngülerinden):")
eski = il[il.DONGU.isin(["1999-2000", "2001-2002", "2003-2004", "2005-2006"])]
if "RXD240B" in eski.columns:
    print("   ", eski.RXD240B.dropna().astype(str).str.upper().value_counts().head(10).to_dict())

print("\n" + "=" * 90)
print("ANKET — DIQ010 döngü başına")
print("=" * 90)
an = pd.read_parquet(GENIS / "anket.parquet", columns=["SEQN", "DONGU", "DIQ010"])
for d, g in an.groupby("DONGU", observed=True):
    print(f"  {d:14s} satır {len(g):>7,}  DIQ010 geçerli {g.DIQ010.notna().sum():>7,}")
