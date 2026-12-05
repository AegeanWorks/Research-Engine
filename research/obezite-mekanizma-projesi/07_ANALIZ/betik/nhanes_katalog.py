"""
NHANES RESMÎ DOSYA KATALOĞU — CDC'nin kendi listesinden

NEDEN BU GEREKLİ (2026-09-23'te öğrenildi)
  Dosya adlarını TAHMİN EDİP tek tek yoklamak güvenilmez:
    • CDC eşzamanlı/hızlı istekleri sessizce reddediyor -> YANLIŞ NEGATİF
    • 16 iş parçacığında keşif, 63 kavramın 45'ini "yok" gösterdi
    • 4 iş parçacığında bile 16 sınanan dosyanın 13'ü yanlış negatifti
    • Akıl sağlığı kontrolüm (DR1TOT) İŞE YARAMADI çünkü o dosya zaten yereldeydi
      -> YEREL ÖNBELLEK, KISITLAMAYI MASKELEDİ

  Çözüm: adları tahmin etme. CDC'nin bileşen listeleme sayfalarını oku —
  5 istek, eksiksiz ve yetkili liste.

ÇIKTI: cikti/nhanes_resmi_katalog.csv
        (bileşen, dosya_adi, xpt_yolu, yillar, aciklama)
"""
from __future__ import annotations

import re
import time

import pandas as pd
import requests

import nhanes as nh

BILESENLER = ["Demographics", "Dietary", "Examination", "Laboratory", "Questionnaire"]
LISTE = "https://wwwn.cdc.gov/nchs/nhanes/search/datapage.aspx?Component={bilesen}"

SATIR = re.compile(r"<tr>(.*?)</tr>", re.S | re.I)
HUCRE = re.compile(r"<td[^>]*>(.*?)</td>", re.S | re.I)
LINK = re.compile(r'href="([^"]+\.[Xx][Pp][Tt])"')
ETIKET = re.compile(r"<[^>]+>")


def metin(h: str) -> str:
    return " ".join(ETIKET.sub(" ", h).replace("&nbsp;", " ").split())


def bilesen_oku(bilesen: str) -> list[dict]:
    for deneme in range(4):
        try:
            r = requests.get(LISTE.format(bilesen=bilesen),
                             headers={"User-Agent": nh.UA}, timeout=120)
            if r.status_code == 200 and len(r.text) > 5000:
                break
            time.sleep(3 * (deneme + 1))
        except Exception:
            time.sleep(3 * (deneme + 1))
    else:
        print(f"  ✗ {bilesen}: okunamadı")
        return []

    satirlar = []
    for ham in SATIR.findall(r.text):
        hucreler = HUCRE.findall(ham)
        if len(hucreler) < 4:
            continue
        xpt = LINK.search(ham)
        if not xpt:
            continue
        yol = xpt.group(1)
        if not yol.startswith("http"):
            yol = "https://wwwn.cdc.gov" + yol
        satirlar.append({
            "bilesen": bilesen,
            "yillar": metin(hucreler[0]),
            "aciklama": metin(hucreler[1]),
            "dosya_adi": yol.rsplit("/", 1)[-1].rsplit(".", 1)[0],
            "xpt_url": yol,
        })
    print(f"  ✓ {bilesen:15s} {len(satirlar):4d} dosya")
    return satirlar


def main():
    print("=" * 78); print("NHANES RESMÎ DOSYA KATALOĞU (CDC listeleme sayfalarından)"); print("=" * 78)
    hepsi = []
    for b in BILESENLER:
        hepsi += bilesen_oku(b)
        time.sleep(1.5)

    df = pd.DataFrame(hepsi).drop_duplicates(subset=["xpt_url"])
    df.to_csv(nh.CIKTI / "nhanes_resmi_katalog.csv", index=False, encoding="utf-8")

    print(f"\nTOPLAM: {len(df):,} dosya")
    print("\nBileşene göre:")
    print(df.groupby("bilesen").size().to_string())
    print("\nYıla göre (ilk 20):")
    print(df.yillar.value_counts().head(20).to_string())
    print(f"\nÇıktı: {nh.CIKTI / 'nhanes_resmi_katalog.csv'}")

    # Doğrulama: daha önce "yanlış negatif" çıkan dosyalar katalogda var mı?
    print("\n" + "=" * 78); print("DOĞRULAMA — önceki yanlış negatifler katalogda mı?"); print("=" * 78)
    for ad in ["DIQ_C", "DIQ_D", "RXQ_RX_C", "RXQ_RX_D", "PAQ_C", "SMQ_C",
               "BPQ_C", "OSQ_C", "GHB_L", "L24PH_C"]:
        var = (df.dosya_adi.str.upper() == ad).any()
        print(f"  {ad:12s} {'✓ katalogda' if var else '✗ YOK'}")


if __name__ == "__main__":
    main()
