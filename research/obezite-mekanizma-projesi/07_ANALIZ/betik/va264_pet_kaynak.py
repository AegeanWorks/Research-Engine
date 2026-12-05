"""VA264 — 7. KURAL 97. UYGULAMA: mek:PET_beyin_metabolizma (26 kenar, 22 kaynak).
  Denetim SIFIRDAN; 22 kaynakli mek grubunda PET (son hedef VA254/VA245).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41348591 2026 (Am J Physiol Endocrinol Metab) — INSAN n=10 PET
             crossover: intranazal insulin BEYIN glukoz alimini azaltti
             AMA kas/karaciger/yag dokusunda ETKISIZ
             -> EVIDENCE + MEASUREMENT_ABSENT (periferik).
    40604159 2024 (npj Metab Health Dis) — INSAN n=79 PET/MR: insulin
             direnci GENC eriskinlerde regional beyin glukoz metabolizmasini
             dusurdu, YASLILARDA ayni iliski YOK; working memory bozuldu
             -> EVIDENCE + PARTIAL (yasa ozel).
    37824728 2024 (J Cereb Blood Flow Metab) — INSAN obez+lean, FDG-PET
             + 1H-MRS: clamp sirasinda BGU glutamin/glutamat, kolin ve
             kreatin ile iliskili; MRS koprusu -> EVIDENCE + PARTIAL.

  -> farkli kaynak 22 -> 25; 7 kenar. K13 on-kayit: scratch/k13-va264.md.
  NOT: K5 aleyhte arama 41348591 (periferik null) ve 40604159'u getirdi;
       39644424/37353036/40775126 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+PET+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v200. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41348591", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41348591", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:40604159", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:40604159", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:37824728", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:37824728", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:37824728", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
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
    with ((C / "VA263-kanonik-v188.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA264-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41348591", "HUMAN n=10 PET crossover 2026 (Am J Physiol Endocrinol Metab)",
                    "intranasal insulin produced a global decrease in brain glucose uptake, with magnitude related to visceral adipose tissue, but NO significant effect on skeletal muscle, liver or adipose tissue glucose uptake",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (peripheral null)"])
        w.writerow(["40604159", "HUMAN n=79 PET/MR 2024 (npj Metab Health Dis)",
                    "higher insulin resistance associated with lower regional cerebral glucose metabolism in younger adults but NOT in older adults; lower brain metabolism linked to worse working memory",
                    "yes - EVIDENCE + PARTIAL (age-specific association)"])
        w.writerow(["37824728", "HUMAN obesity/lean 1H-MRS + FDG-PET 2024 (J Cereb Blood Flow Metab)",
                    "during clamp brain glucose uptake correlated positively with glutamine/glutamate, total choline and total creatine; total NAA lower in obesity; after weight loss only creatine increased significantly",
                    "yes - EVIDENCE + PARTIAL + MRS bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA264")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA264-kanonik-v189.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA263-matris-v199.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 97: brain PET 22 -> 25 sources; intranasal insulin lowers brain but not peripheral glucose uptake, insulin resistance affects younger but not older adults, and FDG-PET couples to MRS metabolites in obesity — VA264")
    with (C / "VA264-matris-v200.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA264-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 97)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "41348591 intranasal insulin had NO significant effect on muscle, liver or adipose glucose uptake; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "40604159 insulin-resistance effect present in younger but not older adults; 37824728 obesity/cross-sectional PET-MRS coupling"])
        w.writerow(["bridges", "37824728 -> MRS (same subjects measured with both modalities)"])
        w.writerow(["already_in_graph", "39644424, 37353036, 40775126 present; not re-counted"])
        w.writerow(["human_triad", "all human PET studies but none measures hypothalamic fructose + appetite/leptin"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PET sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
