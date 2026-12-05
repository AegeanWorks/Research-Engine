"""VAVA437 — 7. KURAL 270. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (51 kaynak). Dalga-11 MRS raporu ses_dd7ea1f7bffe8zDEhIbxvvLj40 EPMC core ile dogrulandi. Hicbir aday beyin fruktozu olcmedi; fruktoz-ozgul birincil yok."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42128812","mek:MRS_BRAIN_FRUCTOZ","EVIDENCE_LINK"],["PMID:42128812","mek:MRS_BRAIN_FRUCTOZ","MEASUREMENT_ABSENT"],["PMID:42128812","mek:fruktoz","EVIDENCE_LINK"],["PMID:42128812","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41054910","mek:MRS_BRAIN_FRUCTOZ","EVIDENCE_LINK"],["PMID:41054910","mek:MRS_BRAIN_FRUCTOZ","PARTIAL_MEASUREMENT"],["PMID:41054910","mek:PET_beyin_metabolizma","EVIDENCE_LINK"],["PMID:42720751","mek:MRS_BRAIN_FRUCTOZ","EVIDENCE_LINK"],["PMID:42720751","mek:MRS_BRAIN_FRUCTOZ","PARTIAL_MEASUREMENT"],["PMID:42720751","mek:PET_beyin_metabolizma","EVIDENCE_LINK"]]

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
    with ((C / "VA436-kanonik-v361.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    with (C / "VA437-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42128812","HUMAN 30 adults with type 1 diabetes before and after recurrent hypoglycaemia with 3T MRS glucose transport kinetics 2026 (Journal of Clinical Endocrinology and Metabolism)","hypothalamic and prefrontal glucose transport kinetics fitted with reversible Michaelis-Menten did not change after recurrent hypoglycaemia, contradicting the upregulation hypothesis; brain fructose was not measured","yes - EVIDENCE + MEASUREMENT_ABSENT (null) + counter-direction + fructose/hypothalamus bridges"])
        w.writerow(["41054910","HUMAN 10 volunteers given a beta-hydroxybutyrate ester with occipital MRS and EEG 2025 (European Journal of Neuroscience)","the ketone ester raised occipital glutamate but not GABA and increased steady-state visual evoked potentials and alpha power, with glutamate change correlating with evoked amplitude; fructose was not measured","yes - EVIDENCE + PARTIAL + brain-metabolic imaging bridge"])
        w.writerow(["42720751","HUMAN 38 type 2 diabetes participants with painful or painless neuropathy plus 11 controls with dual 1H and 31P MRS 2026 (Diabetologia)","painful neuropathy showed higher thalamic NAA:Cho and lower Pi:ATP with pain intensity correlating to Pi:ATP; fructose was not measured","yes - EVIDENCE + PARTIAL + brain-metabolic imaging bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA437")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before
    with (C / "VA437-kanonik-v362.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA436-matris-v372.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 270: brain MRS 51 -> 54 sources; recurrent hypoglycaemia does not upregulate brain glucose transport, a ketone ester raises occipital glutamate and excitability, and painful diabetic neuropathy alters thalamic bioenergetics — none measures fructose — VA437 (subagent research re-verified in main session)"
    with (C / "VA437-matris-v373.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA437-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 270)"])
        w.writerow(["target","mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["fructose_specificity","None of the three measures brain fructose; fructose-specific DMI primary 37465695 is liver; indirect hexose/ketone bridge only"])
        w.writerow(["counter_direction","42128812 recurrent hypoglycaemia did not upregulate glucose transport"])
        w.writerow(["null_result","42128812 no change in transport kinetics; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42128812 -> fructose/hypothalamus; 41054910 and 42720751 -> PET_beyin_metabolizma"])
        w.writerow(["subagent_workflow","ses_dd7ea1f7bffe8zDEhIbxvvLj40; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human brain spectroscopy; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
