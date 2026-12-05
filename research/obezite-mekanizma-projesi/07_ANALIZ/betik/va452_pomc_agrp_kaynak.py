"""VAVA452 — 7. KURAL 285. UYGULAMA: mek:POMC-AgRP (54 kaynak). Dalga-13 POMC raporu ses_dd7d0723cffey6LbIdlvZhOUXs EPMC core ile dogrulandi. 42829179 astrosit EV POMC, 40664708 POMC leptini HPA, 41951597 AgRP birincil kirpik butirat."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42829179","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:42829179","mek:POMC-AgRP","ANIMAL_MECHANISM"],["PMID:42829179","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:42829179","mek:hipotalamus","EVIDENCE_LINK"],["PMID:42829179","mek:istah_davranis","EVIDENCE_LINK"],["PMID:40664708","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:40664708","mek:POMC-AgRP","ANIMAL_MECHANISM"],["PMID:40664708","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:40664708","mek:POMC-AgRP","MEASUREMENT_ABSENT"],["PMID:40664708","mek:leptin","EVIDENCE_LINK"],["PMID:40664708","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41951597","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:41951597","mek:POMC-AgRP","ANIMAL_MECHANISM"],["PMID:41951597","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:41951597","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:41951597","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41951597","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA451-kanonik-v376.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:POMC-AgRP")
    with (C / "VA452-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42829179","MOUSE hypothalamic astrocyte extracellular vesicles with fatty-acid loading and ICV or arcuate infusion 2026 (Metabolism Clinical and Experimental)","astrocyte vesicles were internalised by POMC neurons and raised Pomc expression, and their infusion altered mitochondrial density, mitochondria-ER contacts, food intake and glucose metabolism with donor fatty-acid and sex dependence","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/appetite bridges"])
        w.writerow(["40664708","MOUSE Lepr deletion in AgRP versus POMC neurons with fasting and HPA-axis readouts 2025 (Scientific Reports)","AgRP Lepr deletion did not affect fasting HPA activation, while POMC Lepr deletion abolished the corticosterone rise with unchanged plasma leptin and no change in PVN CRF activity","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + leptin/hypothalamus bridges"])
        w.writerow(["41951597","MOUSE hypothalamic and AgRP-specific primary cilia disruption with butyrate 2026 (Nature Communications)","peripheral or central butyrate enhanced hypothalamic ciliogenesis, suppressed food intake and improved glucose homeostasis, while cilia disruption in hypothalamus or AgRP neurons but not ventromedial hypothalamus abolished the effects","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (VMH control) + gut-brain/hypothalamus/appetite bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA452")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:POMC-AgRP")
    genuinely_new = after - before
    with (C / "VA452-kanonik-v377.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA451-matris-v387.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 285: POMC-AgRP 54 -> 57 sources; astrocyte vesicles reshape POMC mitochondria and intake, POMC rather than AgRP leptin signalling drives the fasting HPA response, and AgRP primary cilia are required for butyrate anorexia — VA452 (subagent research re-verified in main session)"
    with (C / "VA452-matris-v388.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA452-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 285)"])
        w.writerow(["target","mek:POMC-AgRP"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","40664708 AgRP Lepr deletion null while POMC deletion abolished response; 41951597 VMH cilia disruption null"])
        w.writerow(["null_result","40664708 no rise in ARC AgRP immunoreactivity or PVN CRF; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42829179/40664708/41951597 -> hypothalamus; 42829179/41951597 -> appetite; 40664708 -> leptin; 41951597 -> gut-brain"])
        w.writerow(["subagent_workflow","ses_dd7d0723cffey6LbIdlvZhOUXs; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse POMC/AgRP studies; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"POMC-AgRP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
