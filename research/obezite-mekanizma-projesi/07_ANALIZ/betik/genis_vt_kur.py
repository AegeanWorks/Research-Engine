"""
GENİŞLETİLMİŞ NHANES VERİ TABANI — ALAN TABLOLARI

Çekirdek tablo (nhanes_birlesik.parquet, 57 sütun) olduğu gibi kalır.
Bu betik, keşifte (kesif_genis.py) bulunan 60 kavramı ALAN TABLOLARINA çevirir.

NEDEN AYRI TABLOLAR: 60 kavramın hepsini tek geniş tabloya koymak binlerce
sütun üretir ve çoğu hücre boş olur (her modül farklı alt örneklemde). Her alan
SEQN ile anahtarlanmış ayrı parquet olarak tutulur; analiz gerekeni birleştirir.

ALANLAR
  cevresel : ftalat, BPA/paraben, PFAS, ağır metal, arsenik, perklorat, pestisit,
             VOC, PCB, alev geciktirici, akrilamid, kotinin, iyot, Cu/Se/Zn
             -> projenin HİÇ dokunmadığı L1 maruziyet katmanı
  endokrin : tiroid (TSH/T4/T3), seks hormonları, D vitamini, folat, B12,
             ferritin, CBC, apoB, idrar albumin/kreatinin
             -> H32 (BMR düşüşü) için tiroid ekseni KRİTİK ve hiç bakılmadı
  vucut    : femur/omurga KMY, android-gynoid yağ, karaciğer elastografi (CAP),
             kan basıncı  -> H33 (gravitostat) kemik yükü
  anket    : aktivite, uyku, sigara, alkol, diyabet, tıbbi durum, osteoporoz,
             depresyon, gıda güvencesizliği, diyet davranışı, meslek, kilo öyküsü
  ilac     : RXQ_RX reçeteli ilaç -> VA-03e (HbA1c bulgusunun ilaç kontrolü)
  diyet    : DR1TOT/DR2TOT/DSQTOT besin toplamları ve takviyeler

ÜRETİLEN
  veri/genis/<alan>.parquet
  cikti/genis_degisken_katalogu.csv   — her değişken: alan, kaynak, kaç döngü,
                                        kaç geçerli değer, ilk/son döngü

NOT: DR1IFF (bireysel besin kayıtları) BU BETİĞE DAHİL DEĞİL — döngü başına
çok büyük. VA-17d için ayrıca çekilecek.
"""
from __future__ import annotations

import pandas as pd

import nhanes as nh

GENIS = nh.KOK / "veri" / "genis"
GENIS.mkdir(parents=True, exist_ok=True)

ALANLAR: dict[str, list[str]] = {
    "cevresel": ["PHTHTE", "EPHPP", "PFAS", "PBCD", "UM", "UTAS", "PERNT", "COT",
                 "OPD", "UPHOPM", "PP", "VOCWB", "PCBPOL", "BFRPOL", "AAS",
                 "ETHOX", "DEET", "FORMAL", "IHGEM", "UIO", "CUSEZN"],
    "endokrin": ["THYROD", "TST", "VID", "FOLATE", "B12", "FERTIN", "CBC",
                 "APOB", "ALB_CR", "UCFLOW"],
    "vucut":    ["DXXFEM", "DXXSPN", "DXXAG", "LUX", "BPX"],
    "anket":    ["PAQ", "SLQ", "SMQ", "ALQ", "DIQ", "BPQ", "MCQ", "OSQ", "DPQ",
                 "FSQ", "DBQ", "OCQ", "HUQ", "RHQ", "WHQ"],
    "ilac":     ["RXQ_RX"],
    "diyet":    ["DR1TOT", "DR2TOT", "DSQTOT"],
}

# Her satırda tekrarlanan, bilgi taşımayan sütunlar
ATILACAK = {"SDDSRVYR", "RIDSTATR"}


def harita() -> pd.DataFrame:
    p = nh.CIKTI / "nhanes_kapsam_genis.csv"
    if not p.exists():
        raise SystemExit("Önce kesif_genis.py çalıştırılmalı (kapsam haritası yok).")
    return pd.read_csv(p).fillna("")


