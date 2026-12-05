import pandas as pd

import nhanes as nh

NHIS = nh.KOK / "veri" / "nhis"

# --- 2015 CSV: doğrudan okunabilir ---
p = NHIS / "2015" / "samadult.csv"
print("=" * 78); print("NHIS 2015 Sample Adult (CSV)"); print("=" * 78)
if p.exists():
    df = pd.read_csv(p, nrows=5000, low_memory=False)
    print(f"  örnek {df.shape[0]:,} satır × {df.shape[1]} sütun")
    hedef = [c for c in df.columns
             if any(k in c.upper() for k in ("HEIGHT", "WEIGHT", "BMI", "AHGT", "AWGT"))]
    print(f"  boy/kilo sütunları: {hedef}")
    tam = pd.read_csv(p, usecols=["SEX", "AGE_P", "WTFA_SA"] + hedef, low_memory=False)
    print(f"  tam dosya: {len(tam):,} satır")
    for c in hedef:
        s = pd.to_numeric(tam[c], errors="coerce")
        gecerli = s[(s > 0) & (s < 900)]
        print(f"    {c:10s} geçerli {len(gecerli):>7,}  medyan {gecerli.median():.1f}  "
              f"min {gecerli.min():.0f} max {gecerli.max():.0f}")
else:
    print("  csv yok")

# --- 1997 readme: sütun düzeni ipucu var mı? ---
r = NHIS / "1997" / "readme.txt"
print("\n" + "=" * 78); print("NHIS 1997 readme.txt (ilk 40 satır)"); print("=" * 78)
if r.exists():
    for i, satir in enumerate(r.read_text("latin1", errors="replace").splitlines()[:40]):
        print("   ", satir[:120])

# --- yerel NHIS envanteri ---
print("\n" + "=" * 78); print("YEREL NHIS ENVANTERİ"); print("=" * 78)
for d in sorted(NHIS.iterdir()):
    if d.is_dir():
        for f in sorted(d.iterdir()):
            print(f"  {d.name}/{f.name:20s} {f.stat().st_size / 1e6:8.1f} MB")
