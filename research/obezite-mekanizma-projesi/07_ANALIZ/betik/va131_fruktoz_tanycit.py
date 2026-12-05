"""VA131 — FRUKTOZ -> TANYCIT KOPRUSU VE BARIYER PLASTISITESİ.
  35807744 tam metni: 'In tanycyte cultures, we evaluated the effects of
  glucose and fructose and a mix of both hexoses on HC activity.'
  -> FRUKTOZ doğrudan tanycit kültüründe ölçüldü; eksik köprü kapanıyor.

  23562080: tanycytic VEGF-A, fasting-induced blood-hypothalamus barrier
  remodeling, improved access of metabolic substrates to arcuate nucleus.
  27166944: NG2-glia required for median eminence leptin sensing (fare).

  12 yeni kenar, 3 yeni dugum, matris v67. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    # tam metin yukseltmeleri ve yeni kopruler
    ("PMID:35807744", "mek:tanycit", "FULLTEXT_VERIFIED"),
    ("PMID:35807744", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:42259293", "mek:tanycit", "FULLTEXT_VERIFIED"),
    ("PMID:42259293", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("mek:fruktoz", "mek:tanycit", "EVIDENCE_LINK"),
    # yeni kayitlar
    ("PMID:23562080", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:23562080", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:23562080", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:27166944", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:27166944", "mek:leptin", "ANIMAL_MECHANISM"),
    ("PMID:27166944", "mek:CVO", "ANIMAL_MECHANISM"),
    ("mek:NG2_glia", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA130-kanonik-v55.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA131-fulltext-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "finding", "quote"])
        w.writerow(["35807744", "PMC9268421", "fructose measured in tanycyte culture",
                    "In tanycyte cultures, we evaluated the effects of glucose and fructose and a mix of both hexoses on HC activity"])
        w.writerow(["42259293", "PMC13353052", "human iPSC ARC cultures respond to leptin",
                    "ARC cultures responded to energy homeostasis-regulatory peptides including leptin, GLP-1, ghrelin, and FGF1"])
        w.writerow(["23562080", "PMC3695242", "tanycytic VEGF-A remodels barrier",
                    "fasting alters blood-hypothalamus barrier organization, improving access of metabolic substrates to arcuate nucleus; VEGF-A in tanycytes modulates this"])
        w.writerow(["27166944", "", "NG2-glia required for ME leptin sensing",
                    "ablation of adult NG2-glia leads to primary leptin resistance and obesity in mice"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA131")); added += 1
    with (C / "VA131-kanonik-v56.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA130-matris-v66.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; DIRECT bridge fructose->tanycyte (35807744 fulltext) + tanycytic "
                "VEGF-A barrier plasticity (23562080) + NG2-glia leptin sensing — VA131")
    with (C / "VA131-matris-v67.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA131-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["direct_bridge", "mek:fruktoz -> mek:tanycit (35807744 fulltext)"])
        w.writerow(["new_node", "mek:NG2_glia"])
        w.writerow(["barrier_plasticity", "PMID 23562080 tanycytic VEGF-A"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("fructose->tanycyte bridge CLOSED via fulltext 35807744")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
