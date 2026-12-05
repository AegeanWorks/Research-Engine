"""WHQ225 (kilo döngüsü sayısı) hangi döngülerde var, nasıl kodlanmış; DXA ile örtüşme."""
import pandas as pd
import pyreadstat
import nhanes as nh

for d in nh.DONGULER:
    ad = d.dosya("WHQ")
    hedef = nh.HAM / f"{ad}.xpt"
    if not hedef.exists():
        try:
            nh._indir_buyuk(nh.BASE.format(yil=d.yil, dosya=ad), hedef)
        except Exception as e:
            print(f"{d.ad:13s} WHQ yok ({e})"); continue
    try:
        df, meta = pyreadstat.read_xport(str(hedef), encoding="latin1")
    except Exception:
        df, meta = pyreadstat.read_xport(str(hedef))
    var = [c for c in ("WHQ225", "WHD140", "WHQ150", "WHD110", "WHD120", "WHQ190", "WHD080O", "WHD080D", "WHQ070") if c in df.columns]
    dxx = nh.HAM / f"{d.dosya('DXX')}.xpt"
    print(f"{d.ad:13s} n={len(df):5d}  var: {', '.join(var)}   DXX:{'✓' if dxx.exists() or d.ad in ('1999-2000','2001-2002','2003-2004','2005-2006','2011-2012','2013-2014','2015-2016','2017-2018') else '—'}")
    if "WHQ225" in df.columns:
        print("      WHQ225 dağılımı:", df.WHQ225.value_counts(dropna=False).sort_index().to_dict())
