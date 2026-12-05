"""VA261 — 7. KURAL 94. UYGULAMA: mek:ürik_asit (26 kenar, 21 kaynak).
  Denetim SIFIRDAN; 21 kaynakli son mek dugumu: urik_asit (son hedef VA232).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39380170 2024 (Hum Reprod) — INSAN n=774 PCOS kadin: serum fruktoz ve
             urik asit yukseldi; fruktoz hiperurisemi icin bagimsiz risk
             -> EVIDENCE + PARTIAL (kesitsel, kadin).
    39796487 2024 (Nutrients) — INSAN n=200 Pasifik genci: sekerli icecek
             SUA ile pozitif AMA apendikuler kas kutlesi de pozitif ve
             iliskiyi zayiflatyor -> EVIDENCE + PARTIAL (karistirici).
    22701608 2012 (PLoS One) — INSAN n=2076 Iskocya: SSB urat ile pozitif
             AMA enerji-duzeltilmis fruktoz ILISKILI DEGIL (p=0.66)
             -> EVIDENCE + MEASUREMENT_ABSENT (fruktoz nedensel degil).

  -> farkli kaynak 21 -> 24; 6 kenar. K13 on-kayit: scratch/k13-va261.md.
  NOT: K5 aleyhte arama 22701608 (fruktoz null) ve 41350584'u getirdi;
       41323133/43016920/42336330 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+urik asit+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v197. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39380170", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:39380170", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:39796487", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:39796487", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:22701608", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:22701608", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA260-kanonik-v185.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA261-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39380170", "HUMAN n=774 PCOS case-control 2024 (Hum Reprod)",
                    "serum fructose and uric acid both higher in PCOS; serum fructose an independent risk factor for hyperuricemia; cross-sectional with residual covariates (smoking, ethnicity)",
                    "yes - EVIDENCE + PARTIAL (cross-sectional, women only)"])
        w.writerow(["39796487", "HUMAN n=200 Pacific adolescents 2024 (Nutrients)",
                    "sugary-drink intake positively associated with serum uric acid in both sexes, but appendicular skeletal muscle mass also positively related (r=0.593 in boys) and attenuated the sugar association",
                    "yes - EVIDENCE + PARTIAL (muscle-mass confounding)"])
        w.writerow(["22701608", "HUMAN n=2076 Scotland 2012 (PLoS One)",
                    "sugar-sweetened beverage consumption positively associated with plasma urate (p=0.008) BUT energy-adjusted fructose intake NOT associated (p=0.66); purine-rich vegetables also null",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (fructose not the causal agent)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA261")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA261-kanonik-v186.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA260-matris-v196.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 94: uric acid 21 -> 24 sources; PCOS serum fructose tracks urate, Pacific youth show muscle-mass confounding, and a Scottish cohort finds SSB-urate positive but energy-adjusted fructose null — VA261")
    with (C / "VA261-matris-v197.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA261-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 94)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "22701608 energy-adjusted fructose NOT associated with plasma urate (p=0.66) while SSB was (p=0.008); MEASUREMENT_ABSENT"])
        w.writerow(["partial", "39380170 cross-sectional PCOS women; 39796487 muscle-mass confounding in Pacific youth"])
        w.writerow(["already_in_graph", "41323133, 43016920, 42336330 present; not re-counted"])
        w.writerow(["human_triad", "all three human cohorts but no hypothalamic urate or appetite/leptin outcome"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"uric acid sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
