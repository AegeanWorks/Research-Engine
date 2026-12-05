"""
VA-03 · SERUM BİYOBELİRTEÇLERİ: SABİT BMI'DE SEKÜLER DEĞİŞİM
Birleşik NHANES 1999-2023

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)  Tarih: 2026-09-21
============================================================================

SORU
  Mekanizma haritasındaki düğümlere karşılık gelen serum biyobelirteçleri,
  BMI SABİT TUTULDUĞUNDA 1999-2023 arasında değişti mi?

MANTIK
  Belirteç = adipozitenin SONUCU ise  -> BMI sabitken yıl etkisi ≈ 0
  Belirteç adipozitenin ÜSTÜNDE bir şeyi yansıtıyorsa -> yıl etkisi ≠ 0
  İkincisi bir SÜRÜCÜ imzasıdır: maruziyet değişmiş, bedene yansımış.

BİRİNCİL SONLANIM (tek)
  Her belirteç için: WLS  belirteç ~ yıl + BMI + yaş + cinsiyet
  Yıl katsayısı (10 yıl başına), BMI sabitken.
  Belirteçler (mekanizma düğümüne göre, veri görülmeden seçildi):
    URIK_ASIT   -> H03 fruktokinaz / D8 ürik asit-NOX
    OZMOLALITE  -> D3 aldoz redüktaz / hiperozmolalite
    SODYUM      -> D4 doku sodyumu
    ALT, GGT    -> hepatik DNL (Tur 08, Eissing)
    TG_ACLIK    -> hepatik DNL çıktısı
    INSULIN     -> insülin ekseni (SWELL1 sinyali, Tur 10)
    HOMA_IR     -> insülin direnci
    GLUKOZ_ACLIK
    CRP_MGL     -> inflamasyon
    HBA1C

İKİNCİL
  - BMI × yıl etkileşimi: belirteç-BMI eğimi zamanla dikleşti mi?
  - Cinsiyete göre ayrı model

YORUM KURALI (önceden)
  |yıl katsayısı| > belirtecin 1999 SD'sinin %10'u/10yıl VE p<0.01 -> "anlamlı seküler kayma"
  Aksi -> "adipoziteyle açıklanıyor"

ÖNCEDEN YAZILAN SINIRLAMALAR
  1. ASSAY DEĞİŞİMİ: NHANES laboratuvar yöntemleri döngüler arasında değişti
     (ör. ürik asit, kreatinin, insülin yöntem kaymaları belgelenmiş). Sabit
     BMI'de bir seküler kayma, biyoloji DEĞİL assay kayması olabilir. Bu analiz
     bunu AYIRAMAZ. Bulgular "aday sinyal" statüsündedir; NHANES crosswalk
     denklemleriyle doğrulanmalıdır -> VA-03b.
  2. Standart hatalar: PSU-kümelenmiş sağlam SE (yaklaşık); tasarım-tabanlı
     Taylor SE değil.
  3. Açlık belirteçleri (GLU/INS/TG) açlık alt-örneklem ağırlığıyla; BIOPRO
     belirteçleri MEC ağırlığıyla.
  4. 2021-2023 yanıt oranı düşük (%25.7).

POPÜLASYON
  20-74 yaş, gebe hariç, BMI geçerli. VA-02 ile aynı.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import istatistik as sm   # statsmodels.api engelleniyor — bkz. istatistik.py

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"

BELIRTECLER = {
    # ad: (ağırlık sütunu, log dönüşüm?)
    "URIK_ASIT":    ("W_MEC",   False),
    "OZMOLALITE":   ("W_MEC",   False),
    "SODYUM":       ("W_MEC",   False),
    "ALT":          ("W_MEC",   True),
    "GGT":          ("W_MEC",   True),
    "TG_ACLIK":     ("W_ACLIK", True),
    "INSULIN":      ("W_ACLIK", True),
    "HOMA_IR":      ("W_ACLIK", True),
    "GLUKOZ_ACLIK": ("W_ACLIK", False),
    "CRP_MGL":      ("W_MEC",   True),
    "HBA1C":        ("W_MEC",   False),
}


def hazirla() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    n0 = len(vt)
    vt = vt[(vt.YAS >= 20) & (vt.YAS <= 74)]
    vt = vt[vt.GEBE != 1]
    vt = vt[vt.BMI.notna() & (vt.BMI < 100)]
    vt["YIL10"] = (vt.ORTA_NOKTA - 1999.5) / 10.0     # 1999-2000 = 0, 10 yıl başına
    vt["KADIN"] = (vt.CINSIYET == 2).astype(float)
    vt["KUME"] = vt.TABAKA.astype(str) + "_" + vt.PSU.astype(str)
    print(f"Popülasyon: {n0} -> 20-74, gebe hariç, BMI geçerli: {len(vt)}")
    return vt


def model(df: pd.DataFrame, y: str, w: str, log: bool, etkilesim: bool = False):
    d = df[[y, w, "YIL10", "BMI", "YAS", "KADIN", "KUME"]].dropna()
    d = d[d[w] > 0]
    if log:
        d = d[d[y] > 0]
        yv = np.log(d[y].values)
    else:
        yv = d[y].values
    X = pd.DataFrame({"const": 1.0, "YIL10": d.YIL10, "BMI": d.BMI - 27.0,   # BMI merkezi 27
                      "YAS": d.YAS - 45.0, "KADIN": d.KADIN})
    if d.KADIN.nunique() < 2:            # cinsiyet-katmanlı model: sabit sütunu at
        X = X.drop(columns=["KADIN"])
    if etkilesim:
        X["YIL10xBMI"] = X.YIL10 * X.BMI
    m = sm.WLS(yv, X, weights=d[w].values).fit(cov_type="cluster",
                                                cov_kwds={"groups": pd.factorize(d.KUME)[0]})
    return m, len(d)


def main():
    print("=" * 78); print("VA-03 · SABİT BMI'DE SEKÜLER BİYOBELİRTEÇ DEĞİŞİMİ"); print("=" * 78)
    vt = hazirla()

    # 1999-2000 referans SD'leri (yorum kuralı için)
    ref = vt[vt.DONGU == "1999-2000"]

    satirlar = []
    for y, (w, log) in BELIRTECLER.items():
        if y not in vt.columns:
            continue
        m, n = model(vt, y, w, log)
        mi, _ = model(vt, y, w, log, etkilesim=True)
        r = ref[ref[y].notna() & (ref[y] > 0 if log else True)]
        ref_ort = nh.agirlikli_ortalama(r[y], r[w]) if len(r) else np.nan
        ref_sd = np.sqrt(nh.agirlikli_moment(r[y], r[w], 2)) if len(r) else np.nan
        b = m.params["YIL10"]; se = m.bse["YIL10"]; p = m.pvalues["YIL10"]
        if log:
            # log ölçekte katsayı ≈ oransal değişim
            etki_txt = f"{(np.exp(b) - 1) * 100:+.1f}% / 10 yıl"
            esik_gecti = abs(np.exp(b) - 1) > 0.10 * (ref_sd / ref_ort) and p < 0.01
        else:
            etki_txt = f"{b:+.3f} / 10 yıl"
            esik_gecti = abs(b) > 0.10 * ref_sd and p < 0.01
        satirlar.append({
            "belirtec": y, "n": n, "log": log,
            "ref1999_ort": ref_ort, "ref1999_sd": ref_sd,
            "yil10_katsayi": b, "yil10_se": se, "yil10_p": p,
            "yil10_etki": etki_txt,
            "bmi_katsayi": m.params["BMI"], "bmi_p": m.pvalues["BMI"],
            "etkilesim_yilxbmi": mi.params["YIL10xBMI"], "etkilesim_p": mi.pvalues["YIL10xBMI"],
            "sekuler_kayma": "EVET" if esik_gecti else "hayır",
        })
    out = pd.DataFrame(satirlar)
    out.to_csv(nh.CIKTI / "va03_sekuler_sabit_bmi.csv", index=False, encoding="utf-8")

    print("\nBİRİNCİL: yıl etkisi (10 yıl başına), BMI + yaş + cinsiyet sabit")
    print("-" * 78)
    for _, r in out.iterrows():
        yildiz = "***" if r.yil10_p < 0.001 else "**" if r.yil10_p < 0.01 else "*" if r.yil10_p < 0.05 else ""
        print(f"  {r.belirtec:13s} n={r.n:6d}  yıl: {r.yil10_etki:>16s}  p={r.yil10_p:.4f} {yildiz:3s}"
              f"  | ref1999 {r.ref1999_ort:7.2f}±{r.ref1999_sd:5.2f}  | seküler: {r.sekuler_kayma}")

    print("\nİKİNCİL: BMI×yıl etkileşimi (eğim dikleşiyor mu?)")
    print("-" * 78)
    for _, r in out.iterrows():
        yildiz = "***" if r.etkilesim_p < 0.001 else "**" if r.etkilesim_p < 0.01 else "*" if r.etkilesim_p < 0.05 else ""
        print(f"  {r.belirtec:13s}  BMI eğimi {r.bmi_katsayi:+.4f}  | yıl×BMI {r.etkilesim_yilxbmi:+.5f}  p={r.etkilesim_p:.4f} {yildiz}")

    # Cinsiyete göre
    print("\nCİNSİYETE GÖRE yıl etkisi (10 yıl, sabit BMI)")
    print("-" * 78)
    cins_satir = []
    for y, (w, log) in BELIRTECLER.items():
        if y not in vt.columns:
            continue
        for c, ad in ((0.0, "E"), (1.0, "K")):
            sub = vt[vt.KADIN == c]
            m, n = model(sub, y, w, log)
            b = m.params["YIL10"]; p = m.pvalues["YIL10"]
            txt = f"{(np.exp(b) - 1) * 100:+.1f}%" if log else f"{b:+.3f}"
            cins_satir.append({"belirtec": y, "cinsiyet": ad, "n": n, "yil10": b, "p": p, "etki": txt})
        e = [s for s in cins_satir if s["belirtec"] == y]
        print(f"  {y:13s}  E: {e[0]['etki']:>8s} (p={e[0]['p']:.3f})   K: {e[1]['etki']:>8s} (p={e[1]['p']:.3f})")
    pd.DataFrame(cins_satir).to_csv(nh.CIKTI / "va03_cinsiyet.csv", index=False, encoding="utf-8")

    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
