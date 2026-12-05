"""VA400 — 7. KURAL 233. UYGULAMA: mek:poliyol_yolu (44 kaynak).
  Denetim SIFIRDAN; kaynaklar poliyol alt-ajani raporundan
  (ses_dd8535817ffe0Skj3K1pAeQCn7), EPMC core ile dogrulandi:
    39710324 2025 (J Biol Chem) — ısı stresi Nrf2/Akr1b3 ile endojen
             fruktoz artırdı, Nrf2 inhibisyonu hasarı azalttı ->
             endojen_fruktoz_yolu/KHK + KARŞI-YÖN.
    42346335 2026 (Metabolites) — diyabetik böbrek, poliyol yolu
             erken aktif, 8. haftada azaldı -> DNL + KARŞI-YÖN.
    38373627 2024 (Chem Biol Interact) — AR KO sorbitolü azalttı AMA
             yağ bezi iltihabı arttı -> MEASUREMENT_ABSENT + iltihap.

  -> farkli kaynak 44 -> 47; 14 kenar. K13: scratch/k13-va400.md.
  NOT: 42998287 karışım, 42941763 ilaç çıktısı, 38538210 kalıtsal,
       41289874/39406918 tümör, 41223342/42021567 tanı; derlemeler.
  NOT: insan+hipotalamus+poliyol_yolu+fruktoz+iştah/leptin beslisi
       acik; fare/sıçan böbrek/lens; merkezi ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v336. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39710324", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:39710324", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:39710324", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:39710324", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:39710324", "mek:endojen_fruktoz_yolu", "EVIDENCE_LINK"),
    ("PMID:39710324", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:42346335", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42346335", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:42346335", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:42346335", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:38373627", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:38373627", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:38373627", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:38373627", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA399-kanonik-v324.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA400-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39710324", "MOUSE/CELL acute heat stress with Nrf-2 and Akr1b3 manipulation 2025 (Journal of Biological Chemistry)",
                    "acute heat stress raised reactive oxygen species, activating Nrf-2 and Akr1b3 and increasing endogenous fructose, which was required for kidney-cell injury; Nrf-2 inhibition lowered fructose and mitigated injury, while sorbitol and sorbitol-dehydrogenase flux were not quantified",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no sorbitol/SORD flux) + counter-direction + endogenous-fructose/KHK bridges"])
        w.writerow(["42346335", "RAT alloxan-induced diabetes with spatial metabolomics and proteomics at 4 and 8 weeks 2026 (Metabolites)",
                    "spatial metabolomics showed time- and region-dependent renal reprogramming with elevated glucose, polyol-pathway activation and acylcarnitine accumulation at 4 weeks but falling glucose and mitochondrial dysfunction at 8 weeks, with marked cortex-medulla differences",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (pathway inferred, no direct AR activity) + counter-direction (early signal attenuates) + lipid-metabolism bridge"])
        w.writerow(["38373627", "MOUSE CRISPR AKR1B3 knockout with lens and preputial gland phenotyping 2024 (Chemico-Biological Interactions)",
                    "aldose-reductase knockout reduced tissue sorbitol and lens-epithelial mesenchymal transition after lens extraction, but homozygous males frequently developed preputial sebaceous-gland swelling with CD3-positive infiltration despite unchanged reproductive fitness",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no fructose/KHK/DNL/diabetes readout) + PARTIAL (counter-direction: inflammation with AR loss) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA400")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA400-kanonik-v325.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA399-matris-v335.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 233: polyol pathway 44 -> 47 sources; heat stress raises endogenous fructose through Nrf-2/Akr1b3 and drives kidney injury, diabetic renal polyol activation is early and attenuates later, and aldose-reductase loss lowers sorbitol but co-occurs with inflammation — VA400 (subagent research re-verified in main session)")
    with (C / "VA400-matris-v336.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA400-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 233)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "39710324 Nrf-2 inhibition reversed fructose and injury; 42346335 polyol activation attenuated by 8 weeks; 38373627 AR loss co-occurred with gland inflammation"])
        w.writerow(["null_result", "39710324 no sorbitol/SORD flux; 38373627 no fructose/KHK/DNL/diabetes readout; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "39710324 -> endogenous fructose/KHK; 42346335 -> lipid metabolism; 38373627 -> inflammation"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8535817ffe0Skj3K1pAeQCn7; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "43085071, 43027891, 42926079, 42480131, 42511318 present; reviews and off-scope flux studies excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat renal and lens models; no hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
