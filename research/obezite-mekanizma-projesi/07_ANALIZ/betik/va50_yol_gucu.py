"""VA50 — VA44 iplikleri arasi YOL TABANLI baglanti gucleri (tam bagli graf)
ve kopru dugumlerinin insan CNS+leptin+istah bosluguna (T578/T588) baglanmasi.

Ledger'a YAZMAZ. Ciktilar:
  VA50-iplik-yol-gucleri.csv -- 10 iplik cifti: en kisa yol uzunlugu + farkli yol sayisi + kopru dugumler
  VA50-kopru-bosluk-yollari.csv -- kopru dugum -> bosluk (T578/T588 / mek:leptin) yollari
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
REG = ROOT / "09_SENTEZ/iddia-register.csv"

THREADS = {
    "A_purinergik": ["PANX1", "ADORA1", "GLS"],
    "B_ferroptozis": ["PER2", "TFE3", "HMGB1"],
    "C_laktat": ["BCKDK", "LDHA", "GLS", "DGAT", "TFE3", "EGR1"],
    "D_ERstres": ["seipin", "XO", "AKR1B10", "DGAT"],
    "E_otofaji": ["seipin", "TFE3", "HMGB1"],
}
BRIDGES = ["iddia:929", "iddia:1943", "iddia:2258", "iddia:1046", "iddia:2718", "iddia:961"]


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


def bfs_tree(adj, s):
    dist = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in dist:
                dist[v] = dist[u] + 1; q.append(v)
    return dist


def all_shortest_paths(adj, s, t, cap=500):
    dist = bfs_tree(adj, s)
    if t not in dist:
        return []
    # sayim + DP (artan dist sirasiyla)
    cnt = defaultdict(int); cnt[s] = 1
    pred = defaultdict(list)
    order = sorted(dist, key=dist.get)
    for u in order:
        for v in sorted(adj[u]):
            if dist.get(v) == dist[u] + 1:
                cnt[v] += cnt[u]
                pred[v].append(u)
    # yollari uret (cap)
    out = []
    def rec(node, path):
        if len(out) >= cap:
            return
        if node == s:
            out.append(path[::-1]); return
        for p in sorted(pred[node]):
            rec(p, path + [p])
    rec(t, [t])
    return out


def main():
    adj = build_adj()
    print(f"graph nodes={len(adj)} edges={sum(len(a) for a in adj.values())//2}")
    tn = {k: [f"katman:{x}" for x in v] for k, v in THREADS.items()}

    # A) iplik cifti yol gucleri
    pairs = []
    names = sorted(tn)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            best = None; paths_all = []
            for na in tn[a]:
                for nb in tn[b]:
                    ps = all_shortest_paths(adj, na, nb)
                    if not ps:
                        continue
                    L = len(ps[0]) - 1
                    if best is None or L < best:
                        best, paths_all = L, ps
                    elif L == best:
                        paths_all += ps
            if best is None:
                continue
            if best == 0:
                shared = sorted(set(tn[a]) & set(tn[b]))
                pairs.append(dict(pair=f"{a}<->{b}", hops=0, n_paths=1,
                                  bridge_nodes="PAYLAŞILAN_KATMAN:" + ";".join(shared)))
                continue
            mids = defaultdict(int)
            for p in paths_all[:500]:
                for n in p[1:-1]:
                    mids[n] += 1
            top = sorted(mids.items(), key=lambda kv: -kv[1])[:5]
            pairs.append(dict(pair=f"{a}<->{b}", hops=best, n_paths=len(paths_all),
                              bridge_nodes=";".join(f"{n}({c})" for n, c in top)))
    with (C / "VA50-iplik-yol-gucleri.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pair", "hops", "n_paths", "bridge_nodes"])
        w.writeheader(); w.writerows(pairs)
    print("\nthread pair path strengths:")
    for r in pairs:
        print(f"  {r['pair']:36s} hops={r['hops']} paths={r['n_paths']:4d} bridges={r['bridge_nodes'][:90]}")

    # B) kopru -> bosluk yollari
    gap_claims = set()
    with (REG).open(encoding="utf-8-sig") as fh:
        for x in csv.DictReader(fh):
            txt = (x["claim"] or "").lower()
            if "t578" in txt or "t588" in txt:
                gap_claims.add(f"iddia:{x['id']}")
    gap_nodes = sorted(n for n in gap_claims if n in adj)
    gap_nodes.append("mek:leptin")
    print(f"\ngap nodes in graph: {len(gap_nodes)} (T578/T588 claims) + mek:leptin")

    rows = []
    for br in BRIDGES:
        if br not in adj:
            continue
        best = None
        for g in gap_nodes:
            ps = all_shortest_paths(adj, br, g, cap=50)
            if not ps:
                continue
            L = len(ps[0]) - 1
            if best is None or L < best[0]:
                best = (L, g, ps[0], len(ps))
        if best:
            L, g, path, np = best
            core = [n for n in path if n in ("mek:fruktoz", "mek:hipotalamus", "mek:leptin", "mek:POMC-AgRP")]
            # DUrust kalibrasyon: leptin 1-atlama baglantisi gercek olcum mu, yoksa
            # olumsuzlama/arama-dizesi mi? (iddia metninden kontrol)
            cid = br[6:]
            claim = ""
            with (REG).open(encoding="utf-8-sig") as fh:
                for x in csv.DictReader(fh):
                    if x["id"] == cid:
                        claim = (x["claim"] or "").lower(); break
            neg_markers = ["sonlanımı yok", "yok (k12", " leptın", "and (leptin", "leptin or",
                           "leptin OR", "leptin AND", "korelasyon ≠", "ölçülmedi",
                           "bos leptini", "deseni)", "bosh"]
            is_artifact = any(m.lower() in claim for m in neg_markers) and ("leptin" in claim or "leptın" in claim)
            quality = "KEYWORD_ARTIFACT" if is_artifact else "substantive"
            rows.append(dict(bridge=br, gap_target=g, hops=L, n_paths=np,
                             path=" -> ".join(path[:8]), core_nodes=";".join(core),
                             link_quality=quality))
    with (C / "VA50-kopru-bosluk-yollari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["bridge", "gap_target", "hops", "n_paths", "path", "core_nodes", "link_quality"])
        w.writeheader(); w.writerows(rows)
    print("\nbridge -> gap paths:")
    for r in rows:
        print(f"  {r['bridge']} -> {r['gap_target']}: {r['hops']} hops, core={r['core_nodes']}, {r['path'][:100]}")


if __name__ == "__main__":
    main()
