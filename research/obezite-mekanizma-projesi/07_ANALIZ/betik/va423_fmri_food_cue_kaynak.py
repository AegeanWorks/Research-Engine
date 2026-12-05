""""VAVA423 — 7. KURAL 256. UYGULAMA: mek:fMRI_food_cue (49 kaynak).
  Denetim SIFIRDAN; dalga-8 gida-cue fMRI raporu (ses_dd815b9cbffeXqaV4QKbHNVHOL) EPMC core ile dogrulandi. 39607733 insülin+hipokampus FC cinsiyet ters-yön, 42061108 lif takviyesi BOLD NULL, 40962900 PET-fMRI salience vs dorsal-attention inversiyonu.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:39607733","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:39607733","mek:fMRI_food_cue","PARTIAL_MEASUREMENT"],["PMID:39607733","mek:istah_davranis","EVIDENCE_LINK"],["PMID:39607733","mek:hipotalamus","PARTIAL_MEASUREMENT"],["PMID:42061108","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:42061108","mek:fMRI_food_cue","MEASUREMENT_ABSENT"],["PMID:42061108","mek:istah_davranis","EVIDENCE_LINK"],["PMID:42061108","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:42061108","mek:leptin","MEASUREMENT_ABSENT"],["PMID:40962900","mek:fMRI_food_cue","EVIDENCE_LINK"],["PMID:40962900","mek:fMRI_food_cue","PARTIAL_MEASUREMENT"],["PMID:40962900","mek:istah_davranis","EVIDENCE_LINK"]]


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
    with ((C / "VA422-kanonik-v347.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA423-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39607733","HUMAN 60 adults with intranasal insulin versus placebo during visual food-cue fMRI 2025 (Journal of Clinical Endocrinology and Metabolism)","insulin raised hippocampal-prefrontal functional connectivity irrespective of sex alongside a larger drop in hunger and craving, men showed higher hippocampal-calcarine connectivity after insulin while women showed lower, and in premenopausal women the response correlated negatively with luteal estradiol to progesterone ratio","yes - EVIDENCE + PARTIAL (hippocampus measured, hypothalamus implied) + counter-direction + appetite bridge"])
        w.writerow(["42061108","HUMAN overweight and prediabetes adults in 12-week potato-fiber/pectin versus maltodextrin randomized trial with food-cue fMRI 2026 (Clinical Nutrition)","fiber did not change reward-region BOLD response to high versus low calorie cues, amygdala BOLD trended upward and tracked colonic permeability, hunger fell in both groups and satiety hormones including leptin were unchanged","yes - EVIDENCE + MEASUREMENT_ABSENT (no reward BOLD change, no satiety hormone change) + appetite/gut-brain bridges"])
        w.writerow(["40962900","HUMAN 20 obesity and 16 control subjects with simultaneous PET-fMRI during salient food cues 2025 (Communications Biology)","salient food cues raised alpha4beta2 nicotinic receptor availability in obesity especially with disinhibited eating but not in controls, and BOLD shifted from dorsal attention network in controls to salience network in obesity","yes - EVIDENCE + PARTIAL + counter-direction + control null + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA423")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA423-kanonik-v348.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA422-matris-v358.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 256: food-cue fMRI 49 -> 52 sources; intranasal insulin raises hippocampal-prefrontal connectivity with opposite sex effects, fiber supplementation changes no reward-region BOLD despite lower hunger and unchanged satiety hormones, and obesity inverts cue processing from dorsal-attention to salience networks — VA423 (subagent research re-verified in main session)"
    with (C / "VA423-matris-v359.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA423-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 256)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","39607733 men increased and women decreased hippocampal-calcarine connectivity; 40962900 dorsal-attention in controls versus salience in obesity"])
        w.writerow(["null_result","42061108 no reward-region BOLD change and no satiety hormone change; 40962900 no receptor availability change in controls; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","appetite bridges for all three; 39607733 -> hypothalamus partial; 42061108 -> gut-brain axis; leptin null"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd815b9cbffeXqaV4QKbHNVHOL; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","42949946, 41495379, 35715625, 42834140 present; reviews and protocol excluded"])
        w.writerow(["human_triad","human food-cue neuroimaging; no hypothalamic fructose plus leptin/appetite measurement in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI_food_cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
