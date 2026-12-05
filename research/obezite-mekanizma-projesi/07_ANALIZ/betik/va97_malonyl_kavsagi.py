"""VA97 — 2 tam metin + 1 core dogrulama:
  26035307 TAM METIN (PMC4452737): 25 gebe, BOS fruktozu plazmanin ~20 kat,
    sorbitol ~9 kat; BOS fruktozu ~ BOS glukozu (rho .45) ve sorbitol (.75);
    leptin/istah YOK. Ledger'da VAR.
  18971329 TAM METIN (PMC2579345): fare i.c.v. fruktoz -> hipotalamik ATP↓,
    AMPK↑, ACC fosfo↑, MALONYL-CoA↓, POMC mRNA↓, yem↑; glukoz tersi.
    LEDGER'DA YOK.
  18032600 core (PNAS 2007): LEPTIN hipotalamik malonyl-CoA'yu artirir,
    glukozla ADDITIF; ob/ob'da glukoz etkisi bozuk degil -> leptin gerekli degil.
    LEDGER'DA YOK. -> fruktoz ve leptin ayni dugumde kavsuyor.

10 yeni kenar, 1 yeni dugum (mek:malonyl-CoA), matris v33.
Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(pmid="26035307", level="TAM METIN (PMC4452737)", ledger="VAR",
         claim="25 gebe, BOS/plazma/kordon, GC-MS; 6 zayif, 10 obez, 9 T2DM/GDM",
         result="BOS fruktoz/plazma ~20x, sorbitol ~9x; BOS fruktoz~BOS glukoz rho0.45, sorbitol rho0.75; gruplar arasi fark yok",
         missing="leptin/istah YOK; BOS -> beyin interstisyel surrogate"),
    dict(pmid="18971329", level="TAM METIN (PMC2579345)", ledger="YOK",
         claim="fare i.c.v. fruktoz/glukoz, hipotalamus, 10-20 dk",
         result="fruktoz: ATP↓, P-AMPK↑, P-ACC↑, MALONYL-CoA↓, POMC mRNA↓, 30 dk yem↑; glukoz tersi",
         missing="insan yok; leptin olculmedi"),
    dict(pmid="18032600", level="core abstract", ledger="YOK",
         claim="fare, merkezi glukoz + leptin, hipotalamik malonyl-CoA/AMPK/ACC",
         result="leptin malonyl-CoA'yu artirir, glukozla ADDITIF; ob/ob'da glukoz/refeeding etkisi normal",
         missing="insan yok; fruktoz test edilmedi"),
]
EDGES = [
    ("PMID:26035307", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:26035307", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:26035307", "mek:leptin", "MEASUREMENT_ABSENT"),
    ("PMID:18971329", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:18971329", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:18971329", "mek:POMC-AgRP", "FULLTEXT_VERIFIED"),
    ("PMID:18971329", "mek:malonyl-CoA", "FULLTEXT_VERIFIED"),
    ("PMID:18032600", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:18032600", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:18032600", "mek:malonyl-CoA", "EVIDENCE_LINK"),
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
    with (C / "VA97-malonyl-kavsagi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","level","ledger","claim","result","missing"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA96-kanonik-v23.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA97")); added += 1
    with (C / "VA97-kanonik-v24.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA96-matris-v32.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; fructose lowers and leptin raises hypothalamic "
                                           "malonyl-CoA (18971329/18032600) — VA97")
    with (C / "VA97-matris-v33.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA97-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 26035307, 18971329"])
        w.writerow(["new_ledger_missing_studies","PMID 18971329, 18032600"])
        w.writerow(["key_convergence","fructose depletes / leptin raises hypothalamic malonyl-CoA"])
        w.writerow(["new_mechanism_node","mek:malonyl-CoA"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("convergence found: fructose↓ / leptin↑ hypothalamic malonyl-CoA")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
