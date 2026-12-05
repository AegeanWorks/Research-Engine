"""VA88 — INSAN BEYNİ FRUKTOZ calismasi (PMID 28239653) alinti mahallesi:
SS 89 eser (ozetli), EPMC 82. Leptin gecen 3 kayit: 40186919 fare (negatif),
37907746 fare (ledger'da var), 37846155 hipotez derlemesi. Insan ucu YOK.

2 yeni dugum, 3 kenar, matris v24. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

SCREEN = [
    dict(scope="SS citations of DOI:10.1172/jci.insight.90508", records="89 (abstracts)",
         result="leptin mentions=3, all mouse/hypothesis", verdict="NO_HUMAN_TRIAD"),
    dict(scope="EPMC citations of PMID 28239653", records="82", result="not individually inspected",
         verdict="PARTIAL"),
    dict(scope="independent evidence stream", records="brain-endogenous-fructose",
         result="second systematic null (first was leptin-study neighborhood VA87)", verdict="CONFIRMED"),
]
NEW = [
    dict(pmid="40186919", kind="MOUSE PRIMARY, core abstract (BBRC 2025)",
         claim="LepR-Cre;Khk(fl/fl) fare: KHK knockdown i LepR-nöronlarinda; 2-sise fruktoz tercihi + enerji metabolizmasi",
         result="NEGATIF: kilo, glukoz, fruktoz tercihi, enerji harcamasi degismedi -> KHK LepR-nöronlarinda gerekli DEGIL",
         missing="insan yok; leptin konsantrasyonu olculmedi (reseptr-genetik model)",
         ledger="YOK", edge="ANIMAL_MECHANISM", targets="mek:leptin;mek:fruktoz"),
    dict(pmid="37846155", kind="HYPOTHESIS REVIEW (2023)",
         claim="Fructose survival hypothesis unifying obesity hypotheses",
         result="derleme/hipotez", missing="birincil olcum yok",
         ledger="YOK", edge="REVIEW_LINK", targets="mek:fruktoz"),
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
    with (C / "VA88-beyin-komsu.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["scope","records","result","verdict"])
        w.writeheader(); w.writerows(SCREEN)
        for r in NEW:
            w.writerow(dict(scope="NEW:" + r["pmid"], records=r["kind"], result=r["result"], verdict=r["edge"]))
    with (C / "VA88-yeni-dugumler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edge","targets"])
        w.writeheader(); w.writerows(NEW)

    with ((C / "VA87-kanonik-v14.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in NEW:
        for tgt in r["targets"].split(";"):
            key = ("PMID:" + r["pmid"], tgt, r["edge"])
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA88")); added += 1
    with (C / "VA88-kanonik-v15.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA87-matris-v23.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; two independent citation neighborhoods screened "
                                           "(leptin + brain-fructose), 0 human triad — VA87/88")
    with (C / "VA88-matris-v24.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA88-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["brain_study_citations_ss",89])
        w.writerow(["brain_study_citations_epmc",82])
        w.writerow(["leptin_mentions",3])
        w.writerow(["new_human_triads",0])
        w.writerow(["negative_animal_mechanism","PMID 40186919 LepR-KHK knockout null"])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("brain-fructose neighborhood: 89 works, 3 leptin mentions, 0 human triad")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
