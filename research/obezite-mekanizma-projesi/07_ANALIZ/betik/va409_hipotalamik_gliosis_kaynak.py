"""VA409 — 7. KURAL 242. UYGULAMA: mek:hipotalamik_gliosis (46 kaynak).
  Denetim SIFIRDAN; dalga-5 gliosis raporu
  (ses_dd838b0a4ffeAVtzwrlgdWC7ct) EPMC core EXT_ID ile dogrulandi:
    23047490 2013 (J Comp Neurol) — obez farede GFAP astrogliyozu
             MPO/PVH/DMH'de, VMH/LHA'da az -> bölge farkı + BBB.
    37534400 2023 (J Neuroendocrinol) — gluten+HFD ARC'de Iba1+
             ve GFAP+ arttı -> astrosit/mikroglia/iltihap.
    27080240 2016 (Mol Brain) — zayıf hiper-metabolik Gnasxl KO'da
             Gfap/α-tanycit AZALDI -> MEASUREMENT_ABSENT + KARŞI-YÖN.

  -> farkli kaynak 46 -> 49; 21 kenar. K13: scratch/k13-va409.md.
  NOT: 40541637 zaten grafikte, 39775194/41065953/42722379 derleme,
       38215799/33584172 geri çekildi;preprint/citationsiz elendi.
  NOT: insan+hipotalamus+gliosis+fruktoz+iştah/leptin beslisi acik;
       fare hipotalamus; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v345. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:23047490", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:23047490", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:23047490", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:23047490", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:23047490", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:23047490", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:23047490", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:37534400", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:37534400", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:37534400", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:37534400", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:37534400", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:37534400", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:37534400", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:27080240", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:27080240", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:27080240", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:27080240", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:27080240", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:27080240", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:27080240", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA408-kanonik-v333.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA409-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["23047490", "MOUSE diet-induced and genetic obesity with GFAP immunohistochemistry 2013 (Journal of Comparative Neurology)",
                    "regional astrogliosis mapped across the hypothalamus with the largest differential GFAP immunoreactivity in medial preoptic, paraventricular and dorsomedial nuclei, little response in ventromedial, lateral and anterior areas, and high GFAP frequently associated with microvasculature, with the same pattern in dietary and genetic obesity",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (regional anatomical mapping) + hypothalamus/inflammation/barrier/astrocyte bridges"])
        w.writerow(["37534400", "MOUSE high-fat diet with and without wheat gluten, ARC glial markers 2023 (Journal of Neuroendocrinology)",
                    "gluten added to high-fat diet increased body mass and adiposity and, regardless of background diet, produced a profound increase in Iba-1-positive microglia and GFAP-positive astrocytes in the arcuate nucleus, with gluten on low-fat diet raising circulating CRP",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + astrocyte/microglia/inflammation/hypothalamus bridges"])
        w.writerow(["27080240", "MOUSE lean hypermetabolic Gnasxl-deficient adults with hypothalamic RNAseq and glial histology 2016 (Molecular Brain)",
                    "knockout mice showed reduced hypothalamic Gfap expression, fewer Gfap-positive glial cells in adulthood but not postnatally, loss of many Gfap-positive alpha-tanycytes lining the third ventricle while median-eminence beta-tanycytes were unaffected, with unchanged glial solute transporters, contrasting with obesity-associated gliosis",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (counter-direction: gliosis absent in a lean hypermetabolic state) + PARTIAL + astrocyte/tanycyte/circumventricular/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA409")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA409-kanonik-v334.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA408-matris-v344.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 242: hypothalamic gliosis 46 -> 49 sources; obesity produces region-selective GFAP reactivity near the vasculature, dietary gluten amplifies arcuate astro- and microgliosis, and lean hypermetabolic mice lose Gfap and alpha-tanycytes rather than gaining them — VA409 (subagent research re-verified in main session)")
    with (C / "VA409-matris-v345.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA409-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 242)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "27080240 lean hypermetabolic state shows reduced Gfap and alpha-tanycytes, opposite to obesity gliosis"])
        w.writerow(["null_result", "27080240 no gliosis and unchanged solute transporters; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "23047490 -> hypothalamus/inflammation/barrier/astrocyte; 37534400 -> astrocyte/microglia/inflammation/hypothalamus; 27080240 -> astrocyte/tanycyte/circumventricular/hypothalamus"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd838b0a4ffeAVtzwrlgdWC7ct; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "40541637 present; 39775194/41065953/42722379 reviews, 38215799/33584172 retracted, uncitable preprint excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse hypothalamic mapping and dietary models; no hypothalamic gliosis + fructose + appetite/leptin measurement"])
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
