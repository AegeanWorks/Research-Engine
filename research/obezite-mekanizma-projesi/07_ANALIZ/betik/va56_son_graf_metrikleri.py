"""VA56 — VA55 temizliginden SONRAKI nihai grafin (1.808 dugum) Brandes
betweenness ve topluluklarini yeniden hesaplar, VA49/VA51/VA53 siralariyla karsilastirir.

Ledger'a YAZMAZ. Ciktilar:
  VA56-son-kopruler.csv     -- nihai betweenness ilk 40 + onceki siralar
  VA56-son-topluluklar.csv  -- nihai topluluklar
  VA56-karsilastirma.csv    -- once/sona metrik tablosu
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"


def build():
    """VA46 + VA48 + VA52 + VA53 + VA54 + VA55 temizliklerinin TUMUNU uygula."""
    adj = defaultdict(set)
    def edge(s, t):
        adj[s].add(t); adj[t].add(s)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        for e in csv.DictReader(fh):
            edge(e["source"], e["target"])
    with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
            edge(a, e); edge(e, b)
    with ((C / "VA52-ada-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, e, b = r["island_claim"], r["entity"], r["main_claim"]
            edge(a, e); edge(e, b)
    # kalici kaldirimlar: VA51(3 leptin) + VA53(281) + VA54(87) + VA55(103)
    for bad in ["iddia:1943", "iddia:2258", "iddia:2718"]:
        adj[bad].discard("mek:leptin"); adj["mek:leptin"].discard(bad)
    for f, keyfn in [
        ("VA53-kalici-artefakt.csv", lambda r: (r["source"], r["target"])),
        ("VA54-substantive-reaudit.csv", lambda r: ((r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
                                                   if r["verdict"] == "QUERY_ONLY_ARTIFACT" else None)),
        ("VA54-nokeyword-duzeltme.csv", lambda r: ((r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
                                                   if r["verdict"] == "RESOLVED_ARTIFACT" else None)),
        ("VA55-nokeyword-cozum.csv", lambda r: ((r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
                                                if r["verdict"].endswith("ARTIFACT") else None)),
        ("VA55-mixed-denetim.csv", lambda r: ((r["edge"].split(">")[0].rstrip("-"), r["edge"].split(">")[1])
                                              if r["verdict"] == "NEGATED_PROSE_ARTIFACT" else None)),
    ]:
        with ((C / f)).open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                pair = keyfn(r)
                if pair:
                    s, t = pair
                    adj[s].discard(t); adj[t].discard(s)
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
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def communities(adj):
    labels = {v: v for v in adj}
    for _ in range(25):
        changed = False
        for v in sorted(adj):
            if not adj[v]: continue
            freq = defaultdict(int)
            for w in adj[v]: freq[labels[w]] += 1
            if not freq: continue
            top = max(freq.values())
            best = sorted([k for k, c in freq.items() if c == top])[0]
            if labels[v] != best: labels[v] = best; changed = True
        if not changed: break
    g = defaultdict(list)
    for v, l in labels.items(): g[l].append(v)
    return g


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


def load_old():
    old = {}
    for f in ["VA49-yeni-kopruler.csv", "VA51-filtreli-kopruler.csv", "VA53-yapi-sonrasi.csv"]:
        p = C / f
        if not p.exists(): continue
        with (p).open(encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if "node" in r and r["node"]:
                    rk = r.get("rank") or r.get("rank_new") or ""
                    old.setdefault(r["node"], {})[f.split("-")[0]] = rk
                elif "metric" in r and str(r["metric"]).startswith("top_betweenness"):
                    try:
                        node = r["value"].split("=")[0]
                        old.setdefault(node, {})[f.split("-")[0]] = r["metric"].replace("top_betweenness_", "")
                    except (KeyError, AttributeError): pass  # hygiene: allow tolerant-row skip (parse guard)
    return old


def main():
    adj = build()
    cc = comps(adj)
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))
    pos = {v: i + 1 for i, v in enumerate(rk)}
    gs = sorted(communities(adj).items(), key=lambda kv: -len(kv[1]))
    old = load_old()

    with (C / "VA56-son-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["rank", "node", "betweenness", "degree", "VA49_rank", "VA51_rank", "VA53_rank"])
        for i, v in enumerate(rk[:40], 1):
            o = old.get(v, {})
            w.writerow([i, v, bet[v], len(adj[v]), o.get("VA49", ""), o.get("VA51", ""), o.get("VA53", "")])
    with (C / "VA56-son-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["community_rank", "size", "member_sample"])
        for i, (lab, m) in enumerate(gs[:40], 1):
            w.writerow([i, len(m), ";".join(sorted(m)[:8])])
    with (C / "VA56-karsilastirma.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["final_nodes", len(adj)]); w.writerow(["final_edges", sum(len(a) for a in adj.values())//2])
        w.writerow(["final_components", len(cc)]); w.writerow(["largest", len(cc[0])])
        w.writerow(["communities", len(gs)]); w.writerow(["largest_community", len(gs[0][1])])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_{i}", f"{v}={bet[v]}"])

    print(f"FINAL nodes={len(adj)} edges={sum(len(a) for a in adj.values())//2}")
    print(f"components={len(cc)} sizes={[len(c) for c in cc[:8]]}")
    print(f"communities={len(gs)} top sizes={[len(m) for _, m in gs[:6]]}")
    print("top betweenness (with old ranks):")
    for v in rk[:10]:
        o = old.get(v, {})
        print(f"  {v}: bet={bet[v]} deg={len(adj[v])} VA49={o.get('VA49','-')} VA51={o.get('VA51','-')} VA53={o.get('VA53','-')}")


if __name__ == "__main__":
    main()
