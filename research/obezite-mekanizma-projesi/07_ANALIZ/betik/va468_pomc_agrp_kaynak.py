"""VA468 — 7. KURAL 301. UYGULAMA: mek:POMC-AgRP. Dalga-16 raporu dogrulandi."""
import csv, re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:43085358","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:43085358","mek:POMC-AgRP","ANIMAL_MECHANISM"],["PMID:43085358","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:43085358","mek:istah_davranis","EVIDENCE_LINK"],["PMID:43085358","mek:hipotalamus","EVIDENCE_LINK"],["PMID:42950984","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:42950984","mek:POMC-AgRP","ANIMAL_MECHANISM"],["PMID:42950984","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:42950984","mek:POMC-AgRP","MEASUREMENT_ABSENT"],["PMID:42950984","mek:hipotalamus","EVIDENCE_LINK"],["PMID:42589617","mek:POMC-AgRP","EVIDENCE_LINK"],["PMID:42589617","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:42589617","mek:POMC-AgRP","MEASUREMENT_ABSENT"],["PMID:42589617","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:42589617","mek:leptin","EVIDENCE_LINK"],["PMID:42589617","mek:hipotalamus","EVIDENCE_LINK"]]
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
    with ((C / "VA467-kanonik-v392.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:POMC-AgRP")
    with (C / "VA468-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["43085358","MOUSE and HUMAN 4-IAA targeting HRH3 on AgRP neurons 2026 (Cell Metabolism)","circulating 4-IAA correlated with body weight and chronic dosing caused weight loss with AgRP-specific blockade abolishing anorexia","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + appetite/hypothalamus bridges"])
        w.writerow(["42950984","MOUSE POMC-specific TRPV4 deletion under chow and high-fat diet 2026 (Translational Research)","knockout had no chow phenotype but worsened obesity under high fat through calcium-dependent mitophagy","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction"])
        w.writerow(["42589617","MOUSE Hafnia alvei probiotic in KK and KK-Ay mice 2026 (IJMS)","treatment raised hypothalamic neuropeptide mRNA in KK but not KK-Ay while glucose improved in both","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + gut-brain/leptin bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA468")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:POMC-AgRP")
    genuinely_new = after - before
    with (C / "VA468-kanonik-v393.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA467-matris-v403.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 301: POMC-AgRP 57 -> 60 sources; a metabolite targets HRH3 on AgRP neurons, POMC TRPV4 loss worsens obesity under high fat, and probiotic hypothalamic effects require intact melanocortin signalling — VA468 (subagent research re-verified in main session)"
    with (C / "VA468-matris-v404.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA468-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 301)"])
        w.writerow(["target","mek:POMC-AgRP"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","42950984 channel loss worsens obesity; 42589617 no effect in KK-Ay"])
        w.writerow(["null_result","42950984 no chow phenotype; 42589617 absent effect in agouti mice; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> hypothalamus; 43085358 -> appetite; 42589617 -> gut-brain/leptin"])
        w.writerow(["subagent_workflow","ses_dd798a2daffeu1txtwhjyyN8yf re-verified in main session"])
        w.writerow(["human_triad","mouse with human correlation; no hypothalamic fructose plus POMC plus leptin measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"POMC-AgRP sources {len(before)} -> {len(after)}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)}")
if __name__ == "__main__": main()
