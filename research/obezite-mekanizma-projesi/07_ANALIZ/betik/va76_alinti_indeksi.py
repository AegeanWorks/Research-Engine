"""VA76 — Alinti-indeks cakismasi: VA75'te NON_ANSWER olan CITES sorgusu
OpenAlex'te cozuldu (W1854089373, cited_by_count=136). Semantic Scholar ve
OpenAlex 'citing works' sorgulari 429 (rate limit — yokluk degil).

OpenAlex kimligini TRIAD_EVIDENCE studiesi iddia:2091'e baglar; kanonik grafi
ve matris v12'yi yeniden uretir. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

SEARCHES = [
    dict(n=32, endpoint="Europe PMC CITES:PMC4443321", result="0 hits", verdict="NON_ANSWER",
         note="PMID anahtariyla ayni sonuc (VA75 #30) — Europe PMC alinti indeksi bu makale icin bos"),
    dict(n=33, endpoint="Semantic Scholar /paper/PMID:25941364/citations", result="HTTP 429", verdict="RATE_LIMIT",
         note="Oran siniri — alinti yoklugu degil, cevap alinamadi"),
    dict(n=34, endpoint="OpenAlex /works/doi:10.1073/pnas.1503358112", result="W1854089373; cited_by_count=136",
         verdict="INDEX_CONFLICT_RESOLVED",
         note="Europe PMC CITES=0 iken OpenAlex 136 alinti gosteriyor → NON_ANSWER kismen cozuldu"),
    dict(n=35, endpoint="OpenAlex /works?filter=cites:W1854089373 (+leptin/hypothalamus)", result="HTTP 429",
         verdict="RATE_LIMIT", note="136 alintinin icerigi incelenemedi — yokluk kaniti DEGIL"),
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
            for v in pred[w]: delta[v] += (sigma[v]/sigma[w]) * (1 + delta[w])
            if w != s: bet[w] += delta[w]
    return {v: round(bet[v]/2.0, 3) for v in bet}


def main():
    with (C / "VA76-arama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["n","endpoint","result","verdict","note"])
        w.writeheader(); w.writerows(SEARCHES)

    with ((C / "VA75-kanonik-v2.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    new_edge = dict(source="OPENALEX:W1854089373", target="iddia:2091",
                    edge_type="EVIDENCE_LINK", origin="VA76")
    # ayni kenar varsa tekrar ekleme
    if new_edge not in canon:
        canon.append(new_edge)
    with (C / "VA76-kanonik-v3.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA75-matris-v11.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; OpenAlex W1854089373 (136 citations); +2 registry near-miss"
    with (C / "VA76-matris-v12.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA76-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["searches_this_turn", len(SEARCHES)])
        w.writerow(["rate_limited", sum(1 for s in SEARCHES if s["verdict"] == "RATE_LIMIT")])
        w.writerow(["non_answers", sum(1 for s in SEARCHES if s["verdict"] == "NON_ANSWER")])
        w.writerow(["index_conflict_resolved", "Europe PMC CITES=0 vs OpenAlex cited_by_count=136"])
        w.writerow(["canonical_edges", len(canon)])
        w.writerow(["map_nodes", len(adj)])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"searches: {len(SEARCHES)} | canonical {len(canon)} edges / {len(adj)} nodes")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
