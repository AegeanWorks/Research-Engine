"""VA398 — 7. KURAL 231. UYGULAMA: mek:NG2_glia (44 kaynak).
  Denetim SIFIRDAN; kaynaklar NG2 alt-ajani raporundan
  (ses_dd85ebfacffeitbxECIdWIDjOy), EPMC core EXT_ID ile dogrulandi:
    42636022 2026 (FASEB J) — irisin OPC ferroptosis'i baskıladı,
             AMPK'yı aktive etti; Compound C korumayı bozdu -> AMPK.
    42381008 2026 (J Transl Med) — CTSS inhibisyonu OPC farklılaşmasını
             AZALTTI, miyelin onarımını geciktirdi -> KARŞI-YÖN.
    40747870 2025 (Glia) — yaşlı OPC'lerden olgun OL verimi AZALDI
             -> KARŞI-YÖN/null.

  -> farkli kaynak 44 -> 47; 13 kenar. K13: scratch/k13-va398.md.
  NOT: 42298866 yedek, 42131908 OPC ölçmedi, 41876812 OLIG2,
       41927490 manipülasyon yok, 42587127 nadir hastalık; derlemeler.
  NOT: insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin beslisi acik;
       fare TBI/ICH/aging; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v334. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42636022", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42636022", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42636022", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42636022", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:42636022", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42381008", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42381008", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42381008", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42381008", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:40747870", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:40747870", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:40747870", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:40747870", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA397-kanonik-v322.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA398-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42636022", "MOUSE controlled cortical impact traumatic brain injury with irisin, Compound C and cFOS silencing 2026 (FASEB Journal)",
                    "peri-lesional irisin was transiently suppressed after injury; exogenous irisin improved motor and cognitive performance, attenuated demyelination and OPC loss, suppressed an xCT-dependent ferroptotic program in OPCs through AMPK activation and cFOS repression, and Compound C abolished protection",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no diet or lineage tracing) + AMPK bridge"])
        w.writerow(["42381008", "MOUSE collagenase intracerebral haemorrhage with CTSS inhibition and bone-marrow macrophage to OPC co-culture 2026 (Journal of Translational Medicine)",
                    "single-cell RNA sequencing identified CTSS-positive lipid-associated macrophages; CTSS inhibition reduced cholesterol-handling transcripts and myelin-derived lipid transfer to OPCs, limited OPC differentiation in vitro, raised g-ratio and delayed neurological recovery in vivo, and LXR agonism partially rescued",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: protease inhibition impaired repair) + microglia bridge"])
        w.writerow(["40747870", "MOUSE Pdgfra-CreER-T2 Tau-mGFP lineage tracing in 78-week versus 8-week corpus callosum 2025 (Glia)",
                    "aged mice showed a significantly lower fraction of newly generated oligodendrocytes reaching maturity, a reduced accumulation rate of myelinating cells, greater internode height and fewer shorter internodes, indicating preserved progenitor identity with declining differentiation efficiency",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: ageing lowers OPC-to-OL output) + MEASUREMENT_ABSENT (no metabolic context)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA398")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA398-kanonik-v323.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA397-matris-v333.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 231: NG2 glia 44 -> 47 sources; irisin restrains OPC ferroptosis through AMPK after injury, CTSS inhibition paradoxically impairs macrophage-to-OPC lipid transfer and repair, and aged OPCs lose differentiation efficiency — VA398 (subagent research re-verified in main session)")
    with (C / "VA398-matris-v334.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA398-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 231)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42381008 CTSS inhibition worsened white-matter repair; 40747870 ageing reduced OPC-to-oligodendrocyte output"])
        w.writerow(["null_result", "42636022 and 40747870 had no diet, fructose or hypothalamic measurement; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42636022 -> AMPK; 42381008 -> microglia"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd85ebfacffeitbxECIdWIDjOy; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "40110018, 41957643, 41508773, 42522778 present; reviews and reserves excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse injury and ageing models; no hypothalamic NG2 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2_glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
