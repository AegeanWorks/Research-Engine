""""VAVA430 — 7. KURAL 263. UYGULAMA: mek:fNIRS (50 kaynak).
  Denetim SIFIRDAN; dalga-9 fNIRS raporu (ses_dd805209cffe5fZ77iFZi4SwXZ) EPMC core ile dogrulandi. 41156548 glisemik indeks değişti AMA prefrontal oksi-Hb aynı (null), 40387835 MetS'te nörovasküler kupplama azaldı, 41704175 T2DM-MCI hipoaktivasyon + tek-hastalık null'u.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:41156548","mek:fNIRS","EVIDENCE_LINK"],["PMID:41156548","mek:fNIRS","MEASUREMENT_ABSENT"],["PMID:41156548","mek:CBF","EVIDENCE_LINK"],["PMID:40387835","mek:fNIRS","EVIDENCE_LINK"],["PMID:40387835","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:40387835","mek:CBF","EVIDENCE_LINK"],["PMID:41704175","mek:fNIRS","EVIDENCE_LINK"],["PMID:41704175","mek:fNIRS","PARTIAL_MEASUREMENT"],["PMID:41704175","mek:fNIRS","MEASUREMENT_ABSENT"],["PMID:41704175","mek:CBF","EVIDENCE_LINK"]]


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
    with ((C / "VA429-kanonik-v354.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA430-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41156548","HUMAN 10 male athletes in randomized low versus high glycaemic index breakfast crossover with 3-back and prefrontal fNIRS 2025 (Nutrients)","high glycaemic index raised glucose before and after exercise but 3-back performance and post-exercise prefrontal oxyhaemoglobin did not differ, so the manipulation did not produce a differential cortical response","yes - EVIDENCE + MEASUREMENT_ABSENT (no differential oxy-Hb despite confirmed glucose change) + CBF bridge"])
        w.writerow(["40387835","HUMAN 22 older adults with metabolic syndrome and 26 controls performing n-back with frontoparietal fNIRS and brachial flow-mediated dilation 2025 (Journal of Applied Physiology)","metabolic syndrome showed attenuated premotor oxyhaemoglobin rise at 2-back, poorer flow-mediated dilation and lower 2-back accuracy with an association between vascular and cognitive measures","yes - EVIDENCE + PARTIAL + counter-direction (blunted neurovascular coupling) + CBF bridge"])
        w.writerow(["41704175","HUMAN 75 elderly participants with type 2 diabetes, mild cognitive impairment or both, fNIRS during fluency, n-back and dual-task walking 2026 (Journal of Alzheimer's Disease)","comorbid type 2 diabetes and mild cognitive impairment showed reduced prefrontal and motor activation with globally diminished connectivity, while the type-2-diabetes-only and mild-cognitive-impairment-only groups did not differ","yes - EVIDENCE + PARTIAL + counter-direction + MEASUREMENT_ABSENT (single-disease null) + CBF bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA430")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA430-kanonik-v355.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA429-matris-v365.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 263: fNIRS 50 -> 53 sources; glycaemic-index manipulation confirmed hyperglycaemia without changing prefrontal oxygenation, metabolic syndrome blunts neurovascular coupling, and comorbid diabetes with cognitive impairment reduces cortical activation while single diseases do not differ — VA430 (subagent research re-verified in main session)"
    with (C / "VA430-matris-v366.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA430-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 263)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","40387835 metabolic syndrome reduced cortical oxygenation response; 41704175 comorbid group hypoactivated while single-disease groups did not differ"])
        w.writerow(["null_result","41156548 no differential prefrontal oxy-Hb despite glucose change; 41704175 no single-disease difference; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","all three -> CBF (task-evoked cortical haemodynamics)"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd805209cffe5fZ77iFZi4SwXZ; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","VA414 PMIDs 28043899/43075280/33590302 excluded; protocol 42435898, review 42068457, TCD 38313913 excluded"])
        w.writerow(["human_triad","human prefrontal fNIRS cohorts; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
