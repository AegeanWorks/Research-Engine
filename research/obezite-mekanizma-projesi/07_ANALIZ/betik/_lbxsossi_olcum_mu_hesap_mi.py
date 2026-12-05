"""
Teşhis: NHANES BIOPRO'daki LBXSOSSI ölçülmüş mü (ozmometre) yoksa laboratuvar
tarafından Na/glukoz/BUN'dan hesaplanmış mı?

Mantık: Eğer hesaplanmışsa, LBXSOSSI ~ 2*Na + Glu/18 + BUN/2.8 ilişkisi neredeyse
mükemmel olmalı (artık = yalnızca yuvarlama). Ölçülmüşse, artık (ozmolal açık)
gerçek bir dağılım göstermeli (SD birkaç mOsm/kg, etanol vb. ile ilişkili).
Döngü döngü bakılır — 2017 analizör geçişinde yöntem değişmiş olabilir.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import pyreadstat
import nhanes as nh

HAM = nh.KOK / "veri" / "ham"

for d in ["BIOPRO_D", "BIOPRO_E", "BIOPRO_F", "BIOPRO_G", "BIOPRO_H", "BIOPRO_I", "BIOPRO_J", "P_BIOPRO"]:
    yol = HAM / f"{d}.xpt"
    if not yol.exists():
        print(f"{d}: dosya yok")
        continue
    df = None
    for enc in (None, "latin1", "cp1252"):
        try:
            df, _ = pyreadstat.read_xport(str(yol), encoding=enc)
            break
        # hygiene: allow alternative XPT encoding is the fallback
        except Exception:
            continue
    if df is None:
        print(f"{d}: okunamadı")
        continue
    df.columns = [c.upper() for c in df.columns]
    gerek = ["LBXSOSSI", "LBXSNASI", "LBXSGL", "LBXSBU"]
    if not all(c in df.columns for c in gerek):
        print(f"{d}: eksik sütun {[c for c in gerek if c not in df.columns]}")
        continue
    x = df[gerek].dropna()
    hes = 2 * x.LBXSNASI + x.LBXSGL / 18.0 + x.LBXSBU / 2.8
    artik = x.LBXSOSSI - hes
    r = np.corrcoef(x.LBXSOSSI, hes)[0, 1]
    # Alternatif formüller (bazı analizörler farklı katsayı kullanır)
    hes2 = 1.86 * x.LBXSNASI + x.LBXSGL / 18.0 + x.LBXSBU / 2.8 + 9
    r2 = np.corrcoef(x.LBXSOSSI, hes2)[0, 1]
    # Ölçülen değerin tamsayı mı, ondalıklı mı olduğu (ozmometre genelde tamsayı verir)
    tamsayi_orani = (x.LBXSOSSI == x.LBXSOSSI.round()).mean()
    print(f"{d}: n={len(x):,}  r(2Na+G/18+B/2.8)={r:.5f}  artık ort={artik.mean():+.2f} SD={artik.std():.2f} "
          f"min={artik.min():+.1f} max={artik.max():+.1f}  r(1.86Na+..+9)={r2:.5f}  tamsayı oranı={tamsayi_orani:.3f}")
