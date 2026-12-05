"""VA61 — 10 yeni birincil sorgu T578/T588 uculusunu yine bulamadi.
Bunun yerine, INSANDA hipotalamus+istahi AYNI protokolde olcen (ama fruktoz
ve leptin olmeyen) 42323164'u NEAR_MISS_PROTOCOL olarak matris ve haritaya ekler.

Ledger'a YAZMAZ. Ciktilar: VA61-yakin-kacan.csv, VA61-matris-v2.csv,
VA61-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
NEAR = ("PMID:42323164", "hipotalamik CBF + iştah (aynı protokol)", "sucrose/LNCS, fructose YOK, leptin YOK")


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
    # yeni sorgu sonucu (VA59'daki 12 + bu tur 10 = 22)
    with (C / "VA61-yakin-kacan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["new_queries_this_turn", 10])
        w.writerow(["cumulative_queries_T578_T588", 22])
        w.writerow(["triad_studies_found", 0])
        w.writerow(["near_miss_claim", NEAR[0]])
        w.writerow(["near_miss_measurement", NEAR[1]])
        w.writerow(["near_miss_caveat", NEAR[2]])

    # matris v2: yakin-kacan satiri ekle
    with ((C / "VA60-kapsama-matrisi.csv")).open(encoding="utf-8") as fh:
        old = list(csv.DictReader(fh))
    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad"]
    rows = []
    for r in old:
        rows.append({c: r.get(c, "") for c in cols})
    rows.append({
        "claim": "NEW_PRIMARY_NOT_IN_LEDGER", "pmid": "42323164",
        "primary_component": NEAR[1],
        "CNS-fruktoz/poliyol": "NOT_MEASURED",
        "istah-ornegi": "MEASURED",
        "leptin-veya-ogl-Ahormon": "NOT_MEASURED",
        "same_protocol_triad": "NO — aynı protokolde hipotalamus+istah VAR ama fruktoz/leptin YOK",
    })
    with (C / "VA61-matris-v2.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

    # haritaya NEAR_MISS kenari ekle (iddia2263'e)
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source=NEAR[0], target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with (C / "VA61-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["matrix_rows", len(rows)])
        w.writerow(["cells_measured", sum(1 for r in rows for c in ["CNS-fruktoz/poliyol","istah-ornegi","leptin-veya-ogl-Ahormon"] if r[c] == "MEASURED")])
        w.writerow(["same_protocol_triad", 0])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("near-miss added:", NEAR[0])
    print("matrix rows:", len(rows))
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
