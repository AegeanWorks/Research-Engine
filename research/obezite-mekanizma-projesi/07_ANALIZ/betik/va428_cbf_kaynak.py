""""VAVA428 — 7. KURAL 261. UYGULAMA: mek:CBF (50 kaynak).
  Denetim SIFIRDAN; dalga-9 CBF raporu (ses_dd80555ffffe5ndKVrnxEN35nX) EPMC core ile dogrulandi. 40214756 T2D ASL perfüzyon düştü, 42263845 keton monoester insülin CBF yanıtini beklenenin TERSINE degistirdi, 42473186 MRS beyin glukozu olçtü AMA perfüzyon YOK (MEASUREMENT_ABSENT).
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:40214756","mek:CBF","EVIDENCE_LINK"],["PMID:40214756","mek:CBF","PARTIAL_MEASUREMENT"],["PMID:40214756","mek:PET_beyin_metabolizma","EVIDENCE_LINK"],["PMID:42263845","mek:CBF","EVIDENCE_LINK"],["PMID:42263845","mek:CBF","PARTIAL_MEASUREMENT"],["PMID:42263845","mek:PET_beyin_metabolizma","EVIDENCE_LINK"],["PMID:42473186","mek:CBF","MEASUREMENT_ABSENT"],["PMID:42473186","mek:PET_beyin_metabolizma","EVIDENCE_LINK"]]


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
    with ((C / "VA427-kanonik-v352.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA428-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40214756","HUMAN 38 participants with type 2 diabetes, overweight and lean with ASL-MRI and FDG/FTHA-PET 2025 (Diabetologia)","FDG glucose uptake was lower in type 2 diabetes than in lean or overweight groups, ASL perfusion was reduced in both diabetes and overweight versus lean, and both measures correlated negatively with HOMA-IR, insulin and HbA1c while white-matter fatty-acid uptake was elevated","yes - EVIDENCE + PARTIAL_MEASUREMENT + brain-metabolic imaging bridge"])
        w.writerow(["42263845","HUMAN 18 overweight older men in randomized crossover with ketone monoester or placebo and pCASL plus transcranial Doppler 2026 (Metabolism Clinical and Experimental)","ketone monoester lowered insulin-induced cerebral blood flow responses in ten clusters, a pattern opposite to that typically seen in peripheral insulin resistance, and also reduced resting whole-brain perfusion and middle-cerebral-artery velocity","yes - human RCT; counter-direction + EVIDENCE + PARTIAL + brain-metabolic imaging bridge"])
        w.writerow(["42473186","HUMAN 47 healthy adults across the lifespan with ultra-high-field 1H-MRS of posterior cingulate and structural MRI 2026 (Journal of Cerebral Blood Flow and Metabolism)","fasting brain glucose rose with older age and independently predicted grey-matter loss, partly mediating age-related atrophy with strongest effects in subcortical GLUT4-expressing regions, while blood glucose followed a distinct trajectory and no perfusion was acquired","yes - MEASUREMENT_ABSENT (no CBF) + EVIDENCE on glucose side + brain-metabolic imaging bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA428")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA428-kanonik-v353.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA427-matris-v363.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 261: CBF 50 -> 53 sources; type 2 diabetes lowers both cerebral perfusion and glucose uptake with insulin-resistance correlations, ketone monoester reverses the expected insulin-CBF pattern, and fasting brain MRS predicts atrophy without any perfusion measurement — VA428 (subagent research re-verified in main session)"
    with (C / "VA428-matris-v364.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA428-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 261)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","42263845 ketone ester produced an insulin-CBF pattern opposite to typical peripheral insulin resistance"])
        w.writerow(["null_result","42473186 no perfusion acquired despite brain glucose and structural endpoints; MEASUREMENT_ABSENT for CBF"])
        w.writerow(["bridges","all three -> PET_beyin_metabolizma (ASL, pCASL or MRS glucose)"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd80555ffffe5ndKVrnxEN35nX; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","41633980 SSRI CBF null dropped for weak metabolic bridge; 42841520 alternate; protocols/reviews excluded"])
        w.writerow(["human_triad","human perfusion and spectroscopy cohorts; no hypothalamic fructose plus appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
