"""VA137 — DUSUK-DERECE DUGUMLERI HEDEFLEDI: NOX4(1), FGF21(2),
  SREBP-1c(2), ACC(3). EPMC taramasi 5 yeni derleme dogrulandi.

  42570698: 'Diets low in protein and high in carbohydrates, particularly
   simple sugars, strongly stimulate FGF21. Once secreted, FGF21 acts on
   the brain, stimulating protein intake and suppressing preference for sugars.'
  -> FGF21 artik istah/seker tercihine bagli.

  42883860: SREBP-1c, ChREBP, AMPK, FGF21, adiponectin/leptin
  42934234: AMPK ATP:AMP/ADP ratio sensing (purinerjik iplik)
  42564630: adipokine brain-liver cross talk (leptin)
  42114333: AGE/RAGE, redox imbalance, neuropsychiatric

  14 yeni kenar, 5 yeni dugum, matris v73. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42570698": [("mek:FGF21", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK"),
                 ("mek:fruktoz", "REVIEW_LINK")],
    "42883860": [("mek:SREBP-1c", "REVIEW_LINK"), ("mek:FGF21", "REVIEW_LINK"),
                 ("mek:leptin", "REVIEW_LINK")],
    "42934234": [("mek:AMPK", "REVIEW_LINK"),
                 ("iplik:A_purinergik_ATP_adenozin", "REVIEW_LINK")],
    "42564630": [("mek:leptin", "REVIEW_LINK"), ("mek:hipotalamus", "REVIEW_LINK")],
    "42114333": [("mek:inflamasyon", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:FGF21", "mek:istah_davranis", "EVIDENCE_LINK",
     "42570698: FGF21 acts on brain, stimulating protein intake and suppressing sugar preference"),
    ("mek:FGF21", "mek:fruktoz", "EVIDENCE_LINK",
     "42570698: high simple-sugar diets strongly stimulate FGF21"),
    ("mek:AMPK", "iplik:A_purinergik_ATP_adenozin", "EVIDENCE_LINK",
     "42934234: AMPK senses ATP:AMP/ADP ratio"),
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
    with ((C / "VA136-kanonik-v61.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA137-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "title", "finding"])
        w.writerow(["42570698", "FGF21 early life/nutrition",
                    "simple sugars strongly stimulate FGF21; FGF21 acts on brain, suppresses sugar preference"])
        w.writerow(["42883860", "Canonical/non-canonical lipid regulators",
                    "SREBP-1c, ChREBP, AMPK, FGF21/FGF19, adiponectin/leptin"])
        w.writerow(["42934234", "AMPK signaling", "canonical activation by ATP:AMP/ADP ratio"])
        w.writerow(["42564630", "Adipokine brain-liver cross talk", "leptin and other adipokines act centrally to regulate liver metabolism"])
        w.writerow(["42114333", "Protein glycoxidation", "AGEs/RAGE, redox imbalance in neuropsychiatric disorders"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA137")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA137")); added += 1
    with (C / "VA137-kanonik-v62.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA137-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA136-matris-v72.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; low-degree-node audit -> FGF21 linked to sugar preference and AMPK "
                "to purinergic ATP sensing — VA137")
    with (C / "VA137-matris-v73.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA137-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["audit_target", "NOX4(1), FGF21(2), SREBP-1c(2), ACC(3)"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["new_bridges", "FGF21->istah, FGF21->fruktoz, AMPK->purinergic"])
        w.writerow(["fgf21_degree_before", 2])
        w.writerow(["fgf21_degree_after", len(adj.get("mek:FGF21", set()))])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"low-degree audit: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"FGF21 degree 2 -> {len(adj.get('mek:FGF21',set()))}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
