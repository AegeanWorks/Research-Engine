"""VAVA441 — 7. KURAL 274. UYGULAMA: mek:hipotalamik_gliosis (52 kaynak). Dalga-11 gliosis raporu ses_dd7e9ac1bffeHXjUxntGMI36BO EPMC core ile dogrulandi. 28377875 astrosit IKKβ KO zamana bagli, 29742238 propentofillin GFAP'i azaltti AMA kilo ayni, 35125071 doymus yag gliosis + leptin direnci."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:28377875","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:28377875","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:28377875","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:28377875","mek:hipotalamik_gliosis","MEASUREMENT_ABSENT"],["PMID:28377875","mek:astrosit","EVIDENCE_LINK"],["PMID:28377875","mek:hipotalamus","EVIDENCE_LINK"],["PMID:28377875","mek:inflamasyon","EVIDENCE_LINK"],["PMID:29742238","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:29742238","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:29742238","mek:astrosit","EVIDENCE_LINK"],["PMID:29742238","mek:mikroglia","EVIDENCE_LINK"],["PMID:29742238","mek:hipotalamus","EVIDENCE_LINK"],["PMID:29742238","mek:inflamasyon","EVIDENCE_LINK"],["PMID:35125071","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:35125071","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:35125071","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:35125071","mek:hipotalamik_gliosis","MEASUREMENT_ABSENT"],["PMID:35125071","mek:leptin","EVIDENCE_LINK"],["PMID:35125071","mek:astrosit","EVIDENCE_LINK"],["PMID:35125071","mek:hipotalamus","EVIDENCE_LINK"]]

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
    with ((C / "VA440-kanonik-v365.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")
    with (C / "VA441-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["28377875","MOUSE tamoxifen-inducible astrocyte-specific IKKbeta knockout before or after high-fat diet 2017 (Molecular Metabolism)","knockout before diet had no effect with minimal recombination, but knockout after six weeks of diet increased recombination and protected against further weight gain with reduced intake, increased expenditure and lower hypothalamic inflammation and astrocytosis","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (pre-diet null) + counter-direction (timing) + astrocyte/hypothalamus/inflammation bridges"])
        w.writerow(["29742238","RAT hypercaloric diet with propentofylline for 21 days 2018 (Arquivos de Neuro-Psiquiatria)","hypercaloric diet increased body weight and hypothalamic GFAP astrogliosis, while propentofylline reduced GFAP without changing weight gain, dissociating gliosis from adiposity","yes - EVIDENCE + PARTIAL + counter-direction + astrocyte/microglia/hypothalamus/inflammation bridges"])
        w.writerow(["35125071","MOUSE 8-week unsaturated versus saturated fatty-acid diets 2023 (Nutritional Neuroscience)","both diets increased adiposity but only saturated fat produced hypothalamic astrogliosis, and the saturated group lacked the leptin-driven AKT/mTOR activation and AMPK suppression seen in controls and unsaturated-fed mice","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT/counter-direction (unsaturated null) + leptin/astrocyte/hypothalamus bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA441")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before
    with (C / "VA441-kanonik-v366.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA440-matris-v376.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 274: hypothalamic gliosis 52 -> 55 sources; astrocyte IKKbeta deletion protects only when timed after diet onset, propentofylline lowers GFAP without changing body weight, and saturated but not unsaturated fat produces gliosis with a leptin-resistance signature — VA441 (subagent research re-verified in main session)"
    with (C / "VA441-matris-v377.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA441-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 274)"])
        w.writerow(["target","mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","28377875 timing-dependent protection; 29742238 lower GFAP with unchanged adiposity; 35125071 saturated versus unsaturated divergence"])
        w.writerow(["null_result","28377875 no pre-diet effect; 35125071 unsaturated fat produced adiposity without gliosis; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","28377875/29742238/35125071 -> astrocyte/hypothalamus; 29742238 -> microglia/inflammation; 35125071 -> leptin"])
        w.writerow(["subagent_workflow","ses_dd7e9ac1bffeHXjUxntGMI36BO; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse and rat hypothalamic gliosis; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
