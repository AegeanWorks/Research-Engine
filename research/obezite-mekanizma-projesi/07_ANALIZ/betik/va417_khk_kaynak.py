"""VA417 — 7. KURAL 249. UYGULAMA: mek:KHK (48 kaynak).
  Denetim SIFIRDAN; dalga-7 KHK raporu
  (ses_dd8259e35ffep00hVWYe04gUhn) EPMC core EXT_ID ile dogrulandi:
    33762003 2021 (Cancer Metab) — GLUT5 KHK'den bağımsız fruktoz
             proliferasyonu sağladı -> KHK null + GLUT5/fruktoz.
    32502381 2020 (Cell Metab) — bağırsak KHK şekeri, karaciğer
             KHK metabolik bozulmayı yönetti -> fruktoz/DNL.
    36715635 2023 (Cancer Res) — tümör endotel KHK/GLUT5, AMPK
             ve solunumla anjiyogenezi artırdı -> AMPK.

  -> farkli kaynak 48 -> 51; 16 kenar. K13: scratch/k13-va417.md.
  NOT: 36958528 editorial/abstractsız, 42379433 vb derleme,
       34409309 protokol, 41482858/36595531 bitki, 39954938
       Drosophila, 37559908 yedek; elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       hücre/fare tümör-karaciğer; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v352. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:33762003", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:33762003", "mek:KHK", "MEASUREMENT_ABSENT"),
    ("PMID:33762003", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:33762003", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:33762003", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:32502381", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:32502381", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:32502381", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:32502381", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:32502381", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:36715635", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:36715635", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:36715635", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:36715635", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:36715635", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:36715635", "mek:GLUT5", "EVIDENCE_LINK"),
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
    with ((C / "VA416-kanonik-v340.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA417-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["33762003", "CELL 14 tumour cell lines with GLUT5 manipulation and CRISPR KHK knockout 2021 (Cancer Metabolism)",
                    "neither tissue origin nor any single fructolytic gene predicted fructose-dependent growth, chronic exposure trained non-fructolytic cells by upregulating GLUT5, GLUT5 overexpression conferred fructose-dependent proliferation with fructose entering glycolysis through hexokinase rather than KHK, and KHK-null cells still proliferated in fructose",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (KHK dispensable) + PARTIAL + GLUT5/fructose bridges"])
        w.writerow(["32502381", "MOUSE whole-body, liver-specific and intestine-specific fructokinase deletion with excess fructose-glucose 2020 (Cell Metabolism)",
                    "whole-body KHK deletion prevented metabolic syndrome through both reduced fructose metabolism and reduced sugar intake, while tissue-specific deletion showed intestinal KHK controls sugar intake and hepatic KHK metabolism drives the metabolic dysfunction",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/DNL bridges"])
        w.writerow(["36715635", "MOUSE hepatocellular carcinoma tumour endothelial cells with KHK knockdown and SLC2A5 inhibition 2023 (Cancer Research)",
                    "SLC2A5 and KHK were upregulated in tumour endothelium, dietary fructose enhanced angiogenesis and metastasis while SLC2A5 inhibitor attenuated it, endothelial targeted siKHK largely abolished fructose-induced angiogenesis, and fructose raised respiration and ATP through AMPK with HIF1alpha upregulating pathway genes under hypoxia",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + AMPK/fructose/GLUT5 bridges (tumour-endothelial scope)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA417")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA417-kanonik-v341.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA416-matris-v351.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 249: KHK 48 -> 51 sources; GLUT5 rather than KHK limits fructose-driven proliferation, intestinal and hepatic KHK deletions separate sugar intake from metabolic dysfunction, and tumour-endothelial KHK drives AMPK-dependent angiogenesis — VA417 (subagent research re-verified in main session)")
    with (C / "VA417-matris-v352.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA417-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 249)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "33762003 KHK-null cells still proliferate on fructose; 32502381 intestinal KHK deletion reduced intake while hepatic deletion affected metabolism"])
        w.writerow(["null_result", "33762003 no KHK dependence of fructose proliferation; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "33762003 -> GLUT5/fructose; 32502381 -> fructose/DNL; 36715635 -> AMPK/fructose/GLUT5"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8259e35ffep00hVWYe04gUhn; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "36958528 editorial, 42379433/42962315/42954062/40520908 reviews, 34409309 protocol, plant/Drosophila studies excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "cell lines and mouse liver/tumour models; no hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