def dosya_yukle(dongu: nh.Dongu, tam_ad: str) -> pd.DataFrame | None:
    """Kapsam haritasındaki TAM dosya adını indirir (önek/sonek zaten dahil)."""
    hedef = nh.HAM / f"{tam_ad}.xpt"
    if not hedef.exists() or hedef.stat().st_size < nh.MIN_BAYT:
        url = nh.BASE.format(yil=dongu.yil, dosya=tam_ad)
        try:
            nh._indir_buyuk(url, hedef)
        except Exception as e:
            print(f"      ✗ {tam_ad}: {str(e)[:50]}")
            return None
    try:
        import pyreadstat
        for enc in (None, "latin1", "cp1252"):
            try:
                df, _ = (pyreadstat.read_xport(str(hedef)) if enc is None
                         else pyreadstat.read_xport(str(hedef), encoding=enc))
                break
            except UnicodeDecodeError:
                continue
        else:
            return None
    except Exception as e:
        print(f"      ✗ {tam_ad}: okunamadı {str(e)[:40]}")
        return None
    df.columns = [c.upper() for c in df.columns]
    if "SEQN" not in df.columns:
        return None
    return df.drop(columns=[c for c in ATILACAK if c in df.columns])


def alan_kur(alan: str, kavramlar: list[str], hrt: pd.DataFrame) -> pd.DataFrame | None:
    print(f"\n{'=' * 78}\nALAN: {alan}\n{'=' * 78}")
    dongu_tablolari: dict[str, pd.DataFrame] = {}

    for kavram in kavramlar:
        alt = hrt[(hrt.kavram == kavram) & (hrt.dosya != "")]
        if alt.empty:
            print(f"  {kavram:9s} — hiçbir döngüde yok")
            continue
        n_ok = 0
        for _, r in alt.iterrows():
            d = nh.DONGU_ADI.get(r.dongu)
            if d is None:
                continue
            df = dosya_yukle(d, r.dosya)
            if df is None or len(df) == 0:
                continue
            df = df.loc[:, ~df.columns.duplicated()]
            # aynı döngüdeki farklı kavramları SEQN üzerinden yan yana ekle
            if r.dongu in dongu_tablolari:
                onceki = dongu_tablolari[r.dongu]
                yeni = [c for c in df.columns if c != "SEQN" and c not in onceki.columns]
                if yeni:
                    dongu_tablolari[r.dongu] = onceki.merge(df[["SEQN"] + yeni], on="SEQN", how="outer")
            else:
                dongu_tablolari[r.dongu] = df
            n_ok += 1
        print(f"  {kavram:9s} {n_ok:2d} döngü")

    if not dongu_tablolari:
        return None

    parcalar = []
    for dongu_ad, df in dongu_tablolari.items():
        df = df.copy()
        df["DONGU"] = dongu_ad
        df["ORTA_NOKTA"] = nh.DONGU_ADI[dongu_ad].orta_nokta
        parcalar.append(df)
    birlesik = pd.concat(parcalar, ignore_index=True, sort=False)
    birlesik = birlesik.loc[:, ~birlesik.columns.duplicated()]
    print(f"  -> {birlesik.shape[0]:,} satır × {birlesik.shape[1]} sütun")
    birlesik.to_parquet(GENIS / f"{alan}.parquet", index=False)
    return birlesik


def katalog(tablolar: dict[str, pd.DataFrame]) -> None:
    satir = []
    for alan, df in tablolar.items():
        for c in df.columns:
            if c in ("SEQN", "DONGU", "ORTA_NOKTA"):
                continue
            gecerli = df[c].notna()
            if not gecerli.any():
                continue
            dgl = sorted(df.loc[gecerli, "DONGU"].unique())
            satir.append({"alan": alan, "degisken": c, "gecerli_n": int(gecerli.sum()),
                          "dongu_sayisi": len(dgl), "ilk_dongu": dgl[0], "son_dongu": dgl[-1]})
    k = pd.DataFrame(satir).sort_values(["alan", "gecerli_n"], ascending=[True, False])
    k.to_csv(nh.CIKTI / "genis_degisken_katalogu.csv", index=False, encoding="utf-8")
    print(f"\nKatalog: {len(k):,} değişken -> {nh.CIKTI / 'genis_degisken_katalogu.csv'}")
    print("\nAlan başına değişken sayısı:")
    print(k.groupby("alan").size().to_string())


def main():
    hrt = harita()
    tablolar = {}
    for alan, kavramlar in ALANLAR.items():
        t = alan_kur(alan, kavramlar, hrt)
        if t is not None:
            tablolar[alan] = t
    katalog(tablolar)
    print("\n" + "=" * 78); print("ÖZET"); print("=" * 78)
    for alan, df in tablolar.items():
        print(f"  {alan:10s} {df.shape[0]:>8,} × {df.shape[1]:<5} -> veri/genis/{alan}.parquet")


if __name__ == "__main__":
    main()
