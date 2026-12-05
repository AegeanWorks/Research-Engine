"""VA394 — 7. KURAL 227. UYGULAMA: mek:ürik_asit (43 kaynak).
  Denetim SIFIRDAN; 43-kaynak katmaninda yalnizca ürik_asit kaldı
  (son doğrudan VA376, 40→43). Katman bu turle tamamlanır.

  Adaylar explore alt-ajani (ses_dd8868ae9ffe29UJdnBXUauYPM),
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    42776458 2026 (Ir J Med Sci) — CKD SUA yörüngeleri; artan yörünge
             riskli AMA tek zaman noktası/ÜT ilişkisiz -> NULL.
    43072584 2026 (Eur J Pharmacol) — fruktoz HUA sıçan; berberin/
             metformin KHK/PPP/pürin yolu + mikrobiyom -> fruktoz.
    42941644 2026 (J Clin Med) — karotis plak; UA HR 1.32 AMA eGFR
             düzeltilince zayıfladı -> iltihap + NULL.

  -> farkli kaynak 43 -> 46; 12 kenar. K13: scratch/k13-va394.md.
  NOT: 42513352/39380170/43040401/42991583/42639183 zaten grafikte;
       42693259 ilaç odaklı, 41770751 ADHD, 42065688 abstractsiz.
  NOT: insan+hipotalamus+ürik_asit+fruktoz+iştah/leptin beslisi acik;
       insan kohortları ve sıçan; merkezi ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v330. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42776458", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42776458", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42776458", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:43072584", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:43072584", "mek:ürik_asit", "ANIMAL_MECHANISM"),
    ("PMID:43072584", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:43072584", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:43072584", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42941644", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42941644", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42941644", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42941644", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA393-kanonik-v318.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA394-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42776458", "HUMAN 478 chronic-kidney-disease adults followed about 60.6 months with longitudinal serum-urate trajectories 2026 (Irish Journal of Medical Science)",
                    "increasing serum-urate trajectories were more common in rapid progressors and stable urate was protective, but serum urate at individual time points and urate-lowering therapy were not independently associated with rapid progression or dialysis initiation",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT (single timepoints and therapy null)"])
        w.writerow(["43072584", "RAT high-fructose hyperuricaemia treated with berberine or metformin 2026 (European Journal of Pharmacology)",
                    "both agents lowered urate, creatinine and urea raised by long-term high-fructose feeding, activated ketohexokinase, suppressed the pentose-phosphate pathway and de-novo purine biosynthesis, and modulated xanthine oxidase, purine salvage and gut microbiota; urinary urate clearance was not measured",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no direct urinary clearance) + fructose bridge"])
        w.writerow(["42941644", "HUMAN 542 asymptomatic adults with carotid plaque assessment and inflammatory, metabolic and renal markers 2026 (Journal of Clinical Medicine)",
                    "older age, male sex, higher serum urate and higher CRP independently predicted carotid plaque with about 32% higher odds per mg/dL urate, but adding eGFR attenuated the urate association while CRP and male sex remained significant, and HbA1c and SCORE2 added no value",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (cross-sectional) + MEASUREMENT_ABSENT (attenuation after renal adjustment) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA394")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA394-kanonik-v319.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA393-matris-v329.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 227: uric acid 43 -> 46 sources; longitudinal serum-urate trajectories but not single values predict CKD progression, fructose-driven hyperuricaemia responds via ketohexokinase and purine metabolism, and the carotid-plaque urate association attenuates after renal adjustment — VA394 (subagent research re-verified in main session)")
    with (C / "VA394-matris-v330.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA394-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 227)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42776458 single-timepoint urate and urate-lowering therapy null; 42941644 urate-plaque association attenuated by eGFR; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42776458 stable urate trajectory protective while increasing trajectory marks progression; 43072584 interventions lower fructose-driven urate"])
        w.writerow(["bridges", "43072584 -> fructose; 42941644 -> inflammation"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8868ae9ffe29UJdnBXUauYPM; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42513352, 39380170, 43040401, 42991583, 42639183 present; abstracts missing or off-scope records excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human CKD/carotid cohorts and rat fructose model; no hypothalamic uric-acid + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ürik_asit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
