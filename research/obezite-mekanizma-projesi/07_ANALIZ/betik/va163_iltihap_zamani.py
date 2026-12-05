"""VA163 — 5. KURAL 2. UYGULAMA: mek:inflamasyon (derece 35, 0 zaman kenari).
  4 kayit dogrulandi, 9 kenar eklendi:
    42345444 (VA162'de dogrulandi) HFD 1/3/14/28 gun kemokin profili
    42390646 TgF344-AD sican, ERKEN AD'de hipotalamik Abeta40/42
    42867481 3xTg-AD, 12 AY boylamsam SG/C WD, bilis + patoloji
    42780954 INSAN GDM n=400, beslenme mudahalesi oncesi/sonrasi
             TNF-a / IL-6 / adiponektin

  -> inflamasyon ZAMAN kenari 0 -> 4; kural bayragi temizlendi.

  9 yeni kenar, 3 yeni dugum, matris v99. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEW_EDGES = [
    ("PMID:42345444", "mek:inflamasyon", "TEMPORAL_CONTEXT"),
    ("PMID:42390646", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42390646", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42390646", "mek:inflamasyon", "TEMPORAL_CONTEXT"),
    ("PMID:42867481", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42867481", "mek:inflamasyon", "TEMPORAL_CONTEXT"),
    ("PMID:42867481", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42780954", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42780954", "mek:inflamasyon", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA162-kanonik-v87.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    def tc(node):
        return sum(1 for e in canon if e['edge_type'] == 'TEMPORAL_CONTEXT' and node in (e['source'], e['target']))
    before = tc("mek:inflamasyon")

    with (C / "VA163-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42345444", "MOUSE", "HFD 1/3/14/28 days: hypothalamic chemokine profile evolves with duration"])
        w.writerow(["42390646", "RAT", "hypothalamic Abeta40/42 detectable in EARLY AD, associated with energy-homeostasis alterations"])
        w.writerow(["42867481", "MOUSE", "3xTg-AD, 12-month longitudinal sleeve gastrectomy vs Western diet; cognition and pathology"])
        w.writerow(["42780954", "HUMAN (400)", "GDM nutritional intervention: TNF-alpha, IL-6, adiponectin before/after"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in NEW_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA163")); added += 1
    after = tc("mek:inflamasyon")

    with (C / "VA163-kanonik-v88.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA162-matris-v98.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 5 application 2: inflammation temporal gap closed — "
                "1/3/14/28-day chemokine course, early-AD amyloid, 12-month and human before/after — VA163")
    with (C / "VA163-matris-v99.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA163-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "highest-degree node with zero TEMPORAL_CONTEXT (application 2)"])
        w.writerow(["target", "mek:inflamasyon"])
        w.writerow(["temporal_edges_before", before]); w.writerow(["temporal_edges_after", after])
        w.writerow(["predicate_clearable", int(after > before)])
        w.writerow(["verified_records", 4])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"inflammation TEMPORAL_CONTEXT {before} -> {after}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
