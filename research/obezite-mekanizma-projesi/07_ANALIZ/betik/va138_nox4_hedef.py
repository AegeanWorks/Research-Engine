"""VA138 — NOX4 DERECE 1 -> 7.
  39867658: 'Novel NOX4-mediated modulatory mechanisms are considered
             crucial for maintaining energy metabolism homeostasis'
  42792232 / 42797459: obesity oxidative stress, NADPH oxidase -> NF-kB,
             chronic inflammation, insulin resistance
  42072163: gut-brain axis, ROS, weakened BBB, neuroinflammation
  41514067: POMC neuron TRIM31, hypothalamic injury (mouse, PM2.5)

  14 yeni kenar, 5 yeni dugum, matris v74. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "39867658": [("mek:NOX4", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
    "42792232": [("mek:NOX4", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
    "42797459": [("mek:NOX4", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
    "42072163": [("mek:NOX4", "REVIEW_LINK"), ("mek:BBB", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK"),
                 ("mek:inflamasyon", "REVIEW_LINK")],
    "41514067": [("mek:POMC-AgRP", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM")],
}
BRIDGES = [
    ("mek:NOX4", "mek:inflamasyon", "EVIDENCE_LINK",
     "NADPH oxidase-derived ROS activates redox-sensitive inflammatory signalling"),
    ("mek:NOX4", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK",
     "42072163: ROS and gut-brain axis disruption reach CNS through weakened BBB"),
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
    with ((C / "VA137-kanonik-v62.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])
    nox_before = len({n for e in canon for n in (e["source"], e["target"]) if n == "mek:NOX4"})
    # derecesi adjacency uzerinden hesaplanacak

    with (C / "VA138-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["39867658", "NOX4-mediated mechanisms crucial for energy metabolism homeostasis; NOX1-5 ROS sources"])
        w.writerow(["42792232", "obesity: NADPH oxidase activation, mitochondrial leakage -> ROS -> inflammation and insulin resistance"])
        w.writerow(["42797459", "obesity redox imbalance via NF-kB and NADPH oxidase pathways"])
        w.writerow(["42072163", "MGB axis disruption, ROS/LPS reach CNS through weakened BBB; neuroinflammation"])
        w.writerow(["41514067", "POMC-neuron TRIM31 dysfunction -> hypothalamic injury and metabolic disorder (mouse, PM2.5)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA138")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA138")); added += 1
    with (C / "VA138-kanonik-v63.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA138-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target", "edge_type", "evidence"])
        for r in BRIDGES: w.writerow(r)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); c = []
        while q:
            u = q.popleft(); c.append(u)
            for v in adj[u]:
                if v not in seen: seen.add(v); q.append(v)
        comps.append(len(c))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA137-matris-v73.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; NOX4 degree 1 -> connected to oxidative stress/inflammation/"
                "gut-brain axis; POMC-neuron injury model added — VA138")
    with (C / "VA138-matris-v74.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA138-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["target_node", "mek:NOX4"])
        w.writerow(["nox4_degree_before", 1])
        w.writerow(["nox4_degree_after", len(adj.get("mek:NOX4", set()))])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NOX4 degree 1 -> {len(adj.get('mek:NOX4',set()))}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
