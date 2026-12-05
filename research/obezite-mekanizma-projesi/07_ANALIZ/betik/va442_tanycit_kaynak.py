"""VAVA442 — 7. KURAL 275. UYGULAMA: mek:tanycit (52 kaynak). Dalga-11 tanycit raporu ses_dd7e99165ffeEacZvkhWfYVgXu EPMC core ile dogrulandi. 39401613 grelin transsitozu, 39019342 ERα NPY, 35464310 NrCAM KO yapida azalma AMA metabolik null."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:39401613","mek:tanycit","EVIDENCE_LINK"],["PMID:39401613","mek:tanycit","ANIMAL_MECHANISM"],["PMID:39401613","mek:tanycit","PARTIAL_MEASUREMENT"],["PMID:39401613","mek:BBB","EVIDENCE_LINK"],["PMID:39401613","mek:hipotalamus","EVIDENCE_LINK"],["PMID:39019342","mek:tanycit","EVIDENCE_LINK"],["PMID:39019342","mek:tanycit","ANIMAL_MECHANISM"],["PMID:39019342","mek:tanycit","PARTIAL_MEASUREMENT"],["PMID:39019342","mek:hipotalamus","EVIDENCE_LINK"],["PMID:39019342","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:39019342","mek:istah_davranis","EVIDENCE_LINK"],["PMID:35464310","mek:tanycit","EVIDENCE_LINK"],["PMID:35464310","mek:tanycit","PARTIAL_MEASUREMENT"],["PMID:35464310","mek:tanycit","MEASUREMENT_ABSENT"],["PMID:35464310","mek:hipotalamus","EVIDENCE_LINK"]]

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
    with ((C / "VA441-kanonik-v366.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")
    with (C / "VA442-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["39401613","RAT and MOUSE tanycyte ghrelin internalisation in cultures, explants and ventricle with clathrin inhibition 2024 (Molecular Metabolism)","fluorescent ghrelin was selectively internalised at tanycyte soma and apical pole via a GHSR-independent clathrin route and carried to endfeet, and blocking ventricular endocytosis prolonged ghrelin-induced locomotion","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + BBB/hypothalamus bridges"])
        w.writerow(["39019342","MOUSE tanycyte-specific Esr1 deletion and DREADD activation 2024 (Metabolism Clinical and Experimental)","tanycyte activation reduced pulsatile LH and suppressed fasting-induced NPY activation, while tanycytic ERalpha loss raised Npy and body weight and abolished estrogen effects on anorexia, expenditure and fatty-acid oxidation","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + hypothalamus/POMC/appetite bridges"])
        w.writerow(["35464310","MOUSE NrCAM loss of function in postnatal and adult hypothalamic tanycytes 2022 (Frontiers in Neuroscience)","NrCAM loss reduced tanycyte number and markers and slightly reduced tyrosine-hydroxylase arcuate neurons with altered thyroid-hormone genes, but produced only a subtle metabolic phenotype","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (metabolic null) + counter-direction + hypothalamus bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA442")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before
    with (C / "VA442-kanonik-v367.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA441-matris-v377.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 275: tanycytes 52 -> 55 sources; tanycytes clear cerebrospinal ghrelin to terminate orexigenic signalling, tanycytic ERalpha couples oestrogen to NPY and energy expenditure, and NrCAM loss remodels the tanycyte niche without a strong metabolic phenotype — VA442 (subagent research re-verified in main session)"
    with (C / "VA442-matris-v378.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA442-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 275)"])
        w.writerow(["target","mek:tanycit"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","39401613 uptake terminates ghrelin signalling; 39019342 tanycyte activation suppresses LH and NPY"])
        w.writerow(["null_result","35464310 only a subtle metabolic phenotype despite structural tanycyte loss; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","39401613 -> BBB/hypothalamus; 39019342 -> hypothalamus/POMC-AgRP/appetite; 35464310 -> hypothalamus"])
        w.writerow(["subagent_workflow","ses_dd7e99165ffeEacZvkhWfYVgXu; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","rat and mouse tanycyte studies; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"tanycit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
