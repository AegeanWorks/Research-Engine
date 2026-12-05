"""Kapsam haritasında YANLIŞ NEGATİF var mı? Bilinen dosyalar tek tek sınanır."""
import time

import pandas as pd
import requests

import nhanes as nh

XPT = b"HEADER RECORD*******LIBRARY HEADER RECORD"

SINA = [
    ("2003-2004", "DIQ_C"), ("2005-2006", "DIQ_D"),
    ("2003-2004", "RXQ_RX_C"), ("2005-2006", "RXQ_RX_D"),
    ("2021-2023", "RXQ_RX_L"), ("2017-Mar2020", "P_RXQ_RX"),
    ("2003-2004", "PAQ_C"), ("2005-2006", "PAQ_D"),
    ("2003-2004", "SMQ_C"), ("2005-2006", "MCQ_D"),
    ("2003-2004", "BPQ_C"), ("2005-2006", "ALQ_D"),
    ("2003-2004", "PHTHTE_C"), ("2003-2004", "L24PH_C"),
    ("2021-2023", "GHB_L"), ("2003-2004", "OSQ_C"),
]


def sina(yil, ad):
    yerel = nh.HAM / f"{ad}.xpt"
    if yerel.exists() and yerel.stat().st_size >= nh.MIN_BAYT:
        return "YEREL", yerel.stat().st_size
    url = nh.BASE.format(yil=yil, dosya=ad)
    for k in range(4):
        try:
            with requests.get(url, headers={"User-Agent": nh.UA, "Accept-Encoding": "identity"},
                              timeout=60, stream=True) as r:
                if r.status_code == 404:
                    return "404", 0
                if r.status_code != 200:
                    time.sleep(2 * (k + 1)); continue
                ilk = next(r.iter_content(512), b"")
                if ilk.startswith(XPT):
                    return "VAR", int(r.headers.get("Content-Length", 0) or 0)
                return f"HTTP200-ama-XPT-degil", 0
        except Exception:
            time.sleep(2 * (k + 1))
    return "DENEME-BITTI", 0


hrt = pd.read_csv(nh.CIKTI / "nhanes_kapsam_genis.csv").fillna("")
print("=" * 88)
print("KAPSAM HARİTASI DOĞRULAMASI — yanlış negatif araması")
print("=" * 88)
print(f"  {'döngü':14s} {'dosya':14s} {'gerçek':22s} {'haritada':>12s}")
yanlis = 0
for yil, ad in SINA:
    d = nh.DONGU_ADI[yil]
    durum, boyut = sina(d.yil, ad)
    kavram = ad.replace("P_", "").rsplit("_", 1)[0] if ad.count("_") else ad
    satir = hrt[(hrt.dongu == yil) & (hrt.dosya == ad)]
    haritada = "VAR" if len(satir) else "—"
    bayrak = ""
    if durum in ("VAR", "YEREL") and haritada == "—":
        bayrak = "  ⚠ YANLIŞ NEGATİF"; yanlis += 1
    print(f"  {yil:14s} {ad:14s} {durum:22s} {haritada:>12s}{bayrak}")
    time.sleep(0.4)

print(f"\nYanlış negatif sayısı: {yanlis} / {len(SINA)}")
if yanlis:
    print("⚠ Kapsam haritası GÜVENİLMEZ — yeniden, daha yavaş çalıştırılmalı.")
