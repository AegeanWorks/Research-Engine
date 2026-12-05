""""VAVA424 — 7. KURAL 257. UYGULAMA: mek:tanycit (49 kaynak).
  Denetim SIFIRDAN; dalga-8 tanycit raporu (ses_dd815a265ffeY4QRIOZFZ2rqRQ) EPMC core ile dogrulandi. 34325016 GCK tanycit ablation, 34341568 LepR-EGFR leptini tasidiginda lipogenez, 35716660 liraglutid tasimasi. Fruktoz olculmedi; BBB/by-pass ve leptin direk.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:34325016","mek:tanycit","EVIDENCE_LINK"],["PMID:34325016","mek:tanycit","ANIMAL_MECHANISM"],["PMID:34325016","mek:tanycit","PARTIAL_MEASUREMENT"],["PMID:34325016","mek:hipotalamus","EVIDENCE_LINK"],["PMID:34325016","mek:istah_davranis","EVIDENCE_LINK"],["PMID:34341568","mek:tanycit","EVIDENCE_LINK"],["PMID:34341568","mek:tanycit","ANIMAL_MECHANISM"],["PMID:34341568","mek:tanycit","PARTIAL_MEASUREMENT"],["PMID:34341568","mek:leptin","EVIDENCE_LINK"],["PMID:34341568","mek:BBB","EVIDENCE_LINK"],["PMID:34341568","mek:istah_davranis","EVIDENCE_LINK"],["PMID:35716660","mek:tanycit","EVIDENCE_LINK"],["PMID:35716660","mek:tanycit","ANIMAL_MECHANISM"],["PMID:35716660","mek:hipotalamus","EVIDENCE_LINK"],["PMID:35716660","mek:BBB","EVIDENCE_LINK"]]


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
    with ((C / "VA423-kanonik-v348.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA424-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["34325016","MOUSE glucokinase-expressing tanycyte ablation along the third ventricle 2021 (Molecular Metabolism)","GCK expression was low along the third ventricle but detectable in tanycytes facing the ventromedial arcuate nucleus, and adult Gck deletion killed this tanycyte subgroup through BAD signalling impacting energy balance and increasing adiposity","yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL + hypothalamus/appetite bridges"])
        w.writerow(["34341568","MOUSE tanycytic LepR deletion with leptin transcytosis and EGFR complex 2021 (Nature Metabolism)","tanycytes expressed functional leptin receptor, responded with calcium waves and phosphorylation, and transcytosed leptin through a sequentially activated LepR-EGFR complex, while selective LepR deletion blocked brain entry and increased food intake and lipogenesis with glucose intolerance through reduced pancreatic insulin secretion","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + leptin/BBB/appetite bridges"])
        w.writerow(["35716660","MOUSE tanycytic GLP1R silencing and botulinum toxin inhibition of transcytosis with liraglutide 2022 (Cell Metabolism)","liraglutide was shuttled into the hypothalamus by tanycytes bypassing the BBB, and silencing tanycytic GLP1R or blocking transcytosis prevented hypothalamic neuron activation and abolished effects on food intake, body weight, fat mass and fatty-acid oxidation","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + BBB/hypothalamus bridges (drug study, not recommendation)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA424")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA424-kanonik-v349.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA423-matris-v359.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 257: tanycytes 49 -> 52 sources; glucokinase-expressing tanycytes regulate energy balance, a LepR-EGFR shuttle carries leptin into brain to restrain lipogenesis and preserve insulin secretion, and tanycytic transcytosis delivers liraglutide to hypothalamic targets while bypassing the BBB — VA424 (subagent research re-verified in main session)"
    with (C / "VA424-matris-v360.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA424-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 257)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","34341568 loss of tanycytic LepR increased food intake and lipogenesis while impairing glucose tolerance; 35716660 blocking transcytosis abolished drug effects"])
        w.writerow(["null_result","No fructose measurement in any tanycyte record; MEASUREMENT_ABSENT for the five-element gap"])
        w.writerow(["bridges","34325016 -> hypothalamus/appetite; 34341568 -> leptin/BBB/appetite; 35716660 -> BBB/hypothalamus"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd815a265ffeY4QRIOZFZ2rqRQ; 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","backup 38069840 not used (mostly in vitro); all three checked absent from entire graph"])
        w.writerow(["human_triad","mouse tanycyte models; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
