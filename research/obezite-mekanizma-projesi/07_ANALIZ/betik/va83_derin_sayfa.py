"""VA83 — 15181085 alinti mahallesinin derin sayfalari. Europe PMC /citations
sayfalama siniri: offSet parametresi yok sayiliyor; 'page' calisiyor ama
offSet<=49 ile capli — kalan ~350 kayit NON_ANSWER (yokluk degil).

Derin dilimden (page=50, offSet=49) 4. ledger-eksik insan fruktoz+leptin
calismasi PMID 23512943 cikti ve core abstract ile dogrulandi.
6 yeni kenar, matris v19. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

PAGINATION = [
    dict(param="offSet=100 (capital S)", result="request offSet:0 — ignored", verdict="API_QUIRK"),
    dict(param="page=101, pageSize=100", result="offSet=100 echoed, 0 records", verdict="CAP"),
    dict(param="page=51 / pageSize=10", result="offSet=50, 0 records", verdict="CAP"),
    dict(param="page=50, pageSize=5", result="offSet=49, 5 OLDER records returned", verdict="DEEP_SLICE_OK"),
    dict(param="remaining ~350 works", result="not reachable", verdict="NON_ANSWER"),
]
FOUND = [
    dict(pmid="23512943", kind="HUMAN PRIMARY (Obesity 2013, PMC3732502)",
         claim="32 overweight/obese adult, 8 hafta ad libitum + 2 hafta standardize diet, %25 Ereq glukoz- veya fruktoz-sekerli icecek",
         result="24h leptin profili glukozda ARTTI, fruktozda AZALDI; 24h insulin ile korele; MeSH Leptin/blood, Humans",
         missing="CNS YOK -> ucu degil", ledger="YOK (grep 0)",
         edge="EVIDENCE_LINK", targets="mek:fruktoz;mek:leptin;iddia:2263", citation=True),
    dict(pmid="23896654", kind="REVIEW (Nutrients 2013)",
         claim="omega-3 eksikligi + yuksek fruktoz alimi: metabolik sendrom, beyin metabolik anomali, NAFLD",
         result="derleme; fruktoz-beyin baglantisi", missing="birincil olcum yok", ledger="?",
         edge="REVIEW_LINK", targets="mek:fruktoz", citation=False),
    dict(pmid="23732284", kind="REVIEW (Nat Rev Endocrinol 2013)",
         claim="early development high fructose obesogenic effect (hypothalamic programming)",
         result="derleme; hipotalamik programlama", missing="insan birincil yok", ledger="?",
         edge="REVIEW_LINK", targets="mek:hipotalamus", citation=False),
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
    with (C / "VA83-sayfalama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["param","result","verdict"])
        w.writeheader(); w.writerows(PAGINATION)
    with (C / "VA83-derin-bulgular.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edge","targets","citation"])
        w.writeheader(); w.writerows(FOUND)

    with ((C / "VA82-kanonik-v9.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in FOUND:
        src = "PMID:" + r["pmid"]
        for tgt in r["targets"].split(";"):
            key = (src, tgt, r["edge"])
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA83")); added += 1
        if r["citation"]:
            key = (src, "PMID:15181085", "CITATION_LINK")
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA83")); added += 1
    with (C / "VA83-kanonik-v10.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA82-matris-v18.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; 4 human fructose-leptin studies now known: "
                                           "25941364, 15181085, 33352724, 23512943 — VA83")
    with (C / "VA83-matris-v19.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA83-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["pagination_cap","offSet<=49; ~350 works NON_ANSWER"])
        w.writerow(["new_ledger_missing_study","PMID 23512943 (human fructose->leptin, 2013)"])
        w.writerow(["human_fructose_leptin_studies",4])
        w.writerow(["new_triad",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"pagination capped; deep slice found PMID 23512943; 4 human fructose-leptin studies total")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
