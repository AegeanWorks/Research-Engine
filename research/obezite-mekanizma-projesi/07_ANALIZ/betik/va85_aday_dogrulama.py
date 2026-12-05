"""VA85 — SS sayfalarindan gelen 2 adayin dogrulanmasi:
  25449399: SIÇAN, hipotalamik tokluk peptitleri, fruktoz — insan degil, leptin panelde yok
  30364080: TAM METIN, 7 insan, yari-kati ogunde fruktoz+istah+kan biyokimyasi;
            sadece glukoz/laktat/trigliserit — LEPTIN YOK, CNS YOK

6 yeni kenar, matris v21. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = [
    dict(pmid="25449399", kind="RAT PRIMARY (Physiol Behav 2015) — core abstract",
         claim="Sprague-Dawley sicanlar, 24h seyreltik glukoz/sukroz/HFCS/fruktoz erisimi, hipotalamik tokluk peptitleri",
         result="fruktoz: dolasim trigliseridi 2 katina cikti; glukoz: 7 tokluk peptidi yukseldi",
         missing="INSAN DEGIL; olculen panelde leptin yok (CCK/CRH/TRH/TNFa/insulin/GH/RAMP3)",
         ledger="YOK (grep 0)",
         edges="mek:hipotalamus|ANIMAL_MECHANISM;mek:fruktoz|ANIMAL_MECHANISM;mek:leptin|MEASUREMENT_ABSENT"),
    dict(pmid="30364080", kind="HUMAN PRIMARY, TAM METIN (Front Nutr 2018, PMC6191474)",
         claim="7 saglikli erkek, tek-kor randomize crossover, yari-kati ogun + 40g glukoz veya fruktoz, 2h istah VAS + kan",
         result="mide bosalma ve istah farki yok; fruktozda laktat yuksek; kan paneli: glukoz, laktat, trigliserit",
         missing="LEPTIN OLCULMEDI (tam metin Laboratory/Materials bolumu); CNS YOK",
         ledger="YOK (grep 0)",
         edges="mek:fruktoz|PARTIAL_MEASUREMENT;iddia:2263|PARTIAL_MEASUREMENT;mek:leptin|MEASUREMENT_ABSENT"),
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
    with (C / "VA85-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edges"])
        w.writeheader(); w.writerows(VERIFIED)

    with ((C / "VA84-kanonik-v11.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in VERIFIED:
        src = "PMID:" + r["pmid"]
        for spec in r["edges"].split(";"):
            tgt, et = spec.split("|")
            key = (src, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA85")); added += 1
    with (C / "VA85-kanonik-v12.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA84-matris-v20.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; near-misses 26107810 + 30364080 both lack leptin "
                                           "(full text); 25449399 rat hypothalamic — VA85")
    with (C / "VA85-matris-v21.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA85-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["candidates_verified",len(VERIFIED)])
        w.writerow(["fulltext_verified","PMID 30364080 — no leptin, no CNS"])
        w.writerow(["animal_verified","PMID 25449399 — rat hypothalamic peptides"])
        w.writerow(["new_human_triads",0])
        w.writerow(["ledger_missing_added",2])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"verified {len(VERIFIED)} candidates; 0 new triads")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
