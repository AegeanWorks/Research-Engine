import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"

for alan in ("anket", "diyet"):
    df = pd.read_parquet(GENIS / alan + ".parquet" if False else GENIS / f"{alan}.parquet",
                         columns=["SEQN", "DONGU"])
    print("=" * 70)
    print(f"{alan}: {len(df):,} satır, {df.SEQN.nunique():,} benzersiz SEQN")
    # Aynı SEQN kaç döngüde görünüyor?
    say = df.groupby("SEQN").DONGU.nunique()
    print(f"  birden çok DÖNGÜde görünen SEQN: {(say > 1).sum():,}")
    # Aynı döngü içinde tekrar var mı?
    ic = df.groupby(["DONGU", "SEQN"]).size()
    print(f"  aynı döngüde tekrar eden SEQN: {(ic > 1).sum():,}")
    # Hangi döngü çiftleri çakışıyor?
    coklu = say[say > 1].index[:5]
    for s in coklu:
        print(f"    SEQN {int(s)} -> {sorted(df.loc[df.SEQN == s, 'DONGU'].unique())}")
    print("  döngü başına satır / benzersiz:")
    for d, g in df.groupby("DONGU", observed=True):
        print(f"    {d:14s} {len(g):>7,} / {g.SEQN.nunique():>7,}")
