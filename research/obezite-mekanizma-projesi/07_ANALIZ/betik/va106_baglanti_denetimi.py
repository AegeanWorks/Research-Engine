"""VA106 — 263 kenarlik konsolide grafin BAGLANTI BILESENLERI denetimi.
  Hangi dugumler ana aga bagli, hangi kumeler izole?
  Ayrica: TRIAD (25941364) ile diger kanit kollarina en kisa yol uzunluklari.
  Izole kumeler = "baglanmamis noktalar" -> raporlanir, uydurma kenar eklenmez.

Matris v42. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"


def components(adj):
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); comp = []
        while q:
            u = q.popleft(); comp.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        comps.append(sorted(comp))
    return comps


def bfs_dist(adj, src):
    dist = {src: 0}; q = deque([src])
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    return dist


def main():
    with ((C / "VA105-kanonik-v31.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    comps = components(adj)
    comps.sort(key=len, reverse=True)
    rows = []
    for i, comp in enumerate(comps, 1):
        study_nodes = [n for n in comp if n.startswith("PMID:")]
        rows.append(dict(component=i, size=len(comp), study_nodes=len(study_nodes),
                         examples=";".join(comp[:6]),
                         studies=";".join(study_nodes[:8])))
    with (C / "VA106-baglanti-bilesenleri.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["component","size","study_nodes","examples","studies"])
        w.writeheader(); w.writerows(rows)

    triad = "PMID:25941364"
    d = bfs_dist(adj, triad)
    targets = ["mek:leptin", "mek:fruktoz", "mek:hipotalamus", "mek:POMC-AgRP",
               "mek:istah_davranis", "mek:malonyl-CoA", "mek:AMPK", "iddia:2263",
               "PMID:23280226", "PMID:15181085", "PMID:17956983"]
    paths = [dict(target=t, distance=d.get(t, -1)) for t in targets]
    with (C / "VA106-ucu-yollari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["target","distance"]); w.writeheader(); w.writerows(paths)

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA105-matris-v41.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (f"TRIAD_EVIDENCE; graph components={len(comps)}, "
                                           f"largest={len(comps[0])} — VA106")
    with (C / "VA106-matris-v42.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA106-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["components",len(comps)])
        w.writerow(["largest",len(comps[0])])
        w.writerow(["isolated_or_small",sum(1 for c in comps[1:] if len(c)<=3)])
        w.writerow(["edges",len(canon)]); w.writerow(["nodes",len(adj)])
        for p in paths: w.writerow([f"triad_to_{p['target']}",p["distance"]])

    print(f"components={len(comps)} largest={len(comps[0])} isolated_small={sum(1 for c in comps[1:] if len(c)<=3)}")
    print("triad distances:", {p["target"]: p["distance"] for p in paths})
    print("smallest components:", [(c[0], len(c)) for c in comps[-5:]])


if __name__ == "__main__":
    main()
