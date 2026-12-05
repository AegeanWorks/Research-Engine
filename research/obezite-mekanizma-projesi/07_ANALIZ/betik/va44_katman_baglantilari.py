"""VA44 — Noktaları birleştirme: katmanlar arası bağlantı çıkarımı.

Ledger'a YAZMAZ (birleştirme/merge yapmaz); yalnızca 09_SENTEZ/iddia-register.csv
üzerinden tekrar üretilebilir bağlantı kanıtları üretir.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REG = ROOT / "09_SENTEZ/iddia-register.csv"

LAYERS = {
    "seipin (T665)": (2697, 2701, ["seipin", "bscl2"]),
    "BCKDK (T666)": (2702, 2706, ["bckdk", "bckdh"]),
    "LAT1 (T667)": (2707, 2711, ["lat1", "slc7a5"]),
    "TMAO (T668)": (2712, 2716, ["tmao", "trimetilamin"]),
    "ACOT (T669)": (2717, 2721, ["acot", "tiyoesteraz"]),
    "LDHA (T670)": (2722, 2726, ["ldha", "laktat dehidrogenaz"]),
    "XO/XDH (T671)": (2727, 2731, ["xanthine", "ksantin", "xdh"]),
    "GLS (T672)": (2732, 2736, ["glutaminaz", "glutaminase"]),
    "AKR1B10 (T673)": (2737, 2741, ["akr1b10"]),
    "DGAT (T674)": (2742, 2746, ["dgat"]),
    "PANX1 (T675)": (2747, 2751, ["panx1", "panneksin"]),
    "ADORA1 (T676)": (2752, 2756, ["adora1", "a1 resept"]),
    "PER2 (T677)": (2757, 2761, ["per2"]),
    "MSTN (T678)": (2762, 2766, ["mstn", "miostatin"]),
    "FXR (T679)": (2767, 2771, ["fxr", "nr1h4"]),
    "FOXA2 (T680)": (2772, 2776, ["foxa2"]),
    "NR4A1 (T681)": (2777, 2781, ["nr4a1", "nurr1"]),
    "TFE3 (T682)": (2782, 2786, ["tfe3"]),
    "EGR1 (T683)": (2787, 2791, ["egr1", "krox24"]),
    "HMGB1 (T684)": (2792, 2796, ["hmgb1"]),
}

THREADS = {
    "purinergik ATP→adenozin→AgRP/NPY": ["purinergik", "adenozin", "atp sal", "cx43", "panneksin"],
    "ferroptozis": ["ferroptoz"],
    "laktat / AMPK–malonil-CoA": ["laktat", "malonil", "ampk"],
    "ER stres / IRE1α / hipotalamik inflamasyon": ["er stres", "ire1", "grp78", "hipotalamik inflamasyon"],
    "otofaji / lizozom": ["otofaji", "lizozom", "autophag"],
}


def main():
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    by_id = {r["id"]: r for r in rows}
    print(f"claim rows: {len(rows)}")

    pmid_layers = defaultdict(set)
    for name, (lo, hi, keys) in LAYERS.items():
        for cid in (str(i) for i in range(lo, hi + 1)):
            row = by_id.get(cid)
            if not row:
                continue
            txt = ((row.get("source") or "") + " " + (row.get("claim") or "")).lower()
            for p in set(re.findall(r"\d{7,8}", txt)):
                pmid_layers[p].add(name)

    shared = {p: s for p, s in pmid_layers.items() if len(s) >= 2}
    print(f"\n=== PMIDs connecting >=2 recent layers: {len(shared)} ===")
    for p, s in sorted(shared.items(), key=lambda x: (-len(x[1]), x[0])):
        print(f"  PMID {p}: {sorted(s)}")

    print("\n=== mechanism threads (claim counts per layer) ===")
    for th, keys in THREADS.items():
        hit = defaultdict(int)
        for name, (lo, hi, _keys) in LAYERS.items():
            for cid in (str(i) for i in range(lo, hi + 1)):
                row = by_id.get(cid)
                if not row:
                    continue
                txt = (row.get("claim") or "").lower()
                if any(k in txt for k in keys):
                    hit[name] += 1
        print(f"  {th}: {dict(hit)}")


if __name__ == "__main__":
    main()
