"""VA414 — 7. KURAL 247. UYGULAMA: mek:fNIRS (47 kaynak).
  Denetim SIFIRDAN; dalga-6 fNIRS raporu
  (ses_dd82d29c6ffei57O8xOA9gVS95) EPMC core EXT_ID ile dogrulandi:
    28043899 2017 (Behav Brain Res) — Stroop fNIRS, PFC yanıtı
             ve RT girişimi kilo kaybını öngördü -> iştah.
    43075280 2026 (Front Sports Act Living, RCT) — postprandiyal
             bisiklet glukozu düşürdü, ΔHbO2 arttı AMA bilişte
             FARK YOK -> MEASUREMENT_ABSENT + CBF.
    33590302 2021 (Brain Struct Funct) — VR gıda nesnesi, sağ
             dlPFC aktivitesi -> fMRI_food_cue/iştah.

  -> farkli kaynak 47 -> 50; 11 kenar. K13: scratch/k13-va414.md.
  NOT: 42068457 derleme, 42435898 protokol, 34115731/33022538
       bağımlılık örneklemi, 39848305/39453981 oral-sensory,
       34602995/40526596 ilgisiz; ön-baskı elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       insan PFC yüzey; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v350. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:28043899", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:28043899", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:28043899", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:43075280", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43075280", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:43075280", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:43075280", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:33590302", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:33590302", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:33590302", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:33590302", "mek:istah_davranis", "EVIDENCE_LINK"),
]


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
    with ((C / "VA413-kanonik-v338.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA414-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["28043899", "HUMAN 31 overweight or obese adolescents and young adults with Stroop fNIRS during a fitness and weight-loss camp 2017 (Behavioural Brain Research)",
                    "the Stroop interference effect was induced, smaller reaction-time interference predicted greater percentage weight loss, and larger left ventrolateral and bilateral dorsolateral prefrontal haemodynamic responses predicted more weight loss over the intervention",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + appetite bridge"])
        w.writerow(["43075280", "HUMAN 20 adults in a randomised crossover of immediate, delayed and intermittent postprandial cycling with fNIRS and continuous glucose monitoring 2026 (Frontiers in Sports and Active Living)",
                    "immediate cycling lowered postprandial glucose by about 7% and raised cerebral oxygenated haemoglobin by about 45% while delayed cycling raised it about 47%, but there were no significant differences in Stroop performance, focus or well-being",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (cognitive null) + PARTIAL + CBF bridge"])
        w.writerow(["33590302", "HUMAN 30 healthy adults with fNIRS during virtual and touchscreen food versus office-object handling 2021 (Brain Structure and Function)",
                    "food objects were recognised and selected faster but collected more slowly in the virtual-reality setting, with increased right dorsolateral prefrontal activity on food trials interpreted as greater behavioural control during food handling",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + food-cue/appetite bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA414")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA414-kanonik-v339.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA413-matris-v349.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 247: fNIRS 47 -> 50 sources; prefrontal haemodynamics predict weight loss in obese adolescents, postprandial cycling changes cortical oxygenation and glucose without changing cognition, and food-object handling recruits right dorsolateral prefrontal control — VA414 (subagent research re-verified in main session)")
    with (C / "VA414-matris-v350.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA414-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 247)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "43075280 raised cortical oxygenation without cognitive change; 33590302 food handled more slowly despite faster recognition"])
        w.writerow(["null_result", "43075280 no significant differences in Stroop, focus or well-being; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "28043899 and 33590302 -> appetite; 33590302 -> food-cue fMRI; 43075280 -> CBF"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd82d29c6ffei57O8xOA9gVS95; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42068457 review, 42435898 protocol, 34115731/33022538 addiction samples, 39848305/39453981 oral-sensory, 34602995/40526596 off-scope, preprint excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human prefrontal fNIRS cohorts; no hypothalamic fNIRS + fructose + appetite/leptin measurement"])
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
