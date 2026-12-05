"""VA98 — PMID 17956983 TAM METIN (PMC2077261): ICV leptin -> Arc AMPK↓ ->
  ACC aktivasyonu (Ser79 fosforilasyonu azaldi) -> malonyl-CoA↑ (Arc) ->
  yem↓, kilo↓, NPY mRNA↓; TOFA (ACC inhibitor) leptinin etkisini bloke etti.
  LEDGER'DA YOK. VA97'deki fruktoz koluyla ayni AMPK/ACC/malonyl-CoA
  ekseninde ZIT yon: fruktoz AMPK↑ / malonyl-CoA↓.

4 yeni kenar (1 yeni dugum: mek:AMPK), matris v34. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="leptin -> AMPK", detail="ICV leptin decreased pAMPK (Thr172) in Arc and PVN, not in LHA/VMN/DMN", verdict="CONFIRMED"),
    dict(item="AMPK -> ACC", detail="decreased Ser79 phospho-ACC = ACC activation; CA-AMPK overexpression in Arc blocked it", verdict="CONFIRMED"),
    dict(item="ACC -> malonyl-CoA", detail="Arc malonyl-CoA rose after leptin, blocked by TOFA; PVN palmitoyl-CoA rose instead", verdict="CONFIRMED"),
    dict(item="behavior", detail="TOFA abolished leptin-induced hypophagia, weight loss and NPY mRNA downregulation", verdict="CONFIRMED"),
    dict(item="convergence with fructose", detail="leptin: AMPK down / malonyl-CoA up; fructose (18971329): AMPK up / malonyl-CoA down", verdict="OPPOSITE_SAME_AXIS"),
    dict(item="CNS/human", detail="rat, ICV; no human, no fructose in this protocol", verdict="ABSENT"),
]
EDGES = [
    ("PMID:17956983", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:17956983", "mek:malonyl-CoA", "FULLTEXT_VERIFIED"),
    ("PMID:17956983", "mek:AMPK", "FULLTEXT_VERIFIED"),
    ("PMID:18971329", "mek:AMPK", "FULLTEXT_VERIFIED"),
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
            for v in pred[w]: delta[v] += (sigma[v]/sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v]/2.0, 3) for v in bet}


def main():
    with (C / "VA98-leptin-acc.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["item","detail","verdict"])
        for r in FINDINGS: w.writerow([r["item"], r["detail"], r["verdict"]])

    with ((C / "VA97-kanonik-v24.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA98")); added += 1
    with (C / "VA98-kanonik-v25.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA97-matris-v33.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; full molecular convergence: leptin AMPK↓/ACC active/"
                                           "malonyl-CoA↑ vs fructose AMPK↑/malonyl-CoA↓ — VA98")
    with (C / "VA98-matris-v34.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA98-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 17956983 (PMC2077261)"])
        w.writerow(["new_ledger_missing_study","PMID 17956983"])
        w.writerow(["convergence","leptin AMPK down/malonyl-CoA up vs fructose AMPK up/malonyl-CoA down"])
        w.writerow(["new_mechanism_node","mek:AMPK"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("leptin AMPK-down/malonyl-CoA-up confirmed; opposite of fructose arm")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
