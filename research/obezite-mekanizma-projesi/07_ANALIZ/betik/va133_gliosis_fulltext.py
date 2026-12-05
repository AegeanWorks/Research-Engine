"""VA133 — 3 INSAN GLIOSIS KAYDININ TAM METIN DOGRULAMASI.
  40240914: 'The T2 signal has been previously validated as a marker of
             gliosis in rodent and human hypothalamus.'
  42258747: 'obesity is associated with increased gliosis and
             neuroinflammation in the hypothalamus'
  42626467: 'HI induced by high-fat diet leads to reactive astrocytosis
             and astrogliosis... These changes lead to insulin and leptin
             resistance with subsequent impairment in satiety feeling...'
  -> son kaynak, gliosis'u LEPTIN ve ISTAH dugumlerine bagliyor.

  9 yeni kenar, 0 yeni dugum, matris v69. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("PMID:40240914", "mek:hipotalamik_gliosis", "FULLTEXT_VERIFIED"),
    ("PMID:40240914", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:42258747", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:42626467", "mek:hipotalamik_gliosis", "FULLTEXT_VERIFIED"),
    ("PMID:42626467", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:42626467", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:42626467", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("mek:hipotalamik_gliosis", "mek:leptin", "EVIDENCE_LINK"),
    ("mek:hipotalamik_gliosis", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA132-kanonik-v57.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA133-gliosis-fulltext.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "quote"])
        w.writerow(["40240914", "PMC12184564",
                    "The T2 signal has been previously validated as a marker of gliosis in rodent and human hypothalamus; cross-sectional associations with BMI/lipids/CVD risk"])
        w.writerow(["42258747", "PMC13313559",
                    "obesity is associated with increased gliosis and neuroinflammation in the hypothalamus; altered functional insulin responsiveness in posterior hypothalamus may be an early neuropathological feature of diabetes"])
        w.writerow(["42626467", "PMC13492979",
                    "HI induced by high-fat diet leads to reactive astrocytosis and astrogliosis; these changes lead to insulin and leptin resistance with impairment in satiety feeling and food-related reward networks"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA133")); added += 1
    with (C / "VA133-kanonik-v58.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA132-matris-v68.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; 3 human gliosis records fulltext-verified; gliosis -> leptin "
                "resistance -> impaired satiety chain added — VA133")
    with (C / "VA133-matris-v69.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA133-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["fulltext_upgraded", "40240914;42258747;42626467"])
        w.writerow(["new_chain", "hypothalamic inflammation -> gliosis -> leptin resistance -> impaired satiety"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("3 human gliosis records fulltext-verified; gliosis->leptin->satiety chain added")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
