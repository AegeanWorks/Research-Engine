"""VA57 — Nihai temiz grafitan 'kopru -> bosluk' baglanti haritasini cikarir:
  - dayanikli kopru dugumlerinden (2258, 929, 1046, katman:ACOT, 2718)
    T578/T588 bosluk iddialari + mek:leptin/hipotalamus'a en kisa yollari bulur
  - yollar uzerindeki dugumlerden ODAKLI bir altgraf (harita) kurar
  - haritada Brandes betweenness olcur (hangi kopru bosluga en merkezi?)

Ledger'a YAZMAZ. Ciktilar: VA57-kopru-bosluk-yollari.csv, VA57-odak-graf.dot,
VA57-odak-betweenness.csv
"""
import csv, importlib.util
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
spec = importlib.util.spec_from_file_location("va56", ROOT / "07_ANALIZ/betik/va56_son_graf_metrikleri.py")
va56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(va56)

BRIDGES = ["iddia:2258", "iddia:929", "iddia:1046", "katman:ACOT", "iddia:2718"]


def bfs_path(adj, s, t):
    q = deque([s]); prev = {s: None}
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in prev:
                prev[v] = u; q.append(v)
                if v == t:
                    p = [v]
                    while prev[p[-1]] is not None:
                        p.append(prev[p[-1]])
                    return p[::-1]
    return None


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
    adj = va56.build()
    with ((ROOT / "09_SENTEZ/iddia-register.csv")).open(encoding="utf-8-sig") as fh:
        rows = {x["id"]: x for x in csv.DictReader(fh)}
    gap_claims = sorted({f"iddia:{x['id']}" for x in rows.values()
                         if "t578" in (x["claim"] or "").lower() or "t588" in (x["claim"] or "").lower()} & set(adj))
    gaps = gap_claims + ["mek:leptin", "mek:hipotalamus"]

    paths_out, focus_nodes = [], set()
    for b in BRIDGES:
        cands = []
        for g in gaps:
            p = bfs_path(adj, b, g)
            if p:
                cands.append((len(p) - 1, g, p))
        cands.sort(key=lambda x: (x[0], x[1]))
        if not cands:
            continue
        L, g, p = cands[0]
        paths_out.append(dict(bridge=b, gap_target=g, hops=L, path=" -> ".join(p)))
        focus_nodes.update(p)

    with (C / "VA57-kopru-bosluk-yollari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["bridge", "gap_target", "hops", "path"])
        w.writeheader(); w.writerows(paths_out)
    print("bridge -> gap paths:")
    for r in paths_out:
        print(f"  {r['bridge']} -> {r['gap_target']} ({r['hops']} hops): {r['path'][:110]}")

    # odakli altgraf: yol dugumleri + aralarindaki orijinal kenarlar
    fadj = defaultdict(set)
    for n in focus_nodes:
        for m in adj[n]:
            if m in focus_nodes:
                fadj[n].add(m); fadj[m].add(n)
    bet = brandes(fadj)
    rk = sorted(fadj, key=lambda v: (-bet[v], v))
    with (C / "VA57-odak-betweenness.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["rank", "node", "betweenness", "degree"])
        for i, v in enumerate(rk[:30], 1):
            w.writerow([i, v, bet[v], len(fadj[v])])
    print(f"\nfocus graph: nodes={len(fadj)} edges={sum(len(a) for a in fadj.values())//2}")
    print("top focus betweenness:", [(v, bet[v]) for v in rk[:8]])

    dot = ["digraph VA57_bridge_gap {", "  rankdir=LR;", "  node[shape=box,fontsize=8];",
           '  graph[label="VA57 durable bridges -> open human gap (T578/T588)"];']
    for n in sorted(fadj):
        if n in BRIDGES: col = "gold"
        elif n in ("mek:leptin", "mek:hipotalamus") or n in gap_claims: col = "lightcoral"
        else: col = "lightblue"
        dot.append(f'  "{n}" [style=filled,fillcolor={col}];')
    for n in sorted(fadj):
        for m in sorted(fadj[n]):
            if n < m: dot.append(f'  "{n}" -> "{m}";')
    dot.append("}")
    (C / "VA57-odak-graf.dot").write_text("\n".join(dot), encoding="utf-8")
    print(f"DOT written: {len(fadj)} nodes, {''.join(dot).count('->') - 1} edges")


if __name__ == "__main__":
    main()
