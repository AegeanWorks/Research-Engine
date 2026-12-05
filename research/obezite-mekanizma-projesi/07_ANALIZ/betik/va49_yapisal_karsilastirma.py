"""VA49 — VA47'nin ESKI (VA46) grafindaki betweenness/topluluk metriklerini,
VA48'in TAM BAGLI (1813 dugum) grafinde yeniden hesaplar ve karsilastirir.

Ledger'a YAZMAZ. Ciktilar:
  VA49-yeni-kopruler.csv     -- yeni/degisen kopru dugumleri
  VA49-topluluklar.csv       -- yeni topluluklar (VA48 grafi)
  VA49-karsilastirma.csv     -- VA47 vs VA49 metrik karsilastirmasi
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"


def build_adj():
    adj = defaultdict(set)
    with ((C / "VA46-birlesik-kenarlar.csv")).open(encoding="utf-8") as fh:
        for e in csv.DictReader(fh):
            adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    with ((C / "VA48-yeniden-baglama.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            a, b, e = r["isolated_claim"], r["entity"], r["main_claim"]
            adj[a].add(e); adj[e].add(a); adj[e].add(b); adj[b].add(e)
    return adj


def betweenness(adj):
    bet = {v: 0.0 for v in adj}
    for s in sorted(adj):
        stack, pred = [], defaultdict(list)
        dist, sigma = {s: 0}, {s: 1}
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
    return {v: round(bet[v] / 2.0, 3) for v in bet}


def communities(adj):
    labels = {v: v for v in adj}
    for _ in range(25):
        changed = False
        for v in sorted(adj):
            if not adj[v]:
                continue
            freq = defaultdict(int)
            for w in adj[v]:
                freq[labels[w]] += 1
            if not freq:
                continue
            top = max(freq.values())
            best = sorted([k for k, c in freq.items() if c == top])[0]
            if labels[v] != best:
                labels[v] = best; changed = True
        if not changed:
            break
    groups = defaultdict(list)
    for v, l in labels.items():
        groups[l].append(v)
    return groups, labels


def main():
    adj = build_adj()
    deg = {v: len(adj[v]) for v in adj}
    bet = betweenness(adj)
    groups, labels = communities(adj)

    rank_b = sorted(adj, key=lambda v: (-bet[v], v))
    rank_d = sorted(adj, key=lambda v: (-deg[v], v))
    bpos = {v: i + 1 for i, v in enumerate(rank_b)}
    dpos = {v: i + 1 for i, v in enumerate(rank_d)}

    # ESKI VA47 siralari
    old = {}
    with ((C / "VA47-kopru-dugumleri.csv")).open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            old[r["node"]] = (int(r["rank_betweenness"]), float(r["betweenness"]), int(r["degree"]))
    with ((C / "VA47-topluluklar.csv")).open(encoding="utf-8") as fh:
        old_comms = list(csv.DictReader(fh))

    # yeni kopru dugumleri: VA47'de yok ama VA49 ilk 60'ta
    with (C / "VA49-yeni-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["rank_new", "node", "betweenness_new", "degree_new", "rank_degree", "old_rank_or_absent", "status"])
        for i, v in enumerate(rank_b[:60], 1):
            if v in old:
                o = old[v][0]
                status = "rank_up" if o > i else ("rank_down" if o < i else "same")
                oinfo = str(o)
            else:
                status, oinfo = "NEW", "absent"
            w.writerow([i, v, bet[v], deg[v], dpos[v], oinfo, status])

    # karsilastirma: eski ilk 11'in yeni sirasi
    with (C / "VA49-karsilastirma.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["node", "old_rank", "new_rank", "rank_change", "old_bet", "new_bet", "old_deg", "new_deg"])
        for node, (orank, obet, odeg) in sorted(old.items(), key=lambda kv: kv[1][0]):
            w.writerow([node, orank, bpos.get(node, ""),
                        (orank - bpos[node]) if node in bpos else "",
                        obet, bet.get(node, ""), odeg, deg.get(node, "")])

    gs = sorted(groups.items(), key=lambda kv: -len(kv[1]))
    with (C / "VA49-topluluklar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["community_rank", "size", "member_sample"])
        for i, (lab, members) in enumerate(gs[:40], 1):
            w.writerow([i, len(members), ";".join(sorted(members)[:8])])

    new_nodes = [v for v in rank_b[:60] if v not in old]
    print(f"VA48 graph: nodes={len(adj)} edges={sum(len(a) for a in adj.values())//2}")
    print(f"old communities={len(old_comms)} -> new communities={len(groups)}; top sizes={[len(m) for _,m in gs[:8]]}")
    print(f"NEW bridge nodes in top60: {len(new_nodes)}")
    for v in new_nodes[:15]:
        print(f"  {v}: bet={bet[v]} deg={deg[v]} rank={bpos[v]}")
    print("old top-11 rank changes:")
    for node, (orank, _, _) in sorted(old.items(), key=lambda kv: kv[1][0]):
        print(f"  {node}: {orank} -> {bpos.get(node,'-')}")


if __name__ == "__main__":
    main()
