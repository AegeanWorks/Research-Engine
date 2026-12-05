"""VA51 — VA50'de KEYWORD_ARTIFACT olarak isaretlenen leptin kenarlarini
grafikten cikarip (substantive olanlari koruyup) yeniden olcur:
  - baglanti bilesenleri
  - Brandes betweenness (deterministik)
  - kopru dugumlerinin mek:leptin'e ulasabilirligi

Ledger'a YAZMAZ. Ciktilar:
  VA51-filtreli-kenarlar.csv     -- filtre sonrasi kenar listesi
  VA51-filtreli-kopruler.csv     -- yeni betweenness siralari
  VA51-baglanti-ozet.csv         -- once/sonra karsilastirma
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"


def build_adj(filter_artifacts=False):
    adj = defaultdict(set)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        for e in csv.DictReader(fh):
            adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    if filter_artifacts:
        # VA50: bu 3 dugumun mek:leptin kenari KEYWORD_ARTIFACT
        for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
            adj[bad].discard("mek:leptin")
            adj["mek:leptin"].discard(bad)
    return adj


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
            if w != s:
                bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def comps(adj):
    seen, out = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q, c = deque([n]), []; seen.add(n)
        while q:
            u = q.popleft(); c.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        out.append(sorted(c))
    out.sort(key=len, reverse=True)
    return out


def bfs_dist(adj, s):
    d = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in d: d[v] = d[u] + 1; q.append(v)
    return d


def main():
    adj0 = build_adj(False)
    adj1 = build_adj(True)
    c0, c1 = comps(adj0), comps(adj1)
    print(f"edges before={sum(len(a) for a in adj0.values())//2} after={sum(len(a) for a in adj1.values())//2}")
    print(f"components before={len(c0)} sizes={[len(x) for x in c0[:5]]}")
    print(f"components after ={len(c1)} sizes={[len(x) for x in c1[:5]]}")

    # kenar listesi (filtreli)
    removed = []
    for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
        removed.append(dict(removed_edge=f"{bad} <-> mek:leptin", reason="VA50 KEYWORD_ARTIFACT"))
    with (C / "VA51-filtreli-kenarlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["node", "degree_after_filter"])
        for n in sorted(adj1):
            w.writerow([n, len(adj1[n])])
        f.write("\n")
        w2 = csv.DictWriter(f, fieldnames=["removed_edge", "reason"])
        w2.writeheader(); w2.writerows(removed)

    bet = brandes(adj1)
    rk = sorted(adj1, key=lambda v: (-bet[v], v))
    d1 = bfs_dist(adj1, "iddia:929")
    d2 = bfs_dist(adj1, "iddia:2258")
    with (C / "VA51-filtreli-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["rank", "node", "betweenness", "degree", "leptin_dist_from_929", "leptin_dist_from_2258"])
        for i, v in enumerate(rk[:40], 1):
            w.writerow([i, v, bet[v], len(adj1[v]),
                        d1.get("mek:leptin", "unreachable"), d2.get("mek:leptin", "unreachable")])
    print("top betweenness after filter:")
    for v in rk[:8]:
        print(f"  {v}: bet={bet[v]} deg={len(adj1[v])}")
    print(f"iddia:929 -> mek:leptin dist = {d1.get('mek:leptin','unreachable')}")
    print(f"iddia:2258 -> mek:leptin dist = {d2.get('mek:leptin','unreachable')}")

    with (C / "VA51-baglanti-ozet.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "before", "after"])
        w.writerow(["edges", sum(len(a) for a in adj0.values())//2, sum(len(a) for a in adj1.values())//2])
        w.writerow(["components", len(c0), len(c1)])
        w.writerow(["largest_component", len(c0[0]), len(c1[0])])
        w.writerow(["artifact_leptin_edges", 3, 0])
        w.writerow(["929_to_leptin", "3 (substantive)", d1.get("mek:leptin", "unreachable")])
        w.writerow(["2258_to_leptin", "1 (artifact)", d2.get("mek:leptin", "unreachable")])


if __name__ == "__main__":
    main()
