"""VA47 — VA46 birlesik grafının yapisal analizi:
  (1) en buyuk olmayan 10 bilesen (baglanmamis noktalar)
  (2) Brandes betweenness merkeziligi -- derece merkezinden farkli gercek kopru dugumleri
  (3) etiket-yayilimi ile topluluk (community) tespiti

Ledger'a YAZMAZ. VA46 CSV'sini okur, 07_ANALIZ/cikti/ altina yazar.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "07_ANALIZ/cikti/VA46-birlesik-kenarlar.csv"
OUTDIR = ROOT / "07_ANALIZ/cikti"


def components(adj):
    seen, comps = set(), []
    for n in adj:
        if n in seen:
            continue
        q, comp = deque([n]), []
        seen.add(n)
        while q:
            u = q.popleft(); comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v); q.append(v)
        comps.append(sorted(comp))
    comps.sort(key=len, reverse=True)
    return comps


def betweenness(adj):
    """Brandes, undirected unweighted. Returns dict node->score."""
    bet = {v: 0.0 for v in adj}
    for s in sorted(adj):
        stack, pred = [], defaultdict(list)
        dist = {s: 0}; sigma = {s: 1}
        q = deque([s])
        while q:
            v = q.popleft(); stack.append(v)
            for w in sorted(adj[v]):
                if w not in dist:
                    dist[w] = dist[v] + 1; sigma[w] = 0; q.append(w)
                if dist[w] == dist[v] + 1:
                    sigma[w] += sigma[v]; pred[w].append(v)
        delta = defaultdict(float)
        while stack:
            w = stack.pop()
            for v in pred[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s:
                bet[w] += delta[w]
    for v in bet:
        bet[v] = round(bet[v] / 2.0, 3)  # undirected cift sayma + deterministik yuvarlama
    return bet


def communities(adj, seed_order=True):
    """Deterministik etiket-yayilimi (label propagation)."""
    labels = {v: v for v in adj}
    order = sorted(adj) if seed_order else list(adj)
    for _ in range(20):
        changed = False
        for v in order:
            if not adj[v]:
                continue
            freq = defaultdict(int)
            for w in adj[v]:
                freq[labels[w]] += 1
            best = max(freq.values()) if freq else 0
            top = sorted([k for k, c in freq.items() if c == best])[0]
            if labels[v] != top:
                labels[v] = top; changed = True
        if not changed:
            break
    groups = defaultdict(list)
    for v, l in labels.items():
        groups[l].append(v)
    return groups, labels


def main():
    with (SRC).open(encoding="utf-8") as fh:
        edges = list(csv.DictReader(fh))
    adj = defaultdict(set)
    for e in edges:
        adj[e["source"]].add(e["target"])
        adj[e["target"]].add(e["source"])

    comps = components(adj)
    print(f"nodes={len(adj)} edges={len(edges)} components={len(comps)} largest={len(comps[0])}")

    # 1) baglanmamis bilesenler
    small = comps[1:]
    with (OUTDIR / "VA47-baglanmamis-bilesenler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["component", "size", "nodes", "has_sharedPMID", "has_crossera"])
        crossera = {"42665093", "17728716", "24506870", "23562080", "37100994", "21106594"}
        for i, c in enumerate(small, 1):
            pm = [n[5:] for n in c if n.startswith("PMID:")]
            shared = any(pmi in {"40316705","42666691","33794741","35303367","40349341","40452923",
                                  "40631782","41303478","41710159","41798834","41977424","42344270",
                                  "42444486","42535799","42769929","42811021","42934234","43027341"} for pmi in pm)
            cross = any(p in crossera for p in pm)
            w.writerow([f"C{i}", len(c), ";".join(c), "yes" if shared else "no", "yes" if cross else "no"])
    print("small components written:", len(small))

    # 2) betweenness + degree
    bet = betweenness(adj)
    deg = {v: len(adj[v]) for v in adj}
    rank_b = sorted(adj, key=lambda v: (-bet[v], v))
    rank_d = sorted(adj, key=lambda v: (-deg[v], v))
    bpos = {v: i + 1 for i, v in enumerate(rank_b)}
    dpos = {v: i + 1 for i, v in enumerate(rank_d)}
    with (OUTDIR / "VA47-kopru-dugumleri.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["rank_betweenness", "node", "betweenness", "degree", "rank_degree", "rank_delta"])
        for i, v in enumerate(rank_b[:60], 1):
            w.writerow([i, v, f"{bet[v]:.3f}", deg[v], dpos[v], dpos[v] - i])
    print("top betweenness:")
    for v in rank_b[:12]:
        print(f"  {v}: bet={bet[v]:.1f} deg={deg[v]} deg_rank={dpos[v]}")

    # 3) topluluklar
    groups, labels = communities(adj)
    gs = sorted(groups.items(), key=lambda kv: -len(kv[1]))
    with (OUTDIR / "VA47-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["community_rank", "size", "member_sample"])
        for i, (lab, members) in enumerate(gs[:40], 1):
            w.writerow([i, len(members), ";".join(sorted(members)[:8])])
    print("communities:", len(groups), "| top sizes:", [len(m) for _, m in gs[:8]])


if __name__ == "__main__":
    main()
