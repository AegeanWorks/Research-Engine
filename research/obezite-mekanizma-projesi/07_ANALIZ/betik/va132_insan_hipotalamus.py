"""VA132 — INSAN HIPOTALAMIK KANITLARI (gliosis + insülin direnci).
  'human NG2-glia' ve 'human tanycyte+fructose challenge' sorgulari
  BOŞ döndü (kongre özetleri disinda kayit yok) -> bu, insan
  mekanizma kanitinin SINIRI olarak kaydedildi.

  Buna karsin hipotalamik gliosis aramasi INSAN kanitlari verdi:
    40240914 Framingham, N=867, MBH T2 sinyali/gliosis
    42258747 insan fMRI, intranasal insulin, arka hipotalamus (21 T2D + 20 kontrol)
    42626467 insan kraniyofaringioma, hipotalamik T2 S1 -> obezite
    42723978 41 MRI çalismasinin sistematik derlemesi
    41596611 obezite beyin düssürücülügü derlemesi, BBB bozulmasi

  Yeni dugum: mek:hipotalamik_gliosis
  10 yeni kenar, 6 yeni dugum, matris v68. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("PMID:40240914", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:40240914", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42258747", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42626467", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:42626467", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42723978", "mek:fMRI_food_cue", "REVIEW_LINK"),
    ("PMID:42723978", "mek:istah_davranis", "REVIEW_LINK"),
    ("PMID:41596611", "mek:BBB", "REVIEW_LINK"),
    ("PMID:41596611", "mek:inflamasyon", "REVIEW_LINK"),
    ("mek:hipotalamik_gliosis", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA131-kanonik-v56.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA132-insan-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "n", "title", "finding"])
        w.writerow(["40240914", "HUMAN", 867, "Hypothalamic Gliosis and CVD Risk (Framingham)",
                    "MBH T2-signal ratio suggests gliosis; associated with BMI/lipid/CVD risk factors"])
        w.writerow(["42258747", "HUMAN", 41, "Hypothalamic insulin resistance localized to posterior hypothalamus",
                    "intranasal insulin fMRI: controls suppressed posterior hypothalamic signal within 5 min; T2D did not"])
        w.writerow(["42626467", "HUMAN", "", "Hypothalamic obesity after craniopharyngioma surgery",
                    "post-op hypothalamic T2 signal increase (inflammation/edema) associated with BMI change"])
        w.writerow(["42723978", "HUMAN (review)", 41, "Brain MRI changes in childhood/adolescent obesity",
                    "systematic review of 41 studies; consistent reward-control imbalance"])
        w.writerow(["41596611", "HUMAN (review)", "", "Neurometabolic consequences of obesity",
                    "neuroinflammation, impaired insulin signaling, BBB disruption"])

    with (C / "VA132-bos-sorgular.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["query", "result", "note"])
        w.writerow(["human NG2 glia leptin resistance obesity", "0 records", "no human NG2-glia/leptin evidence found"])
        w.writerow(["human tanycyte fructose iPSC challenge", "conference abstracts only",
                    "no primary human fructose-challenge tanycyte protocol found"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA132")); added += 1
    with (C / "VA132-kanonik-v57.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA131-matris-v67.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; HUMAN hypothalamic gliosis (Framingham N=867) and insulin resistance "
                "fMRI; NG2/fructose-challenge human routes empty — VA132")
    with (C / "VA132-matris-v68.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA132-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["verified_human_records", 5])
        w.writerow(["new_node", "mek:hipotalamik_gliosis"])
        w.writerow(["empty_human_routes", "NG2-glia/leptin; tanycyte/fructose challenge"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("human hypothalamic evidence: 5 verified; 2 human routes empty")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
