"""RXQ_RX dosyalarında ilaç ADI hangi sütunda? Döngü döngü, yerel dosyalardan."""
import pandas as pd
import pyreadstat

import nhanes as nh

for ad in ["RXQ_RX_B", "RXQ_RX_E", "RXQ_RX_H", "P_RXQ_RX", "RXQ_RX_L"]:
    yol = nh.HAM / f"{ad}.xpt"
    if not yol.exists():
        print(f"  {ad:12s} — yerelde yok"); continue
    try:
        df, meta = pyreadstat.read_xport(str(yol))
    except UnicodeDecodeError:
        df, meta = pyreadstat.read_xport(str(yol), encoding="latin1")
    df.columns = [c.upper() for c in df.columns]
    print(f"\n{'=' * 70}\n{ad}  n={len(df):,}  sütunlar: {list(df.columns)}")
    for c in df.columns:
        if c == "SEQN":
            continue
        s = df[c].dropna()
        if s.empty:
            print(f"    {c:12s} TAMAMEN BOŞ"); continue
        if s.dtype == object or pd.api.types.is_string_dtype(s):
            v = s.astype(str).str.strip()
            v = v[v != ""]
            print(f"    {c:12s} metin, dolu {len(v):>7,}  ör: {list(v.unique()[:3])}")
        else:
            print(f"    {c:12s} sayı,  dolu {len(s):>7,}  min {s.min():g} max {s.max():g}")

# 2021-2023 ilaç ayrıntısı nerede? Katalogda RX ile başlayan dosyalar:
kat = pd.read_csv(nh.CIKTI / "nhanes_resmi_katalog.csv")
print(f"\n{'=' * 70}\nKATALOGDA 'RX' İÇEREN DOSYALAR")
alt = kat[kat.dosya_adi.str.upper().str.contains("RX")]
print(alt[["yillar", "dosya_adi", "aciklama"]].to_string(index=False))
