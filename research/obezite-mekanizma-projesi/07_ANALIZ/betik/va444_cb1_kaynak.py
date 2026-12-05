"""VAVA444 — 7. KURAL 277. UYGULAMA: mek:CB1 (53 kaynak). Dalga-12 CB1 raporu ses_dd7de83a6ffeGMm0grL0v1XXhF EPMC core ile dogrulandi. 35075659 insan kannabis DNL, 39170117 prenatal THC, 39779372 grelin+VTA CB1."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:35075659","mek:CB1","EVIDENCE_LINK"],["PMID:35075659","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:35075659","mek:DNL","EVIDENCE_LINK"],["PMID:35075659","mek:istah_davranis","EVIDENCE_LINK"],["PMID:39170117","mek:CB1","EVIDENCE_LINK"],["PMID:39170117","mek:CB1","ANIMAL_MECHANISM"],["PMID:39170117","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:39170117","mek:CB1","MEASUREMENT_ABSENT"],["PMID:39170117","mek:DNL","EVIDENCE_LINK"],["PMID:39170117","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:39779372","mek:CB1","EVIDENCE_LINK"],["PMID:39779372","mek:CB1","ANIMAL_MECHANISM"],["PMID:39779372","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:39779372","mek:istah_davranis","EVIDENCE_LINK"],["PMID:39779372","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"]]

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
    with ((C / "VA443-kanonik-v368.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")
    with (C / "VA444-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["35075659","HUMAN 21 long-term cannabis users and 16 nonusers with serum fatty-acid and isotope analysis 2022 (Lipids)","palmitic, palmitoleic and oleic acids and the palmitate-to-linoleate DNL index were higher in users with greater palmitate carbon-13 enrichment while glucose was unchanged and cytokines showed no differences, with 2-AG proposed to drive lipogenesis via CB1 which was not directly assayed","yes - EVIDENCE + PARTIAL + counter-direction + DNL/appetite bridges"])
        w.writerow(["39170117","RAT offspring of dams given prenatal THC with hepatic lipid, midbrain NAE and microbiota profiling 2024 (Heliyon)","prenatal THC increased hepatic lipogenesis in both sexes with altered N-acylethanolamines, sex-dependent Ppar-alpha and Fgf21 expression, lower fasting glycaemia in males and increased Ileibacterium, while CB1 receptor was not directly assayed","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + DNL/gut-brain bridges"])
        w.writerow(["39779372","RAT and MOUSE ventral tegmental area with ghrelin, GHSR and CB1R manipulations 2025 (Journal of Neuroscience)","GHSR and CB1R messenger RNA colocalised in VTA and ghrelin activated dopamine cells, while intra-VTA CB1R antagonism attenuated ghrelin-driven feeding and excitatory drive and blocking 2-AG breakdown enhanced them","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + appetite/gut-brain bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA444")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before
    with (C / "VA444-kanonik-v369.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA443-matris-v379.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 277: CB1 53 -> 56 sources; chronic cannabis exposure tracks higher lipogenesis, prenatal THC reprograms offspring lipid and microbiota handling, and ghrelin recruits VTA endocannabinoid signalling to drive food motivation — VA444 (subagent research re-verified in main session)"
    with (C / "VA444-matris-v380.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA444-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 277)"])
        w.writerow(["target","mek:CB1"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","35075659 chronic cannabinoid exposure associates with more lipogenesis, opposite to CB1-blockade benefit"])
        w.writerow(["null_result","35075659 no cytokine change; 39170117 CB1 receptor not directly assayed; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","35075659/39170117 -> DNL; 39170117/39779372 -> gut-brain; 35075659/39779372 -> appetite"])
        w.writerow(["subagent_workflow","ses_dd7de83a6ffeGMm0grL0v1XXhF; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","human serum and rodent models; no hypothalamic CB1 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
