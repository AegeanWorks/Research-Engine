"""VA466 — 7. KURAL 299. UYGULAMA: mek:KHK. Dalga-15 raporu ses_dd7a5d279ffeD8DKhi0xnanUXD EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:29870677","mek:KHK","EVIDENCE_LINK"],["PMID:29870677","mek:KHK","ANIMAL_MECHANISM"],["PMID:29870677","mek:KHK","PARTIAL_MEASUREMENT"],["PMID:29870677","mek:KHK","MEASUREMENT_ABSENT"],["PMID:29870677","mek:fruktoz","EVIDENCE_LINK"],["PMID:29870677","mek:DNL","EVIDENCE_LINK"],["PMID:16372272","mek:KHK","EVIDENCE_LINK"],["PMID:16372272","mek:KHK","PARTIAL_MEASUREMENT"],["PMID:16372272","mek:KHK","MEASUREMENT_ABSENT"],["PMID:16372272","mek:fruktoz","EVIDENCE_LINK"],["PMID:32386219","mek:KHK","EVIDENCE_LINK"],["PMID:32386219","mek:KHK","ANIMAL_MECHANISM"],["PMID:32386219","mek:KHK","PARTIAL_MEASUREMENT"],["PMID:32386219","mek:GLUT5","EVIDENCE_LINK"],["PMID:32386219","mek:DNL","EVIDENCE_LINK"],["PMID:32386219","mek:fruktoz","EVIDENCE_LINK"]]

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
    with ((C / "VA465-kanonik-v390.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")
    with (C / "VA466-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["29870677","MOUSE ketohexokinase knockout with isotope tracing and high-fat high-fructose diet 2018 (American Journal of Physiology Endocrinology and Metabolism)","knockouts showed elevated plasma and urine labelled fructose with reduced conversion to glucose and lactate and protection from diet-induced liver triglycerides and insulin elevation despite normal chow phenotype","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (endogenous synthesis) + counter-direction + fructose/DNL bridges"])
        w.writerow(["16372272","HUMAN clear-cell renal carcinoma and normal kidney proteomics with KHK mRNA and activity 2006 (Proteomics)","KHK was lower in tumour tissue with reduced messenger RNA and about 1.4-fold lower activity, and in situ hybridisation localised KHK to normal proximal tubular epithelium with very low tumour expression","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (splice status) + counter-direction + fructose bridge"])
        w.writerow(["32386219","MOUSE fructose gavage with Slc2a5 and Khk knockout and intestinal organoids 2020 (Journal of Nutrition)","fructose raised intestinal lipogenic genes including Srebf1, Fasn and Scd1 in wild type but not in GLUT5 or KHK knockouts, with responses restricted to enterocyte-enriched organoids","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + GLUT5/DNL/fructose bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA466")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before
    with (C / "VA466-kanonik-v391.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA465-matris-v401.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 299: KHK 57 -> 60 sources; knockout protects from diet-induced steatosis through a hexokinase bypass, clear-cell renal carcinoma downregulates KHK, and intestinal fructose lipogenesis requires both GLUT5 and KHK — VA466 (subagent research re-verified in main session)"
    with (C / "VA466-matris-v402.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA466-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 299)"])
        w.writerow(["target","mek:KHK"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","29870677 KHK loss protects from steatosis; 16372272 KHK down in renal tumour"])
        w.writerow(["null_result","29870677 chow phenotype normal and endogenous synthesis untested; 16372272 splice status unassessed; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","29870677 -> fructose/DNL; 16372272 -> fructose; 32386219 -> GLUT5/DNL/fructose"])
        w.writerow(["subagent_workflow","ses_dd7a5d279ffeD8DKhi0xnanUXD; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse, human tumour and organoid data; no hypothalamic fructose plus KHK plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
