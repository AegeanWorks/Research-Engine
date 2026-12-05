"""VA82 — PMID 15181085 (insan fruktoz->leptin) alinti mahallesi tarandi:
Europe PMC /citations 452 eser, Semantic Scholar DOI 100+ eser. Komsuluktaki
PMID 33352724 tam metni dogrulandi: 2 hafta insan fruktoz mudahalesi + 24h
leptin AUC + ad libitum yem + kilo — CNS YOK, ucu degil; LEDGER'DA YOK.

6 yeni kenar, matris v18. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEIGHBORHOOD = [
    dict(pmid="33352724", kind="HUMAN PRIMARY (Nutrients 2020, PMC7765993)",
         claim="131 genc yetiskin, 2 hafta, 25% Ereq fruktoz/glukoz/HFCS/sukroz/aspartam SB; 24h leptin AUC (RIA) + ad libitum buffet + kilo",
         result="fruktoz: leptin AUC -13.6 ng/mL*24h (p=0.0006); adi libitum enerji +9%; ama d_leptin ~ d_yem (r2=0.010,p=0.25) ve ~ d_kilo",
         missing="CNS OLCUMU YOK -> ucu degil", ledger="YOK (grep 0)",
         edge="EVIDENCE_LINK", targets="mek:fruktoz;mek:leptin;iddia:2263"),
    dict(pmid="33508421", kind="REVIEW (BBA Mol Basis Dis 2021)",
         claim="Dietary fructose as a model to explore influence of peripheral metabolism on brain function and plasticity",
         result="derleme; birincil olcum yok", missing="leptin birincil yok", ledger="?",
         edge="REVIEW_LINK", targets="mek:fruktoz"),
    dict(pmid="32524664", kind="REVIEW (J Neurosci Res 2020)",
         claim="Can fructose influence the development of obesity mediated through hypothalamic alterations?",
         result="derleme; hipotalamus+fruktoz iliskisi", missing="insan birincil/lipid yok", ledger="?",
         edge="REVIEW_LINK", targets="mek:hipotalamus"),
    dict(pmid="40526287", kind="MOUSE PRIMARY (Metab Brain Dis 2025)",
         claim="uzun sureli yuksek fruktoz, farelerde nuropsikiyatrik bozuklukların molekuler mekanizmaları",
         result="fare; tur yanlis", missing="insan, leptin", ledger="?",
         edge="ANIMAL_MECHANISM", targets="mek:hipotalamus"),
    dict(pmid="36678346", kind="RAT PRIMARY (Nutrients 2023)",
         claim="adolesan sıçan hipotalamusunda fruktoz diyeti proteomik",
         result="ledger'da iddia 2247 notunda zaten anılıyor", missing="insan", ledger="VAR (2247 notu)",
         edge="", targets=""),
]
SEARCH_META = [
    ("Europe PMC /MED/15181085/citations", "hitCount=452 (ilk 100 okundu)"),
    ("Semantic Scholar /paper/DOI:10.1210/jc.2003-031855/citations", "100+ kayıt, başlık düzeyi"),
    ("tam metin dogrulama", "PMID 33352724 (PMC7765993, reader proxy)"),
    ("yeni insan uculusu", "0 — 33352724'te CNS yok"),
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
    with (C / "VA82-leptin-komsu.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edge","targets"])
        w.writeheader(); w.writerows(NEIGHBORHOOD)
        for k, v in SEARCH_META:
            w.writerow(dict(pmid="META", kind=k, claim=v, result="", missing="", ledger="", edge="", targets=""))

    with ((C / "VA81-kanonik-v8.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in NEIGHBORHOOD:
        if not r["edge"]: continue
        src = "PMID:" + r["pmid"]
        for tgt in r["targets"].split(";"):
            key = (src, tgt, r["edge"])
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA82")); added += 1
    # alinti mahallesi baglantisi: 33352724, 15181085'e atif yapiyor
    link = ("PMID:33352724", "PMID:15181085", "CITATION_LINK")
    if link not in existing:
        canon.append(dict(source=link[0], target=link[1], edge_type=link[2], origin="VA82")); added += 1
    with (C / "VA82-kanonik-v9.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA81-matris-v17.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; +PMID 33352724 (human fructose+leptin+intake, "
                                           "NO CNS, ledger missing) — VA82")
    with (C / "VA82-matris-v18.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA82-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["leptin_study_citations_epmc",452])
        w.writerow(["leptin_study_citations_ss","100+"])
        w.writerow(["new_ledger_missing_study","PMID 33352724 (human fructose+leptin+ad libitum intake)"])
        w.writerow(["new_triad",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"leptin neighborhood: EPMC 452 / SS 100+; new ledger-missing PMID 33352724")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
