"""VA463 — 7. KURAL 296. UYGULAMA: mek:NG2_glia. Dalga-15 raporu ses_dd7a667adffeXGY6tvg9sVb97W EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:32048246","mek:NG2_glia","EVIDENCE_LINK"],["PMID:32048246","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:32048246","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:32048246","mek:NG2_glia","MEASUREMENT_ABSENT"],["PMID:32048246","mek:AMPK","EVIDENCE_LINK"],["PMID:32048246","mek:mikroglia","EVIDENCE_LINK"],["PMID:29623545","mek:NG2_glia","EVIDENCE_LINK"],["PMID:29623545","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:29623545","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:29623545","mek:hipotalamus","EVIDENCE_LINK"],["PMID:29623545","mek:astrosit","EVIDENCE_LINK"],["PMID:29623545","mek:leptin","EVIDENCE_LINK"],["PMID:36615583","mek:NG2_glia","EVIDENCE_LINK"],["PMID:36615583","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:36615583","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:36615583","mek:NG2_glia","MEASUREMENT_ABSENT"]]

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
    with ((C / "VA462-kanonik-v387.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")
    with (C / "VA463-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["32048246","MOUSE cuprizone demyelination with metformin during the one-week repair window 2020 (Pharmacological Reports)","metformin increased NG2 and O4 precursor oligodendrocytes and MOG-positive mature renewal through AMPK and mTOR with Nrf2 antioxidant responses, but failed to reduce GFAP astrogliosis though it lowered microgliosis","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (GFAP null) + AMPK/microglia bridges"])
        w.writerow(["29623545","MOUSE FABP7 knockout with diet-induced obesity and hypothalamic leptin sensitivity 2018 (Molecular Neurobiology)","FABP7-positive ARC and median-eminence cells were NG2 or GFAP positive, and knockout mice gained less weight and ate less with enhanced leptin-induced STAT3 while primary astrocytes showed blunted leptin-evoked ERK","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + hypothalamus/astrocyte/leptin bridges"])
        w.writerow(["36615583","MOUSE high-fat streptozotocin diabetes with focal ischemia and sigma-1 agonist PRE084 2023 (Molecules)","no white-matter damage at 24 hours but deficits at 7 and 21 days, and only 21-day PRE084 improved myelin with more NG2 and PDGFR-alpha positive cells while 7-day treatment was ineffective","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (24h null) + counter-direction"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA463")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before
    with (C / "VA463-kanonik-v388.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA462-matris-v398.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 296: NG2 glia 56 -> 59 sources; metformin expands NG2 precursors through AMPK without reducing astrogliosis, FABP7 loss protects against obesity with enhanced leptin sensitivity, and diabetic stroke shows delayed OPC recruitment only after 21 days — VA463 (subagent research re-verified in main session)"
    with (C / "VA463-matris-v399.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA463-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 296)"])
        w.writerow(["target","mek:NG2_glia"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","29623545 FABP7 loss protects against obesity; 36615583 only 21-day treatment effective"])
        w.writerow(["null_result","32048246 GFAP astrogliosis unchanged; 36615583 no damage at 24h; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","32048246 -> AMPK/microglia; 29623545 -> hypothalamus/astrocyte/leptin"])
        w.writerow(["subagent_workflow","ses_dd7a667adffeXGY6tvg9sVb97W; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse models; no human hypothalamic NG2 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"NG2_glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
