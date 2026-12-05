"""
USDA ERS — KİŞİ BAŞI BESİN ÖĞESİ ARZI (1909+) VE GIDA ARZI

NEDEN ÖNEMLİ
  ERS "Nutrient Availability" serisi, ABD gıda arzındaki 27 besin öğesini
  1909'dan 2010'a KİŞİ BAŞI GÜNLÜK olarak verir — NİASİN DAHİL.
  Bu, Zhou SS'in (WJG 2010) "ABD'de kişi başı niasin tüketimi fortifikasyondan
  bu yana ikiye katlandı" iddiasının DAYANDIĞI seridir.
  -> H34'ün Z1/Z2 köprüsü (VA-17a) ancak bu seriyle kurulabilir.

  Ayrıca LAFA "grains" serisi: zenginleştirilmiş tahıl arzının zaman serisi.
  -> [VA-17b](../VA17-RAPOR.md) bireysel diyet geri çağırmadan "sentetik folik
     asit %13.3/10 yıl düşüyor, yani zenginleştirilmiş tahıl tüketimi azalıyor"
     çıkarımını yapmıştı. Bu seri o çıkarımın BAĞIMSIZ, ARZ TARAFI testidir.

URL'LER: ERS sayfasından doğrudan alındı (tahmin değil). Sorgu dizesindeki
`?v=` sürüm damgası zorunlu; onsuz 404 dönüyor.
"""
from __future__ import annotations

import io

import pandas as pd
import requests

import nhanes as nh

DIS = nh.KOK / "veri" / "dis"
DIS.mkdir(parents=True, exist_ok=True)
KOK = "https://www.ers.usda.gov"
UA = {"User-Agent": nh.UA}

DOSYALAR = {
    "ers_besin_ogesi": "/media/5325/nutrient-availability-food-energy-nutrients-and-dietary-components.xls?v=88459",
    "ers_tahil":       "/media/5390/grains.xlsx?v=21856",
    "ers_kalori":      "/media/5380/calories.xls?v=43510",
    "ers_tahil_csv":   "/media/5391/grains.csv?v=81931",
    "ers_kalori_csv":  "/media/5381/calories.csv?v=64370",
}


def indir(yol: str, ad: str) -> bytes | None:
    try:
        r = requests.get(KOK + yol, headers=UA, timeout=300)
    except Exception as e:
        print(f"  ✗ {ad}: {type(e).__name__} {str(e)[:50]}"); return None
    if r.status_code != 200 or len(r.content) < 2000:
        print(f"  ✗ {ad}: HTTP {r.status_code}, {len(r.content)} bayt"); return None
    if r.content[:15].lower().startswith(b"<!doctype html"):
        print(f"  ✗ {ad}: HTML döndü (veri değil)"); return None
    print(f"  ✓ {ad}: {len(r.content):,} bayt")
    (DIS / f"{ad}{'.csv' if ad.endswith('_csv') else ('.xlsx' if 'xlsx' in yol else '.xls')}").write_bytes(r.content)
    return r.content


def sayfalari_oku(ham: bytes, ad: str) -> None:
    """Excel'in TÜM sayfalarını ayrı parquet'e yazar; sayfa adları korunur."""
    for motor in ("xlrd", "openpyxl", None):
        try:
            xl = pd.ExcelFile(io.BytesIO(ham), engine=motor) if motor else pd.ExcelFile(io.BytesIO(ham))
            break
        # hygiene: allow trying the next Excel engine is the fallback
        except Exception:
            continue
    else:
        print(f"    ✗ {ad}: Excel açılamadı (xlrd/openpyxl kurulu mu?)"); return

    print(f"    sayfalar ({len(xl.sheet_names)}): {xl.sheet_names[:12]}")
    yazilan = 0
    for s in xl.sheet_names:
        try:
            df = xl.parse(s, header=None)
        # hygiene: allow malformed: a sheet is skipped by design
        except Exception:
            continue
        if df.dropna(how="all").empty:
            continue
        # ⚠ Ham tablo sayfaları karışık tipli (başlık satırları + sayılar aynı sütunda).
        #   parquet bunu reddediyor (ArrowTypeError) -> CSV yazılır, ayrıştırma analizde.
        güvenli = "".join(ch if ch.isalnum() else "_" for ch in s)[:40]
        df.to_csv(DIS / f"{ad}__{güvenli}.csv", index=False, header=False, encoding="utf-8")
        print(f"      {s:24s} {df.shape[0]:>5} × {df.shape[1]}")
        yazilan += 1
    print(f"    -> {yazilan} sayfa CSV'ye yazıldı")


def main():
    print("=" * 78); print("USDA ERS — BESİN ÖĞESİ VE GIDA ARZI"); print("=" * 78)
    for ad, yol in DOSYALAR.items():
        ham = indir(yol, ad)
        if ham is None:
            continue
        if ad.endswith("_csv"):
            try:
                df = pd.read_csv(io.BytesIO(ham), low_memory=False)
                df.to_parquet(DIS / f"{ad}.parquet", index=False)
                print(f"    -> {df.shape[0]:,} × {df.shape[1]}")
            except Exception as e:
                print(f"    ✗ csv okunamadı: {str(e)[:60]}")
        else:
            sayfalari_oku(ham, ad)

    print("\n" + "=" * 78); print("ÜRETİLEN"); print("=" * 78)
    for p in sorted(DIS.glob("ers_*")):
        print(f"  {p.name}")


if __name__ == "__main__":
    main()
