"""VA156 — ZAYIF-MERKEZ KURALI 6. UYGULAMA: mek:CB1 (6, 0 fulltext).
  4 kayit dogrulandi, 9 kenar eklendi:
    40349341 fare, cok-doku tek-hucre: HIPOTALAMIK NORONLAR
             FRUKTOZA DUYARLI; HFHS'a adiposit/makrofaj yaniti
    39941025 fare, binge eating/obezitede mesolimbik ECS
    41760917 63 preclinical+insan calisma CB1R meta-analizi
    42513202 PEA (endokannabinoid-benzeri lipid) obezite derlemesi

  9 yeni kenar, 4 yeni dugum, matris v92. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "40349341": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM"),
                 ("mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM")],
    "39941025": [("mek:CB1", "ANIMAL_MECHANISM"), ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "41760917": [("mek:CB1", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK")],
    "42513202": [("mek:CB1", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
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
    with ((C / "VA155-kanonik-v80.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA156-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["40349341", "MOUSE", "multi-tissue scRNA-seq: hypothalamic neurons fructose-sensitive; HFHS acts on adipose progenitors/macrophages; both remodel hypothalamic synapses"])
        w.writerow(["39941025", "RAT", "binge eating vs obesity differentially alter mesolimbic endocannabinoid system (NAc/DS/VTA/RMTg)"])
        w.writerow(["41760917", "META-ANALYSIS (63)", "CB1R inverse agonists and CBD reduce intake; CB1R agonists increase it"])
        w.writerow(["42513202", "REVIEW", "palmitoylethanolamide (PEA) in human and animal obesity; inflammation link"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA156")); added += 1
    with (C / "VA156-kanonik-v81.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA155-matris-v91.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; multi-tissue scRNA-seq confirms fructose-sensitive hypothalamic "
                "neurons; CB1 hub linked to intake via 63-study meta-analysis — VA156")
    with (C / "VA156-matris-v92.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA156-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 6)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["key_finding", "hypothalamic neurons fructose-sensitive (40349341 scRNA-seq)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CB1 hub: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
