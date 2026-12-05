"""VAVA447 — 7. KURAL 280. UYGULAMA: mek:fMRI_food_cue (53 kaynak). Dalga-12 gida-cue raporu ses_dd7de231cffeZ20CNbkaFktIOE EPMC core ile dogrulandi. 31668385 GLP-1 x DLPFC etkilesimi, 26909313 GLP-1/insulin ayrismasi, 36056618 hipotalamik FC ac/tok."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:31668385","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:31668385","mek:fMRI_food_cue","PARTIAL_MEASUREMENT"],["PMID:31668385","mek:fMRI_food_cue","MEASUREMENT_ABSENT"],["PMID:31668385","mek:istah_davranis","EVIDENCE_LINK"],["PMID:26909313","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:26909313","mek:fMRI_food_cue","PARTIAL_MEASUREMENT"],["PMID:26909313","mek:istah_davranis","EVIDENCE_LINK"],["PMID:36056618","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:36056618","mek:fMRI_food_cue","PARTIAL_MEASUREMENT"],["PMID:36056618","mek:hipotalamus","EVIDENCE_LINK"],["PMID:36056618","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA446-kanonik-v371.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")
    with (C / "VA447-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["31668385","HUMAN obese adults in a 27-month weight-loss maintenance study with food-cue fMRI and circulating GLP-1 2019 (Molecular Metabolism)","neither GLP-1 level nor dorsolateral prefrontal cue response alone predicted weight change, but their concurrent interaction strongly did, with weight loss when both responses co-occurred","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (single predictors) + appetite bridge"])
        w.writerow(["26909313","HUMAN 24 lean and obese volunteers with 75 g OGTT and food-cue fMRI 2015 (Molecular Metabolism)","rising GLP-1 correlated negatively with orbitofrontal cue activity independent of insulin and glucose, while postprandial insulin tracked orbitofrontal activation only in lean subjects, showing preserved GLP-1 sensitivity with brain insulin resistance in obesity","yes - EVIDENCE + PARTIAL + counter-direction + appetite bridge"])
        w.writerow(["36056618","HUMAN 107 adults viewing high versus low calorie cues fasted and sated in a multicentre study 2023 (Human Brain Mapping)","sated hypothalamus showed higher connectivity with caudate, insula and inferior frontal gyrus, and a hunger-by-BMI interaction appeared in dorsolateral prefrontal cortex favouring normal-weight over overweight when fasted","yes - EVIDENCE + PARTIAL + counter-direction + hypothalamus/appetite bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA447")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before
    with (C / "VA447-kanonik-v372.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA446-matris-v382.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 280: food-cue fMRI 53 -> 56 sources; GLP-1 and prefrontal cue response jointly predict weight loss, GLP-1 sensitivity persists while brain insulin resistance appears in obesity, and hunger state reshapes hypothalamic connectivity by BMI — VA447 (subagent research re-verified in main session)"
    with (C / "VA447-matris-v383.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA447-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 280)"])
        w.writerow(["target","mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","26909313 GLP-1 sensitivity preserved despite insulin resistance; 36056618 hunger-by-BMI interaction reversed by weight status"])
        w.writerow(["null_result","31668385 neither GLP-1 nor DLPFC response alone predicted weight change; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> appetite; 36056618 -> hypothalamus"])
        w.writerow(["subagent_workflow","ses_dd7de231cffeZ20CNbkaFktIOE; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human food-cue neuroimaging; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"fMRI_food_cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
