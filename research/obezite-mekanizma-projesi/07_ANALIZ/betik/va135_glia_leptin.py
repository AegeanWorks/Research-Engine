"""VA135 — ASTROSIT/LEPTIN + GLIA INFLAMMAGING KATMANI.
  42509824 leptin sekresyon paternleri review -> TEMPORAL_CONTEXT
  42722379 hipotalamik inflammaging: mikroglia, astrosit, tanycit, NSC
  42453293 hipotalamik astrosit glukoz algilama
  42985128 astrosit / BBB butunlugu / obezite
  42401161 tanycit Tau mekigi + metabolik/neuroendokrin rolu

  14 yeni kenar, 5 yeni dugum, matris v71. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42509824": [("mek:leptin", "REVIEW_LINK"),
                 ("mek:POMC-AgRP", "REVIEW_LINK"),
                 ("mek:istah_davranis", "REVIEW_LINK"),
                 ("mek:leptin", "TEMPORAL_CONTEXT")],
    "42722379": [("mek:mikroglia", "REVIEW_LINK"), ("mek:astrosit", "REVIEW_LINK"),
                 ("mek:tanycit", "REVIEW_LINK"), ("mek:hipotalamik_gliosis", "REVIEW_LINK")],
    "42453293": [("mek:astrosit", "REVIEW_LINK"), ("mek:hipotalamus", "REVIEW_LINK")],
    "42985128": [("mek:astrosit", "REVIEW_LINK"), ("mek:BBB", "REVIEW_LINK")],
    "42401161": [("mek:tanycit", "REVIEW_LINK"), ("mek:CVO", "REVIEW_LINK")],
}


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
    with ((C / "VA134-kanonik-v59.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA135-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "type", "title", "finding"])
        w.writerow(["42509824", "REVIEW", "Secretion Patterns of Leptin",
                    "leptin via autocrine/paracrine/neurohumoral hypothalamic-melanocortin axis; dietary control/exercise change leptin levels"])
        w.writerow(["42722379", "REVIEW", "Hypothalamic Inflammaging",
                    "microglia, astrocytes, tanycytes and NSCs acquire senescence phenotypes disrupting glucose sensing and insulin responsiveness"])
        w.writerow(["42453293", "REVIEW", "Astrocytes in systemic glucose regulation",
                    "hypothalamic astrocytes sense glucose and modulate glucose homeostasis"])
        w.writerow(["42985128", "REVIEW", "Astrocytes in obesity hypertension",
                    "astrocytes control glutamate, ions, inflammatory signaling, energy metabolism, BBB integrity"])
        w.writerow(["42401161", "REVIEW", "Tanycytic shuttle in neurodegeneration",
                    "tanycytes transport CSF Tau to blood; fragmented in AD; maintain metabolic/neuroendocrine pathways"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA135")); added += 1
    with (C / "VA135-kanonik-v60.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); c = []
        while q:
            u = q.popleft(); c.append(u)
            for v in adj[u]:
                if v not in seen: seen.add(v); q.append(v)
        comps.append(len(c))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA134-matris-v70.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; leptin secretion patterns review adds TEMPORAL_CONTEXT; "
                "hypothalamic inflammaging unifies microglia/astrocyte/tanycyte — VA135")
    with (C / "VA135-matris-v71.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA135-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["verified_records", 5])
        w.writerow(["all_reviews", len(VERIFIED)])
        w.writerow(["temporal_context_source", "PMID 42509824 leptin secretion patterns"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"glia/leptin layer: {len(VERIFIED)} verified reviews, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
