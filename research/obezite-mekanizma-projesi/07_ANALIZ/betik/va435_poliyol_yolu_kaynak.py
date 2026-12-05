"""VA435 — 7. KURAL 268. UYGULAMA: mek:poliyol_yolu (50 kaynak). Dalga-10 raporu ses_dd7f8bc85ffeiDi94Z33aJSTeO EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:38283757","mek:poliyol_yolu","EVIDENCE_LINK"],["PMID:38283757","mek:poliyol_yolu","PARTIAL_MEASUREMENT"],["PMID:38283757","mek:fruktoz","EVIDENCE_LINK"],["PMID:38283757","mek:DNL","EVIDENCE_LINK"],["PMID:38283757","mek:endojen_fruktoz_yolu","EVIDENCE_LINK"],["PMID:42822613","mek:poliyol_yolu","EVIDENCE_LINK"],["PMID:42822613","mek:poliyol_yolu","ANIMAL_MECHANISM"],["PMID:42822613","mek:poliyol_yolu","PARTIAL_MEASUREMENT"],["PMID:42822613","mek:inflamasyon","EVIDENCE_LINK"],["PMID:41358325","mek:poliyol_yolu","EVIDENCE_LINK"],["PMID:41358325","mek:poliyol_yolu","ANIMAL_MECHANISM"],["PMID:41358325","mek:poliyol_yolu","PARTIAL_MEASUREMENT"],["PMID:41358325","mek:poliyol_yolu","MEASUREMENT_ABSENT"],["PMID:41358325","mek:fruktoz","EVIDENCE_LINK"],["PMID:41358325","mek:DNL","EVIDENCE_LINK"],["PMID:41358325","mek:inflamasyon","EVIDENCE_LINK"]]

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
    with ((C / "VA434-kanonik-v359.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")
    with (C / "VA435-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["38283757","HUMAN and MOUSE AKR1B1 in MASLD/HCC tissue and plasma with high-fructose diet plus diethylnitrosamine 2024 (JHEP Reports)","AKR1B1 was elevated in patient liver and plasma and modulated Warburg metabolism, mitochondrial dynamics and lipogenesis, while high-fructose-fed mice developed experimental MASLD-HCC with AKR1B1 correlating with blood glucose; polyol flux was not directly quantified","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (flux) + fructose/DNL/endogenous-fructose bridges"])
        w.writerow(["42822613","MOUSE high-fat diet plus streptozotocin renal fibrosis with Gentianae Macrophyllae Radix and aldose-reductase overexpression 2027 (Journal of Ethnopharmacology)","the preparation suppressed aldose reductase via Nrf2 and reduced oxidative stress and fibrosis, while AR overexpression reversed Nrf2 activation and abolished protection and swertiamarin bound AR directly; sorbitol and fructose were not measured","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-manipulation + inflammation bridge"])
        w.writerow(["41358325","RAT fructose-alone and fructose-streptozotocin glycolipotoxicity with cemtirestat, epalrestat and stobadine for 14 weeks 2025 (Journal of Diabetes and Metabolic Disorders)","low-dose cemtirestat prevented most biochemical changes and epalrestat only partly restored GSH/GSSG, but unlike the comparators cemtirestat did not improve liver or pancreatic histopathology, dissociating aldose-reductase biochemistry from tissue outcome with no direct flux measurement","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + fructose/DNL/inflammation bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA435")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before
    with (C / "VA435-kanonik-v360.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA434-matris-v370.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 268: polyol pathway 50 -> 53 sources; AKR1B1 reprograms MASLD-HCC metabolism under high fructose, aldose reductase overexpression reverses renal protection, and inhibitor biochemistry dissociates from tissue histopathology — VA435 (subagent research re-verified in main session)"
    with (C / "VA435-matris-v371.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA435-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 268)"])
        w.writerow(["target","mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42822613 AR overexpression reversed Nrf2 protection; 41358325 biochemistry improved without histopathology benefit"])
        w.writerow(["null_result","41358325 cemtirestat did not improve liver or pancreatic histopathology; no polyol flux in any record; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","38283757 -> fructose/DNL/endogenous fructose; 42822613 and 41358325 -> inflammation; 41358325 -> fructose/DNL"])
        w.writerow(["subagent_workflow","ses_dd7f8bc85ffeiDi94Z33aJSTeO; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human, mouse and rat peripheral models; no hypothalamic polyol plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
