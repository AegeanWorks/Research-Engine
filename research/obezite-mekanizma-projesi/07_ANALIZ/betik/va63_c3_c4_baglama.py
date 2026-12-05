"""VA63 — C3 (31 dugum, fibrat/CSF-leptin/POMC) ve C4 (29 dugum,
emzirme/sezaryen/sibling + iddia2258) topluluklarini karakterize edip
kopru->bosluk haritasina COMMUNITY_LINK ile baglar; kapsama matrisini v3'e
tasir (CSF leptin insan olcumu 1919'u leptin hucresine ekler).

Ledger'a YAZMAZ. Ciktilar: VA63-topluluklar.csv, VA63-matris-v3.csv,
VA63-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)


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
    gs = sorted(va56.communities(va56.build()).items(), key=lambda kv: -len(kv[1]))
    with ((ROOT / "09_SENTEZ/iddia-register.csv")).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    out = []
    for idx, name in [(2, "C3"), (3, "C4")]:
        lab, mem = gs[idx]
        ids = [x[6:] for x in mem if x.startswith("iddia:")]
        nonc = sorted(x for x in mem if not x.startswith("iddia:"))
        out.append(dict(community=name, size=len(mem), claims=len(ids),
                        non_claim_nodes=";".join(nonc),
                        label="fibrat/CSF-leptin/POMC-promotor" if name == "C3" else "emzirme/sezaryen/sibling kohort + BOS fruktoz",
                        sample=";".join(ids[:5])))
    with (C / "VA63-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community", "size", "claims", "non_claim_nodes", "label", "sample"])
        w.writeheader(); w.writerows(out)

    # matris v3: CSF-leptin olcumu (iddia 1919) leptin hucresine eklenir
    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad"]
    with ((C / "VA61-matris-v2.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    m2.append({"claim": "iddia:1919", "pmid": "C3-topluluk", "primary_component": "insan BOS leptini ölçülebilir (r=0.79)",
               "CNS-fruktoz/poliyol": "NOT_MEASURED", "istah-ornegi": "NOT_MEASURED",
               "leptin-veya-ogl-Ahormon": "MEASURED",
               "same_protocol_triad": "NO — BOS leptin var, fruktoz/iştah aynı öznede yok"})
    with (C / "VA63-matris-v3.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    # harita: C3 -> mek:leptin, C4 -> iddia:2258 (içerdiği parça)
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="topluluk:C3_fibrat_CSFleptin", target="mek:leptin", edge_type="COMMUNITY_LINK"))
    edges.append(dict(source="topluluk:C4_kohort_BOSfruktoz", target="iddia:2258", edge_type="COMMUNITY_LINK"))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with (C / "VA63-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["communities_attached", 2])
        w.writerow(["matrix_rows_v3", len(m2)])
        w.writerow(["leptin_cell_carriers", "iddia:2253 + iddia:1919 (BOS)"])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("attached C3 -> mek:leptin ; C4 -> iddia:2258")
    print("matrix v3 rows:", len(m2))
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
