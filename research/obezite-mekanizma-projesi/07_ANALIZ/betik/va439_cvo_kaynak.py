"""VAVA439 — 7. KURAL 272. UYGULAMA: mek:CVO (52 kaynak). Dalga-11 CVO raporu ses_dd7e9e397ffeLoqTiblTL1jl5o EPMC core ile dogrulandi. 39612642 açlik SFO Nav1.3, 39705721 OVLT lezyonu 2K1C hipertansiyon, 41438692 SFO prosaposin birikimi polidipsi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:39612642","mek:CVO","EVIDENCE_LINK"],["PMID:39612642","mek:CVO","ANIMAL_MECHANISM"],["PMID:39612642","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:39612642","mek:hipotalamus","EVIDENCE_LINK"],["PMID:39612642","mek:BBB","EVIDENCE_LINK"],["PMID:39612642","mek:istah_davranis","EVIDENCE_LINK"],["PMID:39705721","mek:CVO","EVIDENCE_LINK"],["PMID:39705721","mek:CVO","ANIMAL_MECHANISM"],["PMID:39705721","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:39705721","mek:BBB","EVIDENCE_LINK"],["PMID:39705721","mek:istah_davranis","EVIDENCE_LINK"],["PMID:41438692","mek:CVO","EVIDENCE_LINK"],["PMID:41438692","mek:CVO","ANIMAL_MECHANISM"],["PMID:41438692","mek:CVO","MEASUREMENT_ABSENT"],["PMID:41438692","mek:istah_davranis","EVIDENCE_LINK"],["PMID:41438692","mek:BBB","EVIDENCE_LINK"]]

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
    with ((C / "VA438-kanonik-v363.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")
    with (C / "VA439-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["39612642","RAT 48-hour fasting with subfornical organ Nav1.3 expression and patch-clamp 2024 (Biochemical and Biophysical Research Communications)","fasting downregulated SFO Nav1.3 messenger RNA and reduced peak sodium current density, shifted activation and inactivation, slowed recovery, depolarised spike threshold and reduced spontaneous action potentials","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/BBB/appetite bridges"])
        w.writerow(["39705721","RAT 2 kidney 1 clip renovascular hypertension with OVLT lesion 2025 (American Journal of Physiology Regulatory Integrative and Comparative Physiology)","OVLT lesion attenuated neurogenic pressor activity, water intake, copeptin release and renal inflammation in non-salt-dependent hypertension, extending OVLT control beyond salt models","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + BBB/appetite bridges"])
        w.writerow(["41438692","MOUSE prosaposin-deficient animals with subfornical-organ microglial accumulation and primary polydipsia 2026 (Biochemistry and Biophysics Reports)","prosaposin and progranulin accumulated around the SFO with infiltrating CD68-positive microglia and elevated c-Fos, while LAMP1 rose but prosaposin-LAMP1 colocalisation fell, indicating failed lysosomal delivery; no peripheral metabolic signal was measured","yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT + counter-direction + appetite/BBB bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA439")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before
    with (C / "VA439-kanonik-v364.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA438-matris-v374.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 272: circumventricular organs 52 -> 55 sources; fasting remodels subfornical-organ sodium channel excitability, OVLT lesion attenuates renovascular hypertension and polydipsia, and SFO prosaposin accumulation drives polydipsia with failed lysosomal delivery — VA439 (subagent research re-verified in main session)"
    with (C / "VA439-matris-v375.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA439-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 272)"])
        w.writerow(["target","mek:CVO"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","41438692 prosaposin rose while lysosomal colocalisation fell"])
        w.writerow(["null_result","41438692 no glucose, insulin, leptin, angiotensin or fructose measurement; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> BBB/appetite; 39612642 -> hypothalamus"])
        w.writerow(["subagent_workflow","ses_dd7e9e397ffeLoqTiblTL1jl5o; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","rat and mouse CVO studies; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
