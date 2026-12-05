"""
VA-22 · DAĞILIM GENİŞLEMESİ HANGİ DEPODA?
NHANES DXA · visseral/subkutan (2011-2018) + android/gynoid (2003-2018)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 — sonuçlara bakılmadan yazıldı)
Tarih: 2026-09-25
============================================================================
BAĞLAM
  [VA-02](../VA02-RAPOR.md): BMI dağılımı rijit kaymadı, GENİŞLEDİ. Δp95/Δp50 = 2.15-3.40.
  Bu heterojen duyarlılık gerektiriyor. Ama BMI bir TOPLAM ölçüsüdür —
  genişlemenin hangi yağ deposunda olduğu bilinmiyor.

  Üç bağımsız ip aynı yöne işaret ediyor:
    • [VA-25b](../VA25B-RAPOR.md): α2A subkutanda 2.35× yüksek; α2A/β2 oranı 3.59 vs 1.96
    • [VA-26](../VA26-RAPOR.md): ADRA2A BMI ile genetik ilişkili (0.525)
    • [G09](../../04_GOZLEMLER/G09-hafiflik-sisknlik-surekliligi.md): öznenin gözlemi SUBKUTAN bir süreç tarif ediyor

----------------------------------------------------------------------------
BİRİNCİL SONLANIM (tek) — "depo ekseninde genişleme"
----------------------------------------------------------------------------
  VA-02'nin istatistiğini ZAMAN yerine BMI GRADYANINA uygula:
      R_depo = Δp90 / Δp50   (en düşük BMI diliminden en yükseğe)
  Her depo için ayrı hesaplanır (visseral, subkutan).

  YORUM KURALI (önceden yazıldı):
    R ≈ 1  -> o depo BMI ile ORANTILI doluyor; kişiler arası ayrışma yok
    R > 1  -> üst kuyruk medyandan hızlı açılıyor; ayrışma O DEPODA
    R_vis > R_sub -> heterojenlik VİSSERAL tarafta
    R_sub > R_vis -> heterojenlik SUBKUTAN tarafta

  ⚠ Bu KESİTSEL bir gradyandır, zaman serisi DEĞİL. "BMI arttıkça" demek
    "zamanla" demek değildir. Nedensel yön çıkarılamaz.

----------------------------------------------------------------------------
İKİNCİL 1 — göreli değişkenlik
----------------------------------------------------------------------------
  Ağırlıklı CV (SD/ortalama) her BMI diliminde, her depo için.
  Mekanik kısıt: yüksek BMI'da yağ bir yerde OLMAK ZORUNDA; bu, mutlak SD'yi
  yukarı çeker. CV bu kısıttan kısmen bağımsızdır.

----------------------------------------------------------------------------
İKİNCİL 2 — SEKÜLER (asıl ilgi çekici olan)
----------------------------------------------------------------------------
  Android/gynoid oranı 2003-2018 (6 döngü, n≈31 000) — VAT/SAT'tan (4 döngü)
  daha uzun seri. Soru: **sabit BMI'de yağ dağılımı zamanla androide mi kaydı?**
  Model: DXXAGRAT ~ YIL10 + BMI + yaş + cinsiyet + etnik, WLS, PSU-kümeli SE.
  [VA-03](../VA03-RAPOR.md) mantığının antropometriye uygulanması.

----------------------------------------------------------------------------
KALİTE VE AĞIRLIK
----------------------------------------------------------------------------
  DXA tarama durumu bayrağı == 1 (geçerli) zorunlu. MEC ağırlığı (W_MEC).
  KANONIK_SERI değişken bazında (VA-21 dersi): VAT/SAT P_'de yok -> 2017-2018 tutulur.

----------------------------------------------------------------------------
SINIRLAMALAR (önceden)
----------------------------------------------------------------------------
  1. ⚠ DXA visseral yağ DOĞRUDAN görüntüleme değil, android bölgeden TÜRETİLMİŞ
     bir kestirimdir. BT/MR altın standardına göre hata payı taşır; özellikle
     çok yüksek BMI'da kalibrasyonu zayıflar.
  2. VAT/SAT yalnızca 2011-2018 -> seküler pencere kısa, kırılma dönemini içermez.
  3. Kesitsel; yaş-kohort-dönem ayrıştırılamaz.
  4. DXA masası ağırlık/boyut sınırı -> en ağır bireyler sistematik eksik
     (seçilim), ve bu tam olarak ilgilendiğimiz uçtur.
  5. Android/gynoid oranı bir ORANdır; payda da değişirse yorum karmaşıklaşır.
============================================================================
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import istatistik as sm
import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
YAS_ALT, YAS_UST = 20, 74

DILIM = {"<25": (0, 25), "25-30": (25, 30), "30-35": (30, 35),
         "35-40": (35, 40), "≥40": (40, 100)}


def veri() -> pd.DataFrame:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet",
                         columns=["SEQN", "DONGU", "ORTA_NOKTA", "W_MEC", "BMI", "YAS",
                                  "CINSIYET", "GEBE", "ETNIK", "TABAKA", "PSU"])
    vu = pd.read_parquet(GENIS / "vucut.parquet",
                         columns=["SEQN", "DXXVFATM", "DXXSATM", "DXXAGST",
                                  "DXXANFM", "DXXGYFM", "DXXAGRAT", "DXXAPFAT", "DXXGPFAT"])
    df = vt.merge(vu, on="SEQN", how="inner")
    df = df[(df.YAS >= YAS_ALT) & (df.YAS <= YAS_UST) & (df.GEBE != 1)
            & df.BMI.notna() & df.W_MEC.notna() & (df.W_MEC > 0)]
    df["KADIN"] = (df.CINSIYET == 2).astype(float)
    df["KUME"] = df.TABAKA.astype(str) + "_" + df.PSU.astype(str)
    df["YIL10"] = (df.ORTA_NOKTA - 2003.5) / 10
    return df


def yuzdelikler(g: pd.DataFrame, kol: str) -> dict:
    x, w = g[kol].values, g.W_MEC.values
    return {q: float(nh.agirlikli_yuzdelik(x, w, q / 100)) for q in (10, 50, 90)}


def depo_gradyani(df: pd.DataFrame, etiket: str) -> pd.DataFrame:
    """BİRİNCİL: R = Δp90/Δp50, BMI gradyanı boyunca, depo başına."""
    print("\n" + "=" * 100)
    print(f"BİRİNCİL — {etiket}: BMI gradyanı boyunca depo dağılımı")
    print("=" * 100)
    satir = []
    for depo, kol in (("VİSSERAL", "DXXVFATM"), ("SUBKUTAN", "DXXSATM")):
        print(f"\n  {depo}  (g)")
        print(f"  {'BMI':>8s} {'n':>6s} {'p10':>8s} {'p50':>8s} {'p90':>8s} "
              f"{'p90-p10':>9s} {'ağ.ort':>8s} {'ağ.SD':>8s} {'CV':>6s}")
        kayit = {}
        for ad, (lo, hi) in DILIM.items():
            g = df[(df.BMI >= lo) & (df.BMI < hi) & df[kol].notna()]
            if len(g) < 100:
                continue
            p = yuzdelikler(g, kol)
            ort = nh.agirlikli_ortalama(g[kol].values, g.W_MEC.values)
            var = nh.agirlikli_moment(g[kol].values, g.W_MEC.values, 2)
            sd = np.sqrt(var)
            print(f"  {ad:>8s} {len(g):>6,} {p[10]:>8.0f} {p[50]:>8.0f} {p[90]:>8.0f} "
                  f"{p[90] - p[10]:>9.0f} {ort:>8.0f} {sd:>8.0f} {sd / ort:>6.3f}")
            kayit[ad] = {"p10": p[10], "p50": p[50], "p90": p[90],
                         "ort": ort, "sd": sd, "cv": sd / ort, "n": len(g)}
        ilk, son = list(kayit)[0], list(kayit)[-1]
        d50 = kayit[son]["p50"] - kayit[ilk]["p50"]
        d90 = kayit[son]["p90"] - kayit[ilk]["p90"]
        R = d90 / d50 if d50 else float("nan")
        print(f"    Δp50 = {d50:+.0f} g   Δp90 = {d90:+.0f} g   "
              f"**R = Δp90/Δp50 = {R:.3f}**")
        print(f"    CV: {kayit[ilk]['cv']:.3f} ({ilk}) -> {kayit[son]['cv']:.3f} ({son})")
        satir.append({"veri": etiket, "depo": depo, "d_p50": d50, "d_p90": d90, "R": R,
                      "cv_ilk": kayit[ilk]["cv"], "cv_son": kayit[son]["cv"]})
    return pd.DataFrame(satir)


def sekuler_agrat(df: pd.DataFrame):
    """İKİNCİL 2: sabit BMI'de yağ dağılımı androide mi kaydı? (2003-2018)"""
    print("\n" + "=" * 100)
    print("İKİNCİL 2 — SEKÜLER: sabit BMI'de android/gynoid oranı (2003-2018)")
    print("=" * 100)
    sonuc = []
    for y, ad in (("DXXAGRAT", "android/gynoid oranı"),
                  ("DXXAPFAT", "android yağ %"),
                  ("DXXGPFAT", "gynoid yağ %")):
        d = df[[y, "W_MEC", "KUME", "ETNIK", "YIL10", "BMI", "YAS", "KADIN",
                "ORTA_NOKTA"]].dropna()
        d = d[d[y] > 0]
        if len(d) < 1000:
            print(f"  {ad}: yetersiz"); continue
        X = d[["YIL10", "BMI", "YAS", "KADIN"]].copy()
        X["BMI"] -= 30; X["YAS"] -= 45
        X = pd.concat([X, pd.get_dummies(d.ETNIK.astype(int), prefix="E",
                                         drop_first=True).astype(float)], axis=1)
        m = sm.WLS(d[y], sm.add_constant(X), weights=d.W_MEC).fit(
            cov_type="cluster", cov_kwds={"groups": pd.factorize(d.KUME)[0]})
        b = m.params["YIL10"]; lo, hi = m.conf_int().loc["YIL10"]
        print(f"  {ad:22s} n={len(d):>6,}  {b:+.4f} / 10 yıl  "
              f"[{lo:+.4f}, {hi:+.4f}]  p={m.pvalues['YIL10']:.4f}   "
              f"(dönem {int(d.ORTA_NOKTA.min())}-{int(d.ORTA_NOKTA.max())})")
        sonuc.append({"sonlanim": y, "ad": ad, "n": len(d), "katsayi_10yil": b,
                      "alt": lo, "ust": hi, "p": m.pvalues["YIL10"]})

    print("\n  Döngü serisi (ağırlıklı ortalama, göz denetimi):")
    print(f"  {'döngü':14s} {'n':>6s} {'AG oranı':>9s} {'android%':>9s} {'gynoid%':>9s} {'BMI':>6s}")
    for (dg, mid), g in df.dropna(subset=["DXXAGRAT"]).groupby(["DONGU", "ORTA_NOKTA"],
                                                               observed=True):
        print(f"  {dg:14s} {len(g):>6,} "
              f"{nh.agirlikli_ortalama(g.DXXAGRAT.values, g.W_MEC.values):>9.4f} "
              f"{nh.agirlikli_ortalama(g.DXXAPFAT.dropna().values, g.loc[g.DXXAPFAT.notna(), 'W_MEC'].values):>9.2f} "
              f"{nh.agirlikli_ortalama(g.DXXGPFAT.dropna().values, g.loc[g.DXXGPFAT.notna(), 'W_MEC'].values):>9.2f} "
              f"{nh.agirlikli_ortalama(g.BMI.values, g.W_MEC.values):>6.2f}")
    return pd.DataFrame(sonuc)


