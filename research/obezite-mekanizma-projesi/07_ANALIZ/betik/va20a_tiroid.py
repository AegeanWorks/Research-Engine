"""
VA-20a · SABİT BMI'DE TİROİD EKSENİ SEKÜLER KAYMASI VE KESİTSEL DOZ-YANIT (H32 TESTİ)
============================================================================
ÖNCEDEN BELİRLENMİŞ PLAN (GUIDELINE §8 / K13)  Tarih: 2026-09-25
============================================================================

BİRİNCİL SONLANIM
  Sabit BMI'de log(TSH) 10 yıllık seküler değişim katsayısı (WLS, yaş, cinsiyet ve
  BMI kontrollü, PSU kümeli robust standart hata), 1988–2012 (24 yıl, n > 20 000).

İKİNCİL SONLANIMLAR
  1. Total T4 (TT4) seküler eğilimi (1988–2012).
  2. Homojen assay döneminde (2007–2012, Beckman Access 2, tek merkez Minnesota)
     sabit BMI'de TSH, Serbest T4 (FT4), Serbest T3 (FT3) ve FT3/FT4 oranı seküler eğilimi.
  3. Kesitsel doz-yanıt: BMI dilimlerine (<25, 25-30, 30-35, ≥35) göre TSH, FT4, FT3
     ve periferik deiyodinaz aktivite vekili olan FT3/FT4 oranının seyri.
  4. Bilinen tiroid hastalığı öyküsü dışlanmış duyarlılık analizi.

ÖNCEDEN YAZILMIŞ YORUM KURALI
  - TSH düşüşü (b < 0, p < 0.05): H32 (BMR düşüşü) santral regülasyonla desteklenir.
  - TSH artışı (b > 0, p < 0.05): Tiroid direnci hipotezi desteklenir.
  - TSH ve hormonlar düz (p ≥ 0.05, etki büyüklüğü < %2 / 10 yıl): H32'nin tiroid bacağı
    REDDEDİLİR. BMR düşüşü tiroid dışı yollardan (termonötralite/H24, mitokondriyal proton
    kaçağı, sempatik tonus) kaynaklanmaktadır.

SINIRLAMALAR
  1. NHANES III (Nichols ICMA) ile sürekli NHANES (Beckman Access) arasında yöntem farkı
     olabilir; 2007–2012 içi tek-cihaz homojen analiz bu riski kontrol eder.
  2. Sürekli NHANES'te genel tiroid profili 2012'den sonra ölçülmemiştir (seri 2012'de biter).
  3. Serbest T3 ve Serbest T4 yalnızca 2007–2012'de mevcuttur.

POPÜLASYON VE FİLTRE
  - 20–74 yaş yetişkinler, gebe olmayanlar (GEBE != 1), BMI geçerli.
  - Tiroid ilacı (levotiroksin, kurutulmuş tiroid, liotironin, metimazol, PTU) kullananlar hariç.
============================================================================
"""

from __future__ import annotations

import sys
from pathlib import Path
import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

KOK = Path(__file__).resolve().parent.parent
VERI = KOK / "veri"
CIKTI = KOK / "cikti"
BIRLESIK = VERI / "birlesik"
GENIS = VERI / "genis"
ESKI = VERI / "ham" / "eski"


