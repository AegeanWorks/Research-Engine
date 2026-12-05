"""
VA-01c: NHANES III (1988-1994) — MEKSİKALI-AMERİKAN OBEZİTE PREVALANSI, KENDİ HESABIMIZLA

============================================================================
ÖNCEDEN BELİRLENMİŞ ANALİZ PLANI (GUIDELINE §8 / K13)  Tarih: 2026-09-27
============================================================================

BAĞLAM
  VA-01b (HHANES 1982-84), Meksikalı-Amerikan yetişkinlerde obezite
  prevalansını (BMI>=30, erkek %14.9, kadın %23.4) NHANES III (1988-94)
  için YAYIMLANMIŞ bir rakamla (Flegal ve ark., erkek %24, kadın %35 —
  ikincil kaynak) karşılaştırmıştı. Bu betik o karşılaştırmanın
  NHANES III tarafını da KENDİ HESABIMIZA çevirir — VA-01b'nin kendi
  "sonraki adım" maddesi.

MANTIK
  NHANES III'ün DMARETHN (Race-ethnicity) değişkeni, standart ve
  iyi belgelenmiş NHANES III kodlamasını kullanır: 1=Hispanik olmayan
  Beyaz, 2=Hispanik olmayan Siyah, 3=Meksikalı-Amerikalı, 4=Diğer.
  NHANES III bu üç grubu (Meksikalı-Amerikalı dahil) kasıtlı olarak
  fazla örneklemiştir (oversample) — ham örneklemde n=20.050 içinde
  DMARETHN=3 oranı %26.5 (5.306 kişi), bu oversample tasarımıyla
  tutarlıdır (ulusal nüfus oranı değil, örneklenmiş sayı).

BİRİNCİL SONLANIM
  DMARETHN==3, 20-74 yaş, gebe olmayan yetişkinlerde, cinsiyete göre
  ağırlıklı (WTPFEX6) BMI>=30 prevalansı.

ÖNGÖRÜ (K13)
  Flegal ve ark.'ın yayımlanmış rakamına (erkek %24, kadın %35) yakın
  çıkmasını bekliyorum — bu, VA-01b'deki NHANES III tarafının kendi
  hesabımızla da doğrulanabileceği, ikincil kaynağa bağımlılığın
  kapanacağı anlamına gelir.
============================================================================
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
ESKI = KOK / "veri" / "ham" / "eski"

N3_ADULT_KOL = {
    "SEQN": (1, 5), "DMARETHN": (12, 12), "HSSEX": (15, 15),
    "HSAGEIR": (18, 19), "HSAGEU": (20, 20), "WTPFEX6": (61, 69),
    "SDPSTRA6": (44, 45), "SDPPSU6": (43, 43),
}
N3_EXAM_KOL = {"SEQN": (1, 5), "BMPWT": (1508, 1513), "BMPBMI": (1524, 1527),
               "BMPHT": (1528, 1532), "PEPPREG": (1625, 1625)}


def sabit_genislik_oku(yol: Path, kolonlar: dict) -> pd.DataFrame:
    colspecs = [(b - 1, e) for (b, e) in kolonlar.values()]
    df = pd.read_fwf(yol, colspecs=colspecs, names=list(kolonlar.keys()), dtype=str, encoding="latin1")
    for c in df.columns:
        s = df[c].str.strip().replace({"": None})
        df[c] = pd.to_numeric(s, errors="coerce")
    return df


def main():
    print("=" * 78)
    print("VA-01c: NHANES III (1988-94) MEKSİKALI-AMERİKAN OBEZİTESİ")
    print("=" * 78)

    adult = sabit_genislik_oku(ESKI / "n3_adult.dat", N3_ADULT_KOL)
    exam = sabit_genislik_oku(ESKI / "n3_exam.dat", N3_EXAM_KOL)
    df = adult.merge(exam, on="SEQN", how="inner")
    print(f"\nBirleşik örneklem: {len(df):,}")

    print("\nDMARETHN dağılımı (ham, ağırlıksız):")
    print(df.DMARETHN.value_counts().sort_index())

    df = df[df.HSAGEU == 2]  # yaş birimi yıl (yetişkin)
    df = df[(df.HSAGEIR >= 20) & (df.HSAGEIR <= 74)]
    df = df[df.PEPPREG != 1]  # gebe hariç
    df = df[df.BMPBMI.notna() & (df.BMPBMI > 10) & (df.BMPBMI < 80)]
    df = df[df.WTPFEX6 > 0]
    print(f"\nYetişkin (20-74), gebe hariç, geçerli BMI: {len(df):,}")

    ma = df[df.DMARETHN == 3]
    print(f"Meksikalı-Amerikalı (DMARETHN==3): {len(ma):,}")

    print("\n" + "=" * 78)
    print("MEKSİKALI-AMERİKAN OBEZİTE PREVALANSI (BMI>=30), CİNSİYETE GÖRE")
    print("=" * 78)
    flegal_yayimlanmis = {1: 24, 2: 35}  # erkek, kadin -- Flegal ve ark., NHANES III
    for cins, cad in {1: "Erkek", 2: "Kadın"}.items():
        g = ma[ma.HSSEX == cins]
        if len(g) < 10:
            continue
        w = g.WTPFEX6.values
        x = g.BMPBMI.values
        obez = np.average((x >= 30).astype(float), weights=w) * 100
        ort = np.average(x, weights=w)
        print(f"  {cad:6s} n={len(g):5,d}  ort.BMI={ort:5.2f}  obez(>=30)=%{obez:5.2f}  "
              f"(Flegal ve ark. yayımlanmış: %{flegal_yayimlanmis[cins]})")


if __name__ == "__main__":
    main()
