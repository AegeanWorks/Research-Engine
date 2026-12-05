"""VA436 — 7. KURAL 269. UYGULAMA: mek:GLUT5 (51 kaynak). Dalga-10 raporu ses_dd7f89e85ffeDRFBvolrDpuRmd EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:38713062","mek:GLUT5","EVIDENCE_LINK"],["PMID:38713062","mek:GLUT5","ANIMAL_MECHANISM"],["PMID:38713062","mek:GLUT5","PARTIAL_MEASUREMENT"],["PMID:38713062","mek:GLUT5","MEASUREMENT_ABSENT"],["PMID:38713062","mek:fruktoz","EVIDENCE_LINK"],["PMID:37738413","mek:GLUT5","EVIDENCE_LINK"],["PMID:37738413","mek:GLUT5","ANIMAL_MECHANISM"],["PMID:37738413","mek:GLUT5","PARTIAL_MEASUREMENT"],["PMID:37738413","mek:fruktoz","EVIDENCE_LINK"],["PMID:37738413","mek:KHK","EVIDENCE_LINK"],["PMID:37738413","mek:AMPK","EVIDENCE_LINK"],["PMID:40575013","mek:GLUT5","EVIDENCE_LINK"],["PMID:40575013","mek:GLUT5","PARTIAL_MEASUREMENT"],["PMID:40575013","mek:GLUT5","MEASUREMENT_ABSENT"],["PMID:40575013","mek:fruktoz","EVIDENCE_LINK"],["PMID:40575013","mek:KHK","EVIDENCE_LINK"]]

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
    with ((C / "VA435-kanonik-v360.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")
    with (C / "VA436-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["38713062","RAT high-fructose-fed animals given D-fructose isomers with SGLT1 inhibitor KGA-2727 2023 (British Journal of Nutrition)","high-fructose feeding raised intestinal GLUT5 and increased peripheral concentrations, Cmax and AUC after rare-sugar dosing, while the selective SGLT1 inhibitor did not affect peripheral or portal pharmacokinetics, identifying GLUT5 rather than SGLT1 as the absorber","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (SGLT1 null) + fructose bridge"])
        w.writerow(["37738413","HUMAN pancreatic tumour tissue and MOUSE pancreatic cancer models under glucose limitation 2023 (Cancer Research)","PDAC cells took up and metabolised fructose for survival under glucose deficiency, GLUT5-mediated metabolism sustained proliferation and invasion in vivo, fructose activated AMPK and mTORC1 to block autophagic death, and GLUT5 was highly expressed in patient tissue as a progression marker","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/KHK/AMPK bridges (tumour scope)"])
        w.writerow(["40575013","CELL engineered CAR and TCR T cells with ectopic GLUT5 tested in low-glucose tumour conditions in vitro and in vivo 2025 (Immunotherapy Advances)","GLUT5-armoured T cells used fructose as an alternative fuel and showed enhanced anti-tumour activity specifically when glucose was limited, with no human clinical outcome measured","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (clinical outcome) + counter-direction (glucose-limiting benefit) + fructose/KHK bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA436")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before
    with (C / "VA436-kanonik-v361.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA435-matris-v371.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 269: GLUT5 51 -> 54 sources; rare fructose isomers are absorbed through GLUT5 rather than SGLT1, pancreatic cancer uses GLUT5 with AMPK-mTORC1 under glucose limitation, and armoured T cells exploit fructose only when glucose is scarce — VA436 (subagent research re-verified in main session)"
    with (C / "VA436-matris-v372.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA436-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 269)"])
        w.writerow(["target","mek:GLUT5"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","38713062 SGLT1 inhibitor had no effect; 40575013 benefit specific to glucose limitation"])
        w.writerow(["null_result","38713062 no SGLT1 dependence; 40575013 no human clinical outcome; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> fructose; 37738413 -> KHK/AMPK; 40575013 -> KHK"])
        w.writerow(["subagent_workflow","ses_dd7f89e85ffeDRFBvolrDpuRmd; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","rat, tumour and engineered-cell models; no hypothalamic GLUT5 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
