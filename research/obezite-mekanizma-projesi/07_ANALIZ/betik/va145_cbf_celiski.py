"""VA145 — CELISKI KURALI 2. UYGULAMA: mek:CBF.
  Cakisma: NCT01808846 -> CBF REGISTERED_NO_RESULTS (VA115)
           PMID27207544 -> CBF FULLTEXT_VERIFIED (VA119)
  Cozum: kayit sonuclari dergide yayinlanmis, registry'de yok.
  Ayrica yeni INSAN protokolleri:
    35491674 n=68, 75g sukroz, FGF21 0/15/30/120 dk + ASL CBF
    42323164 n=30, randomize crossover, sukroz vs tatlandiricilar + ASL CBF
    37202148 cocuk/ergen obezite beyin derlemesi
  42017287 dogrulandi AMA karsilik dugum yok -> baglanmadi.

  9 yeni kenar, 3 yeni dugum, matris v81. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "35491674": [("mek:CBF", "EVIDENCE_LINK"), ("mek:FGF21", "EVIDENCE_LINK"),
                 ("mek:fruktoz", "EVIDENCE_LINK")],
    "42323164": [("mek:CBF", "EVIDENCE_LINK"), ("mek:fruktoz", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "37202148": [("mek:istah_davranis", "REVIEW_LINK"),
                 ("mek:fMRI_food_cue", "REVIEW_LINK")],
}
UNMAPPED = {"42017287": "human OGTT+fMRI glucagon study — no matching node for the hormone/region"}
BRIDGES = [
    ("mek:CBF", "mek:FGF21", "EVIDENCE_LINK",
     "35491674: higher FGF21 associated with reduced striatal CBF after sucrose in humans"),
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
    with ((C / "VA144-kanonik-v69.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA145-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["claim_a", "source_a", "claim_b", "source_b", "resolution"])
        w.writerow(["CBF outcome registered, no results posted", "NCT01808846 (REGISTERED_NO_RESULTS, VA115)",
                    "CBF measured and published in full text", "PMID 27207544 (FULLTEXT_VERIFIED, VA119)",
                    "registry absence = publication-venue artefact; results existed in journal all along"])
        w.writerow(["new human CBF+sugar protocols", "PMID 35491674 (n=68) and 42323164 (n=30)", "", "",
                    "both used ASL MRI after sucrose; FGF21/striatal CBF association in 35491674"])

    with (C / "VA145-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "connected", "finding"])
        w.writerow(["35491674", "HUMAN (68)", 1, "75g sucrose; FGF21 at 0/15/30/120 min; ASL CBF; higher FGF21 -> lower striatal CBF"])
        w.writerow(["42323164", "HUMAN (30)", 1, "randomised crossover: sucrose vs sucralose/stevia/allulose/monk fruit; ASL CBF"])
        w.writerow(["37202148", "HUMAN REVIEW", 1, "paediatric obesity/MetS: brain structure, reward and cognitive control"])
        w.writerow(["42017287", "HUMAN", 0, UNMAPPED["42017287"]])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA145")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA145")); added += 1
    with (C / "VA145-kanonik-v70.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA145-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA144-matris-v80.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; CBF contradiction RESOLVED (registry absence was publication-venue "
                "artefact); human sucrose+ASL-CBF protocols (35491674, 42323164) — VA145")
    with (C / "VA145-matris-v81.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA145-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "contradiction pairs (application 2)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["contradiction", "REGISTERED_NO_RESULTS vs FULLTEXT_VERIFIED"])
        w.writerow(["resolution", "results published in journal, not posted to registry"])
        w.writerow(["verified_connected", 3]); w.writerow(["verified_unmapped", 1])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("CBF contradiction RESOLVED: registry absence was publication-venue artefact")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
