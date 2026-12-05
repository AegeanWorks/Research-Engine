"""
VA-21 · OBEZOJEN TARAMASI: MARUZİYET ARTTI MI, AZALDI MI?
NHANES 1999-2023 · çevresel kimyasallar

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 — sonuç değerlerine bakılmadan)
Tarih: 2026-09-23
============================================================================

BAĞLAM
  Projenin katman haritasında L1 (MARUZİYET) katmanı boştu. [VA-04](VA04-RAPOR.md)
  gıda arzı kalemlerini test etti, HEPSİ null çıktı; başka hiçbir maruziyet
  sınıfı denenmedi. "Obezojen" hipotezleri literatürde yaygın ama bu projede
  HİÇ test edilmedi. Genişletilmiş VT ile artık mümkün.

  ⚠ Kesitsel obezojen-BMI ilişkisi ZAYIF bir testtir:
     - ters nedensellik (K7): obez birey daha çok işlenmiş gıda yer -> daha çok ftalat
     - idrar seyreltmesi ve GFR farkları
     - vücut yağı lipofilik bileşikler için depo
  Bu yüzden BİRİNCİL SORU kesitsel DEĞİL, SEKÜLER'dir.

----------------------------------------------------------------------------
BİRİNCİL SONLANIM (tek)
----------------------------------------------------------------------------
  Kreatinine göre düzeltilmiş idrar ΣDEHP metabolit toplamının
  (MEHP+MEOHP+MEHHP+MECPP) 1999-2018 seküler eğilimi.
  Model: ln(ΣDEHP/kreatinin) ~ YIL10 + yaş + cinsiyet + etnik
  WLS, ftalat alt örneklem ağırlığı, PSU-kümeli robust SE.

  YORUM KURALI (önceden yazıldı):
    Bir maruziyet, obezite artışının SÜRÜCÜSÜ olabilmek için o dönemde
    ARTMIŞ (ya da en azından azalmamış) olmalıdır.
      • eğilim > 0, anlamlı  -> Z1 uyumlu; aday ayakta
      • eğilim ~ 0           -> Z1 nötr
      • eğilim < 0, anlamlı  -> **Z1 BAŞARISIZ**: maruziyet azalırken sonuç
                                arttı. [H03](../03_HIPOTEZLER/kartlar/H03-fruktoz.md)'ün
                                tatlandırıcıda düştüğü tuzağın aynısı.
                                Aday SÜRÜCÜ olamaz (katkıda bulunmuş olabilir).

----------------------------------------------------------------------------
İKİNCİL
----------------------------------------------------------------------------
  1. Aynı seküler test: MEP, MBP, MBzP (diğer ftalatlar); BPA, triklosan,
     metil/propil paraben, benzofenon-3; kan kurşun, kadmiyum, cıva.
  2. Kesitsel BMI ilişkisi (ASİMETRİK yorum — §Bağlam'daki karıştırıcılar
     nedeniyle pozitif ilişki KANIT DEĞİL, yalnızca işaret).

----------------------------------------------------------------------------
AĞIRLIK — döngüye göre DEĞİŞİYOR (kritik)
----------------------------------------------------------------------------
  Ftalat/fenol alt örneklemi kendi ağırlığını taşır; MEC ağırlığı YANLIŞTIR.
    1999-2002      : WTSPH2YR
    2003-2004..2017-2018 : WTSA2YR
    2017-Mar2020   : WTSAPRP
    2021-2023      : WTPH2YR
  Kan metalleri tam MEC örnekleminde ölçülür -> W_MEC.

----------------------------------------------------------------------------
KREATİNİN — dosya değiştirmiş (⚠ tuzak)
----------------------------------------------------------------------------
  URXUCR `cevresel` tablosunda yalnızca 1999-2013 var; sonraki döngülerde
  ALB_CR dosyasına taşınmış -> `endokrin` tablosunda. İkisi birleştirilir.

----------------------------------------------------------------------------
SINIRLAMALAR (önceden)
----------------------------------------------------------------------------
  1. Tek spot idrar; kişi-içi gün-içi değişkenlik çok yüksek. Grup ortalaması
     için kabul edilebilir, birey sıralaması için zayıf.
  2. LOD altı değerler NHANES'te LOD/√2 ile doldurulmuş -> düşük uçta yapay.
  3. Kesitsel; nedensellik yok.
  4. Ftalat serisi 2018'de bitiyor (2021-23 farklı panel/ağırlık).
  5. Bu analiz "obezojen hipotezi yanlış" DEMEZ; yalnızca SÜRÜCÜLÜK için
     gereken zamansal koşulun sağlanıp sağlanmadığını söyler.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
YAS_ALT, YAS_UST = 20, 74

DEHP = ["URXMHP", "URXMOH", "URXMHH", "URXECP"]      # MEHP, MEOHP, MEHHP, MECPP

IDRAR = {
    "ΣDEHP":        DEHP,
    "MEP":          ["URXMEP"],
    "MBP":          ["URXMBP"],
    "MBzP":         ["URXMZP"],
    "MiBP":         ["URXMIB"],
    "BPA":          ["URXBPH"],
    "Triklosan":    ["URXTRS"],
    "Benzofenon-3": ["URXBP3"],
    "Metilparaben": ["URXMPB"],
    "Propilparaben": ["URXPPB"],
}
KAN = {"Kurşun": "LBXBPB", "Kadmiyum": "LBXBCD", "Cıva": "LBXTHG"}

AGIRLIK_SIRASI = ["WTSPH2YR", "WTSA2YR", "WTSAPRP", "WTPH2YR", "WTSB2YR", "WTSBPRP"]


def veri() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "ORTA_NOKTA", "W_MEC", "BMI", "YAS",
                                  "CINSIYET", "GEBE", "ETNIK", "TABAKA", "PSU", "KANONIK_SERI"])
    # ⚠ KANONIK_SERI burada TOPTAN uygulanmaz — değişken bazında uygulanır (bkz. kanonik()).

    cv = pd.read_parquet(GENIS / "cevresel.parquet")
    kols = ["SEQN"] + [c for c in set(sum(IDRAR.values(), []) + list(KAN.values())
                                      + AGIRLIK_SIRASI + ["URXUCR"]) if c in cv.columns]
    cv = cv[kols]

    # ⚠ Kreatinin dosya değiştirmiş: eksik kalanları endokrin (ALB_CR) tablosundan tamamla
    en = pd.read_parquet(GENIS / "endokrin.parquet", columns=["SEQN", "URXUCR"])
    en = en.rename(columns={"URXUCR": "URXUCR_ALB"})
    cv = cv.merge(en, on="SEQN", how="left")
    if "URXUCR" not in cv.columns:
        cv["URXUCR"] = np.nan
    cv["KREAT"] = cv.URXUCR.fillna(cv.URXUCR_ALB)

    df = vt.merge(cv, on="SEQN", how="left")

    # ftalat/fenol ağırlığı: mevcut olan ilk sütun
    df["W_KIM"] = np.nan
    for c in AGIRLIK_SIRASI:
        if c in df.columns:
            df["W_KIM"] = df.W_KIM.fillna(df[c])

    df = df[(df.YAS >= YAS_ALT) & (df.YAS <= YAS_UST) & (df.GEBE != 1) & df.BMI.notna()]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 2005.0) / 10

    # ΣDEHP (molar değil, kütle toplamı — bileşenler aynı birimde ng/mL)
    mevcut = [c for c in DEHP if c in df.columns]
    df["SDEHP"] = df[mevcut].sum(axis=1, min_count=len(mevcut))
    for ad, kols_ in IDRAR.items():
        if ad == "ΣDEHP":
            continue
        c = kols_[0]
        if c in df.columns:
            df[ad] = df[c]
    df["ΣDEHP"] = df.SDEHP
    return df


def kanonik(df: pd.DataFrame, y: str) -> pd.DataFrame:
    """KANONIK_SERI kuralının DEĞİŞKEN BAZINDA uygulanması.

    ⚠ Tuzak (2026-09-25'te bulundu): KANONIK_SERI toptan uygulanınca 2017-2018
      her değişken için düşer. Ama bu yalnızca P_ (2017-Mar2020) dosyası AYNI
      değişkeni taşıyorsa gereklidir (çift sayım riski ancak o zaman var).
      Ftalat/fenol ölçümleri P_'de YOK -> 2017-2018 o değişkenler için tek
      kaynaktır ve atılırsa seri gereksiz yere 2015'te biter.
    Kural: 2017-2018 satırları, y P_ satırlarında hiç ölçülmemişse TUTULUR.
    """
    p_var = df.loc[df.DONGU == "2017-Mar2020", y].notna().any()
    if p_var:
        return df[df.KANONIK_SERI]
    return df


def sekuler(df: pd.DataFrame, y: str, agirlik: str, kreatinin: bool) -> dict | None:
    df = kanonik(df, y)
    d = df[[y, agirlik, "KUME", "ETNIK", "YIL10", "YAS", "KADIN", "ORTA_NOKTA"] +
           (["KREAT"] if kreatinin else [])].dropna()
    d = d[(d[y] > 0) & (d[agirlik] > 0)]
    if kreatinin:
        d = d[d.KREAT > 0]
        d["DEGER"] = d[y] / d.KREAT * 100.0        # ng/mL per 100 mg/dL kreatinin
    else:
        d["DEGER"] = d[y]
    if len(d) < 800:
        return None
    X = d[["YIL10", "YAS", "KADIN"]].copy()
    X["YAS"] = X.YAS - 45
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    m = sm.WLS(np.log(d.DEGER), sm.add_constant(X), weights=d[agirlik]).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    b = m.params["YIL10"]; lo, hi = m.conf_int().loc["YIL10"]
    return {"analit": y, "n": len(d),
            "ilk_dongu": d.ORTA_NOKTA.min(), "son_dongu": d.ORTA_NOKTA.max(),
            "degisim_pct_10yil": (np.exp(b) - 1) * 100,
            "alt": (np.exp(lo) - 1) * 100, "ust": (np.exp(hi) - 1) * 100,
            "p": m.pvalues["YIL10"]}


def kesitsel(df: pd.DataFrame, y: str, agirlik: str, kreatinin: bool) -> dict | None:
    df = kanonik(df, y)
    kols =[y, agirlik, "KUME", "ETNIK", "BMI", "YAS", "KADIN", "ORTA_NOKTA"] + (["KREAT"] if kreatinin else [])
    d = df[kols].dropna()
    d = d[(d[y] > 0) & (d[agirlik] > 0)]
    if kreatinin:
        d = d[d.KREAT > 0]
        d["DEGER"] = d[y] / d.KREAT * 100.0
    else:
        d["DEGER"] = d[y]
    if len(d) < 800:
        return None
    X = d[["BMI", "YAS", "KADIN", "ORTA_NOKTA"]].copy()
    X["BMI"] = X.BMI - 30; X["YAS"] = X.YAS - 45; X["ORTA_NOKTA"] = X.ORTA_NOKTA - 2010
    X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E", drop_first=True).astype(float)], axis=1)
    m = sm.WLS(np.log(d.DEGER), sm.add_constant(X), weights=d[agirlik]).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    return {"analit": y, "bmi_pct_birim": (np.exp(m.params["BMI"]) - 1) * 100,
            "bmi_p": m.pvalues["BMI"], "n": len(d)}


def main():
    print("=" * 96); print("VA-21 · OBEZOJEN TARAMASI"); print("=" * 96)
    df = veri()
    print(f"Analitik havuz: {len(df):,}   kreatinin geçerli: {int(df.KREAT.notna().sum()):,}")
    print(f"Ftalat/fenol ağırlığı geçerli: {int(df.W_KIM.notna().sum()):,}")

    print("\n" + "=" * 96)
    print("BİRİNCİL + İKİNCİL 1 — SEKÜLER EĞİLİM (kreatinine göre düzeltilmiş)")
    print("=" * 96)
    print(f"  {'analit':14s} {'n':>7s} {'dönem':>13s} {'%/10 yıl':>10s} {'%95 GA':>20s} {'p':>9s}")
    sonuc = []
    for ad in IDRAR:
        r = sekuler(df, ad if ad != "ΣDEHP" else "ΣDEHP", "W_KIM", kreatinin=True)
        if r is None:
            print(f"  {ad:14s} — yetersiz veri"); continue
        r["grup"] = "idrar (kreatinin düzeltmeli)"; r["ad"] = ad
        sonuc.append(r)
        yon = "↓↓" if r["ust"] < 0 else ("↑↑" if r["alt"] > 0 else "~")
        print(f"  {ad:14s} {r['n']:>7,} {int(r['ilk_dongu'])}-{int(r['son_dongu']):<6} "
              f"{r['degisim_pct_10yil']:>+10.1f} [{r['alt']:>+7.1f},{r['ust']:>+7.1f}] "
              f"{r['p']:>9.4f} {yon}")

    print(f"\n  {'kan metali':14s} {'n':>7s} {'dönem':>13s} {'%/10 yıl':>10s} {'%95 GA':>20s} {'p':>9s}")
    for ad, c in KAN.items():
        if c not in df.columns:
            continue
        r = sekuler(df, c, "W_MEC", kreatinin=False)
        if r is None:
            print(f"  {ad:14s} — yetersiz"); continue
        r["grup"] = "kan"; r["ad"] = ad
        sonuc.append(r)
        yon = "↓↓" if r["ust"] < 0 else ("↑↑" if r["alt"] > 0 else "~")
        print(f"  {ad:14s} {r['n']:>7,} {int(r['ilk_dongu'])}-{int(r['son_dongu']):<6} "
              f"{r['degisim_pct_10yil']:>+10.1f} [{r['alt']:>+7.1f},{r['ust']:>+7.1f}] "
              f"{r['p']:>9.4f} {yon}")

    print("\n" + "=" * 96)
    print("İKİNCİL 2 — KESİTSEL BMI İLİŞKİSİ (⚠ ters nedensellik açık, kanıt değil)")
    print("=" * 96)
    print(f"  {'analit':14s} {'n':>7s} {'%/BMI birimi':>13s} {'p':>9s}")
    kes = []
    for ad in IDRAR:
        r = kesitsel(df, ad if ad != "ΣDEHP" else "ΣDEHP", "W_KIM", kreatinin=True)
        if r:
            r["ad"] = ad; kes.append(r)
            print(f"  {ad:14s} {r['n']:>7,} {r['bmi_pct_birim']:>+13.2f} {r['bmi_p']:>9.4f}")
    for ad, c in KAN.items():
        if c not in df.columns:
            continue
        r = kesitsel(df, c, "W_MEC", kreatinin=False)
        if r:
            r["ad"] = ad; kes.append(r)
            print(f"  {ad:14s} {r['n']:>7,} {r['bmi_pct_birim']:>+13.2f} {r['bmi_p']:>9.4f}")

    pd.DataFrame(sonuc).to_csv(nh.CIKTI / "va21_sekuler.csv", index=False, encoding="utf-8")
    pd.DataFrame(kes).to_csv(nh.CIKTI / "va21_kesitsel.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 96); print("ÖNCEDEN YAZILAN KARAR KURALI"); print("=" * 96)
    s = pd.DataFrame(sonuc)
    dusen = s[(s.ust < 0)]
    artan = s[(s.alt > 0)]
    notr = s[(s.alt <= 0) & (s.ust >= 0)]
    print(f"  ANLAMLI AZALAN  ({len(dusen)}): {list(dusen.ad)}")
    print(f"  ANLAMLI ARTAN   ({len(artan)}): {list(artan.ad)}")
    print(f"  NÖTR            ({len(notr)}): {list(notr.ad)}")
    print("\n  -> Anlamlı AZALAN her analit, obezite artışının SÜRÜCÜSÜ olma")
    print("     iddiasında Z1'de BAŞARISIZ olur (katkıda bulunmuş olabilir).")


if __name__ == "__main__":
    main()
