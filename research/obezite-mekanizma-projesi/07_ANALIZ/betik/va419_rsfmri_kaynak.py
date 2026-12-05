""""VAVA419 — 7. KURAL 252. UYGULAMA: mek:RS_fMRI (48 kaynak).
  Denetim SIFIRDAN; dalga-8 RS-fMRI raporu (ses_dd816167dffegoUlhuPzB5xvXB) EPMC core ile dogrulandi. 41532333 dinamik FC, 42170361 sıçan ALFF, 32267660 istirahat vsように cue ters-yön. 42170361 uc HTTP 503 sonrasi dogrulandi.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:41532333","mek:RS_fMRI","EVIDENCE_LINK"],["PMID:41532333","mek:RS_fMRI","PARTIAL_MEASUREMENT"],["PMID:41532333","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42170361","mek:RS_fMRI","EVIDENCE_LINK"],["PMID:42170361","mek:RS_fMRI","ANIMAL_MECHANISM"],["PMID:42170361","mek:RS_fMRI","PARTIAL_MEASUREMENT"],["PMID:42170361","mek:istah_davranis","EVIDENCE_LINK"],["PMID:32267660","mek:RS_fMRI","EVIDENCE_LINK"],["PMID:32267660","mek:RS_fMRI","PARTIAL_MEASUREMENT"],["PMID:32267660","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:32267660","mek:istah_davranis","EVIDENCE_LINK"]]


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
    with ((C / "VA418-kanonik-v343.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA419-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41532333","HUMAN 83 adults with obesity and 40 normal-weight controls with dynamic functional network connectivity rs-fMRI 2026 (Diabetes Obesity & Metabolism)","sliding-window analysis yielded three connectivity states, obesity showed stronger default-mode, attention and visual coupling with longer dwell time and fewer transitions, uncontrolled eating correlated with maladaptive states and cognitive restraint negatively with integrative states","yes - EVIDENCE + PARTIAL_MEASUREMENT + appetite bridge"])
        w.writerow(["42170361","RAT 40 Wistar males on high-fat high-sucrose diet split into obese and obesity-resistant with ALFF fMRI and OGTT 2026 (Metabolism Open)","obese rats showed persistent hyperphagia, elevated triglycerides, TyG index and leptin, impaired glucose tolerance and heavier organs, with hindbrain to retrosplenial cortex circuit remodelling coupled to systemic metabolic burden","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + appetite bridge (hindbrain, not hypothalamic)"])
        w.writerow(["32267660","HUMAN 122 overweight or obese adults scanned at rest and during high-calorie food-cue task with seed-based connectivity 2020 (Psychosomatic Medicine)","for every seed higher BMI was associated with stronger functional connectivity during food-cue viewing but weaker connectivity at rest, a clear sign reversal across the two compartments; cue modulation clustered in default mode and rest modulation in frontostriatal networks","yes - EVIDENCE + PARTIAL (mixed rest plus task) + counter-direction + food-cue/appetite bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA419")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA419-kanonik-v344.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA418-matris-v354.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 252: RS-fMRI 48 -> 51 sources; obesity reduces dynamic connectivity flexibility with eating-behaviour correlations, high-fat high-sucrose diet remodels hindbrain-retrosplenial circuitry in obese but not resistant rats, and BMI-food-cue connectivity sign reverses relative to rest — VA419 (subagent research re-verified in main session)"
    with (C / "VA419-matris-v355.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA419-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 252)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","32267660 BMI-connectivity sign reversed between rest and cue; 42170361 obese versus obesity-resistant phenotypes diverged"])
        w.writerow(["null_result","No hypothalamic or CBF readout in these RS-fMRI records; 32267660 mixed rest plus task design"])
        w.writerow(["bridges","41532333/42170361/32267660 -> appetite; 32267660 -> food-cue fMRI"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd816167dffegoUlhuPzB5xvXB; all 3 PMIDs re-verified in main session, 42170361 after three HTTP 503 retries"])
        w.writerow(["already_in_graph","preprints PPR1374921/PPR1364787, review 42834263, EEG 41807824 and task-PPI 36056618 excluded"])
        w.writerow(["human_triad","human and rat resting-state fMRI; no hypothalamic fructose plus appetite/leptin in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS_fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
