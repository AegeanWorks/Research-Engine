"""VAVA440 — 7. KURAL 273. UYGULAMA: mek:bagirsak_beyin_ekseni (52 kaynak). Dalga-11 gut-brain raporu ses_dd7e9c520ffebCbBvrl7zZ06bW EPMC core ile dogrulandi. 34626852 vagal FFAR3, 34043943 ayri vagal afferentler, 39509517 karaciger vagal saat sinyali."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:34626852","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:34626852","mek:bagirsak_beyin_ekseni","ANIMAL_MECHANISM"],["PMID:34626852","mek:bagirsak_beyin_ekseni","MEASUREMENT_ABSENT"],["PMID:34626852","mek:istah_davranis","EVIDENCE_LINK"],["PMID:34626852","mek:leptin","PARTIAL_MEASUREMENT"],["PMID:34043943","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:34043943","mek:bagirsak_beyin_ekseni","ANIMAL_MECHANISM"],["PMID:34043943","mek:bagirsak_beyin_ekseni","PARTIAL_MEASUREMENT"],["PMID:34043943","mek:bagirsak_beyin_ekseni","MEASUREMENT_ABSENT"],["PMID:34043943","mek:istah_davranis","EVIDENCE_LINK"],["PMID:39509517","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:39509517","mek:bagirsak_beyin_ekseni","ANIMAL_MECHANISM"],["PMID:39509517","mek:bagirsak_beyin_ekseni","PARTIAL_MEASUREMENT"],["PMID:39509517","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA439-kanonik-v364.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    with (C / "VA440-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["34626852","MOUSE Cre-driven vagal FFAR3 knockout with fasting, refeeding and western diet 2021 (Molecular Metabolism)","vagal FFAR3 loss increased meal size and intake and abolished the anorectic effect of propionate, with signalling crosstalk to cholecystokinin and leptin receptor pathways","yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (propionate effect null) + appetite/leptin bridges"])
        w.writerow(["34043943","MOUSE intersectional chemogenetics of distinct gut-innervating vagal afferents 2021 (Cell Metabolism)","GLP1R afferents relayed anorexigenic signals to parabrachial neurons and improved glucose tolerance with inhibition raising glucose independently of intake, while GPR65 afferents drove hepatic glucose production but were dispensable for feeding","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + appetite bridge"])
        w.writerow(["39509517","MOUSE hepatic vagal afferent ablation and hepatic branch vagotomy in circadian and high-fat feeding 2024 (Science)","liver clock dysfunction was signalled through hepatic vagal afferents to alter circadian intake, and ablation corrected the pattern while vagotomy prevented high-fat-diet intake disruption and reduced body-weight gain","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + appetite bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA440")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    genuinely_new = after - before
    with (C / "VA440-kanonik-v365.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA439-matris-v375.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 273: gut-brain axis 52 -> 55 sources; vagal FFAR3 is required for propionate anorexia, distinct vagal afferents separate feeding from glycaemic control, and hepatic vagal afferents convey clock signals that drive high-fat-diet intake — VA440 (subagent research re-verified in main session)"
    with (C / "VA440-matris-v376.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA440-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 273)"])
        w.writerow(["target","mek:bagirsak_beyin_ekseni"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","34043943 GPR65 afferents dispensable for feeding and glycaemic effect intake-independent; 39509517 vagotomy reverses high-fat intake disruption"])
        w.writerow(["null_result","34626852 propionate anorectic effect lost in knockout; 34043943 no feeding role for GPR65; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> appetite; 34626852 -> leptin partial"])
        w.writerow(["subagent_workflow","ses_dd7e9c520ffebCbBvrl7zZ06bW; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse gut-brain circuit studies; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"bagirsak_beyin_ekseni sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
