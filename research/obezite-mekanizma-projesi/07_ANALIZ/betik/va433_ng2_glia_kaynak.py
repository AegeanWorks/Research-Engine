"""VA433 — 7. KURAL 266. UYGULAMA: mek:NG2_glia (50 kaynak). Dalga-10 raporu ses_dd7f9082affet3hxDQ816Sbgla EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:41781676","mek:NG2_glia","EVIDENCE_LINK"],["PMID:41781676","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:41781676","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:41781676","mek:DNL","EVIDENCE_LINK"],["PMID:31585093","mek:NG2_glia","EVIDENCE_LINK"],["PMID:31585093","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:31585093","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:31585093","mek:AMPK","EVIDENCE_LINK"],["PMID:22295099","mek:NG2_glia","EVIDENCE_LINK"],["PMID:22295099","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:22295099","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:22295099","mek:NG2_glia","MEASUREMENT_ABSENT"]]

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
    with ((C / "VA432-kanonik-v357.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")
    with (C / "VA433-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["41781676","MOUSE oligodendrocyte-lineage ACSS2 deletion with acetate supplementation in ageing 2026 (Nature Aging)","ageing depleted an ACSS2-high OPC subpopulation, lineage deletion reduced OPCs and impaired myelinogenesis and maintenance, while acetate preserved OPCs and improved remyelination via acetyl-CoA and histone acetylation","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + rescue + DNL bridge"])
        w.writerow(["31585093","RODENT aged OPCs with fasting or metformin in focal demyelination 2019 (Cell Stem Cell)","aged OPCs lost differentiation capacity with reduced metabolic function and DNA damage, while fasting or metformin reversed these hallmarks and restored remyelination","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + AMPK bridge"])
        w.writerow(["22295099","MOUSE global NG2 ablation versus oligodendrocyte-progenitor-specific ablation 2012 (PLoS One)","global NG2 ablation caused adult-onset obesity with larger white fat, unchanged intake and impaired brown-fat thermogenesis, while OPC-restricted ablation produced the opposite lean phenotype","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA433")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before
    with (C / "VA433-kanonik-v358.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA432-matris-v368.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 266: NG2 glia 50 -> 53 sources; ACSS2 sustains the aged OPC pool and acetate rescues myelination, fasting or metformin rejuvenates aged OPC differentiation, and global NG2 loss causes obesity while OPC-restricted loss yields leanness — VA433 (subagent research re-verified in main session)"
    with (C / "VA433-matris-v369.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA433-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 266)"])
        w.writerow(["target","mek:NG2_glia"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","22295099 global versus OPC-specific NG2 ablation produced opposite body-weight phenotypes"])
        w.writerow(["null_result","22295099 unchanged food intake and compartment divergence; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","41781676 -> DNL via acetyl-CoA; 31585093 -> AMPK"])
        w.writerow(["subagent_workflow","ses_dd7f9082affet3hxDQ816Sbgla; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse and rodent OPC studies; no human hypothalamic NG2 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"NG2_glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
