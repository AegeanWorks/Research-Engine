"""VA402 — 7. KURAL 235. UYGULAMA: mek:POMC-AgRP (45 kaynak).
  Denetim SIFIRDAN; kaynaklar POMC alt-ajani raporundan
  (ses_dd852d98affeX60NNR0YxlEOxP), EPMC core ve proje geneli
  tekrar aramada dogrulandi (0 hit):
    17671657 2007 (J Clin Invest) — POMC/AgRP AMPKα2 KO: POMC KO
             obez, AgRP KO zayıf; glukoz yanıtı YOK -> AMPK/leptin.
    38395148 2024 (Mol Metab) — kronik HFD POMC morpholoji/leptin
             elektrofizyoloji NULL; POMC stimülasyonu yemeği ARTIRDI
             -> KARŞI-YÖN.
    41722850 2026 (Metabolism) — AgRP Gβγ inhibisyonu iştahı/kiloyu
             azalttı, aşırı ifade hipofaji/obezite -> AMPK.

  -> farkli kaynak 45 -> 48; 19 kenar. K13: scratch/k13-va402.md.
  NOT: 42768087 derleme, 41791764 insan korelasyon/manipülasyon yok,
       40071489 karışık, 41986358 yedek, ön-baskı elendi.
  NOT: insan+hipotalamus+POMC-AgRP+fruktoz+iştah/leptin beslisi
       acik; fare ARC; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v338. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:17671657", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:17671657", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:17671657", "mek:POMC-AgRP", "MEASUREMENT_ABSENT"),
    ("PMID:17671657", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:17671657", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:17671657", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:17671657", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:38395148", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:38395148", "mek:POMC-AgRP", "MEASUREMENT_ABSENT"),
    ("PMID:38395148", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:38395148", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:38395148", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:38395148", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41722850", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:41722850", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:41722850", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:41722850", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:41722850", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41722850", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA401-kanonik-v326.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:POMC-AgRP")

    with (C / "VA402-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["17671657", "MOUSE POMC- and AgRP-specific AMPKalpha2 knockout 2007 (Journal of Clinical Investigation)",
                    "POMC alpha2 knockout mice became obese with reduced energy expenditure and dysregulated food intake yet remained leptin sensitive, whereas AgRP alpha2 knockout mice developed an age-dependent lean phenotype with greater melanocortin-agonist sensitivity; neurons showed normal leptin and insulin action but no responses to altered extracellular glucose",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no glucose response) + counter-direction + AMPK/leptin/hypothalamus/appetite bridges"])
        w.writerow(["38395148", "MOUSE POMC-Cre mice after 3 and 6 months of high-fat diet with patch-clamp, chemogenetics and morphology 2024 (Molecular Metabolism)",
                    "at six months there were no significant changes in POMC dendritic spines or projections to PVN, LH and BNST, and leptin did not alter POMC electrophysiological activity; chemogenetic POMC stimulation paradoxically increased high-fat-diet consumption, an effect abolished by switching to standard diet",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (morphology and leptin electrophysiology nulls) + PARTIAL (counter-direction: POMC activation orexigenic) + leptin/hypothalamus/appetite bridges"])
        w.writerow(["41722850", "MOUSE Gbeta gamma inhibition with gallein and AgRP-specific manipulation in diet-induced obesity 2026 (Metabolism: Clinical and Experimental)",
                    "gallein suppressed appetite and ameliorated diet-induced obesity by inhibiting AgRP neuron activity; AgRP-specific Gbeta gamma inhibition reduced food intake while overexpression promoted hyperphagia and obesity, with Gbeta gamma raising AMPK activity, mitochondrial fatty-acid oxidation and ATP production",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + AMPK/appetite/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA402")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:POMC-AgRP")
    genuinely_new = after - before

    with (C / "VA402-kanonik-v327.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA401-matris-v337.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 235: POMC/AgRP 45 -> 48 sources; cell-specific AMPK loss dissociates obesity from leptin resistance and glucose sensing, chronic high-fat diet leaves POMC morphology and leptin electrophysiology unchanged while stimulation paradoxically drives intake, and AgRP Gbeta gamma bidirectionally controls feeding through AMPK — VA402 (subagent research re-verified in main session)")
    with (C / "VA402-matris-v338.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA402-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 235)"])
        w.writerow(["target", "mek:POMC-AgRP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "17671657 AgRP AMPK loss produced leanness while POMC loss produced obesity without leptin resistance; 38395148 POMC stimulation increased high-fat intake"])
        w.writerow(["null_result", "17671657 no glucose-responsive neuronal activity; 38395148 no morphological or leptin-electrophysiological change after chronic HFD; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "17671657 and 41722850 -> AMPK; all three -> appetite/hypothalamus; two -> leptin"])
        w.writerow(["subagent_workflow", "candidate discovery and recursive project-wide 0-hit verification by explore subagent ses_dd852d98affeX60NNR0YxlEOxP; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42768087 review, 41791764 human correlation only, 40071489 mixed, 41986358 reserve, preprint excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse cell-specific knockouts and chemogenetics; no hypothalamic POMC/AgRP + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"POMC-AgRP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
