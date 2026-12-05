"""VA94 — 2 derlemenin dogrulanmasi:
  33374894 TAM METIN (PMC7821920, Nutrients 2021): fruktoz-beyin (kemirgen)
    sentezi. Kilit: 6 ay fruktoz -> HIPOTALAMIK LEPTIN DIRENCI, dolasimda
    leptin degismiyor (BBB tasima bozuklugu, TG); 9 hafta -> NPY mRNA up.
  32524664 core abstract (J Neurosci Res 2020): fruktoz -> hipotalamik
    tokluk/obezite derlemesi, insan+klinik calismalari derliyor.

5 yeni kenar, matris v30. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(pmid="33374894", level="TAM METIN (PMC7821920)", kind="REVIEWS RODENTS",
         claim="fruktozun beyin fonksiyonuna etkisi: yem alimi, noroenflamasyon, mitokondri, oksidatif stres, insulin, bilis",
         result="6 ay: hipotalamik LEPTIN DIRENCI, dolasimda leptin degismiyor (BBB tasimasi bozuk, TG); 9 hafta: NPY mRNA up + hipotalamik leptin direnci; merkezi fruktoz ATP↓->AMPK->yem",
         missing="insan birincil yok; K12e aktarim yok", ledger="YOK"),
    dict(pmid="32524664", level="core abstract", kind="REVIEW (J Neurosci Res 2020)",
         claim="fruktoz -> hipotalamik tokluk mekanizmalari ve obezite; insan klinik + hayvan calismalari",
         result="derleme; hipotalamus/fruktoz/leptin iliskisi", missing="birincil olcum yok",
         ledger="YOK"),
]
EDGES = [
    ("PMID:33374894", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:33374894", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:33374894", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:32524664", "mek:hipotalamus", "REVIEW_LINK"),
    ("PMID:32524664", "mek:fruktoz", "REVIEW_LINK"),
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
    with (C / "VA94-beyin-derleme.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","level","kind","claim","result","missing","ledger"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA93-kanonik-v20.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA94")); added += 1
    with (C / "VA94-kanonik-v21.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA93-matris-v29.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; rodent reviews (33374894 full text): hypothalamic "
                                           "leptin resistance with unchanged circulating leptin — VA94")
    with (C / "VA94-matris-v30.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA94-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 33374894 (PMC7821920)"])
        w.writerow(["key_mechanism","hypothalamic leptin resistance WITHOUT changed plasma leptin (BBB/TG)"])
        w.writerow(["new_human_triads",0])
        w.writerow(["ledger_missing_added",2])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("rodent brain review full text: hypothalamic leptin resistance despite unchanged plasma leptin")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
