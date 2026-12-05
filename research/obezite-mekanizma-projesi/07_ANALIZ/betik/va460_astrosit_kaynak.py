"""VA460 — 7. KURAL 293. UYGULAMA: mek:astrosit (56 kaynak). Dalga-14 raporu ses_dd7b5132effe0ieTat8TkSh0Cw EPMC core ile dogrulandi."""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")
CANDIDATE_EDGES = [["PMID:40235166","mek:astrosit","EVIDENCE_LINK"],["PMID:40235166","mek:astrosit","ANIMAL_MECHANISM"],["PMID:40235166","mek:astrosit","PARTIAL_MEASUREMENT"],["PMID:40235166","mek:hipotalamus","EVIDENCE_LINK"],["PMID:40235166","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:40624006","mek:astrosit","EVIDENCE_LINK"],["PMID:40624006","mek:astrosit","ANIMAL_MECHANISM"],["PMID:40624006","mek:astrosit","PARTIAL_MEASUREMENT"],["PMID:40624006","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42726406","mek:astrosit","EVIDENCE_LINK"],["PMID:42726406","mek:astrosit","PARTIAL_MEASUREMENT"],["PMID:42726406","mek:astrosit","MEASUREMENT_ABSENT"],["PMID:42726406","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:42726406","mek:inflamasyon","EVIDENCE_LINK"]]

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
    with ((C / "VA459-kanonik-v384.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")
    with (C / "VA460-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid","species","finding","attached"])
        w.writerow(["40235166","MOUSE high-fat diet with puberty timing and hypothalamic astrocyte apposition onto GnRH neurons 2025 (Journal of Neuroendocrinology)","HFD advanced puberty and increased astrocyte apposition onto GnRH neurons in the medial preoptic area and arcuate and median eminence, with enhanced glial-neuronal association proposed to raise GnRH excitability","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/gliosis bridges"])
        w.writerow(["40624006","MOUSE chemogenetic manipulation of striatal astrocytes under chronic high-fat high-sucrose diet 2025 (Nature Communications)","striatal astrocyte manipulation directly altered peripheral metabolism and reversed diet-induced cognitive deficits in obese mice, showing an extra-hypothalamic glial route","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction + appetite bridge"])
        w.writerow(["42726406","CELL cultured hypothalamic astrocytes from streptozotocin-dementia rats with senescence marker panel 2026 (Neurochemical Research)","cultured astrocytes showed reduced glutamine synthetase and glutathione with elevated FOXO3a, Nrf2, NF-kB, p53/p21/p16 and SASP factors while Lamin B1 was unchanged","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (Lamin B1 null) + gliosis/inflammation bridges"])
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA460")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before
    with (C / "VA460-kanonik-v385.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA459-matris-v395.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 293: astrocytes 56 -> 59 sources; high-fat diet increases astrocyte apposition onto GnRH neurons, striatal astrocyte manipulation reverses diet-induced deficits outside the hypothalamus, and hypothalamic astrocytes acquire a senescent phenotype with an unchanged Lamin B1 marker — VA460 (subagent research re-verified in main session)"
    with (C / "VA460-matris-v396.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)
    with (C / "VA460-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["rule","source concentration (application 293)"])
        w.writerow(["target","mek:astrosit"])
        w.writerow(["distinct_sources_before",len(before)])
        w.writerow(["distinct_sources_after",len(after)])
        w.writerow(["genuinely_new_sources",";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable",int(len(genuinely_new)>0)])
        w.writerow(["verified_records",3])
        w.writerow(["counter_direction","40624006 astrocyte manipulation rescues rather than drives diet-induced deficit"])
        w.writerow(["null_result","42726406 Lamin B1 unchanged despite other senescence markers; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","40235166/42726406 -> hypothalamus/gliosis; 40624006 -> appetite; 42726406 -> inflammation"])
        w.writerow(["subagent_workflow","ses_dd7b5132effe0ieTat8TkSh0Cw; all 3 PMIDs re-verified via EPMC core EXT_ID"])
        w.writerow(["human_triad","mouse and cultured rat astrocytes; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components",len(comps)]); w.writerow(["largest",max(comps)])
        w.writerow(["edges_added",added]); w.writerow(["edges",len(canon)])
        w.writerow(["nodes",len(adj)]); w.writerow(["new_human_triads",0])
        w.writerow(["triad_cell","FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])
    print(f"astrosit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")

if __name__ == "__main__":
    main()
