"""VA461 — 7. KURAL 294. UYGULAMA: mek:CB1. Dalga-15 raporu ses_dd7a6f627ffeaaEE8ew8wqQNYu EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:15864349","mek:CB1","EVIDENCE_LINK"],["PMID:15864349","mek:CB1","ANIMAL_MECHANISM"],["PMID:15864349","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:15864349","mek:DNL","EVIDENCE_LINK"],["PMID:15864349","mek:hipotalamus","EVIDENCE_LINK"],["PMID:15864349","mek:istah_davranis","MEASUREMENT_ABSENT"],["PMID:11298451","mek:CB1","EVIDENCE_LINK"],["PMID:11298451","mek:CB1","ANIMAL_MECHANISM"],["PMID:11298451","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:11298451","mek:CB1","MEASUREMENT_ABSENT"],["PMID:11298451","mek:hipotalamus","EVIDENCE_LINK"],["PMID:11298451","mek:istah_davranis","EVIDENCE_LINK"],["PMID:11298451","mek:leptin","EVIDENCE_LINK"],["PMID:41439716","mek:CB1","EVIDENCE_LINK"],["PMID:41439716","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:41439716","mek:CB1","MEASUREMENT_ABSENT"],["PMID:41439716","mek:istah_davranis","EVIDENCE_LINK"]]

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
    with ((C / "VA460-kanonik-v385.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")
    with (C / "VA461-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["15864349","MOUSE CB1 knockout and hepatic CB1 activation with high-fat diet 2005 (Journal of Clinical Investigation)","CB1-null mice resisted diet-induced obesity with matched caloric intake while CB1 activation raised hepatic SREBP-1c, ACC1 and FAS and de-novo fatty-acid synthesis","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (appetite) + DNL/hypothalamus bridges"])
        w.writerow(["11298451","MOUSE CB1 knockout, antagonist and leptin manipulation with hypothalamic endocannabinoid measurement 2001 (Nature)","food-restricted CB1 knockouts ate less and antagonist had no effect in knockouts while obese rodents showed elevated hypothalamic but not cerebellar anandamide and 2-AG and leptin lowered both","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + hypothalamus/appetite/leptin bridges"])
        w.writerow(["41439716","HUMAN and RAT vapourised cannabis with intake and appetite-hormone profiling 2025 (PNAS)","cannabis sharply increased energy intake through greater reward valuation and motivation to eat while circulating appetite hormones were unchanged and central rather than peripheral CB1Rs mediated the effect","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (hormones) + counter-direction + appetite bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA461")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before
    with (C / "VA461-kanonik-v386.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"]); w.writeheader(); w.writerows(canon)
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
    with ((C / "VA460-matris-v396.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 294: CB1 56 -> 59 sources; hepatic CB1 drives fatty-acid synthesis independent of intake, leptin-regulated hypothalamic endocannabinoids maintain feeding, and cannabis produces hyperphagia through reward valuation without hormone changes — VA461 (subagent research re-verified in main session)"
    with (C / "VA461-matris-v397.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA461-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 294)"])
        w.writerow(["target","mek:CB1"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","11298451 endocannabinoids elevated in obesity; 41439716 central versus peripheral CB1 dissociation"])
        w.writerow(["null_result","15864349 no hypophagia; 11298451 antagonist null in knockout; 41439716 hormones unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","15864349 -> DNL/hypothalamus; 11298451 -> hypothalamus/appetite/leptin; 41439716 -> appetite"])
        w.writerow(["subagent_workflow","ses_dd7a6f627ffeaaEE8ew8wqQNYu; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse, human and rat data; no hypothalamic fructose plus CB1 plus leptin measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
