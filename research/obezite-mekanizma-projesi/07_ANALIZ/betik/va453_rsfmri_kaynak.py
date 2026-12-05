"""VAVA453 — 7. KURAL 286. UYGULAMA: mek:RS_fMRI (54 kaynak). Dalga-13 RS-fMRI raporu ses_dd7d05411ffewYumIM6smjx2JS EPMC core ile dogrulandi. 42833098 BED null, 40991106 BMI connectome, 40541132 gida bagimliligi negatif FC."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42833098","mek:RS_fMRI","EVIDENCE_LINK"],["PMID:42833098","mek:RS_fMRI","MEASUREMENT_ABSENT"],["PMID:42833098","mek:istah_davranis","EVIDENCE_LINK"],["PMID:40991106","mek:RS_fMRI","EVIDENCE_LINK"],["PMID:40991106","mek:RS_fMRI","PARTIAL_MEASUREMENT"],["PMID:40991106","mek:istah_davranis","EVIDENCE_LINK"],["PMID:40541132","mek:RS_fMRI","EVIDENCE_LINK"],["PMID:40541132","mek:RS_fMRI","PARTIAL_MEASUREMENT"],["PMID:40541132","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:40541132","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA452-kanonik-v377.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")
    with (C / "VA453-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42833098","HUMAN 19 adolescents with binge eating disorder and 20 BMI-matched controls with ROI-to-ROI resting-state fMRI 2027 (Psychiatry Research Neuroimaging)","no between-group functional-connectivity difference survived false-discovery correction and the authors stated no robust alterations were identified, with subtle effects not excluded given the modest sample","yes - EVIDENCE + MEASUREMENT_ABSENT + counter-direction + appetite bridge"])
        w.writerow(["40991106","HUMAN HCP500 and validation cohorts with LASSO BMI-related connectome models and delay discounting 2025 (Brain Imaging and Behavior)","BMI-related resting-state connectivity patterns predicted BMI across datasets and spanned salience, reward and executive circuits, significantly explaining delay-discounting performance","yes - EVIDENCE + PARTIAL (predictive, correlational) + appetite bridge"])
        w.writerow(["40541132","HUMAN 40 women with obesity and food-addiction severity assessed with palatable-food and resting-state fMRI 2025 (Clinical Nutrition)","food-addiction severity tracked reduced dorsal-striatal activation to food pictures and correlated negatively with anterior-cingulate to accumbens resting connectivity but positively with amygdala-hippocampus connectivity","yes - EVIDENCE + PARTIAL + counter-direction + food-cue/appetite bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA453")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before
    with (C / "VA453-kanonik-v378.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA452-matris-v388.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 286: resting-state fMRI 54 -> 57 sources; adolescent binge-eating shows no robust connectivity difference, BMI-related connectome fingerprints track impulsivity, and food-addiction severity inverts cortico-striatal resting connectivity — VA453 (subagent research re-verified in main session)"
    with (C / "VA453-matris-v389.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA453-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 286)"])
        w.writerow(["target","mek:RS_fMRI"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","40541132 negative cortico-striatal connectivity with food-addiction severity"])
        w.writerow(["null_result","42833098 no between-group connectivity difference survived correction; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42833098/40991106/40541132 -> appetite; 40541132 -> food-cue fMRI"])
        w.writerow(["subagent_workflow","ses_dd7d05411ffewYumIM6smjx2JS; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human resting-state fMRI; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"RS_fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
