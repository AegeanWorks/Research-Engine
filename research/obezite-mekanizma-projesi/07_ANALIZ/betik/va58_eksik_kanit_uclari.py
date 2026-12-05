"""VA58 — VA57 kopru->bosluk haritasini, 7 karakterize edilmis bosluk-kayit
dugumunu 'EKSIK_KANIT' ucu olarak ekleyerek genisletir. Yeni kenar turu
MEASUREMENT_ABSENT: olcum OLDUGU anlamina GELMEZ, eksikligi kodlar.

Ledger'a YAZMAZ. Ciktilar:
  VA58-genisletilmis-kenarlar.csv  -- odak graf + 7 eksik-kanit ucu (edge_type'li)
  VA58-genisletilmis-graf.dot      -- görsel (eksik kanit kenarlari kesikli)
  VA58-yapi.csv                    -- bilesen + betweenness (son hali)
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

GAP_NODES = ["iddia:2151", "iddia:2214", "iddia:2265", "iddia:2268", "iddia:2336"]
BRIDGES = ["iddia:2258", "iddia:929", "iddia:1046", "katman:ACOT", "iddia:2718"]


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
    full = va56.build()
    # VA57 odak haritasi: yollar uzerindeki dugumler
    with ((C / "VA57-kopru-bosluk-yollari.csv")).open(encoding="utf-8") as fh:
        path_rows = list(csv.DictReader(fh))
    focus = set()
    for r in path_rows:
        focus.update(r["path"].split(" -> "))
    # 7 singleton: VA56/VA55 sonucu derecesi 0 olan dugumler
    deg0 = sorted([n for n in full if not full[n]])
    print("degree-0 nodes found:", deg0)

    # odak kenarlar (orijinal graf)
    edges = []
    for n in sorted(focus):
        for m in sorted(full[n]):
            if m in focus and n < m:
                edges.append(dict(source=n, target=m, edge_type="EVIDENCE_LINK"))

    # 7 eksik-kanit ucunu en yakin kopruye bagla (tur: MEASUREMENT_ABSENT)
    def bfs(s):
        d = {s: 0}; q = deque([s])
        while q:
            u = q.popleft()
            for v in sorted(full[u]):
                if v not in d: d[v] = d[u] + 1; q.append(v)
        return d
    # tematik eşleştirme: her boşluk kaydı, HANGI boşluğu anlatıyorsa o düğüme bağlanır.
    THEME_TARGET = {
        "iddia:2151": "mek:hipotalamus",   # "hipotalamus değil", ventral striatum
        "iddia:2214": "mek:fruktoz",       # fruktokinaz/ürik asit, kompartman dışı
        "iddia:2250": "mek:POMC-AgRP",     # POMC-AgRP keyword'ü metinde yok
        "iddia:2265": "iddia:2263",        # T578/T588 meta
        "iddia:2268": "iddia:2263",        # BOS/fruktoz akışı ölçülmedi
        "iddia:2336": "iddia:2263",        # ChREBP üçlüsü ölçülmedi
        "iddia:2632": "mek:hipotalamus",   # kemer/CMKLR1 hipotalamik kanal boş
    }
    endpoint_rows = []
    for g in deg0:
        target = THEME_TARGET.get(g, "iddia:2263")
        assert target in focus, f"target not in focus: {target}"
        edges.append(dict(source=g, target=target, edge_type="MEASUREMENT_ABSENT"))
        endpoint_rows.append(dict(gap_node=g, nearest_bridge=target, hops_in_full_graph="isolated",
                                  meaning="ayni protokolde fruktoz+hipotalamus+leptin/istah uculusu OLCOLmedi"))
    with (C / "VA58-genisletilmis-kenarlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type"])
        w.writeheader(); w.writerows(edges)

    # genisletilmis graf (iki kenar turu de topolojik olarak baglanti)
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q, c = deque([n]), []; seen.add(n)
        while q:
            u = q.popleft(); c.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        comps.append(sorted(c))
    comps.sort(key=len, reverse=True)
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    dot = ["digraph VA58_extended {", "  rankdir=LR;", "  node[shape=box,fontsize=8];",
           '  graph[label="VA58 bridge-gap map + 7 missing-evidence endpoints"];']
    for n in sorted(adj):
        if n in deg0: col = "gray"
        elif n in BRIDGES: col = "gold"
        else: col = "lightcoral"
        dot.append(f'  "{n}" [style=filled,fillcolor={col}];')
    for e in edges:
        style = "dashed,color=gray" if e["edge_type"] == "MEASUREMENT_ABSENT" else "solid"
        dot.append(f'  "{e["source"]}" -> "{e["target"]}" [{style}];')
    dot.append("}")
    (C / "VA58-genisletilmis-graf.dot").write_text("\n".join(dot), encoding="utf-8")

    with (C / "VA58-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["focus_nodes", len(focus)])
        w.writerow(["missing_evidence_endpoints", len(deg0)])
        w.writerow(["evidence_links", sum(1 for e in edges if e["edge_type"] == "EVIDENCE_LINK")])
        w.writerow(["measurement_absent_links", sum(1 for e in edges if e["edge_type"] == "MEASUREMENT_ABSENT")])
        w.writerow(["extended_components", len(comps)])
        w.writerow(["extended_nodes", len(adj)])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
        for r in endpoint_rows:
            w.writerow(["endpoint", f"{r['gap_node']} -> {r['nearest_bridge']} (hops={r['hops_in_full_graph']})"])

    print(f"focus={len(focus)} endpoints={len(deg0)} edges={len(edges)}")
    print(f"extended graph: nodes={len(adj)} components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])
    for r in endpoint_rows: print(f"  {r['gap_node']} -> {r['nearest_bridge']} hops={r['hops_in_full_graph']}")


if __name__ == "__main__":
    main()
