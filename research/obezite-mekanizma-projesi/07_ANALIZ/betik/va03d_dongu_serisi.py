"""VA-03d · Glisemik/lipid belirteçlerin döngü serisi — assay basamağı var mı?"""
import numpy as np
import pandas as pd

import nhanes as nh
from va03_biyobelirtec_sekuler import hazirla

vt = hazirla()
print("\nDöngü başına — yaş 20-74, gebe hariç (glukoz/HbA1c/BMI ortalama; insülin/TG/CRP medyan)")
print(f"{'dongu':13s} {'n_glu':>6s} {'GLUKOZ':>8s} {'HBA1C':>7s} {'INSULIN':>8s} {'TG':>6s} {'CRP':>6s} {'BMI':>6s}")
sat = []
for d, g in vt.groupby("DONGU", observed=True):
    a = g[g.GLUKOZ_ACLIK.notna() & (g.W_ACLIK > 0)]
    b = g[g.HBA1C.notna() & (g.W_MEC > 0)]
    c = g[g.INSULIN.notna() & (g.W_ACLIK > 0)]
    t = g[g.TG_ACLIK.notna() & (g.W_ACLIK > 0)]
    r = g[g.CRP_MGL.notna() & (g.W_MEC > 0)]
    m = g[g.BMI.notna() & (g.W_MEC > 0)]
    row = dict(dongu=d, orta=g.ORTA_NOKTA.iloc[0], n_glu=len(a),
               glu=nh.agirlikli_ortalama(a.GLUKOZ_ACLIK, a.W_ACLIK) if len(a) else np.nan,
               hba1c=nh.agirlikli_ortalama(b.HBA1C, b.W_MEC) if len(b) else np.nan,
               ins=float(nh.agirlikli_yuzdelik(c.INSULIN, c.W_ACLIK, .5)) if len(c) else np.nan,
               tg=float(nh.agirlikli_yuzdelik(t.TG_ACLIK, t.W_ACLIK, .5)) if len(t) else np.nan,
               crp=float(nh.agirlikli_yuzdelik(r.CRP_MGL, r.W_MEC, .5)) if len(r) else np.nan,
               bmi=nh.agirlikli_ortalama(m.BMI, m.W_MEC))
    sat.append(row)
    print(f"{row['dongu']:13s} {row['n_glu']:6d} {row['glu']:8.1f} {row['hba1c']:7.2f} "
          f"{row['ins']:8.1f} {row['tg']:6.0f} {row['crp']:6.2f} {row['bmi']:6.2f}")
pd.DataFrame(sat).to_csv(nh.CIKTI / "va03d_dongu_serisi.csv", index=False, encoding="utf-8")
