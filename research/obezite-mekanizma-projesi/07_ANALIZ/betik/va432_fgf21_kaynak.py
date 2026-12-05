"""VA432 — 7. KURAL 265. UYGULAMA: mek:FGF21 (50 kaynak). Dalga-10 raporu ses_dd7f92c70ffeQXp1UsSEBDEwF4 EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:39611214","mek:FGF21","EVIDENCE_LINK"],["PMID:39611214","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:39611214","mek:DNL","EVIDENCE_LINK"],["PMID:33411693","mek:FGF21","EVIDENCE_LINK"],["PMID:33411693","mek:FGF21","ANIMAL_MECHANISM"],["PMID:33411693","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:33411693","mek:hipotalamus","MEASUREMENT_ABSENT"],["PMID:33411693","mek:DNL","EVIDENCE_LINK"],["PMID:31668386","mek:FGF21","EVIDENCE_LINK"],["PMID:31668386","mek:FGF21","ANIMAL_MECHANISM"],["PMID:31668386","mek:FGF21","PARTIAL_MEASUREMENT"],["PMID:31668386","mek:fruktoz","EVIDENCE_LINK"],["PMID:31668386","mek:DNL","EVIDENCE_LINK"],["PMID:31668386","mek:ChREBP","EVIDENCE_LINK"]]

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
    with ((C / "VA431-kanonik-v356.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")
    with (C / "VA432-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["39611214","HUMAN 159 children and adolescents with obesity with GCKR Pro446Leu and Mendelian randomisation 2025 (Diabetes Obesity & Metabolism)","GCKR variant raised triglycerides and serum FGF21 with a fully triglyceride-mediated Mendelian-randomisation effect, so FGF21 rose with lipogenesis despite its triglyceride-lowering pharmacology","yes - EVIDENCE + PARTIAL + counter-direction + DNL bridge"])
        w.writerow(["33411693","MOUSE liver-Fgf21-deficient, neuronal-Klb-null and KLB-antagonist models with glucagon-receptor agonism 2021 (JCI Insight)","hepatic GCGR agonism raised circulating FGF21 and liver-Fgf21 loss partially resisted weight loss, but neuronal Klb loss or antagonist gave only partial rescue and central KLB was dispensable for cholesterol and liver triglyceride improvement","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + DNL bridge"])
        w.writerow(["31668386","MOUSE wild-type and FGF21-knockout mice fed 30 percent fructose with Lactobacillus rhamnosus GG 2019 (Molecular Metabolism)","LGG restored FGF21 and adiponectin and lowered hepatic fat and inflammation via reduced ChREBP and PP2A lipogenic signalling in wild type but not knockout mice, while FGF21 was up at 5 weeks and down at 12 weeks","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + fructose/DNL/ChREBP bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA432")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before
    with (C / "VA432-kanonik-v357.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA431-matris-v367.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 265: FGF21 50 -> 53 sources; genetic lipogenesis raises serum FGF21 in obese youth, central KLB is dispensable for glucagon-driven lipid improvement, and probiotic benefits against fructose fatty liver require FGF21 — VA432 (subagent research re-verified in main session)"
    with (C / "VA432-matris-v368.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA432-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 265)"])
        w.writerow(["target","mek:FGF21"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","39611214 serum FGF21 rises with triglycerides despite analogue lowering; 31668386 up at 5 weeks down at 12"])
        w.writerow(["null_result","33411693 central KLB dispensable for cholesterol and liver triglycerides; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> DNL; 31668386 -> fructose/ChREBP"])
        w.writerow(["subagent_workflow","ses_dd7f92c70ffeQXp1UsSEBDEwF4; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human youth cohort and mouse models; no hypothalamic fructose plus FGF21 plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
