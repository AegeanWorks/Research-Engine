"""VAVA445 — 7. KURAL 278. UYGULAMA: mek:FGF21 (53 kaynak). Dalga-12 FGF21 raporu ses_dd7de6037ffebEheHBAXAdG59O EPMC core ile dogrulandi. 42632431 depresyon FGF21-seker iliskisini zayiflatti, 41665252 karaciger yagi FGF21, 43077167 NRF2/GPX4 fare."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42632431","mek:FGF21","EVIDENCE_LINK"],["PMID:42632431","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:42632431","mek:fruktoz","EVIDENCE_LINK"],["PMID:42632431","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41665252","mek:FGF21","EVIDENCE_LINK"],["PMID:41665252","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:41665252","mek:FGF21","MEASUREMENT_ABSENT"],["PMID:41665252","mek:DNL","EVIDENCE_LINK"],["PMID:43077167","mek:FGF21","EVIDENCE_LINK"],["PMID:43077167","mek:FGF21","ANIMAL_MECHANISM"],["PMID:43077167","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:43077167","mek:DNL","EVIDENCE_LINK"]]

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
    with ((C / "VA444-kanonik-v369.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")
    with (C / "VA445-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42632431","HUMAN 1433 older adults in the Bunkyo Health Study with post-glucose FGF21 response and habitual sucrose intake 2026 (Experimental Gerontology)","higher FGF21 response tracked lower sucrose intake among participants without depressive symptoms, but this association was significantly attenuated in those with elevated depressive symptoms","yes - EVIDENCE + PARTIAL + counter-direction + fructose/hypothalamus bridges"])
        w.writerow(["41665252","HUMAN 58 adolescents with obesity and sub-threshold liver fat 2026 (Pediatric Obesity)","liver fat fraction correlated with FGF21 and remained independently associated after adjustment, while there was no association with HOMA-IR, leptin or adiponectin","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + DNL bridge"])
        w.writerow(["43077167","HUMAN paediatric MASLD cohort plus high-fat mice and HepG2 FGF21 knockdown 2026 (Journal of Molecular Histology)","FGF21, NFE2L2 and GPX4 fell in paediatric MASLD and mouse liver while FGF21 silencing restored NRF2-GPX4 signalling and reduced lipid accumulation","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + DNL bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA445")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before
    with (C / "VA445-kanonik-v370.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA444-matris-v380.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 278: FGF21 53 -> 56 sources; depressive symptoms attenuate the FGF21-sucrose association, liver fat tracks FGF21 without leptin or insulin-resistance links, and FGF21 knockdown protects hepatocyte lipid handling through NRF2-GPX4 — VA445 (subagent research re-verified in main session)"
    with (C / "VA445-matris-v381.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA445-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 278)"])
        w.writerow(["target","mek:FGF21"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42632431 FGF21-sucrose link attenuated by depression; 43077167 FGF21 silencing protective"])
        w.writerow(["null_result","41665252 no association with HOMA-IR, leptin or adiponectin; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42632431 -> fructose/hypothalamus; 41665252/43077167 -> DNL"])
        w.writerow(["subagent_workflow","ses_dd7de6037ffebEheHBAXAdG59O; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human cohorts and mouse/cell models; no hypothalamic fructose plus FGF21 plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
