"""
VA-02e · 52 YILLIK TAM ZİNCİR: 1971-74 → 2021-23  (NHANES I, II, III + sürekli)

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI  (GUIDELINE §8)  Tarih: 2026-09-21
============================================================================

SORU (VA-02b'den doğdu)
  R > 1 obezite epidemisine mi özgü, yoksa BMI dağılımlarının GENEL bir
  özelliği mi? Test: kırılma ÖNCESİ aralık (1971-74 → 1976-80; prevalans
  ~%14.3 → %14.5, neredeyse düz).

YORUM KURALI (önceden)
  Kırılma öncesinde tüm yüzdelikler ±0.5 BMI içinde ve p95 - p5 farkı
  anlamlı değişmiyorsa  -> dağılım DURAĞANDI; imza kırılmayla BAŞLADI
  Kırılma öncesinde de p95 belirgin > p5 hareketi varsa -> imza epidemiden
  bağımsız bir dağılım özelliği; yorum (iddia 15) zayıflar

NOT: Δp50 ≈ 0 iken R = Δp95/Δp50 tanımsız/kararsızdır. Kırılma öncesi
için birincil ölçü R DEĞİL, mutlak Δp95 ve Δp5 ile (p95-p5) aralığının
değişimidir. Bu, veriyi görmeden yazıldı.
============================================================================
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import nhanes as nh
from va02_bmi_dagilim import veri_hazirla, dongu_ozeti, YUZDELIKLER, YAS_ALT, YAS_UST
from va02c_nhanes3_genisletme import nhanes3_hazirla
from va02d_kirilma import nhanes2_hazirla

KOL = ["SEQN", "BMXBMI", "RIAGENDR", "RIDAGEYR", "W", "SDMVSTRA", "SDMVPSU", "DONGU", "ORTA_NOKTA"]


def nhanes1_hazirla() -> pd.DataFrame:
    df = nh.nhanes1_yukle()
    n0 = len(df)
    df = df[(df.RIDAGEYR >= YAS_ALT) & (df.RIDAGEYR <= YAS_UST)]
    df = df[df.BMXBMI.notna() & (df.BMXBMI < 100) & df.W.notna() & (df.W > 0)]
    print(f"NHANES I filtre: {n0} -> 20-74 + BMI + ağırlık: {len(df)}  (gebe dışlanamadı)")
    return df[KOL]


def aralik_bootstrap(df, ilk, son, cins, n_boot=500, tohum=20260921):
    """p95-p5 aralığının değişimi ve Δp95, Δp5 için bootstrap GA."""
    rng = np.random.default_rng(tohum)
    alt = df[(df.RIAGENDR == cins) & (df.DONGU.isin([ilk, son]))]
    d5s, d95s, dr = [], [], []
    for _ in range(n_boot):
        parcalar = []
        for (_d, _s), g in alt.groupby(["DONGU", "SDMVSTRA"], observed=True):
            psu = g.SDMVPSU.unique()
            if len(psu) < 2:
                parcalar.append(g); continue
            sec = rng.choice(psu, size=len(psu), replace=True)
            parcalar.append(pd.concat([g[g.SDMVPSU == p] for p in sec]))
        o = pd.concat(parcalar)
        a = o[o.DONGU == ilk]; b = o[o.DONGU == son]
        pa = nh.agirlikli_yuzdelik(a.BMXBMI, a.W, [.05, .95])
        pb = nh.agirlikli_yuzdelik(b.BMXBMI, b.W, [.05, .95])
        d5s.append(pb[0] - pa[0]); d95s.append(pb[1] - pa[1])
        dr.append((pb[1] - pb[0]) - (pa[1] - pa[0]))
    ci = lambda v: (float(np.mean(v)), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)))
    return ci(d5s), ci(d95s), ci(dr)


def main():
    print("=" * 78); print("VA-02e · 52 YILLIK TAM ZİNCİR  1971-74 → 2021-23"); print("=" * 78)
    n1 = nhanes1_hazirla()
    n2 = nhanes2_hazirla()
    n3 = nhanes3_hazirla(faz_ayir=False)
    sk = veri_hazirla()[KOL]
    df = pd.concat([n1, n2, n3, sk], ignore_index=True)

    ozet = dongu_ozeti(df)
    ozet.to_csv(nh.CIKTI / "va02e_tam_zincir_ozet.csv", index=False, encoding="utf-8")

    print("\nTAM ZİNCİR — yüzdelikler:")
    print(ozet[["cinsiyet", "dongu", "n", "p5", "p25", "p50", "p75", "p95", "sd"]]
          .to_string(index=False, float_format=lambda v: f"{v:6.2f}"))

    print("\n" + "=" * 78)
    print("ARDIŞIK ARALIKLAR — Δp5, Δp50, Δp95, Δ(p95-p5)")
    print("=" * 78)
    satirlar = []
    for cins, g in ozet.groupby("cinsiyet", observed=True):
        g = g.sort_values("orta_nokta").reset_index(drop=True)
        for i in range(1, len(g)):
            a, b = g.iloc[i - 1], g.iloc[i]
            d5, d50, d95 = b.p5 - a.p5, b.p50 - a.p50, b.p95 - a.p95
            daralik = (b.p95 - b.p5) - (a.p95 - a.p5)
            satirlar.append({"cinsiyet": cins, "ilk": a.dongu, "son": b.dongu,
                             "yil": b.orta_nokta - a.orta_nokta,
                             "d_p5": d5, "d_p50": d50, "d_p95": d95, "d_aralik": daralik,
                             "R": d95 / d50 if abs(d50) > 0.3 else np.nan})
    ard = pd.DataFrame(satirlar)
    ard.to_csv(nh.CIKTI / "va02e_ardisik.csv", index=False, encoding="utf-8")
    for cins, g in ard.groupby("cinsiyet", observed=True):
        print(f"\n{cins}")
        for _, r in g.iterrows():
            Rs = f"{r.R:5.2f}" if np.isfinite(r.R) else "  n/a"
            print(f"  {r.ilk} -> {r.son:13s} ({r.yil:4.1f} yıl)  Δp5 {r.d_p5:+5.2f}  Δp50 {r.d_p50:+5.2f}"
                  f"  Δp95 {r.d_p95:+5.2f}  Δ(p95-p5) {r.d_aralik:+5.2f}  R {Rs}")

    print("\n" + "=" * 78)
    print("KIRILMA ÖNCESİ  1971-74 → 1976-80  — bootstrap GA (500)")
    print("=" * 78)
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        (m5, l5, u5), (m95, l95, u95), (mr, lr, ur) = aralik_bootstrap(df, "1971-1974", "1976-1980", cins)
        print(f"  {ad:6s}  Δp5 {m5:+5.2f} [{l5:+5.2f},{u5:+5.2f}]   Δp95 {m95:+5.2f} [{l95:+5.2f},{u95:+5.2f}]"
              f"   Δ(p95-p5) {mr:+5.2f} [{lr:+5.2f},{ur:+5.2f}]")
    print("\nKIRILMA  1976-80 → 1988-94  — aynı ölçüler (karşılaştırma için)")
    for cins, ad in ((1, "Erkek"), (2, "Kadın")):
        (m5, l5, u5), (m95, l95, u95), (mr, lr, ur) = aralik_bootstrap(df, "1976-1980", "1988-1994", cins)
        print(f"  {ad:6s}  Δp5 {m5:+5.2f} [{l5:+5.2f},{u5:+5.2f}]   Δp95 {m95:+5.2f} [{l95:+5.2f},{u95:+5.2f}]"
              f"   Δ(p95-p5) {mr:+5.2f} [{lr:+5.2f},{ur:+5.2f}]")

    print("\nDOĞRULAMA — obezite prevalansı (ham ağırlıklı) | Tur 01 yaş-std: 14.5 / 15.0 / 23.2 / 30.9")
    for dongu in ("1971-1974", "1976-1980", "1988-1994", "1999-2000"):
        g = df[df.DONGU == dongu]
        print(f"  {dongu}: %{np.average((g.BMXBMI >= 30).astype(float), weights=g.W) * 100:.1f}")
    print(f"\nÇıktılar: {nh.CIKTI}")


if __name__ == "__main__":
    main()
