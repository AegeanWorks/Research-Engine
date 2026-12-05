"""VA100 — ILK UCLU KANIT (PMID 25941364) artik grafin bir dugumu:
  tam metin (PMC4443321) ile dogrulandi:
    24 saglikli gonnullu, cift-kor random crossover, 75g fruktoz/glukoz
    ayni protokolde: fMRI yem-ipucu + istah VAS + yem-karar WTP + PLASMA
    LEPTIN (Luminex, 0/30/60 dk, AUC) + insulin/PYY/GLP1/ghrelin/glukoz/laktat
    Sonuc: leptin AUC FARK YOK; gorsel korteks + sol OFC fruktozda yuksek;
    istah ve WTP fruktozda yuksek.
    NUANS: hipotalamik ROI'de anlamli yem-vs-nonyem reaktivitesi YOK.

5 yeni kenar (1 yeni dugum: mek:fMRI_food_cue), matris v36.
Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="design", detail="24 healthy volunteers, 75g fructose vs glucose, double-blind random-order crossover, fMRI x2", verdict="CONFIRMED"),
    dict(item="leptin arm", detail="plasma leptin by Luminex multiplex at 0/30/60 min; AUC NOT different (null)", verdict="MEASURED_NULL"),
    dict(item="other hormones", detail="glucose, fructose, lactate, insulin, GLP-1, PYY, ghrelin also measured in same protocol", verdict="CONFIRMED"),
    dict(item="brain", detail="whole-brain: visual cortex greater food-cue response under fructose; ROI: left OFC (p=0.008), marginal ventral striatum", verdict="CONFIRMED"),
    dict(item="appetite/decision", detail="greater hunger+desire under fructose (p=0.024); greater willingness to pay immediate food over delayed money (p=0.015)", verdict="CONFIRMED"),
    dict(item="hypothalamic ROI", detail="no significant hypothalamic food vs nonfood cue reactivity in this study; small region/signal loss noted", verdict="NULL_HYPOTHALAMIC"),
    dict(item="triad status", detail="all components in ONE protocol, but brain signal was cortical not hypothalamic — triad cell remains FILLED with this nuance", verdict="FILLED_WITH_NUANCE"),
]
EDGES = [
    ("PMID:25941364", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:25941364", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:25941364", "mek:fMRI_food_cue", "FULLTEXT_VERIFIED"),
    ("PMID:25941364", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:25941364", "iddia:2091", "EVIDENCE_LINK"),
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
    with (C / "VA100-ucu-dugum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["item","detail","verdict"])
        for r in FINDINGS: w.writerow([r["item"], r["detail"], r["verdict"]])

    with (C / "VA99-kanonik-v26.csv").open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA100")); added += 1
    with (C / "VA100-kanonik-v27.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with (C / "VA99-matris-v35.csv").open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; PMID 25941364 is now a fulltext-verified node "
                                           "(cortical fMRI, not hypothalamic) — VA100")
    with (C / "VA100-matris-v36.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA100-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["milestone","VA100 — sole triad study is now a fulltext node"])
        w.writerow(["fulltext_verified","PMID 25941364 (PMC4443321)"])
        w.writerow(["nuance","brain signal cortical (visual/OFC), hypothalamic ROI null"])
        w.writerow(["new_mechanism_node","mek:fMRI_food_cue"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("VA100: triad study is now a fulltext-verified node (cortical fMRI nuance)")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
