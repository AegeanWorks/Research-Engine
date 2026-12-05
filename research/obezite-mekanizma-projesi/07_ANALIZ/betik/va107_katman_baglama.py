"""VA107 — 7 izole katman dugumu (VA106) LEDGER'IN KENDI BOSLUK KAYITLARI:
  'FRUKTOZ -> HIPOTALAMIK [X] KANALI BOS' (iddia 2712-2746).
  Bunlari mek:fruktoz ve mek:hipotalamus'a MEASUREMENT_ABSENT kenariyla
  bagla — kanit degil, EKSIKLIGIN KENDISI. Uydurma kenar yok.

14 yeni kenar, matris v43. Ledger'a YAZMAZ.
"""
import csv
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

LAYERS = [
    ("katman:AKR1B10", "2737"),
    ("katman:DGAT", "2742"),
    ("katman:FOXA2", "2772"),
    ("katman:GLS", "2732"),
    ("katman:TFE3", "2782"),
    ("katman:TMAO", "2712"),
    ("katman:seipin", "2697"),
]


def components(adj):
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); comp = []
        while q:
            u = q.popleft(); comp.append(u)
            for v in sorted(adj[u]):
                if v not in seen: seen.add(v); q.append(v)
        comps.append(sorted(comp))
    return comps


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
            for v in pred[w]: delta[v] += (sigma[v]/sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v]/2.0, 3) for v in bet}


def main():
    with ((C / "VA105-kanonik-v31.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for layer, claim in LAYERS:
        for src in ("mek:fruktoz", "mek:hipotalamus"):
            key = (src, layer, "MEASUREMENT_ABSENT")
            if key not in existing:
                canon.append(dict(source=src, target=layer, edge_type="MEASUREMENT_ABSENT", origin="VA107:"+claim))
                added += 1
    with (C / "VA107-kanonik-v32.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA107-katman-baglari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["layer","ledger_claim","edge_type","meaning"])
        for layer, claim in LAYERS:
            w.writerow([layer, claim, "MEASUREMENT_ABSENT", "ledger gap record: fructose+hypothalamic channel EMPTY"])

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    comps = components(adj)
    comps.sort(key=len, reverse=True)
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA106-matris-v42.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (f"TRIAD_EVIDENCE; 7 gap-layer nodes attached as absence branches; "
                                           f"components={len(comps)} — VA107")
    with (C / "VA107-matris-v43.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA107-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["layers_attached",len(LAYERS)]); w.writerow(["absence_edges_added",added])
        w.writerow(["components_before",13]); w.writerow(["components_after",len(comps)])
        w.writerow(["largest_component",len(comps[0])])
        w.writerow(["edges",len(canon)]); w.writerow(["nodes",len(adj)])
        w.writerow(["new_human_triads",0]); w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"7 ledger gap-layers attached as ABSENCE branches ({added} edges)")
    print(f"components 13 -> {len(comps)}; largest={len(comps[0])}; edges={len(canon)} nodes={len(adj)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
