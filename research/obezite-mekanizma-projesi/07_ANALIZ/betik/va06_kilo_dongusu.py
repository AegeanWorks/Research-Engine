"""
VA-06 · KİLO DÖNGÜSÜ SAYISI (WHQ225) VE VÜCUT KOMPOZİSYONU, SABİT BMI'DE
Dulloo (1997) "collateral fattening" öngörüsünün popülasyon testi · [G11]'in veri karşılığı

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN  (GUIDELINE §8)  Tarih: 2026-09-22
============================================================================

BAĞLAM
  G11: öznenin dip noktaları her döngüde yükseldi (70→83→94). Tur 09: Dulloo —
  FFM kaybı → hiperfaji, FFM geri gelene kadar sürer; yağ daha hızlı geri gelir →
  aşım. Hall × Dulloo sentezi: ketojenik/kalorik döngüler FFM kaybı yoluyla aşımı
  büyütebilir.

VERİ
  NHANES 2015-16 + 2017-18: WHQ225 ("10 lb+ kaç kez verdiniz") + DXA (20-59 yaş,
  DXA yaş sınırı) + BMX + biyobelirteçler. n(WHQ) ≈ 12 500; DXA alt kümesi daha az.

MARUZİYET  WHQ225 sıralı: 0=hiç (kod 5), 1=1-2 kez, 2=3-5, 3=6-10, 4=11+ (kod 7/9 dışla)

BİRİNCİL SONLANIM (tek, Dulloo'nun doğrudan öngörüsü)
  DXA toplam yağ yüzdesi ~ WHQ225(sıralı) + BMI + yaş + cinsiyet + etnik + yoksulluk oranı
  Öngörü: WHQ225 katsayısı > 0  (aynı BMI'de daha çok döngü → daha yüksek yağ %)
  Yorum kuralı: katsayı > 0, p<0.01 -> Dulloo imzası popülasyonda var
                ≈ 0             -> döngü sayısı kompozisyonu işaretlemiyor
                < 0             -> ters (döngü yapanlar daha yalın?) — beklenmedik, açıklanmalı

İKİNCİL
  a) DXA yağsız kütle (g, BMC hariç) ~ aynı model  — öngörü: < 0
  b) HbA1c, HOMA-IR, TG_ACLIK ~ aynı model        — keşif
  c) (en yüksek kilo − mevcut kilo) ~ WHQ225      — çok döngü yapanlar zirvelerine yakın mı?
     Dulloo öngörüsü: döngü sayısı arttıkça (max − mevcut) KÜÇÜLMEZ (aşım → yeni zirve)
  d) Yöntem: WHD080O ("daha az karbonhidrat") × WHQ225 etkileşimi — Hall×Dulloo'nun
     "düşük KH döngüleri FFM kaybını büyütür" alt hipotezi; keşif

ÖNCEDEN YAZILAN SINIRLAMALAR
  1. Kesitsel: "döngü → yağ" ile "kolay yağlanan fenotip → daha çok diyet dener" ayrılamaz.
     Sabit BMI'de KOMPOZİSYON farkı yine bilgilendiricidir ama nedensel değildir.
  2. WHQ225 öz-bildirim, geriye dönük.
  3. Kadınlar daha çok diyet dener ve daha yüksek yağ %'sine sahiptir — cinsiyet modelde;
     cinsiyete göre ayrı model de raporlanır.
  4. DXA 20-59 yaş ile sınırlı.
  5. Bariatrik cerrahi (WHQ190==1) dışlanır.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pyreadstat
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
WHQ225_MAP = {5: 0, 1: 1, 2: 2, 3: 3, 4: 4}
WHQ225_AD = {0: "hiç", 1: "1-2", 2: "3-5", 3: "6-10", 4: "11+"}


def whq_yukle() -> pd.DataFrame:
    parcalar = []
    for d in nh.DONGULER:
        if d.ad not in ("2015-2016", "2017-2018"):
            continue
        ad = d.dosya("WHQ"); hedef = nh.HAM / f"{ad}.xpt"
        try:
            df, _ = pyreadstat.read_xport(str(hedef), encoding="latin1")
        except Exception:
            df, _ = pyreadstat.read_xport(str(hedef))
        kol = [c for c in ("SEQN", "WHQ225", "WHD140", "WHQ150", "WHD110", "WHD120", "WHQ190", "WHD080O", "WHD080D", "WHQ070") if c in df.columns]
        parcalar.append(df[kol])
    w = pd.concat(parcalar, ignore_index=True)
    # NHANES sentinel: 7777/9999/77777/99999 = refused/don't know
    for c in ("WHD140", "WHD110", "WHD120"):
        w.loc[w[c] >= 7770, c] = np.nan
    w["DONGU_SAYI"] = w.WHQ225.map(WHQ225_MAP)          # 7/9 -> NaN
    w["MAX_KG"] = w.WHD140 * 0.4536
    w["KG_25"] = w.WHD120 * 0.4536
    w["KG_10YIL"] = w.WHD110 * 0.4536
    w["DUSUK_KH"] = (w.WHD080O == 1).astype(float) if "WHD080O" in w.columns else np.nan
    w["EGZERSIZ"] = (w.WHD080D == 1).astype(float) if "WHD080D" in w.columns else np.nan
    return w


def model(df, y, X_ek=(), w="W_MEC", log=False):
    kol = ["DONGU_SAYI", "BMI", "YAS", "KADIN", "YOKSULLUK_ORANI"] + list(X_ek)
    d = df[[y, w, "KUME"] + kol + ["ETNIK"]].dropna()
    d = d[d[w] > 0]
    yv = np.log(d[y]) if log else d[y]
    if log:
        d = d[d[y] > 0]; yv = np.log(d[y])
    X = d[kol].copy()
    X["BMI"] = X.BMI - 27; X["YAS"] = X.YAS - 40
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="ETN", drop_first=True).astype(float)], axis=1)
    X = sm.add_constant(X)
    m = sm.WLS(yv, X, weights=d[w]).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    return m, len(d)


def main():
    print("=" * 78); print("VA-06 · KİLO DÖNGÜSÜ × VÜCUT KOMPOZİSYONU (sabit BMI)"); print("=" * 78)
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    vt = vt[vt.DONGU.isin(["2015-2016", "2017-2018"])]
    w = whq_yukle()
    df = vt.merge(w, on="SEQN", how="inner")
    df = df[(df.YAS >= 20) & (df.YAS <= 74) & (df.GEBE != 1) & df.BMI.notna()]
    df = df[df.WHQ190 != 1]                         # bariatrik hariç
    df = df[df.DONGU_SAYI.notna()]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["MAX_EKSI_MEVCUT"] = df.MAX_KG - df.KILO
    df["KAZANC_25"] = df.KILO - df.KG_25
    print(f"Analitik n (20-74, gebe/bariatrik hariç, WHQ225 geçerli): {len(df)}")

    print("\nDöngü sayısı dağılımı (ağırlıklı %), ve grup özellikleri:")
    for k, g in df.groupby("DONGU_SAYI"):
        pct = g.W_MEC.sum() / df.W_MEC.sum() * 100
        print(f"  {WHQ225_AD[int(k)]:5s} n={len(g):5d} ({pct:4.1f}%)  BMI {nh.agirlikli_ortalama(g.BMI, g.W_MEC):5.2f}  "
              f"kadın %{nh.agirlikli_ortalama(g.KADIN, g.W_MEC)*100:3.0f}  yaş {nh.agirlikli_ortalama(g.YAS, g.W_MEC):4.1f}  "
              f"max−mevcut {nh.agirlikli_ortalama(g.MAX_EKSI_MEVCUT.dropna(), g.loc[g.MAX_EKSI_MEVCUT.notna(), 'W_MEC']):5.1f} kg  "
              f"kazanç(25→) {nh.agirlikli_ortalama(g.KAZANC_25.dropna(), g.loc[g.KAZANC_25.notna(), 'W_MEC']):5.1f} kg")

    # ---- BİRİNCİL --------------------------------------------------------- #
    print("\n" + "=" * 78); print("BİRİNCİL — DXA yağ % ~ döngü sayısı + BMI + yaş + cinsiyet + etnik + yoksulluk (20-59)"); print("=" * 78)
    dx = df[(df.YAS <= 59) & df.DXA_YAG_PCT.notna()]
    m, n = model(dx, "DXA_YAG_PCT")
    print(f"  n={n}   döngü sayısı (sıralı, kategori başına): {m.params['DONGU_SAYI']:+.3f} yağ-% puanı  "
          f"[{m.conf_int().loc['DONGU_SAYI', 0]:+.3f}, {m.conf_int().loc['DONGU_SAYI', 1]:+.3f}]  p={m.pvalues['DONGU_SAYI']:.4f}")
    print(f"  (karşılaştırma: BMI katsayısı {m.params['BMI']:+.3f}/birim, kadın {m.params['KADIN']:+.2f})")
    # kategori düzeyi (dummy)
    dxk = dx.copy()
    for k in (1, 2, 3, 4):
        dxk[f"D{k}"] = (dxk.DONGU_SAYI == k).astype(float)
    mk, _ = model(dxk.assign(DONGU_SAYI=0), "DXA_YAG_PCT", X_ek=("D1", "D2", "D3", "D4"))
    print("  Kategori (referans: hiç):")
    for k in (1, 2, 3, 4):
        print(f"    {WHQ225_AD[k]:5s}  {mk.params[f'D{k}']:+.3f}  [{mk.conf_int().loc[f'D{k}', 0]:+.2f}, {mk.conf_int().loc[f'D{k}', 1]:+.2f}]  p={mk.pvalues[f'D{k}']:.4f}")
    print("  Cinsiyete göre:")
    for c, ad in ((0.0, "Erkek"), (1.0, "Kadın")):
        ms, ns = model(dx[dx.KADIN == c].assign(KADIN=0.0), "DXA_YAG_PCT")
        print(f"    {ad:6s} n={ns:5d}  {ms.params['DONGU_SAYI']:+.3f}  p={ms.pvalues['DONGU_SAYI']:.4f}")

    # ---- İKİNCİL ---------------------------------------------------------- #
    print("\n" + "=" * 78); print("İKİNCİL"); print("=" * 78)
    m2, n2 = model(dx, "DXA_YAGSIZ_G")
    print(f"  a) DXA yağsız kütle (g): {m2.params['DONGU_SAYI']:+.0f} g/kategori  p={m2.pvalues['DONGU_SAYI']:.4f}  (n={n2})")
    m3, n3 = model(dx, "DXA_GOVDE_YAG_PCT")
    print(f"     DXA gövde yağ %:      {m3.params['DONGU_SAYI']:+.3f}/kategori  p={m3.pvalues['DONGU_SAYI']:.4f}")
    for y, w, log in (("HBA1C", "W_MEC", False), ("HOMA_IR", "W_ACLIK", True), ("TG_ACLIK", "W_ACLIK", True),
                      ("INSULIN", "W_ACLIK", True), ("CRP_MGL", "W_MEC", True), ("GGT", "W_MEC", True)):
        try:
            mm, nn = model(df, y, w=w, log=log)
            b = mm.params["DONGU_SAYI"]
            txt = f"{(np.exp(b) - 1) * 100:+.1f}%" if log else f"{b:+.4f}"
            print(f"  b) {y:9s} ~ döngü: {txt:>8s}/kategori  p={mm.pvalues['DONGU_SAYI']:.4f}  (n={nn})")
        except Exception as e:
            print(f"  b) {y}: {e}")

    print("\n  c) (max kilo − mevcut) ve (mevcut − 25 yaş), döngü sayısına göre — ağırlıklı ortalama:")
    print("     Dulloo: çok döngü yapan, zirvesine YAKIN olmalı (aşım → yeni zirve)")
    for k, g in df.groupby("DONGU_SAYI"):
        a = g[g.MAX_EKSI_MEVCUT.notna()]; b = g[g.KAZANC_25.notna()]
        zirvede = nh.agirlikli_ortalama((a.MAX_EKSI_MEVCUT <= 2.5).astype(float), a.W_MEC) * 100
        print(f"     {WHQ225_AD[int(k)]:5s}  max−mevcut {nh.agirlikli_ortalama(a.MAX_EKSI_MEVCUT, a.W_MEC):5.1f} kg   "
              f"zirvenin ≤2.5 kg içinde %{zirvede:4.0f}   mevcut−25yaş {nh.agirlikli_ortalama(b.KAZANC_25, b.W_MEC):+5.1f} kg")

    print("\n  d) Düşük karbonhidrat yöntemi × döngü sayısı (DXA yağ %, 20-59):")
    dxd = dx[dx.DUSUK_KH.notna()].copy()
    dxd["DKHxD"] = dxd.DUSUK_KH * dxd.DONGU_SAYI
    md, nd = model(dxd, "DXA_YAG_PCT", X_ek=("DUSUK_KH", "DKHxD"))
    print(f"     düşük KH ana etki {md.params['DUSUK_KH']:+.3f} (p={md.pvalues['DUSUK_KH']:.3f})   "
          f"döngü {md.params['DONGU_SAYI']:+.3f}   etkileşim {md.params['DKHxD']:+.3f} (p={md.pvalues['DKHxD']:.3f})  n={nd}")
    print("     (WHD080O yalnızca 'geçen yıl kilo vermeye çalışanlara' sorulmuş → alt örneklem, keşif)")

    df.to_parquet(BIRLESIK / "nhanes_whq_2015_2018.parquet", index=False)
    df.to_csv(nh.CIKTI / "VA06-whq.csv", index=False)  # kontrol §6 tracked-output evidence (T766)
    print(f"\nÇıktı: {BIRLESIK / 'nhanes_whq_2015_2018.parquet'}")


if __name__ == "__main__":
    main()
