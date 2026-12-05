"""VAVA451 — 7. KURAL 284. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (54 kaynak). Dalga-13 MRS raporu ses_dd7d09440ffeEYmcTq3NyG8Qot EPMC core ile dogrulandi. 40633732 keton MRS, 40163169 T1D sıçan beyin keton, 42031083 T2DM varsayilan ag MRS. Hicbiri beyin fruktozu olcmedi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:40633732","mek:MRS_BRAIN_FRUCTOZ","EVIDENCE_LINK"],["PMID:40633732","mek:MRS_BRAIN_FRUCTOZ","PARTIAL_MEASUREMENT"],["PMID:40633732","mek:MRS_BRAIN_FRUCTOZ","MEASUREMENT_ABSENT"],["PMID:40633732","mek:PET_beyin_metabolizma","EVIDENCE_LINK"],["PMID:40163169","mek:MRS_BRAIN_FRUCTOZ","EVIDENCE_LINK"],["PMID:40163169","mek:MRS_BRAIN_FRUCTOZ","ANIMAL_MECHANISM"],["PMID:40163169","mek:MRS_BRAIN_FRUCTOZ","PARTIAL_MEASUREMENT"],["PMID:40163169","mek:MRS_BRAIN_FRUCTOZ","MEASUREMENT_ABSENT"],["PMID:42031083","mek:MRS_BRAIN_FRUCTOZ","EVIDENCE_LINK"],["PMID:42031083","mek:MRS_BRAIN_FRUCTOZ","PARTIAL_MEASUREMENT"],["PMID:42031083","mek:MRS_BRAIN_FRUCTOZ","MEASUREMENT_ABSENT"],["PMID:42031083","mek:PET_beyin_metabolizma","EVIDENCE_LINK"]]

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
    with ((C / "VA450-kanonik-v375.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    with (C / "VA451-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["40633732","HUMAN 63 adults with ultra-high-field 1H-MRS and rs-fMRI before and after ketone monoester or isocaloric glucose 2025 (Biological Psychiatry Cognitive Neuroscience and Neuroimaging)","ketone but not glucose raised cerebral antioxidants and energy markers and lowered GABA, glutamate and glutamine in posterior cingulate cortex with total-creatine increases correlating to improved resting-state function; fructose was not measured","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + imaging bridge"])
        w.writerow(["40163169","RAT streptozotocin type 1 diabetes with 9.4T MRS of cerebral ketone bodies 2025 (Neurochemical Research)","acetone, beta-hydroxybutyrate and acetoacetate rose with diabetes progression and correlated with GABA and glutamine, but fructose, KHK and CBF were not measured","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT"])
        w.writerow(["42031083","HUMAN 20 adults with type 2 diabetes and 20 controls with HERCULES 1H-MRS 2026 (NeuroImage)","medial-prefrontal and posterior-cingulate metabolites were lower and HbA1c correlated inversely with some metabolites but positively with glutamate, glutamine, myo-inositol and lactate; fructose and perfusion were not measured","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + imaging bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA451")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before
    with (C / "VA451-kanonik-v376.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA450-matris-v386.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 284: brain MRS 54 -> 57 sources; ketosis rather than isocaloric glucose shifts cerebral antioxidants and amino acids, diabetic rat brain ketone bodies track neurotransmitters, and type 2 diabetes shows opposite-sign neurochemical associations — none measures fructose — VA451 (subagent research re-verified in main session)"
    with (C / "VA451-matris-v387.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA451-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 284)"])
        w.writerow(["target","mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["fructose_specificity","No new fructose-specific brain MRS primary exists; all fructose probes already in graph or non-brain; indirect hexose/ketone framing only"])
        w.writerow(["counter_direction","40633732 glucose arm null and amino acids fell; 42031083 opposite-sign HbA1c associations"])
        w.writerow(["null_result","No fructose, CBF or hypothalamic measurement in any record; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","40633732/42031083 -> PET_beyin_metabolizma (methodological MRS-PET)"])
        w.writerow(["subagent_workflow","ses_dd7d09440ffeEYmcTq3NyG8Qot; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human and rat brain spectroscopy; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
