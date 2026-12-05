"""VA130 — INSAN TANYCIT KANITI + BARIER DINAMIGI.
  VA129'da 'insan tanycit kaniti yok' notu dusulmustu. Bu tur:
    42259293 -> INSAN iPSC'den uretilen ARC noronlari + beta2-tanycitler;
                leptin, GLP-1, ghrelin'e yanit veriyor
    42180652 -> postmortem AD hastasi tanycitleri (insan doku)
    42562142 -> blood-hypothalamus barrier permeability, glukoz sensing (fare)
    42323316/41613416/41691203 -> tanycit sinaptoid/HUGS/VEGF barier

  13 yeni kenar, 6 yeni dugum, matris v66. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42259293": [("mek:tanycit", "EVIDENCE_LINK"), ("mek:leptin", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK"), ("mek:POMC-AgRP", "EVIDENCE_LINK")],
    "42180652": [("mek:tanycit", "EVIDENCE_LINK"), ("mek:CVO", "EVIDENCE_LINK")],
    "42562142": [("mek:BBB", "EVIDENCE_LINK"), ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "42323316": [("mek:tanycit", "ANIMAL_MECHANISM"), ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "41613416": [("mek:tanycit", "ANIMAL_MECHANISM")],
    "41691203": [("mek:tanycit", "EVIDENCE_LINK"), ("mek:BBB", "EVIDENCE_LINK")],
}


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
    with ((C / "VA129-kanonik-v54.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA130-insan-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "title", "quote", "edges"])
        w.writerow(["42259293", "HUMAN (iPSC-derived)", "Generation of human appetite-regulating neurons and tanycytes from pluripotent stem cells",
                    "β2-tanycytes and AGRP neurons generated; cultures responded to leptin, GLP-1, ghrelin", 4])
        w.writerow(["42180652", "HUMAN (postmortem tissue) + mouse", "Tanycytic degeneration impairs tau clearance in AD",
                    "postmortem AD patient tanycytes display fragmented processes and transcriptomic alteration", 2])
        w.writerow(["42562142", "MOUSE", "Adaptive oligodendrogenesis regulates blood-hypothalamus barrier permeability",
                    "adult oligodendrogenesis in median eminence regulates hypothalamic glucose sensing via blood-hypothalamus barrier", 2])
        w.writerow(["42323316", "MOUSE", "Synaptoid connectome of tanycytic subpopulations", "neuron-tanycyte synaptoids; neuroendocrine regulation", 2])
        w.writerow(["41613416", "MOUSE", "HUGS cilia-tanycyte structures", "cilia-tanycyte contacts disrupted in Bbs4 ciliopathy model", 1])
        w.writerow(["41691203", "MULTI", "Compartmentalized VEGF receptor expression in hypothalamic tanycytes", "VEGFR at blood/CSF barrier, non-endothelial axis", 2])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA130")); added += 1
    with (C / "VA130-kanonik-v55.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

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
    with ((C / "VA129-matris-v65.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; HUMAN tanycyte evidence added (iPSC-derived, leptin-responsive) + "
                "dynamic blood-hypothalamus barrier (mouse) — VA130")
    with (C / "VA130-matris-v66.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA130-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_tanycyte_evidence", "PMID 42259293 (iPSC) + 42180652 (postmortem)"])
        w.writerow(["barrier_is_dynamic", "42562142: oligodendrogenesis regulates BBB permeability"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"human tanycyte + dynamic barrier: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
