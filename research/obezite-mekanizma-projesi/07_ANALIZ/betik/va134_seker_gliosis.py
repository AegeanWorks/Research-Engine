"""VA134 — SEKER -> HIPOTALAMIK ILTIHAP + GLIA KATMANI.
  28752053: 'Dietary sugars, not lipids, drive hypothalamic inflammation'
            (HCHF vs LCHF fare, AGE/RAGE mekanizmasi)
  42782771: T2D fare hipotalamus snRNA-seq, oligodendrocyte-lineage
            degisimleri + Npy aktivasyonu
  42811021: 75,787 hucre, obezite glukoz algisini bozuyor
            (astr/oligodendrosit + Agrp/Ghrh)
  36290695: INSAN obezite/T2D gliosis derlemesi
  36131679: INSAN derleme, astrositler leptin/ghrelin tasir/metabolize eder

  NOT: 42782771 'human' terimiyle aranmasina ragmen FARE modelidir;
  insan gibi etiketlenmedi.

  14 yeni kenar, 5 yeni dugum, matris v70. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "28752053": [("mek:inflamasyon", "EVIDENCE_LINK"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamik_gliosis", "ANIMAL_MECHANISM")],
    "42782771": [("mek:hipotalamus", "ANIMAL_MECHANISM"),
                 ("mek:NG2_glia", "ANIMAL_MECHANISM"),
                 ("mek:POMC-AgRP", "ANIMAL_MECHANISM")],
    "42811021": [("mek:astrosit", "ANIMAL_MECHANISM"),
                 ("mek:NG2_glia", "ANIMAL_MECHANISM"),
                 ("mek:POMC-AgRP", "ANIMAL_MECHANISM")],
    "36290695": [("mek:hipotalamik_gliosis", "REVIEW_LINK")],
    "36131679": [("mek:astrosit", "REVIEW_LINK"), ("mek:leptin", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:fruktoz", "mek:inflamasyon", "EVIDENCE_LINK",
     "28752053: dietary sugars (not fructose-specific) drive hypothalamic inflammation"),
    ("mek:astrosit", "mek:leptin", "EVIDENCE_LINK",
     "36131679: astrocytes possess transporters/machinery for leptin and ghrelin"),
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
    with ((C / "VA133-kanonik-v58.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA134-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["28752053", "MOUSE", "dietary sugars, not lipids, drive hypothalamic inflammation; AGE/RAGE-dependent"])
        w.writerow(["42782771", "MOUSE (not human despite query)", "T2D hypothalamus snRNA-seq: oligodendrocyte-lineage changes, Npy activation"])
        w.writerow(["42811021", "MOUSE", "75,787 cells; obesity disrupts glucose-sensing responses in astrocytes/oligodendrocytes and Agrp/Ghrh neurons"])
        w.writerow(["36290695", "HUMAN (review)", "gliosis in patients with obesity and T2D related to adipokines, lipids, glucose, oxidative stress"])
        w.writerow(["36131679", "HUMAN (review)", "astrocytes transport/metabolize glucose, lactate, fatty acids, ketone bodies, leptin, ghrelin"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA134")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA134")); added += 1
    with (C / "VA134-kanonik-v59.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA134-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA133-matris-v69.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; dietary sugars -> hypothalamic inflammation (28752053) + human "
                "gliosis/astrocyte reviews; 42782771 is MOUSE not human — VA134")
    with (C / "VA134-matris-v70.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA134-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["verified_records", 5])
        w.writerow(["human_reviews", "36290695;36131679"])
        w.writerow(["mislabelled_query_caught", "42782771 is mouse, not human"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"sugar->inflammation + glia layer: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
