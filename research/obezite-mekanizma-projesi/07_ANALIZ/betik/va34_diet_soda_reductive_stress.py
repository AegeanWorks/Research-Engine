"""
VA-34: DİYET KOLA, REDÜKTİF STRES (ÜRİK ASİT & GGT)
Birleşik NHANES 2005-2018 Verisi ile

GÜNCEL SINIR: `KOD924_DUSUK_SEKER`, ürün etiketi değil, ilk gün 924 kod
aralığında <1 g şeker içeren kayıt vekilidir. Aşağıdaki ön kayıt tarihseldir.
PSU-kümeli WLS, tabakalı NHANES tasarımının tam varyans hesabı değildir.

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI
============================================================================

SORU
  Diyet kola ve yapay tatlandırıcılar (sıfır kalori olmalarına rağmen) hücreyi
  Redüktif Strese (Poliol yolağı üzerinden) sokuyor mu? 
  Hipotez: Diyet soda içenlerin, kalori ve BMI'dan bağımsız olarak, 
  Ürik Asit (LBXSUA) ve GGT (LBXSGTSI) seviyeleri (Redüktif Stres ve NAFLD
  belirteçleri) daha yüksektir.

MANTIK
  1. DR1IFF'den Diyet Soda içenler (DR1IFDCD 924... ve şeker < 1g) ayrılacak.
  2. Biyokimya'dan Ürik Asit (LBXSUA) ve GGT (LBXSGTSI) eklenecek.
  3. Ürik Asit ~ DiyetSoda + BMI + KADIN + YAS (WLS)
  4. Log(GGT) ~ DiyetSoda + BMI + KADIN + YAS (WLS)

YORUM KURALI
  - Diyet soda içenlerde BMI'dan bağımsız olarak Ürik Asit veya GGT anlamlı
    derecede yüksekse, bu durum yapay tatlandırıcıların (sıfır kalori olsalar
    dahi) hücresel düzeyde NADH yığılması ve steatoz (DNL) başlattığının kanıtıdır.

============================================================================
EK — eGFR KONTROLLÜ TEST (2026-09-27, "Büyük Sentez" öncesi zorunlu kontrol,
bkz. DUZELTME-2026-09-25.md §A.1 ve INDEX §6i)
============================================================================
BAĞLAM: Ürik asit böbrek atılımıyla doğrudan ilişkilidir (eGFR düştükçe ürik
  asit birikir) — bu değişkenler arasında en açık eGFR-karıştırıcı riski
  burada. GGT için VA-26-OSM'daki emsal (yön zaten ters çıktı, eGFR ile
  neredeyse değişmedi) bir referans noktası.
ÖNGÖRÜ (K13): Ürik asit modelinin eGFR eklenince ÖNEMLİ ÖLÇÜDE küçüleceğini/
  anlamlılığını kaybedebileceğini bekliyorum (doğrudan renal atılım yolu).
  GGT modelinin VA-26-OSM gibi nispeten değişmeyeceğini bekliyorum.
YORUM KURALI: VA-25 ile aynı üç kademeli kural, iki sonlanım için ayrı ayrı.
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import istatistik as sm
import nhanes as nh
import pyreadstat

BIRLESIK = nh.KOK / "veri" / "birlesik"
HAM = nh.KOK / "veri" / "ham"

def siniflandir_kod924(df: pd.DataFrame) -> pd.Series:
    """Reliable day-one records: 1=match, 0=no match, NaN=uncertain."""
    rows = df.loc[df["DR1DRSTZ"].eq(1) & df["SEQN"].notna()].copy()
    codes = pd.to_numeric(rows["DR1IFDCD"], errors="coerce")
    sugars = pd.to_numeric(rows["DR1ISUGR"], errors="coerce")
    candidate = codes.ge(92400000) & codes.lt(92500000)
    valid_sugar = sugars.notna() & sugars.ge(0)
    rows["positive"] = candidate & valid_sugar & sugars.lt(1.0)
    rows["uncertain"] = codes.isna() | (candidate & ~valid_sugar)
    grouped = rows.groupby("SEQN")[["positive", "uncertain"]].any()
    return pd.Series(
        np.where(grouped["positive"], 1.0, np.where(grouped["uncertain"], np.nan, 0.0)),
        index=grouped.index,
        name="KOD924_DUSUK_SEKER",
    )


def gunluk_diyet_agirliklari(df: pd.DataFrame) -> pd.Series:
    """Seven-cycle day-one weights, excluding incomplete or inconsistent persons."""
    rows = df.loc[df["DR1DRSTZ"].eq(1) & df["SEQN"].notna(), ["SEQN", "WTDRD1"]].copy()
    rows["WTDRD1"] = pd.to_numeric(rows["WTDRD1"], errors="coerce")
    grouped = rows.groupby("SEQN")["WTDRD1"].agg(["min", "max", "count", "size"])
    valid = (grouped["count"].eq(grouped["size"]) & grouped["min"].gt(0)
             & np.isfinite(grouped["min"]) & grouped["min"].eq(grouped["max"]))
    return (grouped["min"].where(valid) / 7.0).rename("W_DIET")


def gunluk_kod924() -> pd.DataFrame:
    harfler = ["D", "E", "F", "G", "H", "I", "J"]
    siniflar = []
    dosyalar = [HAM / f"DR1IFF_{harf}.xpt" for harf in harfler]
    eksik = [hedef.name for hedef in dosyalar if not hedef.is_file()]
    if eksik:
        raise ValueError("Why: missing day-one dietary files. Fix: restore " + ", ".join(eksik))

    for hedef in dosyalar:
        try:
            df, _ = pyreadstat.read_xport(str(hedef))
            df.columns = [c.upper() for c in df.columns]
            siniflar.append(pd.concat([siniflandir_kod924(df), gunluk_diyet_agirliklari(df)], axis=1))
        except (ValueError, OSError, KeyError) as e:
            raise ValueError(
                f"Why: cannot read day-one dietary file {hedef.name}. Fix: check its data and columns."
            ) from e

    result = pd.concat(siniflar)
    if not result.index.is_unique:
        raise ValueError("Why: duplicate participant IDs across dietary files. Fix: check cycles.")
    return result


def biyokimya_yukle() -> pd.DataFrame:
    """Require complete, uniquely keyed biochemistry for all seven cycles."""
    dosyalar = [HAM / f"BIOPRO_{harf}.xpt" for harf in "DEFGHIJ"]
    eksik = [hedef.name for hedef in dosyalar if not hedef.is_file()]
    if eksik:
        raise ValueError("Why: missing biochemistry files. Fix: restore " + ", ".join(eksik))
    parcalar = []
    for hedef in dosyalar:
        try:
            try:
                df, _ = pyreadstat.read_xport(str(hedef))
            except UnicodeDecodeError:
                df, _ = pyreadstat.read_xport(str(hedef), encoding="latin1")
        except (ValueError, OSError) as e:
            raise ValueError(f"Why: cannot read biochemistry file {hedef.name}. Fix: check the file.") from e
        df.columns = [c.upper() for c in df.columns]
        if "LBXSGTSI" not in df.columns and "LBXSGT" in df.columns:
            df = df.rename(columns={"LBXSGT": "LBXSGTSI"})
        gerekli = ["SEQN", "LBXSUA", "LBXSGTSI"]
        if any(kolon not in df.columns for kolon in gerekli):
            raise ValueError(f"Why: missing biochemistry fields in {hedef.name}. Fix: check its schema.")
        parcalar.append(df[gerekli])
    sonuc = pd.concat(parcalar, ignore_index=True)
    if sonuc["SEQN"].isna().any() or sonuc["SEQN"].duplicated().any():
        raise ValueError("Why: missing or duplicate participant IDs in biochemistry. Fix: check the cycles.")
    return sonuc


def orneklem_hazirla(vt: pd.DataFrame) -> pd.DataFrame:
    """Select observed covariates and design IDs before encoding model groups."""
    gerekli = ["LBXSUA", "LBXSGTSI", "BMI", "KOD924_DUSUK_SEKER", "TABAKA", "PSU"]
    secim = vt["YAS"].between(20, 74) & vt["GEBE"].ne(1).fillna(True) & vt["CINSIYET"].isin([1, 2])
    df = vt.loc[secim].dropna(subset=gerekli).copy()
    df["KADIN"] = df["CINSIYET"].eq(2).astype(float)
    df["KUME"] = df["TABAKA"].astype(str) + "_" + df["PSU"].astype(str)
    return df


def yedi_donem_sec(vt: pd.DataFrame) -> pd.DataFrame:
    """Require the seven two-year cycles that define the day-one weights."""
    donemler = [f"{yil}-{yil + 1}" for yil in range(2005, 2019, 2)]
    secilen = vt.loc[vt["DONGU"].isin(donemler)].copy()
    eksik = sorted(set(donemler) - set(secilen["DONGU"]))
    if eksik:
        raise ValueError("Why: missing analysis cycles: " + ", ".join(eksik) +
                         ". Fix: check the combined data and its eligible matches.")
    return secilen

def main():
    print("=" * 78)
    print("VA-34: KOD 924 VE DÜŞÜK ŞEKER VEKİLİ (ÜRİK ASİT & GGT)")
    print("=" * 78)
    print("UYARI: PSU-kümeli WLS tabakalı NHANES tasarımının tam varyans hesabı değildir;")
    print("standart hatalar ve p-değerleri anket tasarımına uygun analizle doğrulanmalıdır.")
    
    print("Kod 924 ve düşük şeker ölçütü taranıyor...")
    siniflar = gunluk_kod924()
    print(f"Bir günlük ölçüte uyan kişi sayısı: {int(siniflar['KOD924_DUSUK_SEKER'].eq(1).sum())}")
    
    vt = yedi_donem_sec(pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet"))
    vt["KOD924_DUSUK_SEKER"] = vt["SEQN"].map(siniflar["KOD924_DUSUK_SEKER"])
    vt["W_DIET"] = vt["SEQN"].map(siniflar["W_DIET"])
    vt = vt.dropna(subset=["KOD924_DUSUK_SEKER", "W_DIET"]).copy()
    if vt["KOD924_DUSUK_SEKER"].nunique() < 2:
        raise ValueError("Why: fewer than two observed recall groups. Fix: check DR1IFF coverage.")
    
    biopro = biyokimya_yukle()
    vt = vt.merge(biopro, on="SEQN", how="inner", validate="one_to_one")
        
    df = yedi_donem_sec(orneklem_hazirla(vt))
    if "KREATININ" in df.columns:
        def egfr_ckdepi2021(scr, yas, kadin):
            k = np.where(kadin == 1, 0.7, 0.9); a = np.where(kadin == 1, -0.241, -0.302)
            mn = np.minimum(scr / k, 1) ** a; mx = np.maximum(scr / k, 1) ** -1.200
            return 142 * mn * mx * (0.9938 ** yas) * np.where(kadin == 1, 1.012, 1.0)
        df["EGFR"] = egfr_ckdepi2021(df.KREATININ, df.YAS, df.KADIN)

    # Log GGT (çünkü enzimatik dağılımlar log-normaldir)
    df["LOG_GGT"] = np.log(df["LBXSGTSI"].clip(lower=1))

    kolonlar = ["LBXSUA", "LOG_GGT", "BMI", "YAS", "KADIN", "KOD924_DUSUK_SEKER", "W_DIET", "KUME"]
    if "EGFR" in df.columns:
        kolonlar.append("EGFR")
    sub = df[kolonlar].copy()
    print(f"\nÖrneklem büyüklüğü: {len(sub):,}")
    
    # Model 1: Uric Acid
    X1 = sm.add_constant(sub[["KOD924_DUSUK_SEKER", "BMI", "YAS", "KADIN"]])
    m1 = sm.WLS(sub["LBXSUA"].values, X1, weights=sub["W_DIET"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 1: Ürik Asit ~ Kod 924 düşük şeker vekili + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m1.summary().tables[1])
    
    # Model 2: Log GGT
    m2 = sm.WLS(sub["LOG_GGT"].values, X1, weights=sub["W_DIET"].values).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(sub.KUME)[0]}
    )
    
    print("\nMODEL 2: Log(GGT) ~ Kod 924 düşük şeker vekili + BMI + Yaş + Kadın")
    print("-" * 78)
    print(m2.summary().tables[1])

    if "EGFR" in sub.columns:
        sub3 = sub.dropna(subset=["EGFR"])
        print(f"\n{'=' * 78}\nEK — eGFR KONTROLLÜ TEST (2026-09-27, Büyük Sentez öncesi zorunlu, n={len(sub3):,})\n{'=' * 78}")
        X3 = sm.add_constant(sub3[["KOD924_DUSUK_SEKER", "BMI", "EGFR", "YAS", "KADIN"]])
        m3 = sm.WLS(sub3["LBXSUA"].values, X3, weights=sub3["W_DIET"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub3.KUME)[0]})
        print("\nMODEL 1b: Ürik Asit ~ Kod 924 düşük şeker vekili + BMI + eGFR + Yaş + Kadın")
        print("-" * 78)
        print(m3.summary().tables[1])

        m4 = sm.WLS(sub3["LOG_GGT"].values, X3, weights=sub3["W_DIET"].values).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(sub3.KUME)[0]})
        print("\nMODEL 2b: Log(GGT) ~ Kod 924 düşük şeker vekili + BMI + eGFR + Yaş + Kadın")
        print("-" * 78)
        print(m4.summary().tables[1])

if __name__ == "__main__":
    main()
