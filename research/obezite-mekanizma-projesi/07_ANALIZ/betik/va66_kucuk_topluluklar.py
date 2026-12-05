"""VA66 — C15..C21 kucuk topluluklarini baglar; LEPTOB/uculu icin 25. arama
(Europe PMC NCT03974139 OR LEPTOB OR leptin-transport+CSF+human+fructose)
30 hit ama hepsi derleme, sonuc yayini/uculu calisma YOK.

Ledger'a YAZMAZ. Ciktilar: VA66-arama.csv, VA66-topluluklar.csv, VA66-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

ATTACH = [
    (14, "UPF/emulgator + oksidasyon durumu (Z1)", "mek:inflamasyon"),
    (15, "WNK1/SPAK geri çekilen kayıt + Korgan ön-baskı", "mek:hipotalamus"),
    (16, "MCAS kod-tarihçe/D89.40", "iddia:1943"),
    (17, "NHANES DXA + egzersiz yoğunluğu", "mek:leptin"),
    (18, "EGR1 fruktoz×hipotalamus kanalı", "iddia:2787"),
    (19, "PNN matriks / FGF1 remisyon", "mek:POMC-AgRP"),
    (20, "termojenez/GPR75/OGT fruktoz testi", "katman:ACOT"),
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
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def main():
    with (C / "VA66-arama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["query", "hits", "triad", "note"])
        w.writerow(['"NCT03974139" OR "LEPTOB" OR ("leptin transport" AND cerebrospinal AND human AND fructose)', 30, "NO",
                    "25. arama: en yakinlar BBB/leptin deriveleri (41254897, 42509824) — HEPSI DERLEME, LEPTOB sonuc yayini/YOK, uculu calisma YOK"])
        w.writerow(["kumulatif", 25, 0, "T578/T588 + VA59(12) + VA61(10) + CT.gov(2) + VA66(1) = 25 arama, 0 uculu"])

    gs = sorted(va56.communities(va56.build()).items(), key=lambda kv: -len(kv[1]))
    out = []
    for idx, label, target in ATTACH:
        lab, mem = gs[idx]
        out.append(dict(community=f"C{idx+1}", size=len(mem), claims=sum(1 for x in mem if x.startswith("iddia:")),
                        label=label, attach_target=target,
                        non_claim_nodes=";".join(sorted(x for x in mem if not x.startswith("iddia:"))[:6])))
    with (C / "VA66-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community", "size", "claims", "label", "attach_target", "non_claim_nodes"])
        w.writeheader(); w.writerows(out)

    # tum birikmis kenarlar (VA59 + VA61 + VA62-65 topluluklari + bu tur)
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    prior = [("C2","mek:POMC-AgRP"),("C3","mek:leptin"),("C4","iddia:2258"),("C5","mek:leptin"),
             ("C6","mek:POMC-AgRP"),("C7","mek:hipotalamus"),("C8","iddia:961"),("C9","iddia:1046"),
             ("C10","mek:POMC-AgRP"),("C11","katman:ACOT"),("C12","mek:POMC-AgRP"),
             ("C13","iplik:A_purinergik_ATP_adenozin"),("C14","iddia:2263")]
    for c, tgt in prior:
        et = "REGISTERED_NO_RESULTS" if c == "C14" else "COMMUNITY_LINK"
        edges.append(dict(source=f"topluluk:{c}", target=tgt, edge_type=et))
    for r in out:
        edges.append(dict(source=f"topluluk:{r['community']}", target=r["attach_target"], edge_type="COMMUNITY_LINK"))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with ((C / "VA65-matris-v5.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    with (C / "VA66-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["search_queries_cumulative", 25]); w.writerow(["triad_studies_found", 0])
        w.writerow(["communities_attached_this_turn", len(out)])
        w.writerow(["matrix_v5_rows_unchanged", len(m)])
        w.writerow(["triad_cell_filled", "NO — T578/T588 acik"])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("search: 30 hits, 0 triad (25 cumulative)")
    print("attached:", [r['community'] for r in out])
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
