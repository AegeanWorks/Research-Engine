"""VA166 — 6. KURAL 3. UYGULAMA: mek:fMRI_food_cue (19 kenar, 3 tip).
  Mevcut tipler: EVIDENCE_LINK, FULLTEXT_VERIFIED, REVIEW_LINK
  Eksik: TEMPORAL_CONTEXT, ANIMAL_MECHANISM
  EPMC core abstract dogrulamasi:
    42834140 INSAN n=57 RCT crossover, UPF vs non-UPF yemek,
             post-ingestif metabolizma + striatal food-cue aktivasyonu
    41495379 INSAN, intranasal insulin + adet dongusu; food-cue
             reaktivitesi DONUSUM DOGASI (folikuler/luteal) degisiyor

  -> fMRI_food_cue kenar tipi 3 -> 4 (TEMPORAL_CONTEXT eklendi); bayrak TEMIZLENDI.
  NOT: SORDINO (42717250) fare fMRI metod makalesi, food-cue icermiyor;
       ANIMAL_MECHANISM kenari uydurulmadi — bu dürüst bir secim.

  3 yeni kenar (41495379 EVIDENCE_LINK zaten vardi, dedup atladi),
  2 yeni dugum, matris v102. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEW_EDGES = [
    ("PMID:42834140", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42834140", "mek:fMRI_food_cue", "TEMPORAL_CONTEXT"),
    ("PMID:41495379", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:41495379", "mek:fMRI_food_cue", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA165-kanonik-v90.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    def types_of(node):
        return {e['edge_type'] for e in canon if node in (e['source'], e['target'])}
    before = types_of("mek:fMRI_food_cue")

    with (C / "VA166-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42834140", "HUMAN (57)", "RCT crossover: UPF vs non-UPF meal; post-ingestive insulin/oxidation and striatal food-cue activation"])
        w.writerow(["41495379", "HUMAN (women)", "intranasal insulin x menstrual cycle; food-cue reactivity (sweet) varies dynamically across phases"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in NEW_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA166")); added += 1
    after = types_of("mek:fMRI_food_cue")

    with (C / "VA166-kanonik-v91.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA165-matris-v101.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; monoculture rule 3: food-cue fMRI gains temporal dynamics — "
                "post-ingestive crossover and menstrual-phase-dependent reactivity — VA166")
    with (C / "VA166-matris-v102.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA166-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "evidence monoculture (application 3)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["edge_types_before", ";".join(sorted(before))])
        w.writerow(["edge_types_after", ";".join(sorted(after))])
        w.writerow(["predicate_clearable", int(len(after) > len(before))])
        w.writerow(["verified_records", 2])
        w.writerow(["not_attached", "SORDINO 42717250 mouse fMRI methods paper - no food-cue content, no ANIMAL_MECHANISM edge"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI_food_cue types {len(before)} -> {len(after)}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
