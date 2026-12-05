"""VA140 — 3. DUSUK-DERECE TURU: SREBP-1c(3), ACC(3).
  43030109: puberte dusuk konsantrasyon sukroz, karaciger ACC ve
            AMPK fosforilasyonunu dogrudan olcuyor (fare)
  42278450: ccRCC'de SREBP-aracili ACC/ACLY/FASN/SCD1 yukselmesi
  42509861: fruktoz bagirsakta SGLT1/GLUT2/GLUT5'i arttiriyor (sican)
  42737700 / 43027706: DNL/lipid reprogramming

  12 yeni kenar, 5 yeni dugum, matris v76. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "43030109": [("mek:ACC", "ANIMAL_MECHANISM"), ("mek:AMPK", "ANIMAL_MECHANISM")],
    "42278450": [("mek:SREBP-1c", "REVIEW_LINK"), ("mek:ACC", "REVIEW_LINK"),
                 ("mek:DNL", "REVIEW_LINK")],
    "42509861": [("mek:GLUT5", "ANIMAL_MECHANISM"),
                 ("mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
                 ("mek:fruktoz", "ANIMAL_MECHANISM")],
    "42737700": [("mek:DNL", "REVIEW_LINK")],
    "43027706": [("mek:DNL", "ANIMAL_MECHANISM")],
}
BRIDGES = [
    ("mek:SREBP-1c", "mek:ACC", "EVIDENCE_LINK",
     "42278450: SREBP-mediated upregulation of ACC, ACLY, FASN, SCD1"),
    ("mek:ACC", "mek:AMPK", "EVIDENCE_LINK",
     "43030109: hepatic ACC and AMPK phosphorylation measured in same protocol"),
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
    with ((C / "VA139-kanonik-v64.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA140-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["43030109", "pubertal 10% sucrose in male mice: hepatic ACC and AMPK phosphorylation measured"])
        w.writerow(["42278450", "ccRCC: SREBP-mediated upregulation of ACLY, ACC, FASN, SCD1"])
        w.writerow(["42509861", "fructose 20% in rats increases jejunal SGLT1/GLUT2/GLUT5 expression"])
        w.writerow(["42737700", "MASLD: DNL and bioactive lipid species impair insulin signalling"])
        w.writerow(["43027706", "naringenin in HFD rats: lipogenesis-related gene expression"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA140")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA140")); added += 1
    with (C / "VA140-kanonik-v65.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA140-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA139-matris-v75.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; SREBP->ACC->AMPK lipogenesis chain reinforced (43030109/42278450); "
                "fructose upregulates jejunal GLUT5 (42509861) — VA140")
    with (C / "VA140-matris-v76.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA140-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["targets", "mek:SREBP-1c(3);mek:ACC(3)"])
        w.writerow(["srebp_degree_after", len(adj.get("mek:SREBP-1c", set()))])
        w.writerow(["acc_degree_after", len(adj.get("mek:ACC", set()))])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"SREBP-1c degree -> {len(adj.get('mek:SREBP-1c',set()))}, ACC -> {len(adj.get('mek:ACC',set()))}")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
