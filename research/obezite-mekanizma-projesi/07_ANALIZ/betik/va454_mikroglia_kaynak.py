"""VAVA454 — 7. KURAL 287. UYGULAMA: mek:mikroglia (54 kaynak). Dalga-13 mikroglia raporu ses_dd7d02fabffeNvyC27knqjIwu1 EPMC core ile dogrulandi. 43044588 SUCNR1, 41519472 PPARδ, 41594751 HFD bulk RNA gecikmeli/hipotalamik null."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:43044588","mek:mikroglia","EVIDENCE_LINK"],["PMID:43044588","mek:mikroglia","ANIMAL_MECHANISM"],["PMID:43044588","mek:mikroglia","PARTIAL_MEASUREMENT"],["PMID:43044588","mek:hipotalamus","EVIDENCE_LINK"],["PMID:43044588","mek:leptin","EVIDENCE_LINK"],["PMID:43044588","mek:inflamasyon","EVIDENCE_LINK"],["PMID:41519472","mek:mikroglia","EVIDENCE_LINK"],["PMID:41519472","mek:mikroglia","ANIMAL_MECHANISM"],["PMID:41519472","mek:mikroglia","PARTIAL_MEASUREMENT"],["PMID:41519472","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41519472","mek:inflamasyon","EVIDENCE_LINK"],["PMID:41594751","mek:mikroglia","EVIDENCE_LINK"],["PMID:41594751","mek:mikroglia","PARTIAL_MEASUREMENT"],["PMID:41594751","mek:mikroglia","MEASUREMENT_ABSENT"],["PMID:41594751","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41594751","mek:inflamasyon","EVIDENCE_LINK"]]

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
    with ((C / "VA453-kanonik-v378.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:mikroglia")
    with (C / "VA454-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["43044588","MOUSE and HUMAN microglial SUCNR1 sensing of succinate in normal and high-fat diet states 2026 (Cell Metabolism)","cerebrospinal succinate dissociated from plasma and tracked metabolic status, microglia were principal CNS succinate targets with high SUCNR1, and microglial Sucnr1 deletion resisted diet-induced metabolic stress but disrupted basal energy balance and leptin responsiveness","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + hypothalamus/leptin/inflammation bridges"])
        w.writerow(["41519472","RAT nanoparticle-delivered PPARdelta agonist GW0742 targeting mediobasal hypothalamic microglia in high-fat diet 2026 (Journal of Lipid Research)","microglial PPARdelta activation enhanced phagocytosis and metabolic flexibility and hypothalamic targeting improved insulin sensitivity without changing body weight or food intake","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/inflammation bridges"])
        w.writerow(["41594751","MOUSE high-fat diet for 4, 12 or 24 weeks with bulk RNA sequencing across four brain regions 2025 (Brain Sciences)","hypothalamus showed 0, 11 and 37 differentially expressed genes at the three time points and microglial activation was only inferred from bulk tissue with prior 24-week HFD not raising cytokines","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (cell-specific) + counter-direction + hypothalamus/inflammation bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA454")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:mikroglia")
    genuinely_new = after - before
    with (C / "VA454-kanonik-v379.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA453-matris-v389.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 287: microglia 54 -> 57 sources; microglial SUCNR1 senses a distinct central succinate pool to balance diet-induced stress against basal energy control, hypothalamic PPARdelta activation improves insulin sensitivity without weight change, and bulk-transcriptome hypothalamic microglial signals appear late and remain indirect — VA454 (subagent research re-verified in main session)"
    with (C / "VA454-matris-v390.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA454-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 287)"])
        w.writerow(["target","mek:mikroglia"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","43044588 deletion protective against diet stress yet disrupts basal balance; 41594751 delayed and indirect hypothalamic signal"])
        w.writerow(["null_result","41594751 no cell-specific isolation and prior 24-week HFD cytokine null; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> hypothalamus/inflammation; 43044588 -> leptin"])
        w.writerow(["subagent_workflow","ses_dd7d02fabffeNvyC27knqjIwu1; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse, rat and human-context data; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"mikroglia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
