"""VA128 — BBB CELISKISI BOLGESEL ISTISNA ILE COZULDU.
  VA127'de iki dogrulanmis kaynak celisiyordu:
    41873554: fruktoz BBB'yi gecmez (izotop/MRS, fare)
    40089786: periferik fruktoz CNS'e ulasabilir (iltihap cikarimi)
  Cozum (PMID 39822067 tam metni):
    'An exception to this are brain regions, such as the hypothalamus
     and circumventricular organs, which are irrigated by fenestrated
     capillaries, allowing rapid and direct response to various blood
     components.'
  Yani BBB tek tip degil: hipotalamus ve CVO'da pencere var. Iki bulgu
  da kendi bolgesinde dogru; celiski AYNI BOLGE varsayimindandi.

  Yeni dugumler: mek:tanycit, mek:CVO
  13 yeni kenar, matris v64. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("PMID:39822067", "mek:BBB", "FULLTEXT_VERIFIED"),
    ("PMID:39822067", "mek:CVO", "FULLTEXT_VERIFIED"),
    ("mek:CVO", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("mek:CVO", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:29178321", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:29178321", "mek:hipotalamus", "ANIMAL_MECHANISM"),
    ("PMID:29178321", "mek:istah_davranis", "ANIMAL_MECHANISM"),
    ("PMID:35807744", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:35807744", "mek:hipotalamus", "ANIMAL_MECHANISM"),
    ("PMID:35807744", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:32789766", "mek:BBB", "REVIEW_LINK"),
    ("PMID:32789766", "mek:GLUT5", "REVIEW_LINK"),
    ("PMID:42360090", "mek:GLUT5", "EVIDENCE_LINK"),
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
    with ((C / "VA127-kanonik-v52.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA128-celiski-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["claim_a", "source_a", "claim_b", "source_b", "resolution", "resolution_source"])
        w.writerow(["fructose does not cross BBB", "PMID 41873554 (isotope/MRS, mouse)",
                    "peripheral fructose may reach CNS", "PMID 40089786 (inflammation inference)",
                    "BOTH TRUE IN THEIR OWN REGION: hypothalamus and circumventricular organs have fenestrated capillaries; BBB is not uniform",
                    "PMID 39822067 full text (PMC11737474)"])

    with (C / "VA128-yeni-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "title", "edges"])
        w.writerow(["39822067", "PMC11737474", "Understanding glucose metabolism and insulin action at the blood-brain barrier", 2])
        w.writerow(["29178321", "PMC5814884", "Glial hypothalamic inhibition of GLUT2 expression alters satiety", 3])
        w.writerow(["35807744", "PMC9268421", "Short-term sucrose diet impacts neural precursors in adult hypothalamus", 3])
        w.writerow(["32789766", "PMC7462931", "Glucose transporters in brain in health and disease", 2])
        w.writerow(["42360090", "PMC13336764", "SLC2A5-mediated fructose metabolism in primary CNS lymphoma", 1])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA128")); added += 1
    with (C / "VA128-kanonik-v53.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA127-matris-v63.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; BBB conflict RESOLVED regionally: hypothalamus/CVO have fenestrated "
                "capillaries; tanycyte/GLUT2 satiety circuit added — VA128")
    with (C / "VA128-matris-v64.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA128-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["bbb_conflict", "RESOLVED — regional fenestration (39822067)"])
        w.writerow(["new_nodes", "mek:tanycit;mek:CVO"])
        w.writerow(["verified_records", 5])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("BBB conflict RESOLVED: regional fenestration in hypothalamus/CVO (39822067 fulltext)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
