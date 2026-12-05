"""VA462 — 7. KURAL 295. UYGULAMA: mek:FGF21. Dalga-15 raporu ses_dd7a6be46ffeVX4kgP1SSjweyD EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:41384608","mek:FGF21","EVIDENCE_LINK"],["PMID:41384608","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:41384608","mek:DNL","EVIDENCE_LINK"],["PMID:41384608","mek:hipotalamus","MEASUREMENT_ABSENT"],["PMID:41466216","mek:FGF21","EVIDENCE_LINK"],["PMID:41466216","mek:FGF21","ANIMAL_MECHANISM"],["PMID:41466216","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:41466216","mek:fruktoz","EVIDENCE_LINK"],["PMID:41466216","mek:DNL","EVIDENCE_LINK"],["PMID:41466216","mek:endojen_fruktoz_yolu","EVIDENCE_LINK"],["PMID:41975319","mek:FGF21","EVIDENCE_LINK"],["PMID:41975319","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:41975319","mek:DNL","EVIDENCE_LINK"],["PMID:41975319","mek:fruktoz","EVIDENCE_LINK"]]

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
    with ((C / "VA461-kanonik-v386.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")
    with (C / "VA462-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["41384608","HUMAN beer challenge and 12-week randomised cessation trial 2026 (Endocrine Connections)","beer raised plasma FGF21 and participants who stopped drinking had lower FGF21 than persistent drinkers while smoking cessation had no effect, marking FGF21 as a reversible hepatic-stress signal","yes - EVIDENCE + PARTIAL + counter-direction + MEASUREMENT_ABSENT (smoking) + DNL bridge"])
        w.writerow(["41466216","RAT offspring of fructose-fed dams given fructose or tagatose for 21 days 2025 (Molecular Medicine)","both sugars produced hypertriglyceridaemia with differing lipogenesis and bile-acid handling, and FGF21 rose in plasma and liver while its protective effect on angiotensin-II outcomes appeared only in control-mother males","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + fructose/DNL/endogenous-fructose bridges"])
        w.writerow(["41975319","HUMAN 450-participant MASLD and MASH case-control study with GCKR and FGF21 variants 2026 (BMC Gastroenterology)","variants conferred risk and serum FGF21 rose stepwise from controls to MASLD to MASH, opposing FGF21 triglyceride-lowering pharmacology","yes - EVIDENCE + PARTIAL + counter-direction + DNL/fructose bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA462")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before
    with (C / "VA462-kanonik-v387.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA461-matris-v397.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 295: FGF21 56 -> 59 sources; alcohol cessation lowers FGF21, fructose and tagatose arms raise it with effect modification, and serum FGF21 rises across MASLD severity — VA462 (subagent research re-verified in main session)"
    with (C / "VA462-matris-v398.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA462-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 295)"])
        w.writerow(["target","mek:FGF21"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","41384608 cessation lowers FGF21; 41975319 FGF21 rises with disease"])
        w.writerow(["null_result","41384608 smoking cessation null; no central/KLB readouts; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> DNL; 41466216/41975319 -> fructose; 41466216 -> endogenous fructose"])
        w.writerow(["subagent_workflow","ses_dd7a6be46ffeVX4kgP1SSjweyD; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human trials/cohorts and rat model; no hypothalamic fructose plus FGF21 plus leptin measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
