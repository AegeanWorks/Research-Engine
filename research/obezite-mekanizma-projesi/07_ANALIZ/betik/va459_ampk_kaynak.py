"""VAVA459 — 7. KURAL 292. UYGULAMA: mek:AMPK (56 kaynak). Dalga-14 AMPK raporu ses_dd7b53b34ffe2n6C3Tcp9c4v9P EPMC core ile dogrulandi. 42100877 TBK1-fren, 42665093 SCD1 keton AMPK azaldi, 42952798 dorsomorphin null."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:42100877","mek:AMPK","EVIDENCE_LINK"],["PMID:42100877","mek:AMPK","ANIMAL_MECHANISM"],["PMID:42100877","mek:AMPK","PARTIAL_MEASUREMENT"],["PMID:42100877","mek:DNL","EVIDENCE_LINK"],["PMID:42665093","mek:AMPK","EVIDENCE_LINK"],["PMID:42665093","mek:AMPK","ANIMAL_MECHANISM"],["PMID:42665093","mek:AMPK","PARTIAL_MEASUREMENT"],["PMID:42665093","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42665093","mek:hipotalamus","EVIDENCE_LINK"],["PMID:42665093","mek:DNL","EVIDENCE_LINK"],["PMID:42952798","mek:AMPK","EVIDENCE_LINK"],["PMID:42952798","mek:AMPK","PARTIAL_MEASUREMENT"],["PMID:42952798","mek:AMPK","MEASUREMENT_ABSENT"]]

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
    with ((C / "VA458-kanonik-v383.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")
    with (C / "VA459-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["42100877","MOUSE adipocyte-specific Tbk1 deletion and amlexanox with fasting and AICAR 2026 (JCI Insight)","TBK1 acted as a nutrient-responsive brake on adipocyte AMPK and chronic elevation in obesity limited fasting energy expenditure, while deletion or amlexanox enhanced AMPK activation, mitochondrial function and weight loss with improved insulin sensitivity","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + DNL bridge"])
        w.writerow(["42665093","FISH liver-specific scd1 overexpression with PPARalpha ablation in high-fat-fed black seabream and zebrafish 2026 (Journal of Biological Chemistry)","hepatic SCD1 overexpression reduced lipid deposition and food intake, raised PPARalpha and ketogenesis, and lowered AgRP while raising CART, accompanied by reduced whole-brain AMPK phosphorylation, and PPARalpha ablation weakened the effects","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + appetite/hypothalamus/DNL bridges"])
        w.writerow(["42952798","RAT high-fat MASLD with D-allulose alone or with dorsomorphin 2026 (Frontiers in Nutrition)","D-allulose lowered triglycerides, LDL, insulin and steatosis while dorsomorphin did not block the benefit, and the authors state AMPK activity was not directly measured","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA459")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before
    with (C / "VA459-kanonik-v384.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA458-matris-v394.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 292: AMPK 56 -> 59 sources; a TBK1 brake limits adipocyte AMPK and lipolysis, hepatic SCD1 suppresses intake with reduced brain AMPK phosphorylation, and an AMPK inhibitor fails to block D-allulose benefit while AMPK was never measured — VA459 (subagent research re-verified in main session)"
    with (C / "VA459-matris-v395.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA459-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 292)"])
        w.writerow(["target","mek:AMPK"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42665093 anorexia with decreased rather than increased brain p-AMPK; 42952798 dorsomorphin failed to block benefit"])
        w.writerow(["null_result","42952798 AMPK activity not directly measured and ALT/FBG failed correction; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","42100877/42665093 -> DNL; 42665093 -> appetite/hypothalamus"])
        w.writerow(["subagent_workflow","ses_dd7b53b34ffe2n6C3Tcp9c4v9P; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse, fish and rat models; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
