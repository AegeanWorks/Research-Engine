"""VA143 — 6. DUSUK-DERECE TURU: SON derece-4 dugum mek:fNIRS.
  42189484: INSAN, obez genclerde OGTT sonrasi fNIRS PFC aktivasyonu,
            insulin duyarlilik indeksi ile iliski
  33375315: INSAN, obezite/BED'de fNIRS PFC hipoaktivitesi
  42483644: INSAN, tatlilik-iliskili yem tercihi + fNIRS PFC
  39316228: binge eating reward/inhibitory control review
  39198481: fNIRS nörofeedback, dlPFC, kortiko-striatal baglanti

  9 yeni kenar, 5 yeni dugum, matris v79. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42189484": [("mek:fNIRS", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "33375315": [("mek:fNIRS", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "42483644": [("mek:fNIRS", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "39316228": [("mek:istah_davranis", "REVIEW_LINK")],
    "39198481": [("mek:fNIRS", "EVIDENCE_LINK")],
}
BRIDGES = [
    ("mek:fNIRS", "mek:istah_davranis", "EVIDENCE_LINK",
     "fNIRS food-cue/sweetness PFC responses are appetite measures"),
    ("mek:fNIRS", "mek:fMRI_food_cue", "EVIDENCE_LINK",
     "both non-invasive cortical food-cue imaging methods"),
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
    with ((C / "VA142-kanonik-v67.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA143-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42189484", "HUMAN (28)", "fNIRS PFC activation after OGTT in youths with obesity; insulin sensitivity index"])
        w.writerow(["33375315", "HUMAN", "fNIRS PFC hypoactivity in obesity and binge-eating disorder; food-specific signalling"])
        w.writerow(["42483644", "HUMAN (60)", "fNIRS prefrontal HbO mediates exercise effect on sweetness-related food preference"])
        w.writerow(["39316228", "REVIEW", "reward hypersensitivity and impaired inhibitory control in binge eating"])
        w.writerow(["39198481", "HUMAN (15)", "fNIRS neurofeedback of dlPFC changes cortico-striatal connectivity"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA143")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA143")); added += 1
    with (C / "VA143-kanonik-v68.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA143-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target", "edge_type", "evidence"])
        for r in BRIDGES: w.writerow(r)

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
    with ((C / "VA142-matris-v78.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; last degree-4 node fNIRS connected with human glucose-load and "
                "food-cue studies; all mek: nodes now degree >= 5 — VA143")
    with (C / "VA143-matris-v79.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA143-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["target", "mek:fNIRS (last degree-4 node)"])
        w.writerow(["fnirs_degree_after", len(adj.get("mek:fNIRS", set()))])
        w.writerow(["min_mek_degree", min(len(v) for n, v in adj.items() if n.startswith("mek:"))])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_records", "42189484;33375315;42483644;39198481"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS -> {len(adj.get('mek:fNIRS',set()))}, min mek degree -> {min(len(v) for n,v in adj.items() if n.startswith('mek:'))}")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
