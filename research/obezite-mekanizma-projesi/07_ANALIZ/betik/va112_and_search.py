"""VA112 — OPENALEX AND-ARAMA: baslik+ozette 'fructose' AND 'leptin' AND
'hypothalamus' gecen 38 eser (browser uzerinden, 429 yok).

  - 38 eserin 23'u PMID'li; 2'si zaten grafikte.
  - 13'u Europe PMC core abstract ile dogrulandi (11'i dolu ozetli).
  - Dogrulanan 11 calismadan 3 YENI mekanizma dugumu turetiliyor:
      mek:CB1               (24928368: fruktoz -> beyin CB1, hipotalamus)
      mek:heksosamin_yolu   (25446204/25568075: HBP/O-GlcNAc, leptin direnci)
      mek:STAT3             (25568075: leptin-bagimli STAT3 fosforilasyonu)
  - 38 eserin HICBIRI insan fMRI/CBF + uzun leptin + istah protokolu DEGIL
    (baslik düzeyi tarama) -> VA110 boslugu AND-aramasinda da dogrulandi.

34 yeni kenar, 14 yeni dugum, matris v48. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "24565674": [("mek:fruktoz", "ANIMAL_MECHANISM"), ("mek:leptin", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "35877942": [("mek:AMPK", "ANIMAL_MECHANISM"), ("mek:POMC-AgRP", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM"), ("mek:leptin", "ANIMAL_MECHANISM")],
    "25446204": [("mek:leptin", "ANIMAL_MECHANISM"), ("mek:hipotalamus", "ANIMAL_MECHANISM"),
                 ("mek:heksosamin_yolu", "ANIMAL_MECHANISM"), ("mek:STAT3", "ANIMAL_MECHANISM")],
    "25568075": [("mek:leptin", "ANIMAL_MECHANISM"), ("mek:heksosamin_yolu", "ANIMAL_MECHANISM"),
                 ("mek:STAT3", "ANIMAL_MECHANISM")],
    "24928195": [("mek:leptin", "ANIMAL_MECHANISM")],
    "30260587": [("mek:fruktoz", "ANIMAL_MECHANISM"), ("mek:leptin", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "32580132": [("mek:leptin", "ANIMAL_MECHANISM"), ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "24928368": [("mek:fruktoz", "ANIMAL_MECHANISM"), ("mek:CB1", "ANIMAL_MECHANISM")],
    "20660072": [("mek:fruktoz", "ANIMAL_MECHANISM"), ("mek:leptin", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "12634283": [("mek:hipotalamus", "ANIMAL_MECHANISM"), ("mek:fruktoz", "ANIMAL_MECHANISM")],
    "36096244": [("mek:AMPK", "REVIEW_LINK"), ("mek:POMC-AgRP", "REVIEW_LINK")],
}

BRIDGES = [
    ("mek:heksosamin_yolu", "mek:fruktoz", "EVIDENCE_LINK",
     "25446204/25568075: glucose AND fructose availability stimulate HBP"),
    ("mek:heksosamin_yolu", "mek:STAT3", "EVIDENCE_LINK",
     "25568075: chronic HBP activation interferes with leptin-dependent STAT3 phosphorylation"),
    ("mek:STAT3", "mek:leptin", "EVIDENCE_LINK",
     "25568075: STAT3 is the leptin signalling readout"),
    ("mek:CB1", "mek:hipotalamus", "EVIDENCE_LINK",
     "24928368: CB1 functionality measured in dorsomedial/ventromedial hypothalamus"),
    ("mek:CB1", "mek:fruktoz", "EVIDENCE_LINK",
     "24928368: fructose solution changes brain CB1 receptor functionality"),
]

BRAIN_WORDS = ("fmri", "mri", "cbf", "asl", "human", "insan", "pet ")
IMAGING_WORDS = ("fmri", "mri", "cbf", "asl", "pet ")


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
    raw = json.loads((C / "VA112-openalex-triple-and-raw.json").read_text(encoding="utf-8"))
    works = raw["works"]
    by_pmid = {w["pmid"]: w for w in works if w["pmid"]}

    with ((C / "VA111-kanonik-v36.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])
    have_pmids = {n[5:] for n in have if n.startswith("PMID:")}

    brain_titles = [w for w in works if any(b in (w["title"] or "").lower() for b in BRAIN_WORDS)]
    already = [p for p in VERIFIED if p in have_pmids]

    with (C / "VA112-and-search.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["oa_id", "pmid", "pmcid", "title", "year", "cites",
                    "in_graph", "epmc_core_verified", "human_brain_title"])
        for x in sorted(works, key=lambda z: -z["cites"]):
            w.writerow([x["oa"], x["pmid"], x["pmcid"], x["title"], x["year"], x["cites"],
                        int(x["pmid"] in have_pmids), int(x["pmid"] in VERIFIED),
                        int(any(b in (x["title"] or "").lower() for b in BRAIN_WORDS))])

    with (C / "VA112-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pmid", "title", "edge_count", "edges"])
        for pmid, links in VERIFIED.items():
            x = by_pmid[pmid]
            w.writerow([pmid, x["title"], len(links),
                        ";".join(f"{t}:{et}" for t, et in links)])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        src = "PMID:" + pmid
        for tgt, et in links:
            if (src, tgt, et) not in existing:
                canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA112")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA112")); added += 1
    with (C / "VA112-kanonik-v37.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA112-yeni-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target", "edge_type", "evidence"])
        for r in BRIDGES: w.writerow(r)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA111-matris-v47.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; OpenAlex AND-search (fructose+leptin+hypothalamus): 38 works, "
                "0 human brain-protocol title, 11 verified rodent links + CB1/HBP/STAT3 nodes — VA112")
    with (C / "VA112-matris-v48.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    new_nodes = [f"PMID:{p}" for p in VERIFIED] + [b[0] for b in BRIDGES if b[0].startswith("mek:")]
    with (C / "VA112-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["and_search_hits", len(works)])
        w.writerow(["with_pmid", sum(1 for x in works if x["pmid"])])
        w.writerow(["already_in_graph", len(already)])
        w.writerow(["epmc_core_verified", len(VERIFIED)])
        w.writerow(["human_or_brain_title_hits", len(brain_titles)])
        w.writerow(["imaging_title_hits", sum(1 for x in works
                    if any(b in (x["title"] or "").lower() for b in IMAGING_WORDS))])
        w.writerow(["new_mechanism_nodes", "mek:CB1;mek:heksosamin_yolu;mek:STAT3"])
        w.writerow(["new_nodes", len([n for n in new_nodes if n not in have])])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1):
            w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AND-search {len(works)} hits; {len(brain_titles)} human-brain titles; "
          f"{len(VERIFIED)} EPMC-core verified")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