def nhanes3_tiroid_yukle() -> pd.DataFrame:
    """NHANES III lab2.dat dosyasından TSH, TT4, TPOAb ve öyküyü çeker."""
    records = []
    dat_yol = ESKI / "n3_lab2.dat"
    with open(dat_yol, "rb") as f:
        for line in f:
            seqn_str = line[0:5].decode("latin1").strip()
            if not seqn_str:
                continue
            seqn = int(seqn_str)
            t4_str = line[1264:1268].decode("latin1").strip()
            tsh_str = line[1273:1279].decode("latin1").strip()
            tpo_str = line[1285:1289].decode("latin1").strip()

            t4 = np.nan
            if t4_str and not t4_str.startswith("88"):
                try:
                    t4 = float(t4_str)
                # hygiene: allow unparseable numeric value is treated as missing
                except ValueError:
                    pass

            tsh = np.nan
            if tsh_str and not tsh_str.startswith("88"):
                try:
                    tsh = float(tsh_str)
                # hygiene: allow unparseable numeric value is treated as missing
                except ValueError:
                    pass

            tpo = np.nan
            if tpo_str and not tpo_str.startswith("88"):
                try:
                    tpo = float(tpo_str)
                # hygiene: allow unparseable numeric value is treated as missing
                except ValueError:
                    pass

            records.append({"SEQN": seqn, "TT4": t4, "TSH": tsh, "TPO": tpo})

    df_thy = pd.DataFrame(records)

    # Yetişkin anketinden tiroid öyküsü (HAC1K)
    hac_records = []
    with open(ESKI / "n3_adult.dat", "rb") as f:
        for line in f:
            seqn_str = line[0:5].decode("latin1").strip()
            if not seqn_str:
                continue
            seqn = int(seqn_str)
            hac1k_str = line[1474:1475].decode("latin1").strip()
            hac = 1 if hac1k_str == "1" else (0 if hac1k_str == "2" else np.nan)
            hac_records.append({"SEQN": seqn, "TIROID_OYKU": hac})

    df_hac = pd.DataFrame(hac_records)

    n3_core = pd.read_parquet(BIRLESIK / "nhanes_birlesik_1988.parquet")
    n3_88 = n3_core[n3_core.DONGU == "1988-1994"].copy()

    m = n3_88.merge(df_thy, on="SEQN", how="inner").merge(df_hac, on="SEQN", how="left")
    m["FT4"] = np.nan
    m["FT3"] = np.nan
    m["TT3"] = np.nan
    m["TIROID_ILAC"] = m["TIROID_OYKU"].fillna(0).astype(int)  # NHANES III ilaç vekili
    m["W_TIROID"] = m["W_MEC"]
    m["KAYNAK"] = "NHANES3"
    m["ORTA_NOKTA"] = 1991.5
    m["KUME"] = "N3_" + m.TABAKA.astype(str) + "_" + m.PSU.astype(str)
    return m


def surekli_tiroid_yukle() -> pd.DataFrame:
    """Sürekli NHANES (1999-2012) tiroid, ilaç ve anket verilerini birleştirir."""
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    endo = pd.read_parquet(GENIS / "endokrin.parquet")
    ank = pd.read_parquet(GENIS / "anket.parquet")
    ik = pd.read_parquet(GENIS / "ilac_kalem.parquet")

    # İlaç filtresi
    thy_drugs = ik[ik.apply(lambda r: any(k in str(v).upper() for k in [
        "LEVOTHYR", "THYROID", "LIOTHYRONINE", "METHIMAZOLE", "PROPYLTHIOURACIL"
    ] for v in [r.get("RXDDRUG"), r.get("RXD240B")]), axis=1)]
    thy_drug_seqns = set(thy_drugs.SEQN.unique())

    # Anket öyküsü (MCQ160M)
    ank_thy = ank[["SEQN", "MCQ160M"]].copy()
    ank_thy["TIROID_OYKU"] = (ank_thy["MCQ160M"] == 1.0).astype(int)

    endo_cols = ["SEQN", "DONGU", "LBXTSH", "LBXT4", "WTSTH2YR", "LBXTSH1",
                 "LBXT4F", "LBXT3F", "LBXTT4", "LBXTT3", "WTSA2YR"]
    endo_sub = endo[[c for c in endo_cols if c in endo.columns]].copy()

    endo_sub["TSH"] = endo_sub["LBXTSH1"].combine_first(endo_sub.get("LBXTSH", pd.Series(np.nan, index=endo_sub.index)))
    endo_sub["TT4"] = endo_sub.get("LBXTT4", pd.Series(np.nan, index=endo_sub.index)).combine_first(endo_sub.get("LBXT4", pd.Series(np.nan, index=endo_sub.index)))
    endo_sub["FT4"] = endo_sub.get("LBXT4F", np.nan)
    endo_sub["FT3"] = endo_sub.get("LBXT3F", np.nan)
    endo_sub["TT3"] = endo_sub.get("LBXTT3", np.nan)

    m = vt.merge(endo_sub, on=["SEQN", "DONGU"], how="inner").merge(ank_thy[["SEQN", "TIROID_OYKU"]], on="SEQN", how="left")
    m["TIROID_ILAC"] = m.SEQN.isin(thy_drug_seqns).astype(int)

    # Ağırlık ataması
    m["W_TIROID"] = np.nan
    m.loc[m.DONGU.isin(["1999-2000", "2001-2002"]), "W_TIROID"] = m.loc[m.DONGU.isin(["1999-2000", "2001-2002"]), "WTSTH2YR"]
    m.loc[m.DONGU == "2007-2008", "W_TIROID"] = m.loc[m.DONGU == "2007-2008", "W_MEC"]
    m.loc[m.DONGU.isin(["2009-2010", "2011-2012"]), "W_TIROID"] = m.loc[m.DONGU.isin(["2009-2010", "2011-2012"]), "WTSA2YR"]
    m["KAYNAK"] = "SUREKLI"
    m["KUME"] = m.DONGU.astype(str) + "_" + m.TABAKA.astype(str) + "_" + m.PSU.astype(str)
    return m


