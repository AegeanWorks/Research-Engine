""""VAVA425 — 7. KURAL 258. UYGULAMA: mek:hipotalamik_gliosis (49 kaynak).
  Denetim SIFIRDAN; dalga-9 gliosis raporu (ses_dd805a4e3ffe1n9iwACThjz3kY) EPMC core ile dogrulandi. 24742194 gliosis VAR ama ghrelin direncinin sebebi DEGISIL (null/karsi-yon), 32560726 astrosit MyD88 KO gliosisi azaltti, 37572666 mikroglia iltihabi aktivasyonu glukoz toleransini IYILESTIRDI (karsi-yon).
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:24742194","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:24742194","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:24742194","mek:hipotalamik_gliosis","MEASUREMENT_ABSENT"],["PMID:24742194","mek:hipotalamus","EVIDENCE_LINK"],["PMID:24742194","mek:astrosit","EVIDENCE_LINK"],["PMID:24742194","mek:leptin","EVIDENCE_LINK"],["PMID:32560726","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:32560726","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:32560726","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:32560726","mek:astrosit","EVIDENCE_LINK"],["PMID:32560726","mek:inflamasyon","EVIDENCE_LINK"],["PMID:32560726","mek:leptin","EVIDENCE_LINK"],["PMID:32560726","mek:hipotalamus","EVIDENCE_LINK"],["PMID:37572666","mek:hipotalamik_gliosis","EVIDENCE_LINK"],["PMID:37572666","mek:hipotalamik_gliosis","ANIMAL_MECHANISM"],["PMID:37572666","mek:hipotalamik_gliosis","PARTIAL_MEASUREMENT"],["PMID:37572666","mek:mikroglia","EVIDENCE_LINK"],["PMID:37572666","mek:inflamasyon","EVIDENCE_LINK"],["PMID:37572666","mek:hipotalamus","EVIDENCE_LINK"]]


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
    with ((C / "VA424-kanonik-v349.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA425-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["24742194","MOUSE high-fat diet with pair feeding and ghrelin responsiveness in arcuate NPY/AgRP neurons 2014 (Endocrinology)","after three weeks of high-fat diet ghrelin neither increased food intake nor activated arcuate NPY neurons, GFAP-positive gliosis increased in HFD mice and in gliotic ob/ob mice that stayed ghrelin sensitive, central leptin blocked ghrelin-induced firing, and pair feeding excluded weight-independent effects","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (gliosis not the cause) + counter-direction + hypothalamus/astrocyte/leptin bridges"])
        w.writerow(["32560726","MOUSE astrocyte-specific Myd88 knockout with high-fat diet or saturated fatty acid injection 2020 (Journal of Neuroinflammation)","astrocyte-specific Myd88 deletion reduced hypothalamic GFAP and Iba1 reactive gliosis and inflammation, conferred resistance to high-fat-diet obesity and improved leptin resistance","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + astrocyte/inflammation/leptin/hypothalamus bridges"])
        w.writerow(["37572666","MOUSE microglial IKKbeta deletion, inhibitor deletion and Gq chemogenetics on high-fat diet 2023 (Cell Metabolism)","reducing microglial NF-kB signalling worsened glucose intolerance despite lower adiposity, while increasing microglial pro-inflammatory signalling improved glucose tolerance independent of diet through TNF-alpha activation of POMC and glucose-sensing neurons and amplified first-phase insulin secretion","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (microgliosis not astrocyte GFAP) + counter-direction + microglia/inflammation/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA425")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA425-kanonik-v350.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA424-matris-v360.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 258: hypothalamic gliosis 49 -> 52 sources; gliosis accompanies but does not cause ghrelin resistance, astrocytic MyD88 drives reactive gliosis and obesity, and paradoxically microglial inflammatory activation improves glucose tolerance — VA425 (subagent research re-verified in main session)"
    with (C / "VA425-matris-v361.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA425-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 258)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","24742194 gliotic ob/ob mice remained ghrelin sensitive; 37572666 reducing microglial inflammation worsened glucose tolerance while increasing it improved tolerance"])
        w.writerow(["null_result","24742194 no causal gliosis-ghrelin coupling despite measured gliosis; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","24742194 and 32560726 -> hypothalamus/astrocyte/leptin; 32560726/37572666 -> inflammation; 37572666 -> microglia"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd805a4e3ffe1n9iwACThjz3kY; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","26453898 backup not used; 30537237/34848489 correlational imaging; 43078116/30875909 reviews; preprints and duplicates excluded"])
        w.writerow(["human_triad","mouse hypothalamic gliosis models; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
