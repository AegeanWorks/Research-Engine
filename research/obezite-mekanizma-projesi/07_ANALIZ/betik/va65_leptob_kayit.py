"""VA65 — C13 (purinergik PANX1/ADORA1) ve C14 (LEPTOB NCT03974139)
topluluklarini baglar. LEPTOB: INSAN protokol tasarimi ucun bileseni ayni
hastada olcmeyi HEDEFLIYOR ama hasResults:false, son guncelleme 2023,
durum UNKNOWN -> REGISTERED_NO_RESULTS kenar turu (olcum uydurulmaz).

Ledger'a YAZMAZ. Ciktilar: VA65-topluluklar.csv, VA65-matris-v5.csv,
VA65-yapi.csv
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
    out = []
    for idx, label, target, etype in [
        (12, "purinergik PANX1/ADORA1 (Cx43→adenozin hattı)", "iplik:A_purinergik_ATP_adenozin", "COMMUNITY_LINK"),
        (13, "LEPTOB NCT03974139 — insan BOS/plazma leptin + AgRP/POMC + hipotalamik MRS + TFEQ", "iddia:2263", "REGISTERED_NO_RESULTS"),
    ]:
        lab, mem = gs[idx]
        out.append(dict(community=f"C{idx+1}", size=len(mem), claims=sum(1 for x in mem if x.startswith("iddia:")),
                        label=label, attach_target=target, edge_type=etype,
                        non_claim_nodes=";".join(sorted(x for x in mem if not x.startswith("iddia:")))))
    with (C / "VA65-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community", "size", "claims", "label", "attach_target", "edge_type", "non_claim_nodes"])
        w.writeheader(); w.writerows(out)

    # matris v5: LEPTOB satiri (tasarim var, sonuc yok)
    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA64-matris-v4.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    m2.append({"claim": "NCT03974139", "pmid": "LEPTOB (kayıt, sonuç yok)",
               "primary_component": "insan BOS/plazma leptin + AgRP/POMC/NPY + hipotalamik GABA MRS + TFEQ",
               "CNS-fruktoz/poliyol": "NOT_MEASURED", "istah-ornegi": "PLANNED_NO_RESULT",
               "leptin-veya-ogl-Ahormon": "PLANNED_NO_RESULT",
               "same_protocol_triad": "NO — fruktoz kolu YOK, hasResults:false, durum UNKNOWN (2023)",
               "supporting_communities": "C14 (LEPTOB)"})
    with (C / "VA65-matris-v5.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    # harita: VA59 taban + VA61 yakın-kaçan + VA62-64 toplulukları + bu tur
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    prior = [
        ("C2", "mek:POMC-AgRP"), ("C3", "mek:leptin"), ("C4", "iddia:2258"),
        ("C5", "mek:leptin"), ("C6", "mek:POMC-AgRP"), ("C7", "mek:hipotalamus"),
        ("C8", "iddia:961"), ("C9", "iddia:1046"), ("C10", "mek:POMC-AgRP"),
        ("C11", "katman:ACOT"), ("C12", "mek:POMC-AgRP"),
    ]
    for c, tgt in prior:
        edges.append(dict(source=f"topluluk:{c}", target=tgt, edge_type="COMMUNITY_LINK"))
    for r in out:
        edges.append(dict(source=f"topluluk:{r['community']}", target=r["attach_target"], edge_type=r["edge_type"]))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with (C / "VA65-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["communities_attached", len(out)])
        w.writerow(["matrix_v5_rows", len(m2)])
        w.writerow(["registered_no_results", 1])
        w.writerow(["triad_results_found", 0])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("attached:", [(r['community'], r['edge_type']) for r in out])
    print("matrix v5 rows:", len(m2))
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
