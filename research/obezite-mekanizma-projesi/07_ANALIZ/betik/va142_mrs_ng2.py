"""VA142 — 5. DUSUK-DERECE TURU: MRS_BRAIN_FRUCTOZ(4), NG2_glia(4).
  41185142: INSAN 7T deuterium MRI, 15 gonullu, glucose-d2 vs d7
  40820229: sıçan beyin dilimlerinde DMRS, deuterated lactate
  41762352: DMI review (beyin disi organlar)
  41893947: INSAN MRS, mPFC GABA/BMI >26
  40603647: hipotalamik noron-glia cross-talk, oligodendrocyte
            lineage cells (NG2), tanycit, astrosit, mikroglia

  10 yeni kenar, 5 yeni dugum, matris v78. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "41185142": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
                 ("mek:PET_beyin_metabolizma", "EVIDENCE_LINK")],
    "40820229": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK")],
    "41762352": [("mek:PET_beyin_metabolizma", "REVIEW_LINK"),
                 ("mek:MRS_BRAIN_FRUCTOZ", "REVIEW_LINK")],
    "41893947": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK")],
    "40603647": [("mek:NG2_glia", "REVIEW_LINK"), ("mek:tanycit", "REVIEW_LINK"),
                 ("mek:hipotalamus", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:MRS_BRAIN_FRUCTOZ", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK",
     "both non-invasive brain metabolic imaging methods (DMI/MRS and PET)"),
    ("mek:NG2_glia", "mek:hipotalamus", "EVIDENCE_LINK",
     "40603647: oligodendrocyte lineage cells among hypothalamic glia"),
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
    with ((C / "VA141-kanonik-v66.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA142-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["41185142", "HUMAN (15)", "7T deuterium MRI of cerebral glucose metabolism, glucose-d2 vs glucose-d7"])
        w.writerow(["40820229", "RAT", "deuterium metabolic MRS in perfused rat brain slices; deuterated lactate"])
        w.writerow(["41762352", "REVIEW", "deuterium metabolic imaging beyond brain: liver, tumours, pancreas, kidney, heart"])
        w.writerow(["41893947", "HUMAN", "MRS mPFC GABA/glutamate; memory association disrupted at BMI > 26"])
        w.writerow(["40603647", "REVIEW", "hypothalamic neuronal-glial crosstalk: tanycytes, astrocytes, microglia, oligodendrocyte lineage"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA142")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA142")); added += 1
    with (C / "VA142-kanonik-v67.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA142-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA141-matris-v77.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; human 7T DMI and MRS-BMI records strengthen brain-metabolism "
                "methodology; hypothalamic glia review includes NG2 lineage — VA142")
    with (C / "VA142-matris-v78.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA142-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["targets", "mek:MRS_BRAIN_FRUCTOZ(4);mek:NG2_glia(4)"])
        w.writerow(["mrs_degree_after", len(adj.get("mek:MRS_BRAIN_FRUCTOZ", set()))])
        w.writerow(["ng2_degree_after", len(adj.get("mek:NG2_glia", set()))])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_records", "41185142 (7T DMI, n=15); 41893947 (MRS)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS -> {len(adj.get('mek:MRS_BRAIN_FRUCTOZ',set()))}, NG2 -> {len(adj.get('mek:NG2_glia',set()))}")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
