"""VA99 — 2 tam metin dogrulama:
  29507217 (PMC5866545, ledger iddia 2090): YUKSEK TUZ -> portal osmolalite
    -> TonEBP/AR poliyol -> karaciger+hipotalamusta ENDOJEN FRUKTOZ ->
    HIPERLEPTINEMI (24.3 vs 6.3 ng/mL) + HIPOTALAMIK LEPTIN DIRENCI
    (pSTAT3↓, leptin enjeksiyonu yemi azaltmiyor) -> hiperfaji -> obezite;
    KHK KO fareler korumali. 13,070 insan kohort: tuz diyabet/NAFLD yordayici.
  14532332 (PMC240668, ledger'da YOK): hipotalamik malonyl-CoA yem
    aliminin negatif mediatoru; refeeding ~5x, C75 ~4-8x, TOFA bloke.

6 yeni kenar, matris v35. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(pmid="29507217", level="TAM METIN (PMC5866545)", ledger="VAR (iddia 2090)",
         claim="fare %1 tuzlu su 30 hafta + KHK-A/C KO; 13,070 Japon eriskin retrospektif kohort",
         result="tuz -> TonEBP/AR -> karaciger+hipotalamus endojen fruktoz; plazma leptin 24.3 vs 6.3 ng/mL; pSTAT3↓; leptin enjeksiyonu yemi azaltmiyor (direnç); KHK KO korumali; insan: >11g/gun tuz diyabet OR 1.33",
         missing="insan kismi gozlemsel; insanda CNS fruktoz/leptin ayni protokolde YOK"),
    dict(pmid="14532332", level="TAM METIN (PMC240668)", ledger="YOK",
         claim="fare i.c.v. C75 (FAS inhibitor) / TOFA (ACC inhibitor), hipotalamik malonyl-CoA",
         result="refeeding malonyl-CoA ~5x; C75 ~4-8x ve yem↓; TOFA her ikisini de bloke; NPY/AgRP↓ POMC↑",
         missing="insan yok; fruktoz/leptin yok"),
]
EDGES = [
    ("PMID:29507217", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:29507217", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:29507217", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:14532332", "mek:malonyl-CoA", "FULLTEXT_VERIFIED"),
    ("PMID:14532332", "mek:POMC-AgRP", "FULLTEXT_VERIFIED"),
    ("PMID:14532332", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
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
    with (C / "VA99-tuz-koprusu.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","level","ledger","claim","result","missing"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA98-kanonik-v25.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA99")); added += 1
    with (C / "VA99-kanonik-v26.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA98-matris-v34.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; salt->endogenous fructose->leptin resistance bridge "
                                           "(29507217 full text) + malonyl-CoA mediator (14532332) — VA99")
    with (C / "VA99-matris-v35.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA99-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 29507217, 14532332"])
        w.writerow(["new_ledger_missing_study","PMID 14532332"])
        w.writerow(["bridge_result","salt -> endogenous fructose -> hyperleptinemia + hypothalamic leptin resistance"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("salt bridge full text: hyperleptinemia + hypothalamic leptin resistance, KHK KO protected")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
