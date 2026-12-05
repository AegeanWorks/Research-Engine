"""VA93 — PMID 23746558 (PMC3680788) TAM METIN dogrulandi:
  12 insan, cift-kor crossover, 7h, serum leptin RIA (Millipore, 0.5 ng/mL),
  fasting 2.9+-0.3 ng/mL, fruktoz/glukoz postprandiyal leptin FARK YOK.
  Yazarlar null sonucu Teff 2004 ile karsilastirip 7h vs 12h, tek ogun vs
  coklu ogun, cinsiyet ve karisik ogun ile acikliyor -> zaman penceresi nuansi.

3 FULLTEXT_VERIFIED kenar, matris v29. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="design", detail="12 healthy men, double-blind crossover, 30% kcal fructose vs glucose mixed meal, 7 h, blood at 0/1/4/7 h", verdict="CONFIRMED"),
    dict(item="leptin assay", detail="serum leptin by RIA (Millipore), sensitivity 0.5 ng/mL, fasting 2.9+-0.3 ng/mL", verdict="CONFIRMED"),
    dict(item="leptin result", detail="postprandial leptin NOT different between fructose and glucose meals", verdict="NULL_MEASURED"),
    dict(item="authors' explanation", detail="contrast with Teff 2004: 7h vs 12h, single vs multiple meals, sex, mixed meal — longer sampling might reveal divergence", verdict="TIME_WINDOW_NUANCE"),
    dict(item="other results", detail="insulin lower at 1h after fructose; fat oxidation change correlated with BMI r=-0.59 (p=0.04)", verdict="CONFIRMED"),
    dict(item="CNS", detail="no brain/CNS/appetite measurement", verdict="ABSENT"),
]
EDGES = [
    ("PMID:23746558", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:23746558", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:23746558", "iddia:2263", "FULLTEXT_VERIFIED"),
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
    with (C / "VA93-tammetin.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["item","detail","verdict"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA92-kanonik-v19.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA93")); added += 1
    with (C / "VA93-kanonik-v20.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA92-matris-v28.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; PMID 23746558 full text: human leptin RIA null at "
                                           "7h, authors cite sampling-window differences — VA93")
    with (C / "VA93-matris-v29.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA93-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 23746558 (PMC3680788)"])
        w.writerow(["leptin_assay","serum RIA, sensitivity 0.5 ng/mL, fasting 2.9 ng/mL"])
        w.writerow(["nuance","null at 7h; authors cite 12h/multi-meal protocols for divergent results"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("PMID 23746558 full text verified; human leptin null at 7h (sampling-window nuance)")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
