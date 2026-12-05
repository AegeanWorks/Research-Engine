""""VAVA421 — 7. KURAL 254. UYGULAMA: mek:BBB (49 kaynak).
  Denetim SIFIRDAN; dalga-8 BBB raporu (ses_dd815e30effeoWMy5XubW9R4pO) EPMC core ile dogrulandi. 28990588 trigliserit gecisi, 29748097 leptin tasima NULL, 34803583 HFD+TNFa gekirdek BBB. CVO/apparat yalnizca spekulatif, kenar yok.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:28990588","mek:BBB","EVIDENCE_LINK"],["PMID:28990588","mek:BBB","ANIMAL_MECHANISM"],["PMID:28990588","mek:BBB","PARTIAL_MEASUREMENT"],["PMID:28990588","mek:leptin","EVIDENCE_LINK"],["PMID:28990588","mek:hipotalamus","EVIDENCE_LINK"],["PMID:29748097","mek:BBB","EVIDENCE_LINK"],["PMID:29748097","mek:BBB","MEASUREMENT_ABSENT"],["PMID:29748097","mek:BBB","PARTIAL_MEASUREMENT"],["PMID:29748097","mek:leptin","EVIDENCE_LINK"],["PMID:34803583","mek:BBB","EVIDENCE_LINK"],["PMID:34803583","mek:BBB","ANIMAL_MECHANISM"],["PMID:34803583","mek:astrosit","EVIDENCE_LINK"],["PMID:34803583","mek:inflamasyon","EVIDENCE_LINK"]]


def sources_of(rows, node):
    out = set()
    for e in rows:
        if e['target'] == node and SRC_RE.match(e['source']):
            out.add(e['source'])
        elif e['source'] == node and SRC_RE.match(e['target']):
            out.add(e['target'])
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
    with ((C / "VA420-kanonik-v345.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:BBB")

    with (C / "VA421-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["28990588","HUMAN and RAT radiolabelled triglyceride BBB penetration with central triolein and gemfibrozil 2018 (International Journal of Obesity)","CSF contained triglycerides and radiolabelled triolein crossed the BBB readily, central triolein and peripheral lipids induced in-vivo leptin and insulin resistance at hypothalamic receptors and blocked leptins satiety effect, while gemfibrozil lowering serum triglycerides improved learning and memory inversely with triglyceride levels","yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL + leptin/hypothalamus bridges"])
        w.writerow(["29748097","MOUSE high-fat-fed C57BL/6J with time-resolved hypothalamic open-flow micro-perfusion 2018 (Molecular Metabolism)","HFD mice had 3.8-fold higher basal plasma leptin and no leptin-induced feeding suppression, yet hypothalamic interstitial leptin after administration did not differ between groups, leading authors to conclude BBB leptin transport is not impaired in these leptin-resistant mice","yes - EVIDENCE + MEASUREMENT_ABSENT (expected transport deficit absent) + PARTIAL + leptin bridge"])
        w.writerow(["34803583","MOUSE short-term high-fat diet with hippocampal BBB permeability and TNF-alpha inhibition 2021 (Frontiers in Neuroscience)","memory impairment appeared after 3 days and depressive-like behaviour after 5 days with reduced synaptic density and astrocyte activation, TNF-alpha and IL-6 induction with increased hippocampal BBB permeability preceded or coincided with behaviour, and TNF-alpha inhibition mitigated both","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (hippocampal, not hypothalamic) + astrocyte/inflammation bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA421")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:BBB")
    genuinely_new = after - before

    with (C / "VA421-kanonik-v346.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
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

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA420-matris-v356.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 254: BBB 49 -> 52 sources; circulating triglycerides cross into brain and induce central leptin and insulin resistance, hypothalamic leptin transport is unchanged in leptin-resistant mice, and short-term high-fat diet raises hippocampal barrier permeability through TNF-alpha — VA421 (subagent research re-verified in main session)"
    with (C / "VA421-matris-v357.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA421-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 254)"])
        w.writerow(["target", "mek:BBB"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","29748097 expected leptin transport deficit absent despite resistance; 28990588 lipid lowering improved memory inversely with triglycerides"])
        w.writerow(["null_result","29748097 no difference in hypothalamic interstitial leptin; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","28990588 and 29748097 -> leptin; 28990588 -> hypothalamus; 34803583 -> astrocyte/inflammation"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd815e30effeoWMy5XubW9R4pO; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","40418654, 42322577, 36907120, 30616618, 40186867, 40790693, 42248472, 42585680, 41873554, 38922704 present; reviews and in-vitro only excluded"])
        w.writerow(["human_triad","human and rodent BBB studies; no hypothalamic fructose plus appetite/leptin co-measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"BBB sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
