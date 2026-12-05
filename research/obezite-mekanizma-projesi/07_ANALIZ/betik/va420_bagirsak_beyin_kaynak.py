""""VAVA420 — 7. KURAL 253. UYGULAMA: mek:bagirsak_beyin_ekseni (48 kaynak).
  Denetim SIFIRDAN; dalga-8 gut-brain raporu (ses_dd815faf6ffeLZ4CZN6q3IyiPH) EPMC core ile dogrulandi. 41508004 vagal-GLP-1-ARC, 32776827 NAPE-PLD ama vagus/GLP-1 null, 41786245 PPG nöronlari. Fruktoz-ozgu degil; istah direk.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:41508004","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:41508004","mek:bagirsak_beyin_ekseni","ANIMAL_MECHANISM"],["PMID:41508004","mek:istah_davranis","EVIDENCE_LINK"],["PMID:41508004","mek:POMC-AgRP","PARTIAL_MEASUREMENT"],["PMID:32776827","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:32776827","mek:bagirsak_beyin_ekseni","PARTIAL_MEASUREMENT"],["PMID:32776827","mek:bagirsak_beyin_ekseni","MEASUREMENT_ABSENT"],["PMID:32776827","mek:istah_davranis","EVIDENCE_LINK"],["PMID:41786245","mek:bagirsak_beyin_ekseni","EVIDENCE_LINK"],["PMID:41786245","mek:bagirsak_beyin_ekseni","ANIMAL_MECHANISM"],["PMID:41786245","mek:istah_davranis","EVIDENCE_LINK"]]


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
    with ((C / "VA419-kanonik-v344.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:bagirsak_beyin_ekseni")

    with (C / "VA420-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41508004","RAT high-fat diet obesity with electroacupuncture, chemogenetics and vagal deafferentation 2026 (Chinese Medicine)","NTS GLP-1 was reduced in obesity, chemogenetic NTS-GLP-1 activation suppressed appetite and raised arcuate POMC while lowering NPY, electroacupuncture activated vagal afferents and NTS-GLP-1, and GLP-1 inhibition only partly and vagal deafferentation attenuatingly blocked the anti-obesity effect","yes - EVIDENCE + ANIMAL_MECHANISM + appetite/POMC-AgRP bridges, partial loss of function"])
        w.writerow(["32776827","MOUSE intestinal epithelial Napepld deletion with lipid challenge and exendin-4 2020 (American Journal of Physiology Endocrinology and Metabolism)","IEC-specific Napepld deletion lowered hypothalamic OEA and Pomc after lipid challenge and caused hyperphagia, but this was not due to impaired vagal signalling and portal GLP-1 was similar across genotypes while exendin-4 prevented hyperphagia","yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (vagus and portal GLP-1 null) + appetite bridge"])
        w.writerow(["41786245","MOUSE brainstem preproglucagon neurons with ablation and chronic chemogenetic activation in obese mice 2026 (Molecular Metabolism)","NTS and intermediate reticular PPG neurons set meal size and their number correlated inversely with body-weight gain, ablation delayed satiation and promoted weight gain while chronic activation drove sustained hypophagia and weight loss","yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL + counter-direction + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA420")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    genuinely_new = after - before

    with (C / "VA420-kanonik-v345.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA419-matris-v355.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 253: gut-brain axis 48 -> 51 sources; vagal-GLP-1 to ARC circuit suppresses appetite with only partial reversal by blockade, intestinal NAPE-PLD loss causes hyperphagia despite unchanged vagal and portal GLP-1, and brainstem PPG neuron ablation versus activation bidirectionally controls satiation — VA420 (subagent research re-verified in main session)"
    with (C / "VA420-matris-v356.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA420-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 253)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","41508004 obesity-linked decreased NTS GLP-1 with partial reversal; 41786245 inverse neuron-count/weight correlation and ablation versus activation"])
        w.writerow(["null_result","32776827 vagal signalling and portal GLP-1 measured with no genotype difference; MEASUREMENT_ABSENT"])
        w.writerow(["bridges","appetite bridges for all three; 41508004 -> POMC-AgRP (partial)"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd815faf6ffeLZ4CZN6q3IyiPH; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","42269609, 43024513, 42916053, 42255680 already present; protocol 41141981 and review 42674291 excluded"])
        w.writerow(["human_triad","rat and mouse gut-brain paradigms; no human hypothalamic fructose plus leptin/appetite measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"bagirsak_beyin_ekseni sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
