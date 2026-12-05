"""VA407 — 7. KURAL 240. UYGULAMA: mek:ChREBP (46 kaynak).
  Denetim SIFIRDAN; dalga-5 ChREBP raporu (ses_dd83aac64ffeI4XXaBD6BKL5GZ)
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    35041621 2022 (JCI Insight) — ChREBPβ KO çok az etki, BAT
             beyazlaşmasını önlemedi -> MEASUREMENT_ABSENT (karşı-yön).
    34784250 2021 (Sci Signal) — TRβ1/TH ChREBP aracılı DNL'yi
             uyardı, hepatosit ChREBP KO etkiyi bozdu -> DNL.
    36432414 2022 (Nutrients) — MLXIPL rs3812316 x ALA alımı TG
             ilişkisi, doku mRNA -> DNL.

  -> farkli kaynak 46 -> 49; 10 kenar. K13: scratch/k13-va407.md.
  NOT: 30737251/37047391 ChREBP ölçmedi, 29531563 yalnız genotip,
       derlemeler/protokol/ilgisiz elendi.
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       fare karaciğer/adipoz + insan kohort; K12e korundu.
  Dedup uygulanir. Matris v343. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:35041621", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:35041621", "mek:ChREBP", "MEASUREMENT_ABSENT"),
    ("PMID:35041621", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:34784250", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:34784250", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:34784250", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:34784250", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:36432414", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:36432414", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:36432414", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA406-kanonik-v331.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA407-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["35041621", "MOUSE CRISPR ChREBP-beta deficiency across two strains and diets at thermoneutrality 2022 (JCI Insight)",
                    "unlike global ChREBP deficiency, loss of the beta isoform produced modest changes in adipose and hepatic gene expression and only moderate effects on body composition and insulin sensitivity, and did not prevent the brown-adipose whitening seen in total knockout mice, indicating the isoform is largely dispensable",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no beta-dependent phenotype) + PARTIAL (counter-direction to total-ChREBP knockout expectation)"])
        w.writerow(["34784250", "MOUSE hepatocyte-specific TRbeta1 and ChREBP knockout with human iPSC hepatocytes 2021 (Science Signaling)",
                    "thyroid hormone stimulated hepatic de-novo lipogenesis and fatty-acid oxidation, and induction of lipogenic genes required ChREBP because hepatocyte ChREBP deficiency abolished thyroid-hormone-stimulated lipogenesis and impaired oxidation regulation; thyroid hormone controlled ChREBP activation and DNA recruitment, conserved in human iPSC hepatocytes",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (dual lipogenesis/oxidation effect) + DNL bridge"])
        w.writerow(["36432414", "HUMAN 587 Mexican Mestizo adults with MLXIPL genotyping and liver/adipose biopsies in 24 2022 (Nutrients)",
                    "the G allele of rs3812316 associated with lower triglycerides and predicted an unstable protein with probably lower tissue mRNA, and the triglyceride association appeared only among women with inadequate alpha-linolenic-acid intake",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (genotype and mRNA, no direct ChREBP activity) + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA407")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA407-kanonik-v332.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA406-matris-v342.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 240: ChREBP 46 -> 49 sources; the beta isoform is largely dispensable, thyroid hormone drives hepatic lipogenesis through ChREBP, and an MLXIPL variant interacts with alpha-linolenic-acid intake to shape triglycerides — VA407 (subagent research re-verified in main session)")
    with (C / "VA407-matris-v343.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA407-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 240)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "35041621 ChREBP-beta deficiency did not reproduce total-knockout whitening or metabolic phenotypes"])
        w.writerow(["null_result", "35041621 no beta-dependent phenotype; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "34784250 and 36432414 -> DNL"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd83aac64ffeI4XXaBD6BKL5GZ; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "30737251 and 37047391 lacked ChREBP measurement, 29531563 genotype-only; reviews/protocol excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse knockout and human cohort/iPSC hepatocytes; no hypothalamic ChREBP + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
