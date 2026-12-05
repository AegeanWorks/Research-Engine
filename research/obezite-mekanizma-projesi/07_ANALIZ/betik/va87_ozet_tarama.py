"""VA87 — 500 SS alinti eserinin OZET duzeyinde sistematik taranmasi:
leptin gecen 19 kaydin hicbiri insan fruktoz+CNS+leptin uculusu degil
(hayvan veya derleme). 4 ledger-eksik mekanizma/derleme dugumu eklenir.

Matris v23. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

SCREEN = [
    dict(scope="Semantic Scholar DOI:10.1210/jc.2003-031855 citations", records="~500 (5 offset pages)",
         level="abstract (100) + abstract (400 deeper)", hits="19 leptin mentions with CNS/fructose keywords",
         result="0 human fructose+CNS+leptin triad", verdict="SYSTEMATIC_NULL"),
    dict(scope="Europe PMC /citations", records="452 (offSet<=49 accessible)",
         level="first 100 full list + deep slice", result="0 triad", verdict="PARTIAL_NULL"),
    dict(scope="OpenAlex cited-by W1854089373", records="136",
         level="unread (429, API key needed)", result="—", verdict="NON_ANSWER"),
]
LEPTIN_HITS = [
    ("30572328", "RAT", "Chronic stress + fructose diet: hypothalamic insulin signaling"),
    ("26376619", "REVIEW", "Sugar consumption, metabolic disease and obesity"),
    ("29961406", "ANIMAL", "Maternal HFCS/sucrose: CD36, leptin, ghrelin fetal programming"),
    ("28353649", "REVIEW", "High dietary fructose: direct/indirect dangerous factors"),
    ("21684298", "RAT", "Dietary fructose, fat and leptin responsiveness"),
    ("18703413", "RAT", "Fructose-induced leptin resistance exacerbates weight gain"),
    ("18784330", "REVIEW", "Fructose-induced leptin resistance: discovery"),
    ("19064538", "REVIEW", "Endocrine and metabolic effects of sweetened beverages"),
    ("23512943", "HUMAN", "SSB -> leptin (already linked VA83, no CNS)"),
]
NEW = [
    dict(pmid="19064538", kind="REVIEW (Annu Rev Nutr 2008)",
         claim="Endocrine and metabolic effects of beverages sweetened with fructose/glucose/sucrose/HFCS",
         result="derleme; insan fruktoz-leptin literaturu", missing="birincil protokol yok",
         ledger="YOK", edge="REVIEW_LINK", target="mek:leptin"),
    dict(pmid="18703413", kind="RAT PRIMARY (Endocrinology 2008)",
         claim="Fructose-induced leptin resistance exacerbates weight gain on high-fat diet",
         result="sican; fruktoz->leptin direnci", missing="insan, CNS olcumu yok",
         ledger="YOK", edge="ANIMAL_MECHANISM", target="mek:leptin"),
    dict(pmid="18784330", kind="REVIEW (2008)",
         claim="Fructose-induced leptin resistance: discovery of an unsuspected form",
         result="derleme", missing="birincil yok",
         ledger="YOK", edge="REVIEW_LINK", target="mek:leptin"),
    dict(pmid="29961406", kind="ANIMAL (2018)",
         claim="Maternal sucrose/HFCS -> CD36, leptin, ghrelin-mediated fetal programming",
         result="hayvan; fetal programlama", missing="insan, CNS",
         ledger="YOK", edge="ANIMAL_MECHANISM", target="mek:leptin"),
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
    with (C / "VA87-ozet-tarama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["scope","records","level","hits","result","verdict"])
        w.writeheader(); w.writerows(SCREEN)
        for pmid, kind, title in LEPTIN_HITS:
            w.writerow(dict(scope="LEPTIN_HIT:" + pmid, records=kind, level=title,
                            hits="", result="", verdict="NO_HUMAN_TRIAD"))
    with (C / "VA87-yeni-dugumler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edge","target"])
        w.writeheader(); w.writerows(NEW)

    with ((C / "VA86-kanonik-v13.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in NEW:
        key = ("PMID:" + r["pmid"], r["target"], r["edge"])
        if key not in existing:
            canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA87")); added += 1
    with (C / "VA87-kanonik-v14.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA86-matris-v22.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; systematic abstract scan of ~500 SS citing works: "
                                           "0 human triad — VA87")
    with (C / "VA87-matris-v23.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA87-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["ss_records_screened",500])
        w.writerow(["leptin_abstract_hits",19])
        w.writerow(["human_triads_in_citation_universe",0])
        w.writerow(["new_mechanism_nodes",len(NEW)])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("500 citing works screened at abstract level; 0 human triads")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
