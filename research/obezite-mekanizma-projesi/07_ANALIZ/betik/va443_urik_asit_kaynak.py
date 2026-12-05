"""VAVA443 — 7. KURAL 276. UYGULAMA: mek:ürik_asit (52 kaynak). Dalga-12 urik asit raporu ses_dd7dea34effexkZBGvVcCBltVC EPMC core ile dogrulandi. 42545761 allopurinol RCT null, 40641858 dotinurad kohort, 42940323 resveratrol + fruktoz fare."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42545761","mek:ürik_asit","EVIDENCE_LINK"],["PMID:42545761","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:42545761","mek:ürik_asit","MEASUREMENT_ABSENT"],["PMID:40641858","mek:ürik_asit","EVIDENCE_LINK"],["PMID:40641858","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:40641858","mek:inflamasyon","PARTIAL_MEASUREMENT"],["PMID:42940323","mek:ürik_asit","EVIDENCE_LINK"],["PMID:42940323","mek:ürik_asit","ANIMAL_MECHANISM"],["PMID:42940323","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:42940323","mek:fruktoz","EVIDENCE_LINK"],["PMID:42940323","mek:inflamasyon","EVIDENCE_LINK"]]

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
    with ((C / "VA442-kanonik-v367.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")
    with (C / "VA443-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42545761","HUMAN 71 living kidney donors in a phase 2b randomised allopurinol versus placebo trial for 9 months 2026 (Kidney360)","allopurinol significantly lowered serum urate but produced no clinically relevant benefit on left-ventricular mass, ambulatory blood pressure or insulin sensitivity, with no fructose/KHK/DNL readout","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction"])
        w.writerow(["40641858","HUMAN Japanese asymptomatic hyperuricaemia cohort treated with the URAT1 inhibitor dotinurad for over two years 2025 (Journal of Clinical Medicine Research)","dotinurad raised urinary and lowered serum urate and was associated with improved body weight, liver function, hepatic steatosis index, lipids and albuminuria, with inflammation asserted but not directly assayed","yes - EVIDENCE + PARTIAL + inflammation-assertion bridge"])
        w.writerow(["42940323","MOUSE potassium-oxonate plus high-fructose hyperuricaemia with resveratrol 2026 (Foods)","resveratrol lowered serum urate, inhibited xanthine oxidase and adenosine deaminase, improved renal injury, suppressed cytokines and LPS and restored Akkermansia, with microbiome associations only","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/inflammation bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA443")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before
    with (C / "VA443-kanonik-v368.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA442-matris-v378.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 276: uric acid 52 -> 55 sources; allopurinol lowers urate without cardiovascular or insulin benefit, URAT1 inhibition associates with improved metabolic and renal markers, and resveratrol lowers urate in a fructose-loaded model through gut-microbiota remodelling — VA443 (subagent research re-verified in main session)"
    with (C / "VA443-matris-v379.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA443-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 276)"])
        w.writerow(["target","mek:ürik_asit"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42545761 urate lowering without metabolic or cardiac benefit"])
        w.writerow(["null_result","42545761 no benefit on LV mass, BP or insulin sensitivity and no fructose/KHK/DNL readout; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42940323 -> fructose/inflammation; 40641858 -> inflammation (asserted)"])
        w.writerow(["subagent_workflow","ses_dd7dea34effexkZBGvVcCBltVC; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human RCT/cohort and mouse model; no hypothalamic urate plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"urik_asit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
