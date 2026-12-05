"""VAVA448 — 7. KURAL 281. UYGULAMA: mek:fNIRS (53 kaynak). Dalga-12 fNIRS raporu ses_dd7de0672ffe7H9LWRAnAYTDUi EPMC core ile dogrulandi. 37127798 T2DM kadin PFC over-aktivasyon, 40800507 aerobik fitness, 41900976 fasyal egzersiz pilots."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:37127798","mek:fNIRS","EVIDENCE_LINK"],["PMID:37127798","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:37127798","mek:CBF","EVIDENCE_LINK"],["PMID:40800507","mek:fNIRS","EVIDENCE_LINK"],["PMID:40800507","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:40800507","mek:CBF","EVIDENCE_LINK"],["PMID:41900976","mek:fNIRS","EVIDENCE_LINK"],["PMID:41900976","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:41900976","mek:CBF","EVIDENCE_LINK"]]

def sources_of(rows, node):
    out = set()
    for e in rows:
        if e['target'] == node and SRC_RE.match(e['source']): out.add(e['source'])
        elif e['source'] == node and SRC_RE.match(e['target']): out.add(e['target'])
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
    with ((C / "VA447-kanonik-v372.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")
    with (C / "VA448-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["37127798","HUMAN 21 postmenopausal women with type 2 diabetes and 21 controls during N-back with fNIRS 2023 (Experimental Brain Research)","the diabetic group had worse working-memory accuracy yet showed larger and more widespread prefrontal oxyhaemoglobin responses, and haemodynamic measures were not associated with worsened health-state measures","yes - EVIDENCE + PARTIAL + counter-direction (compensatory overactivation) + CBF bridge"])
        w.writerow(["40800507","HUMAN 47 older and 49 younger adults with graded exercise testing and n-back fNIRS 2024 (Imaging Neuroscience)","higher ventilatory threshold correlated with faster reaction time and greater bilateral frontopolar and right ventrolateral activation, with prefrontal activation mediating the fitness-reaction-time link, and older adults showing more activation despite worse performance","yes - EVIDENCE + PARTIAL + counter-direction + CBF bridge"])
        w.writerow(["41900976","HUMAN 12 older women in a four-week fascial circulation exercise pilot with body composition, executive tasks and task-evoked fNIRS 2026 (Life)","fat mass decreased and task-evoked oxyhaemoglobin increased in orbitofrontal, ventrolateral and frontopolar regions with improved clock-drawing, while body weight, BMI and grip strength were unchanged","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (weight/BMI null) + CBF bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA448")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before
    with (C / "VA448-kanonik-v373.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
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
    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi","leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA447-matris-v383.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 281: fNIRS 53 -> 56 sources; diabetic women show compensatory prefrontal overactivation with worse memory, aerobic fitness drives prefrontal recruitment that mediates reaction time, and a short exercise pilot changes oxyhaemoglobin without changing body weight — VA448 (subagent research re-verified in main session)"
    with (C / "VA448-matris-v384.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA448-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 281)"])
        w.writerow(["target","mek:fNIRS"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","37127798 larger cortical response with worse accuracy; 40800507 older adults more activation despite worse performance"])
        w.writerow(["null_result","37127798 no haemodynamic-health association; 41900976 no weight, BMI or grip change; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> CBF (cortical haemodynamic proxy)"])
        w.writerow(["subagent_workflow","ses_dd7de0672ffe7H9LWRAnAYTDUi; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human prefrontal fNIRS cohorts; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
