"""VA136 — POLIYOL -> ENDOJEN FRUKTOZ -> KHK -> DAVRANIS (fare).
  41214144: ethanol activates aldose reductase/polyol pathway ->
            endogenous fructose -> KHK-A/C; KHK knockout mice show
            REDUCED ethanol preference/reinforcement. Nedensel kanit.
  41863390: deuterium metabolic imaging (DMI) of glucose in brain tumors
  40549205 / 39062559: fructose reviews, neuroinflammation/immune
  42694455: dogrulandi AMA karsilik dugum yok -> ZORLA BAGLANMADI

  11 yeni kenar, 4 yeni dugum, matris v72. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "41214144": [("mek:KHK", "ANIMAL_MECHANISM"),
                 ("mek:poliyol_yolu", "ANIMAL_MECHANISM"),
                 ("mek:endojen_fruktoz_yolu", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "41863390": [("mek:PET_beyin_metabolizma", "EVIDENCE_LINK")],
    "40549205": [("mek:fruktoz", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
    "39062559": [("mek:fruktoz", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
}
UNMAPPED = {"42694455": "maternal circadian disruption review — no matching node in map"}
BRIDGES = [
    ("mek:poliyol_yolu", "mek:istah_davranis", "EVIDENCE_LINK",
     "41214144: KHK knockout causally reduces preference/reinforcement behaviour"),
    ("mek:KHK", "mek:istah_davranis", "EVIDENCE_LINK",
     "41214144: KHK-A/C mediates alcohol intake reinforcement"),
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
    with ((C / "VA135-kanonik-v60.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA136-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "connected", "finding_or_reason"])
        w.writerow(["41214144", 1, "polyol->endogenous fructose->KHK; KHK KO mice reduced ethanol preference (causal, mouse)"])
        w.writerow(["41863390", 1, "deuterium metabolic imaging of brain glucose metabolism"])
        w.writerow(["40549205", 1, "fructose review: hyperuricemia, inflammation, neuroinflammation"])
        w.writerow(["39062559", 1, "fructose/NAFLD review: inflammation and immune recruitment"])
        w.writerow(["42694455", 0, UNMAPPED["42694455"]])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA136")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA136")); added += 1
    with (C / "VA136-kanonik-v61.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA136-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA135-matris-v71.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; polyol->endogenous fructose->KHK causally drives intake behaviour "
                "(41214144 mouse KO); 1 verified record left unmapped — VA136")
    with (C / "VA136-matris-v72.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA136-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["verified_records", len(VERIFIED) + len(UNMAPPED)])
        w.writerow(["connected", len(VERIFIED)])
        w.writerow(["verified_unmapped", ";".join(UNMAPPED)])
        w.writerow(["new_bridge", "polyol -> KHK -> intake behaviour (causal, mouse)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"polyol->behaviour: {len(VERIFIED)} connected, 1 unmapped, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
