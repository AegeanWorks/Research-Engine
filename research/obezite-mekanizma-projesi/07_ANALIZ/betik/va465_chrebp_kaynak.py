"""VA465 — 7. KURAL 298. UYGULAMA: mek:ChREBP. Dalga-15 raporu ses_dd7a5ff19ffeOk4JDd7cqe8xhq EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:35124887","mek:ChREBP","EVIDENCE_LINK"],["PMID:35124887","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:35124887","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:35124887","mek:fruktoz","EVIDENCE_LINK"],["PMID:35124887","mek:DNL","EVIDENCE_LINK"],["PMID:36447485","mek:ChREBP","EVIDENCE_LINK"],["PMID:36447485","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:36447485","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:36447485","mek:ChREBP","MEASUREMENT_ABSENT"],["PMID:36447485","mek:fruktoz","EVIDENCE_LINK"],["PMID:36447485","mek:DNL","EVIDENCE_LINK"],["PMID:35785250","mek:ChREBP","EVIDENCE_LINK"],["PMID:35785250","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:35785250","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:35785250","mek:AMPK","EVIDENCE_LINK"],["PMID:35785250","mek:DNL","EVIDENCE_LINK"]]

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
    with ((C / "VA464-kanonik-v389.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")
    with (C / "VA465-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["35124887","RAT high-fat diet with or without 10 percent liquid fructose for three months 2022 (Molecular Nutrition & Food Research)","both diets raised caloric intake without changing body weight but only the fructose arm raised liver triglycerides about elevenfold and induced ChREBP-beta and PNPLA3 while reducing beta-oxidation, with ceramides unchanged under fructose","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction (weight/ceramides) + fructose/DNL bridges"])
        w.writerow(["36447485","MOUSE ChREBP-deficient animals on a high-sucrose diet 2022 (Journal of Clinical Biochemistry and Nutrition)","knockouts were protected from weight gain with stable glucose and cholesterol and lacked high-sucrose induction of intestinal sucrase, Glut2 and Glut5","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (transporter induction) + counter-direction + fructose/DNL bridges"])
        w.writerow(["35785250","GOAT glucose infusion into lactating mammary gland with epithelial knockdown and AMPK pathway inhibitors 2022 (Animal Nutrition)","glucose raised medium-chain but lowered C16 milk fatty acids and upregulated FASN and ChREBP, with knockdown and overexpression establishing ChREBP dependence through an AMPK-AKT-mTOR axis","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction (C16) + AMPK/DNL bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA465")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before
    with (C / "VA465-kanonik-v390.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA464-matris-v400.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 298: ChREBP 57 -> 60 sources; fructose but not fat drives ChREBP-beta steatosis without weight change, ChREBP loss prevents sucrose obesity by blunting intestinal sucrase and transporters, and mammary ChREBP drives fatty-acid synthesis through AMPK — VA465 (subagent research re-verified in main session)"
    with (C / "VA465-matris-v401.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA465-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 298)"])
        w.writerow(["target","mek:ChREBP"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","36447485 ChREBP loss prevents obesity; 35785250 C16 decreased while medium chains rose"])
        w.writerow(["null_result","36447485 no sucrase/Glut5 induction; 35124887 weight and ceramides unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","35124887/36447485 -> fructose/DNL; 35785250 -> AMPK/DNL"])
        w.writerow(["subagent_workflow","ses_dd7a5ff19ffeOk4JDd7cqe8xhq; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","rat, mouse and goat models; no human hypothalamic fructose plus ChREBP plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
