"""VA139 — 2. DUSUK-DERECE TURU: CB1(3) ve fNIRS(2) hedeflendi.
  40141063: HFHFD (yuksek-yag YUKSEK-FRUKTOZ) sican beyninde
            yem alimi, endokannabinoid sistem ve insulin yolu bozuluyor;
            CB1 antagonisti + GLP-1 tedavi -> dogrudan fruktoz+CB1+beyin
  42545988: INSAN fNIRS, yemek tercihi ve frontopolar aktivite
  41096816: ECS/obezite review (CB1, CB2, asiri yeme)
  36926037: maternal HF diet, süt endokannabinoidleri, yem tercihi (sican)
  37447336: insan fonksiyonel nörogörüntüleme, yeme davranışı review

  12 yeni kenar, 5 yeni dugum, matris v75. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "40141063": [("mek:CB1", "ANIMAL_MECHANISM"), ("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "42545988": [("mek:fNIRS", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "41096816": [("mek:CB1", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK")],
    "36926037": [("mek:CB1", "ANIMAL_MECHANISM"), ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "37447336": [("mek:fMRI_food_cue", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:CB1", "mek:fruktoz", "EVIDENCE_LINK",
     "40141063: high-fat high-fructose diet disrupts brain endocannabinoid system"),
    ("mek:fNIRS", "mek:istah_davranis", "EVIDENCE_LINK",
     "42545988: human fNIRS food-preference/appetite response"),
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
    with ((C / "VA138-kanonik-v63.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA139-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["40141063", "RAT", "HFHFD disrupts brain food-intake, endocannabinoid and insulin pathways; CB1 antagonist+GLP-1 therapy"])
        w.writerow(["42545988", "HUMAN", "fNIRS medial/frontopolar prefrontal responses track food preference during eating"])
        w.writerow(["41096816", "REVIEW", "ECS overactivation in excessive food intake, obesity; CB1/CB2"])
        w.writerow(["36926037", "RAT", "maternal HF diet alters milk endocannabinoids, cannabinoid/dopamine signalling and food preference in offspring"])
        w.writerow(["37447336", "HUMAN REVIEW", "functional neuroimaging of eating behaviour, gut-brain"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA139")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA139")); added += 1
    with (C / "VA139-kanonik-v64.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA139-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA138-matris-v74.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; CB1 linked to high-fructose brain dysfunction (40141063, rat); "
                "human fNIRS food preference added — VA139")
    with (C / "VA139-matris-v75.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA139-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["targets", "mek:CB1(3);mek:fNIRS(2)"])
        w.writerow(["cb1_degree_after", len(adj.get("mek:CB1", set()))])
        w.writerow(["fnirs_degree_after", len(adj.get("mek:fNIRS", set()))])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_records", "42545988 (fNIRS); 37447336 (review)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CB1 degree -> {len(adj.get('mek:CB1',set()))}, fNIRS -> {len(adj.get('mek:fNIRS',set()))}")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
