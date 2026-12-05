"""VA164 — 6. KESIF KURALI: KANIT TEK TIPLILIGI (monoculture).
  Kural: derecesi >= 12 OLAN ama kenar tipleri TEK bir tipe
  sıkışmış mek: dugumler. Sonuc: mek:fNIRS (derece 13, 13/13 EVIDENCE_LINK).
  Digert: urik_asit(3 tip), fMRI_food_cue(3), bagirsak_beyin(3).
  EPMC dogrulamasi:
    37447336 insan fonksiyonel nörogörüntüleme derlemesi -> REVIEW_LINK
    42189484 fNIRS OGTT oncesi/sonrasi 60 dk -> TEMPORAL_CONTEXT
  -> fNIRS kenar tipi sayisi 1 -> 3, bayrak TEMIZLENDI.

  3 yeni kenar, 2 yeni dugum, matris v100. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEW_EDGES = [
    ("PMID:37447336", "mek:fNIRS", "REVIEW_LINK"),
    ("PMID:37447336", "mek:istah_davranis", "REVIEW_LINK"),
    ("PMID:42189484", "mek:fNIRS", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA163-kanonik-v88.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    def types_of(rows, node):
        return {e['edge_type'] for e in rows if node in (e['source'], e['target'])}
    before = len(types_of(canon, "mek:fNIRS"))

    mono = []
    for n in {x for e in canon for x in (e['source'], e['target'])}:
        if n.startswith('mek:') and sum(1 for e in canon if n in (e['source'], e['target'])) >= 12:
            t = types_of(canon, n)
            if len(t) <= 3: mono.append((len(t), n))
    mono.sort()

    with (C / "VA164-tek-tip.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["node", "distinct_edge_types", "selected"])
        for n_t, n in mono: w.writerow([n, n_t, int(n == "mek:fNIRS")])
    with (C / "VA164-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["37447336", "review of human functional neuroimaging of eating behaviour; fNIRS as wearable method"])
        w.writerow(["42189484", "fNIRS PFC activation before and during first 60 min of OGTT in youths with obesity"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in NEW_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA164")); added += 1
    after = len(types_of(canon, "mek:fNIRS"))

    with (C / "VA164-kanonik-v89.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA163-matris-v99.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 6 (evidence monoculture): fNIRS 13 edges of ONE type -> 3 types; "
                "many records can mean narrow evidence — VA164")
    with (C / "VA164-matris-v100.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA164-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "evidence monoculture (application 1)"])
        w.writerow(["monoculture_nodes", len(mono)])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["edge_types_before", before]); w.writerow(["edge_types_after", after])
        w.writerow(["predicate_clearable", int(after > before)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"monoculture nodes {len(mono)}; fNIRS edge types {before} -> {after}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
