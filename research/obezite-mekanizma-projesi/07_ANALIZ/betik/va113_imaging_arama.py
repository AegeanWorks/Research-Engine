"""VA113 — GORUNTULEME TERIMLI AND-ARAMALARI (VA110'un CNS kolunu dogrudan test).
  'hypothalamus' kosulu kaldirildi, yerine goruntuleme terimleri konuldu:
    fructose AND leptin AND fMRI                 -> 2
    fructose AND leptin AND neuroimaging         -> 0
    fructose AND leptin AND 'cerebral blood flow'-> 1
    fructose AND leptin AND 'brain imaging'      -> 2
  Tek yeni eser PMID 33535094: EPMC core abstract sukraloz/karbonhidrat
  yeniden-analizi; fruktoz+leptin+beyin ölçümü icermiyor -> NEAR_MISS_PROTOCOL.
  Sonuc: INSAN fruktoz+leptin+goruntuleme birincil protokolu = 0.

2 yeni kenar, 1 yeni dugum, matris v49. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEAR_MISS = "33535094"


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
    raw = json.loads((C / "VA113-openalex-imaging-and-raw.json").read_text(encoding="utf-8"))
    searches = raw["searches"]
    union = {}
    for s in searches:
        for w in s["works"]:
            union[w["pmid"] or w["doi"] or w["title"]] = w

    with ((C / "VA112-kanonik-v37.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])
    have_pmids = {n[5:] for n in have if n.startswith("PMID:")}
    new_pmids = sorted({w["pmid"] for w in union.values() if w["pmid"] and w["pmid"] not in have_pmids})

    with (C / "VA113-imaging-arama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["query", "hits", "pmids", "titles"])
        for s in searches:
            w.writerow([s["query"], s["count"],
                        ";".join(x["pmid"] for x in s["works"]),
                        " | ".join(x["title"] for x in s["works"])])
        w.writerow(["UNIQUE", len(union), ";".join(sorted(union)), ""])
        w.writerow(["NEW_TO_GRAPH", len(new_pmids), ";".join(new_pmids), ""])

    with (C / "VA113-yakinsama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "title", "verdict", "evidence"])
        w.writerow([NEAR_MISS,
                    "Low-Calorie Sweeteners with Carbohydrate Do Not Impair Insulin Sensitivity in Humans: Re-analysis Highlighting the Importance of the Comparator",
                    "NEAR_MISS_PROTOCOL",
                    "EPMC core abstract: re-analysis of Dalenberg et al.; sucralose + carbohydrate, "
                    "insulin sensitivity — no primary fructose+leptin+brain measurement"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for tgt in ("mek:leptin", "mek:fruktoz"):
        key = ("PMID:" + NEAR_MISS, tgt, "NEAR_MISS_PROTOCOL")
        if key not in existing:
            canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA113")); added += 1
    with (C / "VA113-kanonik-v38.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA112-matris-v48.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; imaging-term AND-searches (fMRI/neuroimaging/CBF/brain imaging): "
                "0 human fructose+leptin+brain primary protocol; 1 sucralose re-analysis near-miss — VA113")
    with (C / "VA113-matris-v49.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA113-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        for s in searches: w.writerow([s["query"].replace(',', '+'), s["count"]])
        w.writerow(["unique_works", len(union)])
        w.writerow(["new_to_graph", len(new_pmids)])
        w.writerow(["human_fructose_leptin_imaging_protocols", 0])
        w.writerow(["near_miss_verified", NEAR_MISS])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("imaging searches:", {s["query"]: s["count"] for s in searches})
    print(f"unique={len(union)} new={len(new_pmids)} human_fructose_leptin_imaging=0")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
