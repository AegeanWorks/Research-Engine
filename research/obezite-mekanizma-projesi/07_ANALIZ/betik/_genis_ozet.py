"""Genişletilmiş alan tablolarının hızlı özeti (tanı amaçlı)."""
import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"

ILGI = {
    "cevresel": ["URXMHP", "URXMHBP", "URXMZP", "URXBPH", "URXTRS", "URXMEP",
                 "LBXBPB", "LBXBCD", "LBXTHG", "LBXPFOA", "LBXPFOS", "URXUCR",
                 "LBXCOT", "URXUIO", "URXNO3", "URXSCN", "LBXBSE", "LBXSZN"],
    "endokrin": ["LBXTSH1", "LBXT4F", "LBXT3F", "LBXTT4", "LBXTT3", "LBXTGN",
                 "LBXTST", "LBXEST", "LBXSHBG", "LBXVIDMS", "LBDFOTSI",
                 "LBXFER", "LBXWBCSI", "LBXHGB", "LBXPLTSI", "URXUMA", "URXUCR"],
    "vucut":    ["DXXOFBMD", "DXXNKBMD", "DXXOSBMD", "DXAAGFAT", "DXXANFAT",
                 "LUXCAPM", "LUXSMED", "BPXSY1", "BPXDI1"],
}


def main():
    for p in sorted(GENIS.glob("*.parquet")):
        df = pd.read_parquet(p)
        alan = p.stem
        print("=" * 78)
        print(f"{alan.upper()}   {df.shape[0]:,} satır × {df.shape[1]} sütun   "
              f"benzersiz SEQN: {df.SEQN.nunique():,}")
        print(f"  döngüler: {sorted(df.DONGU.unique())}")
        hedef = ILGI.get(alan, [])
        varsa = [c for c in hedef if c in df.columns]
        if varsa:
            print("  ilgi çekici değişkenler (geçerli n):")
            for c in varsa:
                n = df[c].notna().sum()
                dg = sorted(df.loc[df[c].notna(), "DONGU"].unique())
                print(f"    {c:10s} {n:7,}   {dg[0]} → {dg[-1]}")
        eksik = [c for c in hedef if c not in df.columns]
        if eksik:
            print(f"  aranıp bulunamayan: {eksik}")
        print()


if __name__ == "__main__":
    main()
