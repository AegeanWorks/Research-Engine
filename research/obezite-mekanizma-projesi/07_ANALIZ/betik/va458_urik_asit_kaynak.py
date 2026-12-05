"""VAVA458 — 7. KURAL 291. UYGULAMA: mek:ürik_asit (55 kaynak). Dalga-14 urik asit raporu ses_dd7b56e97ffejSAiFpxwDtwDRp EPMC core ile dogrulandi. 41605703 allopurinol MASLD RCT null, 41449191 Pandanus urikozurik, 42745169 URAT1 genetigi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:41605703","mek:ürik_asit","EVIDENCE_LINK"],["PMID:41605703","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:41605703","mek:DNL","MEASUREMENT_ABSENT"],["PMID:41449191","mek:ürik_asit","EVIDENCE_LINK"],["PMID:41449191","mek:ürik_asit","ANIMAL_MECHANISM"],["PMID:41449191","mek:inflamasyon","EVIDENCE_LINK"],["PMID:41449191","mek:DNL","PARTIAL_MEASUREMENT"],["PMID:42745169","mek:ürik_asit","EVIDENCE_LINK"],["PMID:42745169","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:42745169","mek:fruktoz","MEASUREMENT_ABSENT"]]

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
    with ((C / "VA457-kanonik-v382.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")
    with (C / "VA458-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["41605703","HUMAN 104 MASLD patients randomised to allopurinol plus hypocaloric diet or diet alone for six months 2026 (Arab Journal of Gastroenterology)","the allopurinol arm improved ultrasound grade and lowered transaminases from baseline while controls did not, but between-group differences were non-significant and serum urate correlated with transaminases only in the allopurinol arm","yes - EVIDENCE + PARTIAL + counter-direction (null between-group) + no fructose/DNL readout"])
        w.writerow(["41449191","RAT potassium-oxonate hyperuricaemia with Pandanus amaryllifolius extract for 14 days 2025 (Scientific Reports)","the extract lowered xanthine oxidase activity and serum urate by reducing reabsorption and enhancing excretion, and improved IRS1/Akt signalling, hyperglycaemia, hepatic fat and cytokines","yes - ANIMAL_MECHANISM + EVIDENCE + inflammation/DNL-adjacent bridges"])
        w.writerow(["42745169","HUMAN 514 adults in a 14-year family-based salt-intervention cohort with urate transporter gene variants 2026 (Journal of Clinical Hypertension)","SLC22A12 and other urate-transporter variants associated with blood-pressure responses and incident hypertension after multiple-testing correction, while serum urate was not a reported endpoint","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (urate/fructose) + transporter bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA458")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before
    with (C / "VA458-kanonik-v383.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA457-matris-v393.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 291: uric acid 55 -> 58 sources; allopurinol in MASLD improves within-arm enzymes without significant between-group benefit, a plant extract lowers urate with insulin and inflammatory improvements, and urate-transporter variants track salt-sensitive blood pressure — VA458 (subagent research re-verified in main session)"
    with (C / "VA458-matris-v394.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA458-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 291)"])
        w.writerow(["target","mek:ürik_asit"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","41605703 within-arm improvement but null between-group difference"])
        w.writerow(["null_result","41605703 no fructose/DNL readout; 42745169 serum urate not reported; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","41449191 -> inflammation/DNL-adjacent; 41605703/42745169 carry explicit nulls"])
        w.writerow(["subagent_workflow","ses_dd7b56e97ffejSAiFpxwDtwDRp; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human trials/cohorts and rat model; no hypothalamic urate plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"urik_asit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
