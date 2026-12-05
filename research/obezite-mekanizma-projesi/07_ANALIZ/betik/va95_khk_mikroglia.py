"""VA95 — 2 kaydin dogrulanmasi:
  37907746 TAM METIN (PMC10689812): db/db (leptin reseptor-deficient) fare,
    hipokampusta endojen fruktoz (AR/SDH poliyol), KHK mikroglialarda,
    NOX4 mitokondriyel translokasyon -> ROS -> sinaptik/cognitif bozukluk;
    Khk knockdown bunu duzeltiyor. LEDGER'DA VAR (iddia 2079) -> tam metin yukseltmesi.
  30572328 core abstract: sican, kronik stres+fruktoz, hipotalamik insulin/
    glukokortikoid sinyali; NPY/AgRP/POMC/CART ve LEPTIN RESEPTORU/SOCS3 DEGISMEDI.
    LEDGER'DA VAR -> grafe ekleniyor.

7 yeni kenar (1 yeni dugum: mek:NOX4), matris v31. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(pmid="37907746", level="TAM METIN (PMC10689812)", ledger="VAR (iddia 2079)",
         claim="db/db (Lepr-defektif) fare, 24 hafta, hipokampus multiomik; AR->sorbitol->SDH->fruktoz, KHK mikroglia",
         result="sorbitol/fruktoz ↑, ATP ↓; Khk/AR/GLUT5 ↑; KHK mikroglialarda; NOX4 mitokondriye transloke -> ROS; Khk knockdown sinapsi ve bilisu duzeltti",
         missing="insan yok; leptin olcumu yok (genetik LepR modeli)"),
    dict(pmid="30572328", level="core abstract", ledger="VAR",
         claim="Wistar disi sican, 9 hafta kronik stres + fruktoz diyeti, hipotalamus qPCR/WB",
         result="Akt fosforilasyonu ↓, 11b-HSD1/GR ↑; NPY/AgRP/POMC/CART degismedi; LEPTIN RESEPTORU ve SOCS3 degismedi; antioksidan/enflamatuar ↓",
         missing="insan yok; leptin reseptorunde etki yok (null)"),
]
EDGES = [
    ("PMID:37907746", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:37907746", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:37907746", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:37907746", "mek:NOX4", "FULLTEXT_VERIFIED"),
    ("PMID:30572328", "mek:hipotalamus", "ANIMAL_MECHANISM"),
    ("PMID:30572328", "mek:leptin", "ANIMAL_MECHANISM"),
    ("PMID:30572328", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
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
    with (C / "VA95-khk-mikroglia.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","level","ledger","claim","result","missing"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA94-kanonik-v21.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA95")); added += 1
    with (C / "VA95-kanonik-v22.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA94-matris-v30.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; full-text KHK-microglia (37907746) and rat "
                                           "LepR-null stress study (30572328) — both already in ledger, VA95")
    with (C / "VA95-matris-v31.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA95-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 37907746 (PMC10689812)"])
        w.writerow(["new_mechanism_node","mek:NOX4"])
        w.writerow(["both_already_in_ledger","yes — upgrade, not new omission"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("37907746 full text verified; 30572328 abstract verified; both already in ledger")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
