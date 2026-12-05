"""VAVA457 — 7. KURAL 290. UYGULAMA: mek:tanycit (55 kaynak). Dalga-14 tanycit raporu ses_dd7b5c0cdffe5ONs3OKg0hK6pI EPMC core ile dogrulandi. 21486800 ATP glukosensing, 21297988 MCT laktat, 22446882 median eminence nörojenez. Fruktoz hicbirinde yok."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:21486800","mek:tanycit","EVIDENCE_LINK"],["PMID:21486800","mek:tanycit","ANIMAL_MECHANISM"],["PMID:21486800","mek:tanycit","MEASUREMENT_ABSENT"],["PMID:21486800","mek:hipotalamus","EVIDENCE_LINK"],["PMID:21297988","mek:tanycit","EVIDENCE_LINK"],["PMID:21297988","mek:tanycit","PARTIAL_MEASUREMENT"],["PMID:21297988","mek:tanycit","MEASUREMENT_ABSENT"],["PMID:21297988","mek:astrosit","EVIDENCE_LINK"],["PMID:21297988","mek:hipotalamus","EVIDENCE_LINK"],["PMID:22446882","mek:tanycit","EVIDENCE_LINK"],["PMID:22446882","mek:tanycit","ANIMAL_MECHANISM"],["PMID:22446882","mek:tanycit","MEASUREMENT_ABSENT"],["PMID:22446882","mek:hipotalamus","EVIDENCE_LINK"],["PMID:22446882","mek:leptin","MEASUREMENT_ABSENT"]]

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
    with ((C / "VA456-kanonik-v381.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")
    with (C / "VA457-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["21486800","RAT third-ventricle tanycyte calcium imaging and ATP release with glucose stimulation 2011 (Journal of Physiology)","tanycytes showed calcium waves and released ATP in response to glucose and non-metabolisable analogues, providing direct evidence of tanycyte glucosensing, while fructose and leptin were not measured","yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT + hypothalamus bridge"])
        w.writerow(["21297988","RAT third-ventricle tanycytes and primary cultures with MCT1/MCT4 lactate transport 2011 (PLoS One)","both monocarboxylate transporters mediated inhibitor-sensitive lactate influx and glucose induced lactate efflux that was blocked by MCT inhibitors, supporting a tanycyte-to-neuron lactate shuttle, with no fructose or leptin readout","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + astrocyte/hypothalamus bridges"])
        w.writerow(["22446882","MOUSE median-eminence tanycyte fate mapping with neurogenesis blockade 2012 (Nature Neuroscience)","median-eminence tanycytes generated newborn neurons in adults and blocking this neurogenesis altered body weight and metabolic activity, with no central fructose or leptin measurement","yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT + hypothalamus/leptin-null bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA457")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before
    with (C / "VA457-kanonik-v382.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA456-matris-v392.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 290: tanycytes 55 -> 58 sources; third-ventricle tanycytes sense glucose through ATP release, shuttle lactate to neighbouring neurons through MCT transporters, and form a diet-responsive neurogenic niche whose blockade changes body weight — none measures fructose — VA457 (subagent research re-verified in main session)"
    with (C / "VA457-matris-v393.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA457-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 290)"])
        w.writerow(["target","mek:tanycit"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","No classic counter in these foundational papers; MEASUREMENT_ABSENT used for the fructose/leptin gap"])
        w.writerow(["null_result","Fructose and leptin absent in all three and tanycyte neurogenesis blockade gave only altered weight; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> hypothalamus; 21297988 -> astrocyte; 22446882 -> leptin null"])
        w.writerow(["subagent_workflow","ses_dd7b5c0cdffe5ONs3OKg0hK6pI; all 3 PMIDs re-verified via EPMC core EXT_ID"])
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
