"""
GENİŞLETİLMİŞ VERİ TABANI — v2, RESMÎ KATALOĞA DAYALI

v1'İN KUSURU: dosya adları TAHMİN EDİLİP ağdan yoklanıyordu. CDC kısıtlaması
sessiz yanlış negatif üretti; sınanan 16 dosyanın 13'ü aslında vardı.
Somut sonuç: ilac ve anket tabloları 2003-2004 ve 2005-2006 döngülerini
hiç içermiyordu ve [VA-03e](../VA03-RAPOR.md) yanlış çalıştı.

v2: `cikti/nhanes_resmi_katalog.csv` (CDC'nin kendi listesi, 1 598 dosya) +
    `veri/ham/` yerel aynası. AĞA HİÇ ÇIKMAZ.

KAVRAM EŞLEME: katalogdaki dosya adından "kök" çıkarılır —
    P_ öneki at  ->  sondaki tek harfli _B.._L sonekini at  ->  kalan = kök
    "RXQ_RX_C" -> "RXQ_RX" ; "P_DIQ" -> "DIQ" ; "L24PH_C" -> "L24PH"
"""
from __future__ import annotations

import re

import pandas as pd
import pyreadstat

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"
GENIS.mkdir(parents=True, exist_ok=True)

ALANLAR: dict[str, list[str]] = {
    "cevresel": ["PHTHTE", "L24PH", "PHPYPA", "EPHPP", "EPH", "L24EPH", "PFAS", "PFC",
                 "L24PFC", "PBCD", "L06BMT", "IHG", "UM", "UHM", "L06UHM", "UTAS", "UTASS",
                 "PERNT", "UCPERNT", "COT", "L06COT", "OPD", "L26OPD", "UPHOPM", "PP",
                 "VOCWB", "L04VOC", "UVOC", "PCBPOL", "SSPCB", "L28POC", "PSTPOL",
                 "BFRPOL", "L28NPB", "AMDGYD", "ETHOX", "SSDEET", "FORMAL", "IHGEM",
                 "UIO", "L06UIO", "CUSEZN"],
    "endokrin": ["THYROD", "L40T4", "LAB18T4", "TST", "TESTOST", "VID", "VITD", "L06VID",
                 "FOLATE", "FOLFMS", "L06FOL", "FOLDS", "B12", "VITB12", "FERTIN", "FETIB",
                 "L06TFR", "CBC", "L25", "LAB25", "APOB", "ALB_CR", "L16", "UCFLOW"],
    "vucut":    ["DXXFEM", "DXXSPN", "DXXAG", "LUX", "BPX", "BPXO"],
    "anket":    ["PAQ", "PAQIAF", "SLQ", "SMQ", "ALQ", "DIQ", "BPQ", "MCQ", "OSQ", "DPQ",
                 "FSQ", "DBQ", "OCQ", "HUQ", "RHQ", "WHQ", "HIQ", "INQ"],
    "ilac":     ["RXQ_RX"],
    "diyet":    ["DR1TOT", "DRXTOT", "DR2TOT", "DSQTOT", "DSQ1", "DSQ2"],
}

YIL_ESLEME = {"2017-2020": "2017-Mar2020"}
ATILACAK = {"SDDSRVYR", "RIDSTATR"}
SONEK = re.compile(r"_[B-Z]$")


def kok_ad(dosya: str) -> str:
    d = dosya.upper()
    if d.startswith("P_"):
        d = d[2:]
    return SONEK.sub("", d)


def yukle_yerel(dosya: str) -> pd.DataFrame | None:
    yol = nh.HAM / f"{dosya}.xpt"
    if not yol.exists() or yol.stat().st_size < nh.MIN_BAYT:
        return None
    for enc in (None, "latin1", "cp1252"):
        try:
            df, _ = (pyreadstat.read_xport(str(yol)) if enc is None
                     else pyreadstat.read_xport(str(yol), encoding=enc))
            break
        except UnicodeDecodeError:
            continue
        except Exception:
            return None
    else:
        return None
    df.columns = [c.upper() for c in df.columns]
    if "SEQN" not in df.columns:
        return None
    return df.drop(columns=[c for c in ATILACAK if c in df.columns])


