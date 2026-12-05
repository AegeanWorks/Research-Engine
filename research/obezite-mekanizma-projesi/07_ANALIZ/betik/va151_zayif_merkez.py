"""VA151 — 3. KESIF KURALI: ZAYIF KANITLI MERKEZ dugumler.
  Kural: derecesi >= 5 OLAN ama HIC FULLTEXT_VERIFIED kenari
  TASIMAYAN mek: dugumlerini bul. Sonuc:
    inflamasyon(26), bagirsak_beyin(16), fNIRS(9),
    PET(8), urik(7), CB1(6), STAT3(5), RS_fMRI(5), NG2(5)
  -> en yuksek dereceli: mek:inflamasyon (26, 0 fulltext).

  EPMC aramasi 3 yeni derleme dogruladi; hepsi REVIEW_LINK.
  BULGU: bu merkezin genisligi, derin tam-metin kanitindan
  degil cok sayida genel derleme/absans kenarindan geliyor.

  4 yeni kenar, 3 yeni dugum, matris v87. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "43028163": [("mek:inflamasyon", "REVIEW_LINK")],
    "43047723": [("mek:inflamasyon", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "42796935": [("mek:inflamasyon", "REVIEW_LINK")],
}
QUERY_ISSUES = "several EPMC queries returned HTTP 503; route failure, not evidence of absence"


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
    with ((C / "VA150-kanonik-v75.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    deg = defaultdict(set); fv = defaultdict(int)
    for e in canon:
        for n in (e['source'], e['target']):
            deg[n].add(e['source'] if e['target'] == n else e['target'])
            if e['edge_type'] == 'FULLTEXT_VERIFIED': fv[n] += 1
    weak = sorted([(len(v), n) for n, v in deg.items()
                   if n.startswith('mek:') and len(v) >= 5 and fv[n] == 0], reverse=True)

    with (C / "VA151-zayif-merkez.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["node", "degree", "fulltext_edges", "selected"])
        for d, n in weak: w.writerow([n, d, 0, int(n == "mek:inflamasyon")])

    with (C / "VA151-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["43028163", "cardiometabolic immune-injury biomarkers review: distinction between inherited susceptibility and acquired responses"])
        w.writerow(["43047723", "ultra-processed foods: gut dysbiosis, inflammation, oxidative stress, metabolic dysfunction"])
        w.writerow(["42796935", "grape bioactives: anti-inflammatory/immunomodulatory effects in cardiometabolic health"])
        w.writerow(["QUERY_ISSUE", QUERY_ISSUES])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA151")); added += 1
    with (C / "VA151-kanonik-v76.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA150-matris-v86.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; weak-evidence-hub rule selected inflammation (degree 26, zero "
                "fulltext edges); breadth from reviews/absence edges, not primary measurements — VA151")
    with (C / "VA151-matris-v87.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA151-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["new_rule", "high-degree mechanism nodes with zero FULLTEXT_VERIFIED edges"])
        w.writerow(["weak_hubs", len(weak)])
        w.writerow(["selected", "mek:inflamasyon (degree 26)"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["query_issues", QUERY_ISSUES])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"weak-hub audit: {len(weak)} nodes; selected inflammation (26 edges, 0 fulltext)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
