""""VAVA427 — 7. KURAL 260. UYGULAMA: mek:AMPK (50 kaynak).
  Denetim SIFIRDAN; dalga-9 AMPK raporu (ses_dd8057489ffer71I5DL7pYdvZD) EPMC core ile dogrulandi. 41220189 HFD hipotalamik pAMPK artti, metformin geri döndürdü; 42332016 LY6D GRB2-AMPK-SREBP1 DNL; 42913361 fruktoz-STZ kasta pAMPK artisi KATABOLIK (karsi-yon).
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:41220189","mek:AMPK","EVIDENCE_LINK"],["PMID:41220189","mek:AMPK","ANIMAL_MECHANISM"],["PMID:41220189","mek:AMPK","PARTIAL_MEASUREMENT"],["PMID:41220189","mek:hipotalamus","EVIDENCE_LINK"],["PMID:41220189","mek:istah_davranis","EVIDENCE_LINK"],["PMID:41220189","mek:leptin","EVIDENCE_LINK"],["PMID:42332016","mek:AMPK","EVIDENCE_LINK"],["PMID:42332016","mek:AMPK","ANIMAL_MECHANISM"],["PMID:42332016","mek:AMPK","PARTIAL_MEASUREMENT"],["PMID:42332016","mek:DNL","EVIDENCE_LINK"],["PMID:42332016","mek:leptin","EVIDENCE_LINK"],["PMID:42913361","mek:AMPK","EVIDENCE_LINK"],["PMID:42913361","mek:AMPK","PARTIAL_MEASUREMENT"],["PMID:42913361","mek:fruktoz","EVIDENCE_LINK"]]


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
    with ((C / "VA426-kanonik-v351.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA427-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41220189","MOUSE 45 percent high-fat diet for 12 weeks with oral metformin 2025 (Journal of Neuroendocrinology)","high-fat feeding raised intake, body weight, insulin resistance and hypothalamic AMPK phosphorylation and Kir6.2 expression, while metformin reduced intake and weight gain and attenuated both molecular changes, interpreted as partial restoration of energy-sensor function","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (whole-hypothalamus lysate) + counter-direction on elevated pAMPK + hypothalamus/appetite/leptin bridges"])
        w.writerow(["42332016","HUMAN and MOUSE LY6D in MASLD liver with ob/ob, db/db and high-fat-fed mice 2026 (International Journal of Obesity)","LY6D was elevated in patient and mouse steatotic liver, overexpression raised lipogenic genes and DNL while reducing AMPK Thr172 phosphorylation through GRB2, and modulating AMPK changed LY6D-dependent SREBP1c abundance and nuclear accumulation","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (human correlative arm) + DNL/leptin bridges"])
        w.writerow(["42913361","RAT fructose-streptozotocin diabetic model with NMR metabolomics of gastrocnemius 2026 (Journal of Diabetes and Its Complications)","rats were hyperglycaemic with impaired insulin secretion but no obesity or dyslipidaemia and showed reduced body and gastrocnemius mass, with increased muscle pAMPK, PPARalpha and pAMPK/AMPK ratio correlating with muscle loss alongside proteolysis signals","yes - EVIDENCE + PARTIAL (measurement only, no AMPK manipulation) + counter-direction (catabolic wasting) + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA427")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA427-kanonik-v352.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA426-matris-v362.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 260: AMPK 50 -> 53 sources; high-fat feeding raises hypothalamic pAMPK that metformin reverses, hepatic LY6D lowers AMPK phosphorylation to drive SREBP1c lipogenesis, and fructose-streptozotocin muscle shows increased pAMPK accompanying catabolic wasting — VA427 (subagent research re-verified in main session)"
    with (C / "VA427-matris-v363.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA427-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 260)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","41220189 obesogenic state carried elevated rather than suppressed hypothalamic pAMPK; 42913361 AMPK activation accompanied muscle loss rather than benefit"])
        w.writerow(["null_result","42913361 no obesity or dyslipidaemia in fructose-STZ model; no AMPK manipulation; PARTIAL_MEASUREMENT"])
        w.writerow(["bridges","41220189 -> hypothalamus/appetite/leptin; 42332016 -> DNL/leptin; 42913361 -> fructose"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd8057489ffer71I5DL7pYdvZD; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","42886405 in-vitro runner-up not used; 42097399 tumour, 42548187 docking-only, reviews excluded"])
        w.writerow(["human_triad","mouse, human liver correlative and rat muscle; no hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
