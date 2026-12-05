"""
NHANES laboratuvar dosyası keşfi.
Hangi döngüde hangi dosya adı var — hafızadan değil, HEAD isteğiyle.
Çıktı: cikti/nhanes_dosya_haritasi.csv
"""

from __future__ import annotations

import pandas as pd
import requests

import nhanes as nh

# Kavram -> döngü başına aday dosya adları (sonek EKLENMEDEN)
# NHANES dosya adları 2005 öncesinde "LABxx"/"Lxx", sonrasında anlamlı kısaltma.
ADAYLAR = {
    "BIOPRO": ["LAB18", "L40", "BIOPRO"],          # standart biyokimya (ürik asit, ozmolalite, Na, ALT...)
    "GLU":    ["LAB10AM", "L10AM", "GLU"],         # açlık glukozu (+ insülin 2011 öncesi)
    "INS":    ["INS"],                             # insülin (2011-12'den itibaren ayrı)
    "TRIGLY": ["LAB13AM", "L13AM", "TRIGLY"],      # açlık trigliserit, LDL
    "HDL":    ["LAB13", "L13", "HDL"],             # HDL (+ total kolesterol 2005 öncesi)
    "TCHOL":  ["TCHOL"],                           # total kolesterol (2005+)
    "CRP":    ["LAB11", "L11", "CRP"],             # CRP 1999-2010
    "HSCRP":  ["HSCRP"],                           # hs-CRP 2015+
    "GHB":    ["LAB10", "L10", "GHB"],             # HbA1c
    "DXX":    ["DXX"],                             # DXA vücut kompozisyonu
    "BMX":    ["BMX"],
    "DEMO":   ["DEMO"],
}


XPT_IMZA = b"HEADER RECORD*******LIBRARY HEADER RECORD"


def var_mi(url: str) -> int:
    """
    HEAD güvenilmez (gzip'li boş gövde boyutu döner). Akışlı GET ile ilk
    parçayı okuyup SAS XPT imzasını kontrol ediyoruz. Var ise 1, yoksa 0.
    """
    try:
        with requests.get(url, headers={"User-Agent": nh.UA, "Accept-Encoding": "identity"},
                          timeout=30, stream=True) as r:
            if r.status_code != 200:
                return 0
            ilk = next(r.iter_content(chunk_size=256), b"")
            return 1 if ilk.startswith(XPT_IMZA) else 0
    except Exception:
        return 0


def main():
    satirlar = []
    for d in nh.DONGULER:
        for kavram, adaylar in ADAYLAR.items():
            bulundu = None
            for temel in adaylar:
                ad = d.dosya(temel)
                url = nh.BASE.format(yil=d.yil, dosya=ad)
                n = var_mi(url)
                if n:
                    bulundu = (ad, n); break
            satirlar.append({"dongu": d.ad, "kavram": kavram,
                             "dosya": bulundu[0] if bulundu else ""})
            print(f"{d.ad:13s} {kavram:7s} -> {bulundu[0] if bulundu else '—'}")
    df = pd.DataFrame(satirlar)
    df.to_csv(nh.CIKTI / "nhanes_dosya_haritasi.csv", index=False, encoding="utf-8")
    print("\nPİVOT (dosya adı):")
    print(df.pivot(index="dongu", columns="kavram", values="dosya").to_string())


if __name__ == "__main__":
    main()
