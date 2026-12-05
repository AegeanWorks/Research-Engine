import pandas as pd

import nhanes as nh

il = pd.read_parquet(nh.KOK / "veri" / "genis" / "ilac.parquet")
g = il[il.DONGU == "2001-2002"]
print("2001-2002 satır:", len(g))
print("RXD240B dtype:", g.RXD240B.dtype)
v = g.RXD240B.astype(str).str.upper().str.strip()
v = v[(v != "") & (v != "NAN")]
print("boş olmayan RXD240B:", len(v))
print("ilk 15 değer:", list(v.unique()[:15]))
print("\nMETFORMIN içeren:", int(v.str.contains("METFORMIN").sum()))
print("GLIPIZIDE içeren:", int(v.str.contains("GLIPIZIDE").sum()))
print("INSULIN içeren  :", int(v.str.contains("INSULIN").sum()))

# AD_METIN mantığını birebir tekrarla
il2 = il.copy()
il2["AD_METIN"] = (il2.RXDDRUG.astype(str).str.upper().str.strip()
                   .replace({"NAN": "", "99999": ""}))
eski = il2.AD_METIN.eq("")
print("\neski (RXDDRUG boş) satır sayısı:", int(eski.sum()))
print("bunlardan 2001-2002:", int((eski & il2.DONGU.eq('2001-2002')).sum()))
il2.loc[eski, "AD_METIN"] = (il2.loc[eski, "RXD240B"].astype(str).str.upper()
                             .str.strip().replace({"NAN": "", "99999": ""}))
g2 = il2[il2.DONGU == "2001-2002"]
bos = g2.AD_METIN.eq("").sum()
print("2001-2002 AD_METIN boş:", int(bos), " dolu:", int(len(g2) - bos))
print("2001-2002 AD_METIN örnek:", list(g2.AD_METIN[g2.AD_METIN != ''].unique()[:10]))
