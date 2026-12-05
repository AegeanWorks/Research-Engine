"""VA59 — Yeni birincil arama (12 sorgu) T578/T588 uculusunu bulamadi;
bunun yerine ucun AYRı AYRı olculdugu 4 insan iddiasini PARTIAL_MEASUREMENT
kenar turuyle kopru->bosluk haritasina baglar. Hicbir uculu olcum uydurulmaz.

Ledger'a YAZMAZ. Ciktilar: VA59-parsal-kenarlar.csv, VA59-parsal-graf.dot,
VA59-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

# (id, olculen bilesen, PMID, hedef dugum)
PARTIAL = [
    ("iddia:2257", "CNS fruktozu (1H-MRS)", "28239653", "iddia:2263"),
    ("iddia:2258", "BOS fruktoz + sorbitol (poliyol)", "26035307", "iddia:2263"),
    ("iddia:2254", "istah VAS + GIP/laktat", "28216550", "iddia:2263"),
    ("iddia:2253", "GLP-1 / insulin hormonu", "30938760", "iddia:2263"),
]


def brandes(adj):
    bet = {v: 0.0 for v in adj}
    for s in sorted(adj):
        stack, pred = [], defaultdict(list)
        dist, sigma = {s: 0}, {s: 1}
        q = deque([s])
        while q:
            u = q.popleft(); stack.append(u)
            for w in sorted(adj[u]):
                if w not in dist:
                    dist[w] = dist[u] + 1; sigma[w] = 0; q.append(w)
                if dist[w] == dist[u] + 1:
                    sigma[w] += sigma[u]; pred[w].append(u)
        delta = defaultdict(float)
        while stack:
            w = stack.pop()
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def main():
    # VA58 genisletilmis kenarlarini yukle
    with ((C / "VA58-genisletilmis-kenarlar.csv")).open(encoding="utf-8") as fh:
        base = list(csv.DictReader(fh))
    edges = [dict(e) for e in base]
    for nid, comp, pmid, target in PARTIAL:
        edges.append(dict(source=nid, target=target, edge_type="PARTIAL_MEASUREMENT"))
    with (C / "VA59-parsal-kenarlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type"])
        w.writeheader(); w.writerows(edges)

    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q, c = deque([n]), []; seen.add(n)
        while q:
            u = q.popleft(); c.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        comps.append(sorted(c))
    comps.sort(key=len, reverse=True)

    dot = ["digraph VA59_partial {", "  rankdir=LR;", "  node[shape=box,fontsize=8];",
           '  graph[label="VA59 triad components measured SEPARATELY - K12g forbids merge"];']
    colors = {"EVIDENCE_LINK": "black", "MEASUREMENT_ABSENT": "gray:dashed", "PARTIAL_MEASUREMENT": "blue:dashed"}
    for n in sorted(adj):
        if n in [p[0] for p in PARTIAL]: col = "lightblue"
        elif n == "iddia:2263": col = "lightcoral"
        else: col = "white"
        dot.append(f'  "{n}" [style=filled,fillcolor={col}];')
    for e in edges:
        dot.append(f'  "{e["source"]}" -> "{e["target"]}" [{colors[e["edge_type"]]}];')
    dot.append("}")
    (C / "VA59-parsal-graf.dot").write_text("\n".join(dot), encoding="utf-8")

    with (C / "VA59-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["new_primary_search_queries", 12])
        w.writerow(["triad_studies_found", 0])
        w.writerow(["partial_measurements_attached", len(PARTIAL)])
        for nid, comp, pmid, target in PARTIAL:
            w.writerow(["partial", f"{nid}|{comp}|PMID{pmid}->{target}"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", len(comps[0])])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("partial measurements attached:", len(PARTIAL))
    print(f"graph nodes={len(adj)} edges={len(edges)} components={len(comps)} largest={len(comps[0])}")
    print("top bet:", [(v, bet[v]) for v in rk[:8]])


if __name__ == "__main__":
    main()
