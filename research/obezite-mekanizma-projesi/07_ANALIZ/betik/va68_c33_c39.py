"""VA68 — 27. arama (PPR/THESIS+fructose+hypothalamus+leptin+human) 0 hit;
C33..C39 baglanir. Ledger'a YAZMAZ.
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

ATTACH = [
    (32, "TMAO hipotalamik kanalı (katman:TMAO)", "katman:TMAO"),
    (33, "Kir7.1 / ML418 / Kir6.2-sparing", "mek:POMC-AgRP"),
    (34, "tanisitik retinoid-tiroid / nöromatriks olgunlaşması", "mek:hipotalamus"),
    (35, "endojen fruktoz / KHK-A-C / FBP1", "mek:fruktoz"),
    (36, "mikroglial fruktoz metabolizması / GLUT5", "mek:inflamasyon"),
    (37, "antibiyotik kohort / enfeksiyon (Leong)", "iddia:1943"),
    (38, "AgRP-C4S / PNN karşı-harita boşluğu", "mek:POMC-AgRP"),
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
    with (C / "VA68-arama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["query", "hits", "triad", "note"])
        w.writerow(['(SRC:PPR OR SRC:THESIS) AND "fructose" AND "hypothalamus" AND "leptin" AND "human"', 0, "NO",
                    "27. arama: preprint/tez kanali da bos — 0 kayit"])
        w.writerow(["kumulatif", 27, 0, "27 arama, 0 uculu; T578/T588 acik"])

    gs = sorted(va56.communities(va56.build()).items(), key=lambda kv: -len(kv[1]))
    out = []
    for idx, label, target in ATTACH:
        lab, mem = gs[idx]
        out.append(dict(community=f"C{idx+1}", size=len(mem), claims=sum(1 for x in mem if x.startswith("iddia:")),
                        label=label, attach_target=target,
                        non_claim_nodes=";".join(sorted(x for x in mem if not x.startswith("iddia:"))[:5])))
    with (C / "VA68-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community", "size", "claims", "label", "attach_target", "non_claim_nodes"])
        w.writeheader(); w.writerows(out)

    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    edges.append(dict(source="PMID:42323164", target="iddia:2263", edge_type="NEAR_MISS_PROTOCOL"))
    prior = [("C2","mek:POMC-AgRP"),("C3","mek:leptin"),("C4","iddia:2258"),("C5","mek:leptin"),
             ("C6","mek:POMC-AgRP"),("C7","mek:hipotalamus"),("C8","iddia:961"),("C9","iddia:1046"),
             ("C10","mek:POMC-AgRP"),("C11","katman:ACOT"),("C12","mek:POMC-AgRP"),
             ("C13","iplik:A_purinergik_ATP_adenozin"),("C14","iddia:2263"),
             ("C15","mek:inflamasyon"),("C16","mek:hipotalamus"),("C17","iddia:1943"),
             ("C18","mek:leptin"),("C19","iddia:2787"),("C20","mek:POMC-AgRP"),("C21","katman:ACOT"),
             ("C22","iddia:929"),("C23","iddia:929"),("C24","mek:POMC-AgRP"),("C25","mek:inflamasyon"),
             ("C26","iddia:2263"),("C27","mek:leptin"),("C28","katman:GLS"),("C29","katman:TFE3"),
             ("C30","mek:POMC-AgRP"),("C31","katman:ACOT"),("C32","iddia:2707")]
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
    with (C / "VA68-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["search_queries_cumulative", 27]); w.writerow(["triad_studies_found", 0])
        w.writerow(["communities_attached_this_turn", len(out)])
        w.writerow(["triad_cell_filled", "NO — T578/T588 acik"])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("search 27: 0 hits")
    print("attached:", [r['community'] for r in out])
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
