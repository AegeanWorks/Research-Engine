"""VA46 — VA44 (5 mekanizma ipligi + 18 ortak PMID) ile VA45'in
3482 kenarlik tam-veri agini TEK bir grafikte birlestirir.

Ledger'a YAZMAZ. Ciktilar:
  07_ANALIZ/cikti/VA46-birlesik-kenarlar.csv   (tum birlesik kenarlar)
  07_ANALIZ/cikti/VA46-kopru-grafi.dot         (okunur kopru projeksiyonu)
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VA45_EDGES = ROOT / "07_ANALIZ/cikti/VA45-baglanti-kenar-listesi.csv"
OUT_CSV = ROOT / "07_ANALIZ/cikti/VA46-birlesik-kenarlar.csv"
OUT_DOT = ROOT / "07_ANALIZ/cikti/VA46-kopru-grafi.dot"
REG = ROOT / "09_SENTEZ/iddia-register.csv"

# --- VA44: 20 katman ve iddia araliklari ---
LAYERS = {
    "seipin": (2697, 2701), "BCKDK": (2702, 2706), "LAT1": (2707, 2711),
    "TMAO": (2712, 2716), "ACOT": (2717, 2721), "LDHA": (2722, 2726),
    "XO": (2727, 2731), "GLS": (2732, 2736), "AKR1B10": (2737, 2741),
    "DGAT": (2742, 2746), "PANX1": (2747, 2751), "ADORA1": (2752, 2756),
    "PER2": (2757, 2761), "MSTN": (2762, 2766), "FXR": (2767, 2771),
    "FOXA2": (2772, 2776), "NR4A1": (2777, 2781), "TFE3": (2782, 2786),
    "EGR1": (2787, 2791), "HMGB1": (2792, 2796),
}
# --- VA44: 5 mekanizma ipligi -> katman uyelikleri ---
THREADS = {
    "A_purinergik_ATP_adenozin": ["PANX1", "ADORA1", "GLS"],
    "B_ferroptozis": ["PER2", "TFE3", "HMGB1"],
    "C_laktat_AMPK_malonil": ["BCKDK", "LDHA", "GLS", "DGAT", "TFE3", "EGR1"],
    "D_ERstres_inflamasyon": ["seipin", "XO", "AKR1B10", "DGAT"],
    "E_otofaji_lizozom": ["seipin", "TFE3", "HMGB1"],
}
# --- VA44: 18 ortak PMID -> katman ciftleri ---
SHARED_PMIDS = {
    "40316705": ["PANX1", "ADORA1"], "42666691": ["BCKDK", "GLS", "LAT1"],
    "33794741": ["TFE3", "seipin"], "35303367": ["AKR1B10", "seipin"],
    "40349341": ["DGAT", "EGR1"], "40452923": ["ADORA1", "MSTN"],
    "40631782": ["DGAT", "MSTN"], "41303478": ["ACOT", "HMGB1"],
    "41710159": ["LDHA", "PANX1"], "41798834": ["DGAT", "FOXA2"],
    "41977424": ["ACOT", "PER2"], "42344270": ["LAT1", "LDHA"],
    "42444486": ["BCKDK", "LAT1"], "42535799": ["FOXA2", "FXR"],
    "42769929": ["FXR", "TMAO"], "42811021": ["EGR1", "NR4A1"],
    "42934234": ["GLS", "TFE3"], "43027341": ["AKR1B10", "EGR1"],
}
CROSS_ERA = {"42665093", "17728716", "24506870", "23562080", "37100994", "21106594"}


def main():
    with (VA45_EDGES).open(encoding="utf-8") as fh:
        va45 = list(csv.DictReader(fh))
    with (REG).open(encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    by_id = {r["id"]: r for r in rows}

    edges = []
    def add(et, s, t, ev, src):
        edges.append(dict(edge_type=et, source=s, target=t, evidence=ev, origin=src))

    # 1) VA45'in tum kenarlari (aynien tasinir)
    for e in va45:
        add(e["edge_type"], e["source"], e["target"], e["evidence"], "VA45")

    # 2) VA44 katman -> iddia kenarlari (20 katman x 5 iddia)
    for layer, (lo, hi) in LAYERS.items():
        for cid in range(lo, hi + 1):
            add("layer_claim", f"katman:{layer}", f"iddia:{cid}", "VA44-aralik", "VA44")

    # 3) VA44 iplik -> katman kenarlari
    for th, layers in THREADS.items():
        for layer in layers:
            add("thread_layer", f"iplik:{th}", f"katman:{layer}", "VA44-mekanizma-ipligi", "VA44")

    # 4) VA44 ortak PMID -> katman kenarlari
    for p, layers in SHARED_PMIDS.items():
        for layer in layers:
            add("sharedpmid_layer", f"PMID:{p}", f"katman:{layer}", "VA44-ortak-PMID", "VA44")

    # deterministik cikti: VA45 CSV satir sirasindan bagimsiz siralama
    edges.sort(key=lambda e: (e["edge_type"], e["source"], e["target"], e["evidence"]))

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["edge_type", "source", "target", "evidence", "origin"])
        w.writeheader(); w.writerows(edges)

    # --- birlesik graf analizi (undirected) ---
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"])
        adj[e["target"]].add(e["source"])

    # baglanti bilesenleri (union-find yerine BFS)
    seen = set(); comps = []
    for node in adj:
        if node in seen: continue
        q = deque([node]); seen.add(node); comp = []
        while q:
            u = q.popleft(); comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v); q.append(v)
        comps.append(comp)
    comps.sort(key=len, reverse=True)

    # derece merkezleri
    hubs = sorted(adj.items(), key=lambda x: -len(x[1]))[:15]

    # iplikler arasi en kisa yollar (BFS)
    def bfs(a, b):
        if a == b: return [a]
        dq = deque([a]); prev = {a: None}
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in prev:
                    prev[v] = u; dq.append(v)
                    if v == b:
                        path = [v]
                        while prev[path[-1]] is not None:
                            path.append(prev[path[-1]])
                        return path[::-1]
        return None

    tnames = [f"iplik:{t}" for t in THREADS]
    paths = []
    for i in range(len(tnames)):
        for j in range(i + 1, len(tnames)):
            p = bfs(tnames[i], tnames[j])
            if p: paths.append((tnames[i], tnames[j], len(p) - 1, p))

    # --- DOT kopru projeksiyonu: iplik + katman + ortak/zamansal PMID + capraz-iddia ---
    keep = set()
    keep |= set(tnames)
    keep |= {f"katman:{k}" for k in LAYERS}
    keep |= {f"PMID:{p}" for p in SHARED_PMIDS}
    keep |= {f"PMID:{p}" for p in CROSS_ERA}
    for e in va45:
        if e["edge_type"] == "cross_era_claim":
            keep |= {e["source"], e["target"]}
    dot = ["digraph VA46_unified {", "  rankdir=LR;", "  node[shape=box,fontsize=9];",
           '  graph[label="VA44+VA46 unified connection graph"];']
    shape = {"iplik": "component", "katman": "ellipse", "PMID": "diamond", "iddia": "box"}
    for n in sorted(keep):
        kind = n.split(":")[0] if ":" in n else "other"
        sh = shape.get(kind, "box")
        col = {"iplik": "gold", "katman": "lightblue", "PMID": "lightgreen", "iddia": "white"}.get(kind, "white")
        dot.append(f'  "{n}" [shape={sh},style=filled,fillcolor={col}];')
    for e in edges:
        if e["source"] in keep and e["target"] in keep:
            col = "red" if e["origin"] == "VA44" else "gray"
            dot.append(f'  "{e["source"]}" -> "{e["target"]}" [color={col},penwidth=0.7];')
    dot.append("}")
    OUT_DOT.write_text("\n".join(dot), encoding="utf-8")

    # --- rapor icin ozet ---
    print(f"VA45 edges carried: {len(va45)}")
    print(f"VA44 layer_claim edges: {len(LAYERS)*5}")
    print(f"VA44 thread_layer edges: {sum(len(v) for v in THREADS.values())}")
    print(f"VA44 sharedpmid_layer edges: {sum(len(v) for v in SHARED_PMIDS.values())}")
    print(f"TOTAL unified edges: {len(edges)}")
    print(f"nodes: {len(adj)}")
    print(f"components: {len(comps)} | largest: {len(comps[0])}")
    print("top hubs:", [(h, len(n)) for h, n in hubs[:10]])
    print("thread-to-thread paths:")
    for a, b, d, p in paths:
        print(f"  {a} <-> {b}: {d} hops | {' -> '.join(p)}")
    print(f"DOT nodes kept: {len(keep)} -> {OUT_DOT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