def main():
    print("=" * 78)
    print("VA-20a · SABİT BMI'DE TİROİD EKSENİ SEKÜLER KAYMASI (H32 TESTİ)")
    print("=" * 78)

    df_n3 = nhanes3_tiroid_yukle()
    df_cont = surekli_tiroid_yukle()

    # Ortak filtreler
    c_n3 = df_n3[(df_n3.YAS >= 20) & (df_n3.YAS <= 74) & (df_n3.GEBE != 1) & df_n3.BMI.notna() & df_n3.TSH.notna()].copy()
    c_cont = df_cont[(df_cont.YAS >= 20) & (df_cont.YAS <= 74) & (df_cont.GEBE != 1) & df_cont.BMI.notna() & df_cont.TSH.notna()].copy()

    cols = ["SEQN", "DONGU", "ORTA_NOKTA", "YAS", "CINSIYET", "BMI", "TSH", "TT4",
            "FT4", "FT3", "TT3", "W_TIROID", "KAYNAK", "KUME", "TIROID_ILAC", "TIROID_OYKU"]
    df = pd.concat([c_cont[cols], c_n3[cols]], ignore_index=True)

    # İlaçsız ana analitik örneklem
    df_ana = df[df.TIROID_ILAC == 0].copy()
    df_ana["LOG_TSH"] = np.log(df_ana.TSH.clip(lower=0.01))
    df_ana["KADIN"] = (df_ana.CINSIYET == 2).astype(float)
    df_ana["FT3_FT4_ORAN"] = df_ana.FT3 / df_ana.FT4
    df_ana["YIL10"] = (df_ana.ORTA_NOKTA - 1999.5) / 10.0

    print(f"\nToplam analitik örneklem (ilaçsız yetişkinler): {len(df_ana):,}")
    print(df_ana.groupby("DONGU").agg(
        n=("SEQN", "count"),
        yas_ort=("YAS", "mean"),
        bmi_ort=("BMI", "mean"),
        tsh_med=("TSH", "median"),
        tsh_q25=("TSH", lambda x: x.quantile(0.25)),
        tsh_q75=("TSH", lambda x: x.quantile(0.75)),
        tt4_med=("TT4", "median"),
        ft4_med=("FT4", "median"),
        ft3_med=("FT3", "median"),
    ).round(2))

    # Döngü özet tablosunu kaydet
    dongu_ozet = df_ana.groupby("DONGU").agg(
        n=("SEQN", "count"),
        tsh_medyan=("TSH", "median"),
        tsh_iqr_alt=("TSH", lambda x: x.quantile(0.25)),
        tsh_iqr_ust=("TSH", lambda x: x.quantile(0.75)),
        tt4_medyan=("TT4", "median"),
        ft4_medyan=("FT4", "median"),
        ft3_medyan=("FT3", "median"),
        bmi_medyan=("BMI", "median"),
    ).round(3)
    dongu_ozet.to_csv(CIKTI / "va20a_dongu_ozet.csv")

    # 1. SEKÜLER MODELLER (Sabit BMI'de)
    print("\n" + "=" * 78)
    print("1. SEKÜLER EĞİLİM MODELLERİ (WLS + PSU Kümeli Robust SE)")
    print("=" * 78)

    modeller = [
        # (etiket, veri_altkumesi, y_degisken, log_mu)
        ("TSH (1988-2012 tam seri, 24 yıl)", df_ana, "LOG_TSH", False),
        ("Total T4 (1988-2012 tam seri, 24 yıl)", df_ana, "TT4", False),
        ("TSH (2007-2012 tek cihaz, homojen)", df_ana[df_ana.DONGU.isin(["2007-2008", "2009-2010", "2011-2012"])], "LOG_TSH", False),
        ("Free T4 (2007-2012 tek cihaz, homojen)", df_ana[df_ana.DONGU.isin(["2007-2008", "2009-2010", "2011-2012"])], "FT4", False),
        ("Free T3 (2007-2012 tek cihaz, homojen)", df_ana[df_ana.DONGU.isin(["2007-2008", "2009-2010", "2011-2012"])], "FT3", False),
        ("FT3/FT4 oranı (2007-2012 deiyodinaz)", df_ana[df_ana.DONGU.isin(["2007-2008", "2009-2010", "2011-2012"])], "FT3_FT4_ORAN", False),
        ("Duyarlılık: TSH (Öykü+İlaçsız, 1988-2012)", df_ana[df_ana.TIROID_OYKU == 0], "LOG_TSH", False),
    ]

    sonuc_sekuler = []
    for etiket, sub_df, y_col, is_log in modeller:
        d = sub_df[[y_col, "YIL10", "BMI", "YAS", "KADIN", "W_TIROID", "KUME"]].dropna()
        d = d[d.W_TIROID > 0]
        yv = np.log(d[y_col].values) if is_log else d[y_col].values
        X = pd.DataFrame({
            "const": 1.0,
            "YIL10": d.YIL10,
            "BMI": d.BMI - 27.0,
            "YAS": d.YAS - 45.0,
            "KADIN": d.KADIN
        })
        mod = sm.WLS(yv, X, weights=d.W_TIROID.values).fit(
            cov_type="cluster", cov_kwds={"groups": d.KUME.values}
        )
        b_yil = mod.params["YIL10"]
        se_yil = mod.bse["YIL10"]
        p_yil = mod.pvalues["YIL10"]
        b_bmi = mod.params["BMI"]
        p_bmi = mod.pvalues["BMI"]

        degisim_pct = (np.exp(b_yil) - 1) * 100 if "LOG" in y_col else np.nan

        sonuc_sekuler.append({
            "model": etiket,
            "n": len(d),
            "beta_yil10": b_yil,
            "se_yil10": se_yil,
            "p_yil10": p_yil,
            "degisim_10y_pct": degisim_pct,
            "beta_bmi": b_bmi,
            "p_bmi": p_bmi,
            "r2": mod.rsquared,
        })
        pct_str = f" ({degisim_pct:+.2f}% / 10y)" if not np.isnan(degisim_pct) else ""
        print(f"  {etiket:<45s} n={len(d):>6,}  β(YIL10)={b_yil:+.4f} (SE={se_yil:.4f}, p={p_yil:.4e}){pct_str}  β(BMI)={b_bmi:+.4f} (p={p_bmi:.2e})")

    df_res_sek = pd.DataFrame(sonuc_sekuler)
    df_res_sek.to_csv(CIKTI / "va20a_sekuler.csv", index=False)

    # 2. KESİTSEL DOZ-YANIT (BMI Dilimleri)
    print("\n" + "=" * 78)
    print("2. KESİTSEL DOZ-YANIT (2007-2012, n ~ 7,197)")
    print("=" * 78)

    g07 = df_ana[df_ana.DONGU.isin(["2007-2008", "2009-2010", "2011-2012"])].copy()
    g07["BMI_GRUP"] = pd.cut(g07.BMI, bins=[0, 25, 30, 35, 100], labels=["<25 (Normal)", "25-30 (Fazla)", "30-35 (Obez I)", "≥35 (Obez II+)"])

    kesitsel_ozet = g07.groupby("BMI_GRUP", observed=True).agg(
        n=("SEQN", "count"),
        tsh_medyan=("TSH", "median"),
        tsh_iqr_alt=("TSH", lambda x: x.quantile(0.25)),
        tsh_iqr_ust=("TSH", lambda x: x.quantile(0.75)),
        ft4_medyan=("FT4", "median"),
        ft4_iqr_alt=("FT4", lambda x: x.quantile(0.25)),
        ft4_iqr_ust=("FT4", lambda x: x.quantile(0.75)),
        ft3_medyan=("FT3", "median"),
        ft3_iqr_alt=("FT3", lambda x: x.quantile(0.25)),
        ft3_iqr_ust=("FT3", lambda x: x.quantile(0.75)),
        oran_medyan=("FT3_FT4_ORAN", "median"),
        oran_iqr_alt=("FT3_FT4_ORAN", lambda x: x.quantile(0.25)),
        oran_iqr_ust=("FT3_FT4_ORAN", lambda x: x.quantile(0.75)),
    ).round(3)
    print(kesitsel_ozet)
    kesitsel_ozet.to_csv(CIKTI / "va20a_kesitsel.csv")

    print("\n" + "=" * 78)
    print("VA-20a Analizi Başarıyla Tamamlandı.")
    print("=" * 78)


if __name__ == "__main__":
    main()
