"""VAVA450 — 7. KURAL 283. UYGULAMA: mek:GLUT5 (54 kaynak). Dalga-13 GLUT5 raporu ses_dd7d0b0b3ffe5aBdKZal0egUYr EPMC core ile dogrulandi. 37238651 HFCS obez fare KHK KO, 35257833 CRC GLUT5-KHK, 37304614 moringa GLUT5 az AMA karaciger fruktoz ayni."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:37238651","mek:GLUT5","EVIDENCE_LINK"],["PMID:37238651","mek:GLUT5","ANIMAL_MECHANISM"],["PMID:37238651","mek:GLUT5","PARTIAL_MEASUREMENT"],["PMID:37238651","mek:fruktoz","EVIDENCE_LINK"],["PMID:37238651","mek:KHK","EVIDENCE_LINK"],["PMID:35257833","mek:GLUT5","EVIDENCE_LINK"],["PMID:35257833","mek:GLUT5","ANIMAL_MECHANISM"],["PMID:35257833","mek:GLUT5","PARTIAL_MEASUREMENT"],["PMID:35257833","mek:fruktoz","EVIDENCE_LINK"],["PMID:35257833","mek:KHK","EVIDENCE_LINK"],["PMID:37304614","mek:GLUT5","EVIDENCE_LINK"],["PMID:37304614","mek:GLUT5","PARTIAL_MEASUREMENT"],["PMID:37304614","mek:GLUT5","MEASUREMENT_ABSENT"],["PMID:37304614","mek:fruktoz","EVIDENCE_LINK"]]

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
    with ((C / "VA449-kanonik-v374.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")
    with (C / "VA450-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["37238651","MOUSE obese metabolic-syndrome pound mice with high-fructose corn syrup and KHK deletion 2023 (Biomolecules)","obese mice showed increased Glut5 and fructokinase expression with enhanced fructose absorption and HFCS caused kidney disease, mortality and oxidative injury that KHK deletion aborted","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/KHK bridges"])
        w.writerow(["35257833","HUMAN colorectal tumour tissue and MOUSE models with GLUT5-KHK interaction 2022 (Cancer Letters)","glucose was insufficient in human CRC and tumour cells upregulated GLUT5 to use fructose, with GLUT5 binding KHK to block its autophagic degradation, while reducing dietary fructose cut tumour growth and restored chemosensitivity","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/KHK bridges"])
        w.writerow(["37304614","RAT high-fructose diet with moringa leaf powder or quercetin for 28 days 2023 (Open Veterinary Journal)","moringa reduced intestinal GLUT5 in duodenum, jejunum and ileum and liver fructose fell in treated groups, but there was no significant difference versus comparators so GLUT5 reduction did not dissociate hepatic fructose","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT/counter-direction + fructose bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA450")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before
    with (C / "VA450-kanonik-v375.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA449-matris-v385.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 283: GLUT5 54 -> 57 sources; obese mice upregulate intestinal GLUT5 before HFCS kidney injury requiring KHK, colorectal cancer uses a GLUT5-KHK complex to weaponise fructose, and reducing intestinal GLUT5 does not clearly dissociate hepatic fructose — VA450 (subagent research re-verified in main session)"
    with (C / "VA450-matris-v386.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA450-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 283)"])
        w.writerow(["target","mek:GLUT5"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","37304614 GLUT5 fell without hepatic fructose dissociation"])
        w.writerow(["null_result","37304614 no significant between-treatment difference in hepatic fructose; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> fructose; 37238651/35257833 -> KHK"])
        w.writerow(["subagent_workflow","ses_dd7d0b0b3ffe5aBdKZal0egUYr; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse, human tumour and rat models; no hypothalamic GLUT5 plus fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
