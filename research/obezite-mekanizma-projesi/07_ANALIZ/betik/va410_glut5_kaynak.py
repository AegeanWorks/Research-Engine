"""VA410 — 7. KURAL 243. UYGULAMA: mek:GLUT5 (46 kaynak).
  Denetim SIFIRDAN; dalga-5 GLUT5 raporu
  (ses_dd838e3ebffecc3iyGW956LyEA) EPMC core EXT_ID ile dogrulandi:
    38474316 2024 (IJMS) — sıçan nefron S3'te Slc2a5 arttı,
             fruktoz reabsorpsiyonu -> PARTIAL + fruktoz.
    40410626 2025 (Discov Oncol) — RCC'de Glut5 yüksek, 2,5-AM
             büyümeyi baskıladı -> ANIMAL + fruktoz/KHK.
    39409861 2024 (Animals) — tavuk böbreğinde GLUT5 DEĞİŞMEDİ
             (karşı-yön/null) -> MEASUREMENT_ABSENT + fruktoz.

  -> farkli kaynak 46 -> 49; 12 kenar. K13: scratch/k13-va408.md
  (plan kartı suffix'i; hedef bu turda GLUT5 işlendi).
  NOT: 43030183/42942930 GLUT5 ölçmedi, 38545789 SGLT5 KO,
       41619507/43085589/41783576 zaten grafikte, derlemeler.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       sıçan/tavuk/insan RCC; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v346. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38474316", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:38474316", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:38474316", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40410626", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:40410626", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:40410626", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:40410626", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40410626", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:39409861", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:39409861", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:39409861", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:39409861", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA409-kanonik-v334.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA410-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38474316", "RAT single-cell and microdissected nephron transcriptomes with human kidney comparison 2024 (International Journal of Molecular Sciences)",
                    "all four apical fructose transporters were detectable in proximal tubule S1 to S3, but SGLT5 and GLUT5/Slc2a5 rose progressively with Slc2a5 increased by 1.4 log2 fold change in S3, with a similar human distribution, identifying S3 as the principal fructose-reabsorption site; mRNA localization rather than flux was measured",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + fructose bridge"])
        w.writerow(["40410626", "HUMAN renal-cell-carcinoma cells and in-vivo tumour model with fructose-transport inhibition 2025 (Discover Oncology)",
                    "GLUT5 was prominently expressed in renal cell carcinoma and supported fructose uptake, survival, proliferation, migration and colony formation under glucose deprivation and hypoxia while reducing apoptosis; the fructose-transport inhibitor 2,5-AM suppressed growth in vitro and in vivo",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/KHK bridges (tumour compartment, not hepatovagal)" ])
        w.writerow(["39409861", "CHICKEN meat-type birds with differing residual water intake, renal sugars and transporter mRNA 2024 (Animals)",
                    "kidney glucose, fructose and arabitol were higher in low-residual-water-intake birds and SGLT1, SGLT5 and SGLT6 expression fell while SGLT4 rose, but among basal transporters only GLUT2 increased and GLUT5 was unchanged, indicating renal hexose handling without GLUT5 abundance change",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (GLUT5 unchanged) + PARTIAL (counter-direction) + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA410")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA410-kanonik-v335.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA409-matris-v345.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 243: GLUT5 46 -> 49 sources; renal S3 proximal tubules upregulate Slc2a5 for fructose reabsorption, renal carcinoma depends on GLUT5-mediated fructose uptake, and chicken kidney handles more hexose without changing GLUT5 abundance — VA410 (subagent research re-verified in main session)")
    with (C / "VA410-matris-v346.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA410-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 243)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "39409861 renal hexose handling changed without GLUT5 abundance change; 40410626 transporter inhibition suppressed tumour growth"])
        w.writerow(["null_result", "39409861 GLUT5 unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "all three -> fructose; 40410626 -> KHK (tumour scope noted)"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd838e3ebffecc3iyGW956LyEA; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "41619507, 43085589, 41783576 present; 43030183/42942930 lacked GLUT5, 38545789 SGLT5-only, reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat kidney, human tumour and chicken kidney; no hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
