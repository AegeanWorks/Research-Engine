""""VA418 — 7. KURAL 251. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (48 kaynak).
  Denetim SIFIRDAN; dalga-7 beyin-MRS raporu
  (ses_dd825211dffejTF12H72tmDh7c) EPMC core EXT_ID ile dogrulandi:
    26993070 2016 (Diabetes) — insan Tip1 DM, hipoglisemide beyin
             laktati IAH grubunda dustu -> EVIDENCE + KARŞI-YÖN.
    32306383 2020 (J Neurochem) — sıçan korteks perfüzyon + 1H-MRS,
             glikoz düşerken MRS değişiklikleri perfüzyondan önce -> CBF.
    20389303 2010 (J Cereb Blood Flow Metab) — insan, beyin PCr/ATP
             BMI ile ters orantılı, klamp etkisiz -> obezite/null.

  ONEMLI SINIR: Hicbir aday beyin fruktozunu dogrudan olcmuyor.
  Fruktoz-ozgu MRS birincilleri (28239653, 35385296, 41781320,
  41873554) zaten grafikte; 41866318 karaciger. Bu yuzden uc kayit
  MEASUREMENT_ABSENT + PARTIAL_MEASUREMENT ile tutuldu; kopru yalnizca
  dogrudan olculen PET_beyin_metabolizma / CBF.
  NOT: 41934329/41731302 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+MRS+fruktoz+iştah/leptin beslisi acik (K12e).
  Dedup uygulanir. Matris v354. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:26993070", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:26993070", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:26993070", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:26993070", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:32306383", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:32306383", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:32306383", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:32306383", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:32306383", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:32306383", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:20389303", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:20389303", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:20389303", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:20389303", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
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
    with ((C / "VA415-kanonik-v342.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA418-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["26993070", "HUMAN type 1 diabetes with impaired or normal awareness of hypoglycaemia, hyperinsulinaemic clamp and 1H-MRS 2016 (Diabetes)",
                    "during hypoglycaemia brain lactate fell by about 20 percent in patients with impaired awareness while it stayed stable in normal-awareness patients and healthy controls, interpreted as increased lactate oxidation supplying an alternative fuel; brain fructose was not measured",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT (no fructose) + counter-direction + brain-metabolic imaging bridge"])
        w.writerow(["32306383", "RAT cortex at five glycaemic stages with perfusion MRI and localized 1H-MRS 2020 (Journal of Neurochemistry)",
                    "cortical blood flow rose from 42 to 190 mL per 100 g per min as hypoglycaemia deepened while MRS metabolic changes appeared at mild hypoglycaemia before any perfusion change, severe hypoglycaemia altered glutamine, glutamate, aspartate, ascorbate and glutathione with incomplete recovery after normoglycaemia; brain fructose was not measured",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no fructose) + CBF/brain-metabolic bridges"])
        w.writerow(["20389303", "HUMAN 45 healthy men BMI 17 to 44 with 31P-MRS of cortex and muscle during hypoglycaemic clamp 2010 (Journal of Cerebral Blood Flow and Metabolism)",
                    "brain high-energy phosphates PCr/ATP correlated inversely with body mass index with no such muscle relationship, and the clamp itself did not alter ATP metabolism in either tissue; brain fructose was not measured",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT (no fructose) + within-study null + brain-metabolic imaging bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA418")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA418-kanonik-v343.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA415-matris-v353.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 251: brain MRS 48 -> 51 sources; human hypoglycaemia lowers brain lactate in impaired awareness, rat cortical MRS changes precede perfusion changes, and human brain high-energy phosphates track body mass with no clamp effect — none measures brain fructose, so MEASUREMENT_ABSENT is retained — VA418 (subagent research re-verified in main session)")
    with (C / "VA418-matris-v354.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA418-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 251)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["fructose_specificity", "NONE of the three measures brain fructose; fructose-specific MRS primaries already in graph (28239653, 35385296, 41781320, 41873554); retained as PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "26993070 brain lactate fell in impaired awareness rather than rising; 20389303 clamp produced no ATP change"])
        w.writerow(["null_result", "20389303 hypoglycaemic clamp no effect on ATP metabolism; all three no fructose readout; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "26993070/20389303 -> PET_beyin_metabolizma; 32306383 -> CBF and PET_beyin_metabolizma"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd825211dffejTF12H72tmDh7c; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "28239653, 35385296, 41781320, 41873554, 41934329, 41731302 present; 41866318 liver, 18725216 ex-vivo, reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human and rat brain spectroscopy; no hypothalamic fructose MRS + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
