"""
VA-05 · SERUM BİYOBELİRTEÇLERİNİ 1988-94'E UZATMA (NHANES III lab.dat)

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN  (GUIDELINE §8)  Tarih: 2026-09-22
============================================================================

SORU
  VA-03'te 1999-2016 için bulunan sabit-BMI seküler kaymalar (glisemi ↑, TG/CRP ↓,
  Na/ozmolalite/ürik asit düz) 1988-94 -> 1999-2000 aralığında da var mıydı?

YÖNTEM
  1. Doğrulama: NHANES III ağırlıklı ortalamalar, yayımlanmış referanslarla
     (NHANES III yetişkin: total kolesterol ~205 mg/dL, HDL ~50, ürik asit ~5.3)
  2. Döngü serisi 1988-94 eklenmiş hâliyle.
  3. WLS  belirteç ~ yıl + BMI + yaş + cinsiyet, 1988-2016 (2017 analizör öncesi).

ÖNCEDEN YAZILAN ASSAY UYARILARI
  - NHANES III ile sürekli NHANES arasında laboratuvar/yöntem değişimleri var (özellikle
    insülin: RIA -> immünoenzimatik; CRP: düşük duyarlılık, alt sınır 0.3 mg/dL).
  - 1988-94 tek nokta olduğundan "trend" 1988-94 vs 1999+ karşılaştırmasına dayanır;
    tek bir yöntem farkı tüm sonucu belirleyebilir. Yorum: yalnızca 1999-2016 içi eğilim
    ile AYNI YÖNDE olan 1988-94 farkları "tutarlı" sayılır; ters yönde olanlar assay
    şüphelisi olarak işaretlenir ve iddiaya dönüştürülmez.

AÇLIK FİLTRESİ  ≥8 saat, <24 saat (NHANES standartı); açlık belirteçleri için W_ACLIK.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh
from va03_biyobelirtec_sekuler import BELIRTECLER, model

BIRLESIK = nh.KOK / "veri" / "birlesik"
KOL = ["SEQN", "CINSIYET", "YAS", "GEBE", "TABAKA", "PSU", "W_MEC", "W_ACLIK", "BMI",
       "URIK_ASIT", "OZMOLALITE", "SODYUM", "KLORUR", "POTASYUM", "BUN", "GLUKOZ_RASTGELE",
       "ALT", "AST", "GGT", "ALBUMIN", "GLUKOZ_ACLIK", "INSULIN", "TG_ACLIK", "HDL",
       "TOTAL_KOL", "CRP_MGL", "HBA1C", "HOMA_IR", "DONGU", "ORTA_NOKTA"]


def main():
    print("=" * 78); print("VA-05 · NHANES III LAB (1988-94) + SÜREKLİ 1999-2016"); print("=" * 78)
    n3 = nh.nhanes3_birlesik()
    # Açlık filtresi: NHANES III'te açlık saati var
    n3.loc[~((n3.ACLIK_SAAT >= 8) & (n3.ACLIK_SAAT < 24)), ["GLUKOZ_ACLIK", "INSULIN", "TG_ACLIK", "HOMA_IR"]] = np.nan
    for c in KOL:
        if c not in n3.columns:
            n3[c] = np.nan
    n3 = n3[KOL]

    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    for c in KOL:
        if c not in vt.columns:
            vt[c] = np.nan
    vt = vt[KOL]
    df = pd.concat([n3, vt], ignore_index=True)
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1) & df.BMI.notna() & (df.BMI < 100)]
    df["YIL10"] = (df.ORTA_NOKTA - 1999.5) / 10.0
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df.to_parquet(BIRLESIK / "nhanes_birlesik_1988.parquet", index=False)

    # ---- 1. Doğrulama ----------------------------------------------------- #
    g = df[df.DONGU == "1988-1994"]
    print(f"\nNHANES III 20-74, gebe hariç: n={len(g)}")
    print("Ağırlıklı ortalama (MEC) — yayımlanmış NHANES III yetişkin referansları parantezde:")
    for y, ref in (("TOTAL_KOL", "~203-205"), ("HDL", "~50-51"), ("URIK_ASIT", "~5.2-5.4"),
                   ("SODYUM", "~140-141"), ("OZMOLALITE", "~279-282"), ("HBA1C", "~5.3-5.4"),
                   ("GLUKOZ_ACLIK", "~95-97 (açlık alt-örneklem)")):
        s = g[g[y].notna() & (g.W_MEC > 0)]
        w = "W_ACLIK" if y in ("GLUKOZ_ACLIK",) else "W_MEC"
        s = s[s[w] > 0]
        print(f"  {y:14s} n={len(s):5d}  {nh.agirlikli_ortalama(s[y], s[w]):7.2f}   (ref {ref})")
    # insülin/CRP medyan
    for y in ("INSULIN", "CRP_MGL", "TG_ACLIK"):
        w = "W_ACLIK" if y in ("INSULIN", "TG_ACLIK") else "W_MEC"
        s = g[g[y].notna() & (g[w] > 0)]
        print(f"  {y:14s} n={len(s):5d}  medyan {float(nh.agirlikli_yuzdelik(s[y], s[w], .5)):7.2f}")

    # ---- 2. Döngü serisi --------------------------------------------------- #
    print("\nDÖNGÜ SERİSİ (1988-94 eklenmiş; ortalama: glukoz/HbA1c/UA/Na/ozm; medyan: ins/TG/CRP)")
    print(f"{'dongu':13s} {'GLUKOZ':>7s} {'HBA1C':>6s} {'INS':>5s} {'TG':>4s} {'CRP':>5s} {'UA':>5s} {'NA':>6s} {'OZM':>6s} {'GGT':>5s} {'BMI':>6s}")
    for d, gg in df.groupby("DONGU", observed=True):
        def m(y, w, med=False):
            s = gg[gg[y].notna() & (gg[w] > 0)]
            if not len(s):
                return np.nan
            return float(nh.agirlikli_yuzdelik(s[y], s[w], .5)) if med else nh.agirlikli_ortalama(s[y], s[w])
        print(f"{d:13s} {m('GLUKOZ_ACLIK','W_ACLIK'):7.1f} {m('HBA1C','W_MEC'):6.2f} {m('INSULIN','W_ACLIK',True):5.1f} "
              f"{m('TG_ACLIK','W_ACLIK',True):4.0f} {m('CRP_MGL','W_MEC',True):5.2f} {m('URIK_ASIT','W_MEC'):5.2f} "
              f"{m('SODYUM','W_MEC'):6.1f} {m('OZMOLALITE','W_MEC'):6.1f} {m('GGT','W_MEC',True):5.1f} {m('BMI','W_MEC'):6.2f}")

    # ---- 3. Sabit BMI modeli 1988-2016 ------------------------------------ #
    print("\n" + "=" * 78)
    print("SABİT BMI + YAŞ + CİNSİYET — yıl etkisi / 10 yıl")
    print("  A: 1988-2016 (NHANES III dahil)   B: 1999-2016 (VA-03c)   tutarlılık = aynı işaret")
    print("=" * 78)
    a_df = df[df.ORTA_NOKTA <= 2016]
    b_df = df[(df.ORTA_NOKTA >= 1999) & (df.ORTA_NOKTA <= 2016)]
    sat = []
    for y, (w, log) in list(BELIRTECLER.items()) + [("KLORUR", ("W_MEC", False)), ("BUN", ("W_MEC", False))]:
        if y not in df.columns or df[y].notna().sum() < 1000:
            continue
        ma, na = model(a_df.rename(columns={"CINSIYET": "RIAGENDR"}) if False else a_df, y, w, log)
        mb, nb = model(b_df, y, w, log)
        ba, pa = ma.params["YIL10"], ma.pvalues["YIL10"]
        bb, pb = mb.params["YIL10"], mb.pvalues["YIL10"]
        fmt = (lambda b: f"{(np.exp(b) - 1) * 100:+6.1f}%") if log else (lambda b: f"{b:+7.3f}")
        tutarli = "✓" if (np.sign(ba) == np.sign(bb) and pa < 0.05 and pb < 0.05) else ("~" if pa >= 0.05 and pb >= 0.05 else "✗ assay?")
        sat.append({"belirtec": y, "A_1988_2016": ba, "A_p": pa, "B_1999_2016": bb, "B_p": pb, "tutarli": tutarli})
        print(f"  {y:13s}  A {fmt(ba):>8s} (p={pa:.4f})   B {fmt(bb):>8s} (p={pb:.4f})   {tutarli}")
    pd.DataFrame(sat).to_csv(nh.CIKTI / "va05_1988_2016.csv", index=False, encoding="utf-8")
    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
