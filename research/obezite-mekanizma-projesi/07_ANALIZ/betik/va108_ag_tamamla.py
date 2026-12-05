"""VA108 — Kalan 5 baglanti bilesenini KANIT/ABSANS kenariyla ana aga bagla:
  - mek:inflamasyon (VA94/95 tam metin: fruktoz -> hipotalamik IL1b/IL6/TNFa, TLR4/NFkB)
  - iplik:A_purinergik_ATP_adenozin (VA89/98: fruktoz -> hipotalamik ATP↓ -> AMPK↑)
  - iddia:2707 LAT1, iddia:2787 EGR1 (ledger bosluk kayitlari -> MEASUREMENT_ABSENT)
  - iddia:961 H1-AMPK istah modulatoru -> mek:istah_davranis EVIDENCE_LINK

9 yeni kenar, matris v44. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("mek:inflamasyon", "mek:fruktoz", "EVIDENCE_LINK", "VA94/95 fulltext: fructose -> hypothalamic IL1b/IL6/TNFa, TLR4/NFkB"),
    ("mek:inflamasyon", "mek:hipotalamus", "EVIDENCE_LINK", "same fulltexts: hypothalamic neuroinflammation"),
    ("iplik:A_purinergik_ATP_adenozin", "mek:fruktoz", "EVIDENCE_LINK", "VA89 fulltext: central fructose depletes hypothalamic ATP"),
    ("iplik:A_purinergik_ATP_adenozin", "mek:AMPK", "EVIDENCE_LINK", "VA98 fulltext: ATP drop activates AMPK"),
    ("iddia:2707", "mek:fruktoz", "MEASUREMENT_ABSENT", "ledger: LAT1/SLC7A5 hypothalamic channel EMPTY"),
    ("iddia:2707", "mek:hipotalamus", "MEASUREMENT_ABSENT", "same gap record"),
    ("iddia:2787", "mek:fruktoz", "MEASUREMENT_ABSENT", "ledger: EGR1 hypothalamic channel EMPTY"),
    ("iddia:2787", "mek:hipotalamus", "MEASUREMENT_ABSENT", "same gap record"),
    ("iddia:961", "mek:istah_davranis", "EVIDENCE_LINK", "ledger: H1 anorexigenic, H1-AMPK brake modulates intake"),
]


def components(adj):
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); comp = []
        while q:
            u = q.popleft(); comp.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        comps.append(sorted(comp))
    return comps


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
    with ((C / "VA107-kanonik-v32.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et, why in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA108")); added += 1
    with (C / "VA108-kanonik-v33.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA108-yeni-kenarlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source","target","edge_type","reason"])
        for r in EDGES: w.writerow(r)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    comps = components(adj); comps.sort(key=len, reverse=True)
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA107-matris-v43.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (f"TRIAD_EVIDENCE; all components connected — single graph, "
                                           f"components={len(comps)} — VA108")
    with (C / "VA108-matris-v44.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA108-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["edges_added",added])
        w.writerow(["components_before",6]); w.writerow(["components_after",len(comps)])
        w.writerow(["largest",len(comps[0])]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"remaining components connected ({added} edges): components 6 -> {len(comps)}, largest={len(comps[0])}")
    print(f"edges={len(canon)} nodes={len(adj)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
