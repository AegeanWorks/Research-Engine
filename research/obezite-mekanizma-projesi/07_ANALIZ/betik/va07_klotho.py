"""
VA-07 · α-KLOTHO: ADİPOZİTENİN SONUCU MU, ÜSTÜNDE BİR ŞEY Mİ?
NHANES SSKL 2007-2016 (40-79 yaş özel örneklem)

============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN  (GUIDELINE §8)  Tarih: 2026-09-23
============================================================================

BAĞLAM ([Tur 16](../01_SORULAR/tur-16-gravitostat-hipotalamus-fgf.md))
  Literatür: çözünür α-klotho obezite/abdominal yağla TERS korele; farede arkuat
  hücre popülasyonlarını modüle ediyor. H33'ün "alıcı katmanı yükle zayıflıyor"
  yapısına aday. Ama tüm insan verisi KESİTSEL ve K7 (ters nedensellik) açık:
  obezite α-klotho'yu düşürüyor olabilir.

  NHANES prospektif değil — nedensellik ÇÖZÜLEMEZ. Ama üç şey test edilebilir:

SORU 1 (birincil) — α-klotho adipoziteyle mi, yoksa adipoziteden BAĞIMSIZ bir
  eksenle mi ilişkili? Model: ln(klotho) ~ BMI + yaş + cinsiyet + etnik + eGFR
  Yorum kuralı (önceden): BMI katsayısı anlamlı negatif kalıyorsa ilişki adipoziteye
  özgü; eGFR eklenince kayboluyorsa **böbrek fonksiyonu vekili** (α-klotho ağırlıklı
  olarak böbrekten salınır — bu en güçlü karıştırıcı ve literatürde sıklıkla
  kontrol edilmiyor).

SORU 2 — Doz-yanıt: BMI dilimlerine göre ağırlıklı medyan klotho. Tekdüze azalıyor mu?

SORU 3 — Seküler: sabit BMI'de α-klotho 2007→2016 değişti mi? (VA-03 mantığı)
  Değişiyorsa H33'ün alıcı katmanı için seküler bir sinyal; değişmiyorsa yok.

SINIRLAMALAR (önceden)
  1. Kesitsel; nedensellik yok.
  2. 40-79 yaş özel örneklem, kendi ağırlığı (WTSSKL2Y/WTSSBJ2Y) — MEC ağırlığı DEĞİL.
  3. α-klotho ELISA; döngüler arası assay tutarlılığı kontrol edilmeli (VA-03 dersi).
  4. eGFR kreatininden (CKD-EPI 2021, ırk-içermeyen); kreatinin assay'i 2017 öncesi tek dönem.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pyreadstat
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
DONGULER = ["2007-2008", "2009-2010", "2011-2012", "2013-2014", "2015-2016"]


def klotho_yukle() -> pd.DataFrame:
    p = []
    for d in nh.DONGULER:
        if d.ad not in DONGULER:
            continue
        ad = d.dosya("SSKL"); hedef = nh.HAM / f"{ad}.xpt"
        if not hedef.exists():
            nh._indir_buyuk(nh.BASE.format(yil=d.yil, dosya=ad), hedef)
        try:
            df, meta = pyreadstat.read_xport(str(hedef), encoding="latin1")
        except Exception:
            df, meta = pyreadstat.read_xport(str(hedef))
        df.columns = [c.upper() for c in df.columns]
        if p == []:
            print(f"  {ad} sütunlar: {list(df.columns)}")
        df["DONGU"] = d.ad
        p.append(df)
    return pd.concat(p, ignore_index=True)


def egfr_ckdepi2021(scr, yas, kadin):
    """CKD-EPI 2021, ırk içermeyen."""
    k = np.where(kadin == 1, 0.7, 0.9)
    a = np.where(kadin == 1, -0.241, -0.302)
    mn = np.minimum(scr / k, 1) ** a
    mx = np.maximum(scr / k, 1) ** -1.200
    return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)


def main():
    print("=" * 78); print("VA-07 · α-KLOTHO"); print("=" * 78)
    kl = klotho_yukle()
    kol = [c for c in kl.columns if "KL" in c or "WT" in c]
    print(f"\nKlotho dosyaları: n={len(kl)}, ilgili sütunlar: {kol}")

    deger = next((c for c in ("SSKLOTH", "LBXKL", "SSKL", "LBDKLSI") if c in kl.columns), None)
    agirlik = next((c for c in ("WTSSKL2Y", "WTSSBJ2Y", "WTSSGL2Y", "WTSSKL") if c in kl.columns), None)
    # SSKL dosyalarında ayrı ağırlık yok; MEC ağırlığı kullanılır (özel örneklem 40-79 yaş,
    # tüm MEC katılımcılarından seçilmiş) → sınırlama olarak raporlanır.
    print(f"Değer sütunu: {deger} | ağırlık: {agirlik}")
    if deger is None:
        print("Klotho değer sütunu bulunamadı — sütun listesine bak."); return

    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    df = vt.merge(kl[["SEQN", deger] + ([agirlik] if agirlik else []) ], on="SEQN", how="inner")
    df = df.rename(columns={deger: "KLOTHO"})
    df["W_KL"] = df[agirlik] if agirlik else df.W_MEC
    df = df[(df.YAS >= 40) & (df.YAS <= 79) & (df.GEBE != 1) & df.BMI.notna()
            & df.KLOTHO.notna() & (df.KLOTHO > 0) & (df.W_KL > 0)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)
    df["YIL10"] = (df.ORTA_NOKTA - 2007.5) / 10
    print(f"Analitik n (40-79, gebe hariç, klotho+BMI geçerli): {len(df)}")

    print("\nDöngü başına (assay tutarlılık kontrolü — VA-03 dersi):")
    for d, g in df.groupby("DONGU", observed=True):
        print(f"  {d}: n={len(g):5d}  medyan {float(nh.agirlikli_yuzdelik(g.KLOTHO, g.W_KL, .5)):7.1f} pg/mL  "
              f"ort {nh.agirlikli_ortalama(g.KLOTHO, g.W_KL):7.1f}  BMI {nh.agirlikli_ortalama(g.BMI, g.W_KL):5.2f}")

    # ---- SORU 2: doz-yanıt --------------------------------------------- #
    print("\nSORU 2 — BMI dilimine göre ağırlıklı medyan α-klotho:")
    for ad, (lo, hi) in {"<25": (0, 25), "25-30": (25, 30), "30-35": (30, 35), "35-40": (35, 40), "≥40": (40, 100)}.items():
        g = df[(df.BMI >= lo) & (df.BMI < hi)]
        if len(g) < 50:
            continue
        print(f"  BMI {ad:6s} n={len(g):5d}  medyan {float(nh.agirlikli_yuzdelik(g.KLOTHO, g.W_KL, .5)):7.1f}  "
              f"eGFR {nh.agirlikli_ortalama(g.EGFR.dropna(), g.loc[g.EGFR.notna(), 'W_KL']):5.1f}")

    # ---- SORU 1: model ------------------------------------------------- #
    print("\n" + "=" * 78); print("SORU 1 — ln(klotho) ~ BMI, kademeli model"); print("=" * 78)
    for etiket, kolonlar in (("BMI yalnız", ["BMI"]),
                             ("+ yaş, cinsiyet", ["BMI", "YAS", "KADIN"]),
                             ("+ etnik, yoksulluk", ["BMI", "YAS", "KADIN", "YOKSULLUK_ORANI"]),
                             ("+ eGFR  ← kritik", ["BMI", "YAS", "KADIN", "YOKSULLUK_ORANI", "EGFR"])):
        d = df[["KLOTHO", "W_KL", "KUME", "ETNIK"] + kolonlar].dropna()
        X = d[kolonlar].copy(); X["BMI"] = X.BMI - 30
        if "YAS" in X: X["YAS"] = X.YAS - 55
        X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
        m = sm.WLS(np.log(d.KLOTHO), sm.add_constant(X), weights=d.W_KL).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
        b = m.params["BMI"]
        print(f"  [{etiket:20s}] n={len(d):5d}  BMI: {(np.exp(b) - 1) * 100:+6.2f}%/birim  p={m.pvalues['BMI']:.4f}  R²={m.rsquared:.3f}")
        if "EGFR" in kolonlar:
            print(f"     eGFR katsayısı: {(np.exp(m.params['EGFR']) - 1) * 100:+.3f}%/mL/dk  p={m.pvalues['EGFR']:.4f}")

    # ---- SORU 3: seküler ------------------------------------------------ #
    print("\n" + "=" * 78); print("SORU 3 — sabit BMI'de seküler değişim (2007→2016)"); print("=" * 78)
    d = df[["KLOTHO", "W_KL", "KUME", "ETNIK", "BMI", "YAS", "KADIN", "YIL10", "EGFR"]].dropna()
    X = d[["YIL10", "BMI", "YAS", "KADIN", "EGFR"]].copy(); X["BMI"] -= 30; X["YAS"] -= 55
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    m = sm.WLS(np.log(d.KLOTHO), sm.add_constant(X), weights=d.W_KL).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    b = m.params["YIL10"]
    print(f"  n={len(d)}  yıl: {(np.exp(b) - 1) * 100:+.2f}% / 10 yıl  p={m.pvalues['YIL10']:.4f}")

    df.to_parquet(BIRLESIK / "nhanes_klotho.parquet", index=False)
    df.to_csv(nh.CIKTI / "VA07-klotho.csv", index=False)  # kontrol §6 tracked-output evidence (T766)
    print(f"\nÇıktı: {BIRLESIK / 'nhanes_klotho.parquet'}")


if __name__ == "__main__":
    main()
