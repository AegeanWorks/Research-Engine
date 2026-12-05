"""VA408 — 7. KURAL 241. UYGULAMA: mek:ürik_asit (46 kaynak).
  Denetim SIFIRDAN; dalga-5 ürik asit raporu (ses_dd8385dc7fferXbfRE4DVsBHqO)
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    42934487 2026 (J Diabetes Res) — 7051 T2DM: yüksek SUA ve
             yüksek idrar UA atılımı birlikte obezite/MetS -> KARŞI-YÖN.
    41298520 2025 (Sci Rep) — obez çocuk NAFLD: sUA/Cr ilişkili AMA
             sUA'nın kendisiyle NAFLD ilişkisi YOK -> MEASUREMENT_ABSENT.
    42798760 2026 (Cureus) — 1. trimester SUA GDM'yi öngördü.

  -> farkli kaynak 46 -> 49; 9 kenar. K13: scratch/k13-va410.md
  (kart suffix'i plan kaydı; hedef ürik_asit bu turda işlendi).
  NOT: 42639183/43032500 zaten grafikte, 41506326 ürik ölçmedi,
       41770751 abstracthasarlı, derlemeler elendi.
  NOT: insan+hipotalamus+ürik_asit+fruktoz+iştah/leptin beslisi acik;
       insan kohortları; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v344. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42934487", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42934487", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42934487", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:41298520", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:41298520", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:41298520", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:41298520", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42798760", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42798760", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA407-kanonik-v332.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA408-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42934487", "HUMAN 7051 Chinese type-2-diabetes patients with serum urate and urinary urate excretion 2026 (Journal of Diabetes Research)",
                    "isolated high serum urate and isolated high urinary urate excretion each associated with higher obesity prevalence than normal in both compartments, and coexisting high values carried the highest odds of obesity and metabolic syndrome, implicating renal handling rather than simple retention",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (fructose and inflammatory markers unmeasured) + PARTIAL (counter-direction: urinary loss tracks obesity)"])
        w.writerow(["41298520", "HUMAN 228 children with obesity and 167 controls with serum urate and urate-to-creatinine ratio 2025 (Scientific Reports)",
                    "urate and the urate-to-creatinine ratio were higher in obesity and in obese NAFLD, and the ratio predicted NAFLD with odds about 1.32, but the authors explicitly reported no correlation between serum urate itself and NAFLD",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no serum-urate NAFLD correlation) + PARTIAL + inflammation bridge"])
        w.writerow(["42798760", "HUMAN 212 nondiabetic women in the first trimester followed to 24 to 28 weeks 2026 (Cureus)",
                    "44 women developed gestational diabetes and first-trimester serum urate was higher in those who did, with urate above 4 mg/dL giving an odds ratio near 12, providing temporal precedence for the association",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (fructose and inflammation unmeasured)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA408")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA408-kanonik-v333.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA407-matris-v343.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 241: uric acid 46 -> 49 sources; urinary urate excretion alongside serum urate tracks obesity and metabolic syndrome, serum urate alone does not correlate with paediatric NAFLD while the creatinine ratio does, and first-trimester urate precedes gestational diabetes — VA408 (subagent research re-verified in main session)")
    with (C / "VA408-matris-v344.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA408-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 241)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42934487 high urinary urate excretion, not simple retention, tracked obesity and metabolic syndrome"])
        w.writerow(["null_result", "41298520 no correlation between serum urate itself and paediatric NAFLD; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41298520 -> inflammation via pro-inflammatory/pro-oxidative urate framing"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8385dc7fferXbfRE4DVsBHqO; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42639183 and 43032500 present; 41506326 lacked urate, 41770751 abstract truncated, reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human metabolic and pregnancy cohorts; no hypothalamic uric-acid + fructose + appetite/leptin measurement"])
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
