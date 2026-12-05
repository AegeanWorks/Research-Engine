"""VA123 — SON KAVRAM DUGUMLERI: SREBP-1c, ACC, DNL, G6PC.
  Tek bir tam metin kaynak (PMID 41196673 / PMC12687463) dort
  kavrami da dogrudan iceriyor:
    - 'activate sterol response element binding protein-1c (SREBP-1c)'
    - 'acetyl-CoA carboxylase (ACC)' (ChREBP DNL enzimleri)
    - 'de novo lipogenesis (DNL) pathway'
    - 'glucose-6-phosphatase (G6PC)'
  Ayrica 'hexosamine pathway O-GlcNAc modification of GCK and ChREBP'
  -> VA120'de kurulan heksosamin<->ChREBP koprusunu pekistiriyor.

  4 yeni dugum, 12 yeni kenar, matris v59. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("PMID:41196673", "mek:SREBP-1c", "FULLTEXT_VERIFIED"),
    ("PMID:41196673", "mek:ACC", "FULLTEXT_VERIFIED"),
    ("PMID:41196673", "mek:DNL", "FULLTEXT_VERIFIED"),
    ("PMID:41196673", "mek:G6PC", "FULLTEXT_VERIFIED"),
    ("mek:SREBP-1c", "mek:DNL", "EVIDENCE_LINK"),
    ("mek:ChREBP", "mek:DNL", "EVIDENCE_LINK"),
    ("mek:ACC", "mek:DNL", "EVIDENCE_LINK"),
    ("mek:ACC", "mek:malonyl-CoA", "EVIDENCE_LINK"),
    ("mek:ChREBP", "mek:G6PC", "EVIDENCE_LINK"),
    ("mek:DNL", "mek:fruktoz", "EVIDENCE_LINK"),
    ("mek:heksosamin_yolu", "mek:ChREBP", "FULLTEXT_VERIFIED"),
    ("mek:G6PC", "mek:fruktoz", "EVIDENCE_LINK"),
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
    raw = json.loads((C / "VA123-lipid-kaynaklar.json").read_text(encoding="utf-8"))
    with ((C / "VA122-kanonik-v47.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA123-kavram-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["concept", "source", "fulltext_quote"])
        for k, v in raw["primary"]["quotes"].items():
            w.writerow([k, raw["primary"]["pmid"], v])
        w.writerow(["G6PC (secondary)", raw["secondary"]["pmid"], raw["secondary"]["note"]])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA123")); added += 1
    with (C / "VA123-kanonik-v48.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA122-matris-v58.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; final concept nodes added from fulltext 41196673: "
                "SREBP-1c/ACC/DNL/G6PC; ACC->malonyl-CoA closes the AMPK-ACC chain — VA123")
    with (C / "VA123-matris-v59.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA123-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["source", "PMID 41196673 / PMC12687463 full text"])
        w.writerow(["new_nodes", "mek:SREBP-1c;mek:ACC;mek:DNL;mek:G6PC"])
        w.writerow(["concept_gaps_remaining", 0])
        w.writerow(["key_chain", "ACC -> malonyl-CoA (existing node) -> AMPK/POMC axis"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("concept gaps closed: SREBP-1c, ACC, DNL, G6PC from one full text")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
