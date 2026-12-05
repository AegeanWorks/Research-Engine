"""VAVA455 — 7. KURAL 288. UYGULAMA: mek:CVO (55 kaynak). Dalga-14 CVO raporu ses_dd7b65dc7ffe8ORWUbyNKNM4qI EPMC core ile dogrulandi. 38064571 AP GFRAL glukoz, 32005766 OVLT susamlik/tuz ayrimi, 40059655 HFD dehidrasyon SFO."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:38064571","mek:CVO","EVIDENCE_LINK"],["PMID:38064571","mek:CVO","ANIMAL_MECHANISM"],["PMID:38064571","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:38064571","mek:CVO","MEASUREMENT_ABSENT"],["PMID:38064571","mek:BBB","EVIDENCE_LINK"],["PMID:38064571","mek:istah_davranis","MEASUREMENT_ABSENT"],["PMID:32005766","mek:CVO","EVIDENCE_LINK"],["PMID:32005766","mek:CVO","ANIMAL_MECHANISM"],["PMID:32005766","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:32005766","mek:CVO","MEASUREMENT_ABSENT"],["PMID:32005766","mek:BBB","EVIDENCE_LINK"],["PMID:32005766","mek:istah_davranis","EVIDENCE_LINK"],["PMID:32005766","mek:hipotalamus","EVIDENCE_LINK"],["PMID:40059655","mek:CVO","EVIDENCE_LINK"],["PMID:40059655","mek:CVO","ANIMAL_MECHANISM"],["PMID:40059655","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:40059655","mek:CVO","MEASUREMENT_ABSENT"],["PMID:40059655","mek:BBB","EVIDENCE_LINK"],["PMID:40059655","mek:hipotalamus","EVIDENCE_LINK"],["PMID:40059655","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA454-kanonik-v379.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")
    with (C / "VA455-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["38064571","RAT high-fat diet with area-postrema GDF15 infusion and local GFRAL knockdown 2024 (Diabetes)","area-postrema GDF15 raised glucose tolerance and insulin sensitivity and lowered hepatic glucose production without changing food intake, body weight or plasma insulin, and GFRAL knockdown abolished GDF15 and metformin effects","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + BBB/appetite bridges"])
        w.writerow(["32005766","RAT OVLT patch-clamp, single-unit recording and optogenetics with hypertonic NaCl and angiotensin II 2020 (Journal of Neuroscience)","individual OVLT neurons integrated NaCl and AngII signals, and optogenetic excitation drove thirst but not salt appetite while inhibition attenuated hypernatraemic and AngII thirst but not hypovolaemic thirst","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + BBB/appetite/hypothalamus bridges"])
        w.writerow(["40059655","RAT high-fat diet with 24-hour water deprivation and renal denervation 2025 (American Journal of Physiology Regulatory Integrative and Comparative Physiology)","dehydrated HFD rats showed greater subfornical-organ and supraoptic activation, lower water intake and stronger antidiuresis, with renal denervation not altering the responses and pressure rise more AT1-dependent","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + BBB/hypothalamus/appetite bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA455")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before
    with (C / "VA455-kanonik-v380.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA454-matris-v390.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 288: circumventricular organs 55 -> 58 sources; area-postrema GFRAL improves glucose handling independent of intake and weight, OVLT separates thirst from salt appetite, and dehydrated high-fat-fed rats show SFO activation with AT1 dependence — VA455 (subagent research re-verified in main session)"
    with (C / "VA455-matris-v391.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA455-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 288)"])
        w.writerow(["target","mek:CVO"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","32005766 thirst driven but salt appetite absent and hypovolaemic thirst unaffected; 38064571 glucose benefit without intake or weight change"])
        w.writerow(["null_result","38064571 no intake, weight or insulin change; 32005766 no salt appetite; 40059655 renal denervation null; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> BBB; 32005766/40059655 -> hypothalamus/appetite"])
        w.writerow(["subagent_workflow","ses_dd7b65dc7ffe8ORWUbyNKNM4qI; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","rat CVO studies; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
