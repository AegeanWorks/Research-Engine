"""S22.2 hazırlığı: VAT örnekleminde (2011-2018) hangi aday değişkenler yeterli kapsamda?"""
import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"
BIRLESIK = nh.KOK / "veri" / "birlesik"

vu = pd.read_parquet(GENIS / "vucut.parquet", columns=["SEQN", "DONGU", "DXXVFATM", "DXXAGST"])
vat_seqn = set(vu.loc[(vu.DXXAGST == 1) & vu.DXXVFATM.notna(), "SEQN"])
print(f"VAT geçerli SEQN: {len(vat_seqn):,}  döngüler: {sorted(vu.loc[vu.SEQN.isin(vat_seqn),'DONGU'].unique())}")

ADAYLAR = {
    "endokrin": ["LBXTSH1", "LBXT4F", "LBXFER", "LBXVIDMS", "LBXTST", "LBXSHBG",
                 "LBXWBCSI", "URXUMA", "URXUCR"],
    "cevresel": ["LBXBPB", "LBXBCD", "LBXTHG", "LBXCOT", "URXBPH", "URXMHP",
                 "URXNO3", "URXSCN"],
    "anket": ["PAQ605", "SLD012", "SMQ020", "ALQ130", "WHQ225", "DPQ020", "OCQ180"],
    "diyet": ["DR1TKCAL", "DR1TPROT", "DR1TSUGR", "DR1TFIBE"],
}

for alan, kols in ADAYLAR.items():
    df = pd.read_parquet(GENIS / f"{alan}.parquet",
                         columns=["SEQN"] + [c for c in kols if True])
    mevcut = [c for c in kols if c in df.columns]
    eksik = [c for c in kols if c not in df.columns]
    print(f"\n{alan}: eksik sütunlar {eksik}")
    dfv = df[df.SEQN.isin(vat_seqn)]
    for c in mevcut:
        n = dfv[c].notna().sum()
        print(f"  {c:10s} VAT örnekleminde geçerli n={n:>6,}")
