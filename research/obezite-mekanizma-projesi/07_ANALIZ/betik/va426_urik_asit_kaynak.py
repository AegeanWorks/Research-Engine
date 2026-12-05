""""VAVA426 — 7. KURAL 259. UYGULAMA: mek:ürik_asit (49 kaynak).
  Denetim SIFIRDAN; dalga-9 urik_asit raporu (ses_dd8058c49ffe7759ZrEekVlRoi) EPMC core ile dogrulandi. 40442934 fruktoz purin/PPP yollarini acti AMA KHK aktiflesmedi, 36777082 fruktoz urik asiti yukseltti AMA sitokinler degismedi, 38774922 fruktoz urik asiti YUKSELTMedi (karsi-yon).
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:40442934","mek:ürik_asit","EVIDENCE_LINK"],["PMID:40442934","mek:ürik_asit","ANIMAL_MECHANISM"],["PMID:40442934","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:40442934","mek:fruktoz","EVIDENCE_LINK"],["PMID:40442934","mek:KHK","MEASUREMENT_ABSENT"],["PMID:40442934","mek:endojen_fruktoz_yolu","EVIDENCE_LINK"],["PMID:36777082","mek:ürik_asit","EVIDENCE_LINK"],["PMID:36777082","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:36777082","mek:fruktoz","EVIDENCE_LINK"],["PMID:36777082","mek:inflamasyon","MEASUREMENT_ABSENT"],["PMID:38774922","mek:ürik_asit","EVIDENCE_LINK"],["PMID:38774922","mek:ürik_asit","PARTIAL_MEASUREMENT"],["PMID:38774922","mek:ürik_asit","MEASUREMENT_ABSENT"],["PMID:38774922","mek:fruktoz","EVIDENCE_LINK"]]


def sources_of(rows, node):
    out = set()
    for e in rows:
        if e['target'] == node and SRC_RE.match(e['source']):
            out.add(e['source'])
        elif e['source'] == node and SRC_RE.match(e['target']):
            out.add(e['target'])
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
    with ((C / "VA425-kanonik-v350.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA426-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40442934","RAT 30 percent fructose drinking for 17 weeks with purine-pathway tracing 2025 (Molecular Nutrition & Food Research)","prolonged fructose raised uric acid, creatinine and urea with mild renal alteration, but ketohexokinase was not activated; instead the pentose-phosphate pathway, de novo purine biosynthesis, purinosome formation and xanthine oxidase were engaged with ATP depletion and NAD surge","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction on KHK + fructose/endogenous-fructose bridges"])
        w.writerow(["36777082","HUMAN 10 healthy adults in randomized crossover with 25 g fructose, sucrose or isomaltulose 2023 (Journal of Clinical Biochemistry and Nutrition)","serum uric acid was higher after fructose than after sucrose and isomaltulose across 30 to 240 minutes, while NF-kB pathway genes shifted but TNF, NF-kB, IL-1beta and IL-18 mRNA showed no significant differences","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (cytokine null) + fructose bridge"])
        w.writerow(["38774922","RAT 10 percent fructose for 9 weeks with quercetin in methyl cellulose 2024 (General Physiology and Biophysics)","quercetin normalized fructose drinking, glucose and HOMA-IR, but fructose did not elevate plasma uric acid, TBARS, nitrotyrosine or AGE; these instead fell with the methyl-cellulose vehicle combination","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (expected uric-acid rise absent) + counter-direction + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA426")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA426-kanonik-v351.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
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

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA425-matris-v361.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 259: uric acid 49 -> 52 sources; prolonged fructose drives urate through pentose-phosphate and purine synthesis without KHK activation, acute fructose raises serum urate without cytokine changes, and a chronic fructose model paradoxically lowers urate with the vehicle — VA426 (subagent research re-verified in main session)"
    with (C / "VA426-matris-v362.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA426-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 259)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","40442934 KHK explicitly not activated; 38774922 fructose failed to raise uric acid and levels instead fell"])
        w.writerow(["null_result","36777082 no significant TNF/NF-kB/IL-1beta/IL-18 mRNA change; 38774922 no fructose-induced urate rise; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","40442934 -> fructose/endogenous fructose; 40442934 -> KHK as negative control; 36777082 -> inflammation null"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd8058c49ffe7759ZrEekVlRoi; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","42995395, 42513352, 43032500, 43094694, 41555787, 43072584, 42243132, 42336330, 39380170 present; reviews/alternate 41012372 excluded"])
        w.writerow(["human_triad","rat and human urate studies; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"urik_asit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
