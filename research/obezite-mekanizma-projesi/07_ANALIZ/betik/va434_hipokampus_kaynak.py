"""VA434 — 7. KURAL 267. UYGULAMA: mek:hipokampus (50 kaynak). Dalga-10 raporu ses_dd7f8d827ffe7EJIX46696WcK6 EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:40944384","mek:hipokampus","EVIDENCE_LINK"],["PMID:40944384","mek:hipokampus","ANIMAL_MECHANISM"],["PMID:40944384","mek:hipokampus","PARTIAL_MEASUREMENT"],["PMID:40944384","mek:leptin","EVIDENCE_LINK"],["PMID:38674862","mek:hipokampus","EVIDENCE_LINK"],["PMID:38674862","mek:hipokampus","ANIMAL_MECHANISM"],["PMID:38674862","mek:hipokampus","PARTIAL_MEASUREMENT"],["PMID:38674862","mek:leptin","EVIDENCE_LINK"],["PMID:38674862","mek:istah_davranis","EVIDENCE_LINK"],["PMID:41606910","mek:hipokampus","EVIDENCE_LINK"],["PMID:41606910","mek:hipokampus","PARTIAL_MEASUREMENT"],["PMID:41606910","mek:hipokampus","MEASUREMENT_ABSENT"],["PMID:41606910","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA433-kanonik-v358.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipokampus")
    with (C / "VA434-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["40944384","RAT isocaloric high-fat diet producing metabolically obese normal-weight phenotype with perinatal leptin 2025 (Molecular Nutrition & Food Research)","11-week isocaloric high-fat feeding disrupted hippocampal obesity and cognitive pathways and impaired T-maze working memory, while perinatal leptin attenuated both, with overlapping PBMC changes proposed as a peripheral biomarker","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + leptin bridge"])
        w.writerow(["38674862","RAT activity-based anorexia with hypoleptinaemia and JAK2/STAT3 in dorsal and ventral hippocampus 2024 (Nutrients)","plasma leptin fell then rose above control during recovery, dorsal-hippocampal LepR/JAK2/STAT3 fell at both time points while ventral hippocampus shifted from hypo- to hyperactivation, opposing the acute hypoleptinaemic state","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + leptin/appetite bridges"])
        w.writerow(["41606910","MOUSE diet-induced obesity with flaxseed oil and running focusing on hippocampal GPR120 2025 (Food Research International)","obese mice gained weight with higher fasting glucose, anxiety and hippocampal GPR120, running mitigated weight gain and running plus flaxseed improved glucose, yet hippocampal GPR120 and inflammatory markers stayed unchanged and four weeks did not improve hippocampal function","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + appetite bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA434")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:hipokampus")
    genuinely_new = after - before
    with (C / "VA434-kanonik-v359.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA433-matris-v369.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 267: hippocampus 50 -> 53 sources; perinatal leptin prevents transcriptomic and memory deficits in metabolically obese normal-weight rats, ventral hippocampal leptin signalling flips direction during anorexia recovery, and metabolic gains occur without hippocampal change after flaxseed and running — VA434 (subagent research re-verified in main session)"
    with (C / "VA434-matris-v370.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA434-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 267)"])
        w.writerow(["target","mek:hipokampus"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","38674862 ventral hippocampus shifted hypo- to hyperactivation; 41606910 glucose improved without hippocampal change"])
        w.writerow(["null_result","41606910 no change in hippocampal GPR120 or inflammatory markers; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","40944384 and 38674862 -> leptin; 38674862 and 41606910 -> appetite"])
        w.writerow(["subagent_workflow","ses_dd7f8d827ffe7EJIX46696WcK6; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","rat and mouse hippocampal models; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"hipokampus sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
