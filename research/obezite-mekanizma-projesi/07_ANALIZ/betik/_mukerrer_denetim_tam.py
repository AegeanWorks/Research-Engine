"""
Teşhis (DUZELTME-2026-10-03 §B'nin denetlenmemiş 25 betiği için): hangi DEĞİŞKENLER
çift sayım riski taşıyor?

Mantık: CDC, 2017-Mar2020 (P_) dosyalarında 2017-2018 katılımcılarına yeni SEQN atadı.
Bir betik ancak kullandığı değişken HEM "2017-2018" HEM "2017-Mar2020" döngüsünde
dolu olduğunda aynı kişileri iki kez sayar. Bu yüzden betik betik mantık tekrarlamak
yerine, birleşik VT'nin ve genis/*.parquet tablolarının HER sütunu için iki döngüdeki
dolu-değer sayısı raporlanır. Karar kuralı:

  her iki döngüde de dolu  -> RİSK VAR   (o sütunu DONGU/KANONIK_SERI filtresi olmadan
                                          kullanan her betik çift sayıyor)
  yalnızca birinde dolu    -> RİSK YOK   (iç birleştirme diğer kopyayı zaten düşürür)
  ikisinde de boş          -> İLGİSİZ     (2017 penceresi dışı değişken)

Çıktı: cikti/_mukerrer_denetim_tam.csv
"""
from __future__ import annotations

import pandas as pd

import nhanes as nh

BIRLESIK = nh.KOK / "veri" / "birlesik"
GENIS = nh.KOK / "veri" / "genis"
J, P = "2017-2018", "2017-Mar2020"


def dongu_etiketle(df: pd.DataFrame, vt_harita: pd.Series) -> pd.Series:
    """Tabloda DONGU yoksa SEQN -> DONGU haritasıyla etiketler."""
    if "DONGU" in df.columns:
        return df.DONGU.astype(str)
    return df.SEQN.map(vt_harita).astype(str)


def tabloyu_tara(ad: str, df: pd.DataFrame, dongu: pd.Series) -> list[dict]:
    j_mask, p_mask = (dongu == J), (dongu == P)
    nj_toplam, np_toplam = int(j_mask.sum()), int(p_mask.sum())
    satir = []
    for kol in df.columns:
        if kol in ("SEQN", "DONGU"):
            continue
        dolu = df[kol].notna()
        nj, npp = int((dolu & j_mask).sum()), int((dolu & p_mask).sum())
        durum = ("RISK" if (nj > 0 and npp > 0)
                 else "ILGISIZ" if (nj == 0 and npp == 0)
                 else "TEK_KOPYA")
        satir.append({"tablo": ad, "sutun": kol, "n_2017_2018": nj,
                      "n_2017_Mar2020": npp, "durum": durum,
                      "tablo_n_J": nj_toplam, "tablo_n_P": np_toplam})
    return satir


def main() -> None:
    vt = pd.read_parquet(BIRLESIK / "nhanes_birlesik.parquet")
    harita = vt.set_index("SEQN").DONGU.astype(str)
    harita = harita[~harita.index.duplicated()]

    print("=" * 96)
    print("ÇİFT SAYIM DENETİMİ — sütun düzeyinde (DUZELTME-2026-10-03 §B)")
    print("=" * 96)
    print(f"Birleşik VT: {len(vt):,} satır · {J}: {(vt.DONGU == J).sum():,} · "
          f"{P}: {(vt.DONGU == P).sum():,}")

    tum = tabloyu_tara("birlesik", vt, vt.DONGU.astype(str))
    for yol in sorted(GENIS.glob("*.parquet")):
        try:
            g = pd.read_parquet(yol)
        except Exception as e:                      # bozuk/kısmi tablo atlanır
            print(f"  ✗ {yol.name}: {e}")
            continue
        if "SEQN" not in g.columns:
            print(f"  – {yol.name}: SEQN yok, atlandı")
            continue
        tum += tabloyu_tara(yol.stem, g, dongu_etiketle(g, harita))

    d = pd.DataFrame(tum)
    d.to_csv(nh.CIKTI / "_mukerrer_denetim_tam.csv", index=False, encoding="utf-8")

    print("\nTABLO BAZINDA ÖZET (sütun sayısı)")
    print(d.pivot_table(index="tablo", columns="durum", values="sutun",
                        aggfunc="count", fill_value=0).to_string())

    riskli = d[d.durum == "RISK"]
    print(f"\nRİSKLİ SÜTUN SAYISI: {len(riskli):,} / {len(d):,}")
    print("\nRİSKLİ SÜTUNLARIN TABLO DAĞILIMI")
    print(riskli.tablo.value_counts().to_string())
    print(f"\nÇıktı: {nh.CIKTI / '_mukerrer_denetim_tam.csv'}")


if __name__ == "__main__":
    main()