def main():
    kat = pd.read_csv(nh.CIKTI / "nhanes_resmi_katalog.csv")
    kat["kok"] = kat.dosya_adi.map(kok_ad)
    kat["dongu"] = kat.yillar.map(lambda y: YIL_ESLEME.get(str(y).strip(), str(y).strip()))
    kat = kat[kat.dongu.isin(nh.DONGU_ADI.keys())]
    print("=" * 78); print("GENİŞLETİLMİŞ VT v2 — resmî katalog + yerel ayna"); print("=" * 78)
    print(f"Katalogda döngüye eşlenen dosya: {len(kat):,}")

    tablolar = {}
    for alan, kokler in ALANLAR.items():
        print(f"\n{'=' * 78}\nALAN: {alan}\n{'=' * 78}")
        alt = kat[kat.kok.isin([k.upper() for k in kokler])]
        dongu_tab: dict[str, pd.DataFrame] = {}
        kalem_parcalar: list[pd.DataFrame] = []      # kişi başı ÇOK satırlı dosyalar
        eksik_dosya, kalem_dosya = [], []
        for kok, g in alt.groupby("kok"):
            n_ok = 0
            for _, r in g.iterrows():
                df = yukle_yerel(r.dosya_adi)
                if df is None or df.empty:
                    eksik_dosya.append(r.dosya_adi); continue
                df = df.loc[:, ~df.columns.duplicated()]
                d = r.dongu

                # ⚠ KALEM DÜZEYİ DOSYA TUZAĞI (2026-09-23'te bulundu):
                #   PAQIAF (aktivite başına satır), DSQ1/DSQ2 (takviye başına satır),
                #   RXQ_RX (reçete başına satır) kişi başına ÇOK satır taşır.
                #   Kişi düzeyi tabloya `outer merge` ile girerse satırları ÇOĞALTIR
                #   (anket tablosunda 1999-2006'da 12 146 kişi ikilenmişti) ve
                #   bu tabloyu kullanan her ağırlıklı tahmini bozar.
                #   -> Kişi düzeyi tablodan AYRILIR, ayrı "_kalem" tablosuna yazılır.
                if df.SEQN.duplicated().any():
                    kalem_dosya.append(r.dosya_adi)
                    df2 = df.copy()
                    df2["DONGU"] = d
                    df2["ORTA_NOKTA"] = nh.DONGU_ADI[d].orta_nokta
                    kalem_parcalar.append(df2)
                    n_ok += 1
                    continue

                if d in dongu_tab:
                    onceki = dongu_tab[d]
                    yeni = [c for c in df.columns if c != "SEQN" and c not in onceki.columns]
                    if yeni:
                        dongu_tab[d] = onceki.merge(df[["SEQN"] + yeni], on="SEQN", how="outer")
                else:
                    dongu_tab[d] = df
                n_ok += 1
            print(f"  {kok:10s} {n_ok:2d}/{len(g):2d} döngü")
        if kalem_dosya:
            print(f"  ⓘ kalem düzeyi (kişi başı çok satır) → ayrı tabloya: {sorted(set(kalem_dosya))[:10]}")
            kt = pd.concat(kalem_parcalar, ignore_index=True, sort=False)
            kt = kt.loc[:, ~kt.columns.duplicated()]
            kt.to_parquet(GENIS / f"{alan}_kalem.parquet", index=False)
            print(f"     -> {alan}_kalem.parquet  {kt.shape[0]:,} × {kt.shape[1]}")
        if eksik_dosya:
            print(f"  ⚠ yerelde bulunamayan {len(eksik_dosya)}: {eksik_dosya[:8]}")
        if not dongu_tab:
            continue
        parcalar = []
        for d, df in dongu_tab.items():
            df = df.copy()
            df["DONGU"] = d
            df["ORTA_NOKTA"] = nh.DONGU_ADI[d].orta_nokta
            df["KANONIK_SERI"] = d != "2017-2018"
            parcalar.append(df)
        t = pd.concat(parcalar, ignore_index=True, sort=False)
        t = t.loc[:, ~t.columns.duplicated()]
        t.to_parquet(GENIS / f"{alan}.parquet", index=False)
        tablolar[alan] = t
        print(f"  -> {t.shape[0]:,} × {t.shape[1]}   döngüler: {sorted(t.DONGU.unique())}")

    # katalog
    satir = []
    for alan, df in tablolar.items():
        for c in df.columns:
            if c in ("SEQN", "DONGU", "ORTA_NOKTA", "KANONIK_SERI"):
                continue
            g = df[c].notna()
            if not g.any():
                continue
            dgl = sorted(df.loc[g, "DONGU"].unique())
            satir.append({"alan": alan, "degisken": c, "gecerli_n": int(g.sum()),
                          "dongu_sayisi": len(dgl), "ilk_dongu": dgl[0], "son_dongu": dgl[-1]})
    k = pd.DataFrame(satir).sort_values(["alan", "gecerli_n"], ascending=[True, False])
    k.to_csv(nh.CIKTI / "genis_degisken_katalogu.csv", index=False, encoding="utf-8")

    print("\n" + "=" * 78); print("ÖZET"); print("=" * 78)
    for alan, df in tablolar.items():
        print(f"  {alan:10s} {df.shape[0]:>8,} × {df.shape[1]:<5} "
              f"{df.DONGU.nunique():>2} döngü")
    print(f"\nKatalog: {len(k):,} değişken")
    print(k.groupby("alan").size().to_string())


if __name__ == "__main__":
    main()
