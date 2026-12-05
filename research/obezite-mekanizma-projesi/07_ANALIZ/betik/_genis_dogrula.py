"""Genişletilmiş tabloların yapısal doğrulaması (SEQN tekilliği, anahtar değişkenler)."""
import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"

print("=" * 78)
print("YAPI DOĞRULAMASI")
print("=" * 78)
for p in sorted(GENIS.glob("*.parquet")):
    df = pd.read_parquet(p, columns=["SEQN", "DONGU"])
    tekil = df.SEQN.nunique() == len(df)
    print(f"  {p.stem:10s} {len(df):>8,} satır  benzersiz SEQN {df.SEQN.nunique():>8,}  "
          f"{'✓ kişi başı 1 satır' if tekil else '⚠ KİŞİ BAŞI ÇOK SATIR'}")

print("\n" + "=" * 78)
print("İLAÇ TABLOSU — yapı")
print("=" * 78)
il = pd.read_parquet(GENIS / "ilac.parquet")
print(f"  sütunlar: {list(il.columns)}")
print(f"  kişi başı ortalama kayıt: {len(il) / il.SEQN.nunique():.2f}")
for c in ("RXDDRUG", "RXDDRGID", "RXDUSE", "RXDCOUNT"):
    if c in il.columns:
        print(f"  {c}: geçerli {il[c].notna().sum():,}")
if "RXDDRUG" in il.columns:
    print("\n  En sık 15 ilaç:")
    print(il.RXDDRUG.value_counts().head(15).to_string())

print("\n" + "=" * 78)
print("VÜCUT — android/gynoid ve DXA sütun adları")
print("=" * 78)
vu = pd.read_parquet(GENIS / "vucut.parquet")
dxa = [c for c in vu.columns if c.startswith("DX")]
print(f"  DXA sütunları ({len(dxa)}): {dxa}")

print("\n" + "=" * 78)
print("ANKET — anahtar değişkenler")
print("=" * 78)
an = pd.read_parquet(GENIS / "anket.parquet")
for c in ("PAQ605", "PAD680", "SLD010H", "SLD012", "SMQ020", "ALQ130",
          "DIQ010", "MCQ080", "OSQ060", "WHD140", "WHQ225", "DPQ020", "FSDAD"):
    if c in an.columns:
        print(f"  {c:9s} geçerli {an[c].notna().sum():>7,}  "
              f"{sorted(an.loc[an[c].notna(), 'DONGU'].unique())[0]} → "
              f"{sorted(an.loc[an[c].notna(), 'DONGU'].unique())[-1]}")
