""""VAVA422 — 7. KURAL 255. UYGULAMA: mek:CVO (49 kaynak).
  Denetim SIFIRDAN; dalga-8 CVO raporu (ses_dd815cfc1ffeKRZZu5D1ackbZ0) EPMC core ile dogrulandi. 40731077 SFO Anjiyotensin II, 40308261 NPY elektriksel KARŞI-YÖN, 39893636 OVLT susamlik. Hepsi CVO disinda BBB; hipotalamus yalnizca 39893636 PVN terminali.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:40731077","mek:CVO","EVIDENCE_LINK"],["PMID:40731077","mek:CVO","ANIMAL_MECHANISM"],["PMID:40731077","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:40731077","mek:istah_davranis","EVIDENCE_LINK"],["PMID:40308261","mek:CVO","EVIDENCE_LINK"],["PMID:40308261","mek:CVO","PARTIAL_MEASUREMENT"],["PMID:40308261","mek:CVO","MEASUREMENT_ABSENT"],["PMID:40308261","mek:istah_davranis","MEASUREMENT_ABSENT"],["PMID:39893636","mek:CVO","EVIDENCE_LINK"],["PMID:39893636","mek:CVO","ANIMAL_MECHANISM"],["PMID:39893636","mek:hipotalamus","EVIDENCE_LINK"],["PMID:39893636","mek:istah_davranis","EVIDENCE_LINK"]]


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
    with ((C / "VA421-kanonik-v346.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA422-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40731077","RAT 5/6 nephrectomy with 4 percent NaCl diet and ICV AT1R antagonist ZD 7155 2025 (Hypertension Research)","high-salt diet raised angiotensin II in kidney and subfornical organ, elevated blood pressure and renal injury and increased sodium appetite, while chronic ICV AT1R antagonism attenuated that appetite and saline did not","yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL + sodium-appetite bridge"])
        w.writerow(["40308261","CELL dissociated rat subfornical organ neurons with NPY patch-clamp 2025 (Current Research in Neurobiology)","300 nM NPY depolarized 16 percent of SFO neurons, hyperpolarized 26 percent and left about 58 percent insensitive with EC50 near 3.9 and 3.5 nM, Y5 skewing hyperpolarizing and Y1/Y2 mixed, with increased potassium current and hyperpolarizing shift of persistent sodium current; food intake, body weight, glucose and leptin were not measured","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + counter-direction (opposing responses)"])
        w.writerow(["39893636","MOUSE hypertonic stimulation, OVLT glutamatergic photostimulation and PVN terminal manipulation 2025 (Cell Reports)","hypertonic stimulation raised sniffing and activated OVLT glutamatergic neurons, photostimulating their soma or PVN terminals evoked robust sniffing, and ablating PVN to preBotzinger neurons reduced evoked sniffing and prolonged drinking latency","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/thirst bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA422")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA422-kanonik-v347.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA421-matris-v357.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 255: circumventricular organs 49 -> 52 sources; subfornical-organ angiotensin II drives sodium appetite, NPY produces opposing electrophysiological responses in SFO neurons without metabolic readouts, and OVLT glutamatergic PVN terminals drive thirst sniffing — VA422 (subagent research re-verified in main session)"
    with (C / "VA422-matris-v358.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA422-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 255)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","40308261 NPY hyperpolarized more SFO neurons than it depolarized, contradicting a simple excitation-appetite claim"])
        w.writerow(["null_result","40308261 food intake, body weight, glucose and leptin unmeasured; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","40731077 and 39893636 -> appetite/thirst; 39893636 -> hypothalamus (PVN terminals)"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd815cfc1ffeKRZZu5D1ackbZ0; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","39705721, 38505704, 38805791, 41295444 excluded for weak endpoints or overlap; reviews 40630229/40864749/40179463 excluded"])
        w.writerow(["human_triad","rat and mouse CVO studies; no human hypothalamic fructose plus leptin/appetite co-measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
