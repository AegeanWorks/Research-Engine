"""VA90 — 2 insan fruktoz calismasinin dogrulanmasi (core abstract):
  23746558: 12 erkek, cift-kor crossover, fruktoz/glukoz mix ogun, 7h
    GLUKOZ+INSULIN+LEPTIN+TG + dolayli kalorimetri; leptin FARK YOK; CNS YOK
  27099245: 27 kisi, fruktoz/sukroz/sukraloz muffin, glukoz/insulin/TG;
    LEPTIN YOK, CNS YOK, istah YOK

6 yeni kenar, matris v26. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = [
    dict(pmid="23746558", kind="HUMAN RCT, core abstract (Nutr Res 2013, PMC3680788)",
         claim="12 saglikli erkek, cift-kor crossover, %30 kalori fruktoz veya glukozlu karisik ogun, 7 saat aralikli kan + dolayli kalorimetri",
         result="insulin fruktozda yuksek; PLASMA LEPTIN olculdu ve FARK YOK; yag oksidasyonu degisimi BMI ile negatif korele (r=-0.59)",
         missing="CNS YOK; istah VAS YOK -> ucu degil",
         ledger="YOK", edges="mek:fruktoz|EVIDENCE_LINK;mek:leptin|EVIDENCE_LINK;iddia:2263|PARTIAL_MEASUREMENT"),
    dict(pmid="27099245", kind="HUMAN RCT, core abstract (AJCN 2016)",
         claim="27 kisi, randomize crossover, 52g fruktoz / 65g sukroz / 0.1g sukraloz muffin, 4h kan",
         result="fruktozda glukoz iAUC ve insulin yaniti dusuk; TG fark yok",
         missing="LEPTIN YOK; CNS YOK; istah YOK",
         ledger="YOK", edges="mek:fruktoz|EVIDENCE_LINK;iddia:2263|PARTIAL_MEASUREMENT;mek:leptin|MEASUREMENT_ABSENT"),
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
    with (C / "VA90-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edges"])
        w.writeheader(); w.writerows(VERIFIED)

    with ((C / "VA89-kanonik-v16.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in VERIFIED:
        for spec in r["edges"].split(";"):
            tgt, et = spec.split("|")
            key = ("PMID:" + r["pmid"], tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA90")); added += 1
    with (C / "VA90-kanonik-v17.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA89-matris-v25.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; +PMID 23746558 human fructose+leptin (no CNS, "
                                           "no appetite) — VA90")
    with (C / "VA90-matris-v26.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA90-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["candidates_verified",len(VERIFIED)])
        w.writerow(["new_human_triads",0])
        w.writerow(["ledger_missing_added",2])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"verified {len(VERIFIED)}; 23746558 human fructose+leptin but no CNS")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
