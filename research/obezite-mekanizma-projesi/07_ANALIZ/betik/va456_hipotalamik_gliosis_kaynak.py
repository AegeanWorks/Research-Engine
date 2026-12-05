"""VAVA456 — 7. KURAL 289. UYGULAMA: mek:hipotalamik_gliosis (55 kaynak). Dalga-14 gliosis raporu ses_dd7b5fdceffepZuYNZ3ZcMhExW EPMC core ile dogrulandi. 32297553 cinsiyet + HFHS, 29991652 HDL/apoA-I, 26453898 neonatal nikotin."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:32297553","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:32297553","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:32297553","mek:hipotalamik_gliosis","MEASUREMENT_ABSENT"],["PMID:32297553","mek:astrosit","EVIDENCE_LINK"],["PMID:32297553","mek:mikroglia","EVIDENCE_LINK"],["PMID:32297553","mek:hipotalamus","EVIDENCE_LINK"],["PMID:32297553","mek:inflamasyon","EVIDENCE_LINK"],["PMID:29991652","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:29991652","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:29991652","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:29991652","mek:astrosit","EVIDENCE_LINK"],["PMID:29991652","mek:hipotalamus","EVIDENCE_LINK"],["PMID:29991652","mek:inflamasyon","EVIDENCE_LINK"],["PMID:26453898","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:26453898","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:26453898","mek:hipotalamik_gliosis","MEASUREMENT_ABSENT"],["PMID:26453898","mek:astrosit","EVIDENCE_LINK"],["PMID:26453898","mek:mikroglia","EVIDENCE_LINK"],["PMID:26453898","mek:hipotalamus","EVIDENCE_LINK"],["PMID:26453898","mek:inflamasyon","EVIDENCE_LINK"],["PMID:26453898","mek:leptin","EVIDENCE_LINK"]]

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
    with ((C / "VA455-kanonik-v380.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")
    with (C / "VA456-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["32297553","MOUSE high-fat high-sucrose diet with sex comparison of gut microbiome and hypothalamic glia 2022 (Nutritional Neuroscience)","female HFHS mice showed less hypothalamic astrocyte densitometry and no significant microglial change while males showed no astrogliosis change but increased microgliosis, despite greater weight gain in males","yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT + counter-direction + astrocyte/microglia/hypothalamus/inflammation bridges"])
        w.writerow(["29991652","MOUSE apoa1 knockout low-HDL model with reconstituted HDL rescue 2018 (Journal of Lipid Research)","low HDL enhanced hypothalamic astrogliosis with mitochondrial compromise and increased fat mass, glucose and hepatic triglycerides, while reconstituted HDL normalised hypothalamic inflammation and mitochondrial markers","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + astrocyte/hypothalamus/inflammation bridges"])
        w.writerow(["26453898","RAT neonatal nicotine exposure via osmotic minipump with adult hypothalamic glia and cytokine profiling 2015 (Journal of Neuroendocrinology)","offspring developed obesity and hyperleptinaemia with large increases in astrocyte number and GFAP density across ARC, PVN and lateral hypothalamus, while hypothalamic IL-6 was unchanged and MCP-1 rose only in the periventricular nucleus","yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (IL-6 null) + astrocyte/microglia/hypothalamus/inflammation/leptin bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA456")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before
    with (C / "VA456-kanonik-v381.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA455-matris-v391.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 289: hypothalamic gliosis 55 -> 58 sources; HFHS gliosis diverges by sex, low HDL via apoA-I enhances hypothalamic astrogliosis with HDL rescue, and neonatal nicotine produces region-specific gliosis with an IL-6 null — VA456 (subagent research re-verified in main session)"
    with (C / "VA456-matris-v392.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA456-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 289)"])
        w.writerow(["target","mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","32297553 female astrocyte signal fell while male microgliosis rose; 26453898 gliosis without IL-6 change"])
        w.writerow(["null_result","32297553 no male astrogliosis and no female microglial change; 26453898 IL-6 unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> astrocyte/hypothalamus/inflammation; 32297553/26453898 -> microglia; 26453898 -> leptin"])
        w.writerow(["subagent_workflow","ses_dd7b5fdceffepZuYNZ3ZcMhExW; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse and rat hypothalamic gliosis; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
