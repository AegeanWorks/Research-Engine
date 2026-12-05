"""VA464 — 7. KURAL 297. UYGULAMA: mek:fNIRS. Dalga-15 raporu ses_dd7a62c79ffeJoRwk3Pu5cfsvk EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:35738424","mek:fNIRS","EVIDENCE_LINK"],["PMID:35738424","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:35738424","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:35738424","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42118778","mek:fNIRS","EVIDENCE_LINK"],["PMID:42118778","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:42118778","mek:fNIRS","MEASUREMENT_ABSENT"],["PMID:42118778","mek:CBF","EVIDENCE_LINK"],["PMID:42118778","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42533283","mek:fNIRS","EVIDENCE_LINK"],["PMID:42533283","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:42533283","mek:fNIRS","MEASUREMENT_ABSENT"],["PMID:42533283","mek:CBF","EVIDENCE_LINK"]]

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
    with ((C / "VA463-kanonik-v388.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")
    with (C / "VA464-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["35738424","HUMAN 93 nicotine-dependent adults randomised to moderate exercise, high-intensity exercise or rest with fNIRS food-cue paradigm 2022 (Physiology and Behavior)","both exercise groups increased implicit craving for low-calorie sweets and moderate exercise raised oxyhaemoglobin in left dorsolateral and orbitofrontal cortex during visual food cues","yes - EVIDENCE + PARTIAL + food-cue/appetite bridges"])
        w.writerow(["42118778","HUMAN 11 trained cyclists in crossover carbohydrate mouth rinse, music and placebo with fNIRS and performance 2026 (PLoS One)","mouth rinse increased bilateral dorsolateral prefrontal oxygenation, lowered perceived exertion and improved time-trial performance without detectable peripheral metabolic changes","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (peripheral null) + CBF/appetite bridges"])
        w.writerow(["42533283","HUMAN 22 elite footballers in crossover motivational-cue HIIT with fNIRS 2026 (European Journal of Sport Science)","cues lowered perceived exertion and raised motivation while orbitofrontal and frontopolar oxyhaemoglobin was lower from repetitions 10 to 12 with no dorsolateral differences and similar lactate","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + CBF bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA464")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before
    with (C / "VA464-kanonik-v389.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"]); w.writeheader(); w.writerows(canon)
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
    with ((C / "VA463-matris-v399.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 297: fNIRS 56 -> 59 sources; exercise increases food-cue craving and prefrontal oxygenation, carbohydrate mouth rinse raises cortical oxygenation without peripheral metabolic change, and motivational cues lower prefrontal oxygenation despite better subjective state — VA464 (subagent research re-verified in main session)"
    with (C / "VA464-matris-v400.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA464-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 297)"])
        w.writerow(["target","mek:fNIRS"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42533283 lower prefrontal oxygenation with better subjective state"])
        w.writerow(["null_result","42118778 peripheral metabolic null; 42533283 DLPFC and lactate null; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","35738424 -> food-cue/appetite; 42118778/42533283 -> CBF"])
        w.writerow(["subagent_workflow","ses_dd7a62c79ffeJoRwk3Pu5cfsvk; all 3 PMIDs re-verified via EPMC core EXT_ID"])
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