def main():
    print("=" * 100); print("VA-22 · DAĞILIM GENİŞLEMESİ HANGİ DEPODA?"); print("=" * 100)
    df = veri()
    print(f"Havuz: {len(df):,}")

    # VAT/SAT: geçerli tarama zorunlu
    vs = df[(df.DXXAGST == 1) & df.DXXVFATM.notna() & df.DXXSATM.notna()]
    print(f"VAT/SAT analitik (tarama geçerli): {len(vs):,}  "
          f"döngüler {sorted(vs.DONGU.unique())}")

    g_hepsi = depo_gradyani(vs, "tüm yetişkinler")

    # Cinsiyete göre — bilinen güçlü fark
    parcalar = [g_hepsi]
    for cins, etiket in ((1, "ERKEK"), (2, "KADIN")):
        parcalar.append(depo_gradyani(vs[vs.CINSIYET == cins], etiket))

    print("\n" + "=" * 100)
    print("BİRİNCİL SONUÇ — önceden yazılan karar kuralı")
    print("=" * 100)
    ozet = pd.concat(parcalar, ignore_index=True)
    print(f"  {'grup':18s} {'depo':10s} {'Δp50':>9s} {'Δp90':>9s} {'R':>7s} {'CV ilk→son':>16s}")
    for _, r in ozet.iterrows():
        print(f"  {r.veri:18s} {r.depo:10s} {r.d_p50:>9.0f} {r.d_p90:>9.0f} "
              f"{r.R:>7.3f} {r.cv_ilk:>7.3f}→{r.cv_son:.3f}")
    for grup in ozet.veri.unique():
        s = ozet[ozet.veri == grup]
        rv = float(s[s.depo == "VİSSERAL"].R.iloc[0])
        rs = float(s[s.depo == "SUBKUTAN"].R.iloc[0])
        kazanan = "VİSSERAL" if rv > rs else "SUBKUTAN"
        print(f"  -> {grup:18s} R_vis={rv:.3f}  R_sub={rs:.3f}  "
              f"heterojenlik daha çok: **{kazanan}**")

    # Android/gynoid, tüm 6 döngü
    ag = df[df.DXXAGRAT.notna()]
    print(f"\nAndroid/gynoid analitik: {len(ag):,}  döngüler {sorted(ag.DONGU.unique())}")
    sek = sekuler_agrat(ag)

    ozet.to_csv(nh.CIKTI / "va22_depo_gradyan.csv", index=False, encoding="utf-8")
    sek.to_csv(nh.CIKTI / "va22_sekuler_agrat.csv", index=False, encoding="utf-8")
    print(f"\nÇıktı: {nh.CIKTI / 'va22_depo_gradyan.csv'} · {nh.CIKTI / 'va22_sekuler_agrat.csv'}")


if __name__ == "__main__":
    main()
