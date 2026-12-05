"""VA431 — 7. KURAL 264. UYGULAMA: mek:CB1 (50 kaynak).
  Dalga-10 CB1 raporu ses_dd7f94768ffeLHr8TQZhDCYwCi EPMC core ile dogrulandi. 40135380 kahve kabugu CB1-seramid, 41883411 kenevir yagi CB1 normallestirdi, 42298563 insan eCBome 2-AG artti.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:40135380","mek:CB1","EVIDENCE_LINK"],["PMID:40135380","mek:CB1","ANIMAL_MECHANISM"],["PMID:40135380","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:40135380","mek:DNL","EVIDENCE_LINK"],["PMID:40135380","mek:hipotalamus","MEASUREMENT_ABSENT"],["PMID:40135380","mek:istah_davranis","MEASUREMENT_ABSENT"],["PMID:41883411","mek:CB1","EVIDENCE_LINK"],["PMID:41883411","mek:CB1","ANIMAL_MECHANISM"],["PMID:41883411","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:41883411","mek:DNL","EVIDENCE_LINK"],["PMID:41883411","mek:fruktoz","EVIDENCE_LINK"],["PMID:42298563","mek:CB1","EVIDENCE_LINK"],["PMID:42298563","mek:CB1","PARTIAL_MEASUREMENT"],["PMID:42298563","mek:CB1","MEASUREMENT_ABSENT"],["PMID:42298563","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42298563","mek:DNL","EVIDENCE_LINK"]]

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
    with ((C / "VA430-kanonik-v355.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")
    with (C / "VA431-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["40135380","MOUSE high-fat high-cholesterol diet with coffee-peel polyphenols 2025 (Phytotherapy Research)","polyphenols improved steatosis and insulin resistance, lowered anandamide and 2-AG while blocking hepatic CB1 overexpression, and depleted ceramides with lower SREBP-1c and higher PPARalpha; no central or appetite data","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + DNL bridge"])
        w.writerow(["41883411","RAT female sucrose-rich diet with cannabis oil 2026 (Frontiers in Nutrition)","sucrose-rich diet caused steatosis and endocannabinoid overactivation while cannabis oil improved lipid handling and normalised hepatic CB1 and circulating endocannabinoids, opposing simple blockade narrative","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + DNL/fructose bridges"])
        w.writerow(["42298563","HUMAN 33 adults with severe obesity before and after sleeve gastrectomy 2026 (Lipids in Health and Disease)","improved adiposity and insulin were accompanied by lower EPEA/DHEA and higher 2-AG/2-LG/2-DPG/2-DHG, while before surgery adiposity and dietary fat did not influence the endocannabinoidome","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction + appetite/DNL bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA431")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before
    with (C / "VA431-kanonik-v356.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA430-matris-v366.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 264: CB1 50 -> 53 sources; coffee-peel polyphenols restrain hepatic CB1-ceramide lipogenesis, cannabis oil normalises CB1 in female sucrose-fed rats, and human weight loss raises 2-AG despite metabolic improvement — VA431 (subagent research re-verified in main session)"
    with (C / "VA431-matris-v367.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA431-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 264)"])
        w.writerow(["target","mek:CB1"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","41883411 cannabis oil normalised overexpressed CB1; 42298563 2-AG rose despite metabolic improvement"])
        w.writerow(["null_result","40135380 no central/appetite data; 42298563 no receptor/CNS readout; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> DNL; 41883411 -> fructose; 42298563 -> appetite"])
        w.writerow(["subagent_workflow","ses_dd7f94768ffeLHr8TQZhDCYwCi; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse, rat and human cohorts; no hypothalamic CB1 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
