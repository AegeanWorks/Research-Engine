"""VA189 — 7. KURAL 22. UYGULAMA: mek:poliyol_yolu (13 kenar, 9 kaynak;
  8 hakemli + 1 Qeios preprint).
  Denetim SIFIRDAN; poliyol hala 9 kaynakli tek hedef.
  EPMC HTTPS GET ile core abstract dogrulamasi, 4 YENI kaynak:
    40040471 DERLEME, ALDOZ REDUKTAZ -> endojen FRUKTOZ uretimi,
             poliyol yoluNAFLD, fruktoz-urik asit yolu
    39891559 DERLEME, fruktoz-spesifik AGE glukozelizin,
             poliyol yolu kaynakli fruktoz
    40321666 INSAN n=80 T2DM+DR, SORD epigenetik duzenleme,
             miR-320 ile SDH aktivitesi guclu negatif korelasyon
    42511318 SIÇAN, nohut flavonoidleri poliyol yolu AR/SORD'u
             baskiliyor -> mekanizma, tedavi onerisi DEGIL

  -> farkli kaynak 9 -> 13; bayrak TEMIZLENDI. 4 kenar.
  -> artik 12 hakemli + 1 preprint (preprint sayisi sabit).
  Dedup uygulanir. Matris v125. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40040471", "mek:poliyol_yolu", "REVIEW_LINK"),
    ("PMID:39891559", "mek:poliyol_yolu", "REVIEW_LINK"),
    ("PMID:40321666", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42511318", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
]


def sources_of(rows, node):
    out = set()
    for e in rows:
        if e['target'] == node and SRC_RE.match(e['source']):
            out.add(e['source'])
        elif e['source'] == node and SRC_RE.match(e['target']):
            out.add(e['target'])
    return out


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
    with ((C / "VA188-kanonik-v113.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA189-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40040471", "REVIEW", "aldose reductase governs glucose entry into polyol pathway; endogenous fructose production and fructose-uric acid axis in NAFLD", "yes - core-mechanism relevant"])
        w.writerow(["39891559", "REVIEW", "glucoselysine is a fructose-specific AGE formed via polyol-pathway-derived fructose", "yes"])
        w.writerow(["40321666", "HUMAN (80)", "T2DM with/without diabetic retinopathy: miR-320 strongly negatively correlated with SORD activity (r=-0.968)", "yes"])
        w.writerow(["42511318", "RAT", "chickpea flavonoids downregulate aldose reductase and sorbitol dehydrogenase in T2DM", "yes - mechanism, not therapy advice"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA189")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA189-kanonik-v114.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA188-matris-v124.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 22: polyol pathway 9 -> 13 sources (12 peer-reviewed + 1 preprint); "
                "endogenous fructose via aldose reductase and human SORD epigenetics — VA189")
    with (C / "VA189-matris-v125.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA189-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 22)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 4])
        w.writerow(["human_record", "40321666 - n=80, miR-320 vs SORD activity in diabetic retinopathy"])
        w.writerow(["core_mechanism", "40040471 - aldose reductase opens endogenous fructose production from glucose"])
        w.writerow(["preprint_count_unchanged", "1 Qeios preprint among sources; 12 peer-reviewed after this turn"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"polyol sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
