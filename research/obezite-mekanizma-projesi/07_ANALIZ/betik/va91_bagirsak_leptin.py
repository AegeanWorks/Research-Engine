"""VA91 — 2 kemirgen mekanizma calismasinin dogrulanmasi (core abstract):
  19956534: Wistar sican + AMPKalpha2-/- fare, lüminal leptin GLUT2/5'i artiriyor;
    fruktoz mide leptini salgiliyor (plazma degismiyor) -> pozitif geri besleme
  20005540: Wistar sican, 6 ay sukroz diyeti -> adiposit leptin salinimi/storage degisimi

6 yeni kenar, matris v27. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = [
    dict(pmid="19956534", kind="RODENT PRIMARY, core abstract (PLoS One 2009, PMC2780353)",
         claim="Wistar sican + AMPKalpha2-/- fare, izole jejunum; lüminal leptin, GLUT2/5, fruktoz/galaktoz tasimasi; mide suyu ve plazma leptini",
         result="fruktoz mide leptini salgilar (PLAZMA degismez); leptin GLUT5'i yukseltir, karaciger glukoneogenez/lipogenez genlerini artirir -> POZITIF GERI BESLEME",
         missing="INSAN YOK; CNS/HIPOTALAMUS OLCUMU YOK",
         ledger="YOK", edges="mek:fruktoz|ANIMAL_MECHANISM;mek:leptin|ANIMAL_MECHANISM;mek:hipotalamus|MEASUREMENT_ABSENT"),
    dict(pmid="20005540", kind="RAT PRIMARY, core abstract (Metabolism 2010)",
         claim="Wistar sican, 6 ay yuksek-sukroz diyeti; adiposit leptin salinimi/deposu, insulin, lipoliz; balik yagi 6-8. ay",
         result="sukrozda basal/insulin-stimule leptin salinimi azaldi, leptin deposu artti; balik yagi normallestirdi",
         missing="SAF FRUKTOZ DEGIL (sukroz); INSAN YOK; CNS YOK",
         ledger="YOK", edges="mek:leptin|ANIMAL_MECHANISM;mek:fruktoz|MEASUREMENT_ABSENT;mek:hipotalamus|MEASUREMENT_ABSENT"),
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
    with (C / "VA91-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edges"])
        w.writeheader(); w.writerows(VERIFIED)

    with ((C / "VA90-kanonik-v17.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in VERIFIED:
        for spec in r["edges"].split(";"):
            tgt, et = spec.split("|")
            key = ("PMID:" + r["pmid"], tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA91")); added += 1
    with (C / "VA91-kanonik-v18.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA90-matris-v26.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; gut-leptin/GLUT5 loop (PMID 19956534) and "
                                           "sucrose-adipocyte leptin (20005540) — rodent only, VA91")
    with (C / "VA91-matris-v27.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA91-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["candidates_verified",len(VERIFIED)])
        w.writerow(["new_human_triads",0])
        w.writerow(["rodent_mechanism_nodes",2])
        w.writerow(["ledger_missing_added",2])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"verified {len(VERIFIED)} rodent mechanism studies; 0 human triads")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
