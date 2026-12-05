"""VAVA449 — 7. KURAL 282. UYGULAMA: mek:ChREBP (54 kaynak). Dalga-13 ChREBP raporu ses_dd7d0e522ffeONLna0Ke3ihl1l EPMC core ile dogrulandi. 40073115 MLX fosforilasyonu, 39626011 Them1 direnci, 39885014 CD4 T HIF1a koruyucu."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:40073115","mek:ChREBP","EVIDENCE_LINK"],["PMID:40073115","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:40073115","mek:DNL","EVIDENCE_LINK"],["PMID:39626011","mek:ChREBP","EVIDENCE_LINK"],["PMID:39626011","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:39626011","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:39626011","mek:DNL","EVIDENCE_LINK"],["PMID:39885014","mek:ChREBP","EVIDENCE_LINK"],["PMID:39885014","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:39885014","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:39885014","mek:inflamasyon","EVIDENCE_LINK"]]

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
    with ((C / "VA448-kanonik-v373.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")
    with (C / "VA449-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["40073115","MOLECULAR MLX phosphorylation and ChREBP-MLX heterotetramer with Drosophila validation 2025 (Science Advances)","MLX phosphorylation on a conserved CK2 and GSK3 motif was required for heterotetramer formation and transcriptional activity, while high glucose-6-phosphate inhibited MLX phosphorylation and ChoRE binding, a negative feedback on lipogenic genes","yes - EVIDENCE + PARTIAL + counter-direction + DNL bridge"])
        w.writerow(["39626011","MOUSE brown and beige adipose ChREBP-Them1 axis under chronic cold or nutrient stress 2024 (Science Signaling)","ChREBP induced Them1 in thermogenic adipose tissue and Them1-null mice resisted high-fat-diet obesity, while nuclear Them1 bound ChREBP and reduced its glycolysis and lipogenesis target genes","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + DNL bridge"])
        w.writerow(["39885014","MOUSE CD4 T-cell Hif-1alpha ablation and Chrebp-null transfer in diabetic kidney disease 2025 (Diabetologia)","high glucose drove HIF-1alpha through a ChREBP site and T-cell ablation accelerated kidney disease while Chrebp-null CD4 cells worsened damage through Th1 and interferon-gamma signalling","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction (protective) + inflammation bridge"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA449")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before
    with (C / "VA449-kanonik-v374.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA448-matris-v384.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 282: ChREBP 54 -> 57 sources; MLX phosphorylation is required for ChoRE binding but high glucose-6-phosphate suppresses it, Them1 is a ChREBP-induced brake on lipogenesis, and a ChREBP-HIF-1alpha T-cell axis protects diabetic kidney — VA449 (subagent research re-verified in main session)"
    with (C / "VA449-matris-v385.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA449-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 282)"])
        w.writerow(["target","mek:ChREBP"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","40073115 high G6P inhibits ChoRE binding; 39626011 Them1 suppresses ChREBP lipogenesis; 39885014 ChREBP axis protective"])
        w.writerow(["null_result","No fructose-specific readout in these records; PARTIAL_MEASUREMENT retained"])
        w.writerow(["bridges","40073115/39626011 -> DNL; 39885014 -> inflammation"])
        w.writerow(["subagent_workflow","ses_dd7d0e522ffeONLna0Ke3ihl1l; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","molecular, mouse and human-context data; no hypothalamic fructose plus ChREBP plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
