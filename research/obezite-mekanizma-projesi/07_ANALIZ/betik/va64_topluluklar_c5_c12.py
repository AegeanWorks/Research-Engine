"""VA64 — C5..C12 topluluklarini karakterize edip kopru->bosluk haritasina
COMMUNITY_LINK ile baglar; kapsama matrisini v4'e tasir (destekleyen topluluklar
sutunu; yeni olcum YOK).

Ledger'a YAZMAZ. Ciktilar: VA64-topluluklar.csv, VA64-matris-v4.csv,
VA64-yapi.csv
"""
import csv, importlib.util
from collections import defaultdict, deque, Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

# (community index, label, haritadaki hedef dugum)
ATTACH = [
    (4, "GLP-1/semaglutid + area postrema + Hall UPF", "mek:leptin"),
    (5, "C4S/ARSB insülin tuzağı + kan-beyin bariyeri", "mek:POMC-AgRP"),
    (6, "Klimentidis çapraz-tür obezite", "mek:hipotalamus"),
    (7, "histaminerjik H1/H3/pitolisant", "iddia:961"),
    (8, "sigara bırakma / Flegal popülasyon kayması", "iddia:1046"),
    (9, "POMC K-ATP / UCP2 (Parton 2007)", "mek:POMC-AgRP"),
    (10, "PFAS/PFOA + ACOT", "katman:ACOT"),
    (11, "maternal/paternal obezite → melanokortin programlama", "mek:POMC-AgRP"),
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
    gs = sorted(va56.communities(va56.build()).items(), key=lambda kv: -len(kv[1]))
    out = []
    for idx, label, target in ATTACH:
        lab, mem = gs[idx]
        out.append(dict(community=f"C{idx+1}", size=len(mem), claims=sum(1 for x in mem if x.startswith("iddia:")),
                        label=label, attach_target=target,
                        non_claim_nodes=";".join(sorted(x for x in mem if not x.startswith("iddia:"))[:8])))
    with (C / "VA64-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["community", "size", "claims", "label", "attach_target", "non_claim_nodes"])
        w.writeheader(); w.writerows(out)

    # matris v4: destekleyen topluluklar sutunu (yeni olcum yok)
    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA63-matris-v3.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    support = {"CNS-fruktoz/poliyol": "C4 (BOS fruktoz), C7 (çapraz-tür)",
               "istah-ornegi": "C2 (POMC/AgRP), C6 (C4S/ARSB), C8 (H1/H3), C10 (K-ATP), C12 (programlama)",
               "leptin-veya-ogl-Ahormon": "C3 (BOS leptin), C5 (GLP-1)"}
    m2 = []
    for r in m:
        d = {c: r.get(c, "") for c in cols}
        b = [lab for cell, lab in support.items() if r.get(cell) == "MEASURED"]
        d["supporting_communities"] = ";".join(b)
        m2.append(d)
    with (C / "VA64-matris-v4.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    # harita
    with ((C / "VA59-parsal-kenarlar.csv")).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    for r in out:
        edges.append(dict(source=f"topluluk:{r['community']}", target=r["attach_target"], edge_type="COMMUNITY_LINK"))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    with (C / "VA64-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["communities_attached_this_turn", len(out)])
        w.writerow(["matrix_v4_rows", len(m2)])
        w.writerow(["triad_studies_found", 0])
        w.writerow(["map_nodes", len(adj)]); w.writerow(["map_edges", len(edges)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("attached communities:", [r['community'] for r in out])
    print("map nodes/edges:", len(adj), len(edges))
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
