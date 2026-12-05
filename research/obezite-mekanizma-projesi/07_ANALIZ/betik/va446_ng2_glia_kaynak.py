"""VAVA446 — 7. KURAL 279. UYGULAMA: mek:NG2_glia (53 kaynak). Dalga-12 NG2 raporu ses_dd7de40e1ffeJCkob8ej81mb0G EPMC core ile dogrulandi. 42983557 metformin gelisme miyelinini azaltti, 42930359 BCL11A yasli OPC, 42270005 iltihapta OPC ama OL az."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42983557","mek:NG2_glia","EVIDENCE_LINK"],["PMID:42983557","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:42983557","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:42983557","mek:NG2_glia","MEASUREMENT_ABSENT"],["PMID:42983557","mek:AMPK","EVIDENCE_LINK"],["PMID:42930359","mek:NG2_glia","EVIDENCE_LINK"],["PMID:42930359","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:42930359","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:42270005","mek:NG2_glia","EVIDENCE_LINK"],["PMID:42270005","mek:NG2_glia","ANIMAL_MECHANISM"],["PMID:42270005","mek:NG2_glia","PARTIAL_MEASUREMENT"],["PMID:42270005","mek:inflamasyon","EVIDENCE_LINK"]]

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
    with ((C / "VA445-kanonik-v370.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")
    with (C / "VA446-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42983557","MOUSE juvenile metformin during developmental myelination plus primary OPC cultures 2026 (Journal of Translational Medicine)","metformin attenuated myelination with fewer myelinated axons and more aberrant myelin while oligodendrocyte densities were unchanged, and OPC cultures formed myelin sheets about half the size without changing Olig2-positive or MBP-positive cell numbers","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (AMPK not assayed) + counter-direction + AMPK bridge"])
        w.writerow(["42930359","MOUSE gSWITCH comparison of young and aged OPCs with Bcl11a inhibition and overexpression 2026 (eLife)","Bcl11a inhibition reduced OPC differentiation while overexpression in aged OPCs enhanced differentiation without affecting proliferation and improved remyelination in aged demyelinated lesions","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL"])
        w.writerow(["42270005","MOUSE OPC lineage tracing with MOG-Th17 adoptive transfer in young and middle-aged animals 2026 (Experimental Neurology)","OPCs were enriched in lesions and proliferated at lesion edges but differentiation into mature oligodendrocytes was rare and lowest within lesions, with reduced differentiated cells and mature-cell death despite remyelination","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + inflammation bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA446")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before
    with (C / "VA446-kanonik-v371.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA445-matris-v381.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 279: NG2 glia 53 -> 56 sources; metformin impairs developmental myelination without changing oligodendrocyte density, BCL11A restores aged OPC differentiation, and inflammatory lesions recruit OPCs while mature-cell output stays poor — VA446 (subagent research re-verified in main session)"
    with (C / "VA446-matris-v382.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA446-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 279)"])
        w.writerow(["target","mek:NG2_glia"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42983557 metformin harms developmental myelin despite adult neuroprotection; 42270005 OPC recruitment without mature-cell output"])
        w.writerow(["null_result","42983557 oligodendrocyte densities unchanged and AMPK not assayed; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42983557 -> AMPK (pharmacological, unassayed); 42270005 -> inflammation"])
        w.writerow(["subagent_workflow","ses_dd7de40e1ffeJCkob8ej81mb0G; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse OPC models; no human hypothalamic NG2 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"NG2_glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
