"""VA267 — 7. KURAL 100. UYGULAMA: mek:hipotalamik_gliosis (35 kenar, 22 kaynak).
  Denetim SIFIRDAN; 22 kaynakli son mek dugumu: hipotalamik_gliosis.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    34734493 2021 (Obesity) — INSAN ABCD n=169+238: MBH/AMY T2 orani
             baseline BMI z ile iliskili ve 1 yillik yag artisini ongoruyor
             -> EVIDENCE + TEMPORAL + PARTIAL.
    33084253 2021 (Pediatr Obes) — INSAN n=31 cok merkezli pilot:
             merkez farki YOK, bolgesel T2 farki var, MBH gliosis
             adipo-zite ile iliskili -> EVIDENCE + PARTIAL (yontem).
    24914942 2014 (Endocrinology) — FARE 16 hafta HFD + 4 hafta chow:
             gliosisGERI DONDu AMA MRI bunu tespit ETMEDI; POMC nöron
             sayisi degismedi -> ANIMAL + TEMPORAL + MEASUREMENT_ABSENT
             + POMC-AgRP koprusu.

  -> farkli kaynak 22 -> 25; 9 kenar. K13 on-kayit: scratch/k13-va267.md.
  NOT: K5 aleyhte arama 24914942 (geridonum/MRI tespit edemedi) ve 26530930'u
       getirdi; 40240914/40741982/38273035 zaten grafikte, sayilmadi.
  NOT: insan+hipotalamus+gliosis+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v203. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:34734493", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:34734493", "mek:hipotalamik_gliosis", "TEMPORAL_CONTEXT"),
    ("PMID:34734493", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:33084253", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:33084253", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:24914942", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:24914942", "mek:hipotalamik_gliosis", "TEMPORAL_CONTEXT"),
    ("PMID:24914942", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:24914942", "mek:POMC-AgRP", "EVIDENCE_LINK"),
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
    with ((C / "VA266-kanonik-v191.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA267-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["34734493", "HUMAN ABCD n=169 + n=238 2021 (Obesity)",
                    "MBH/amygdala T2 ratio associated with baseline BMI z-score and predicted 1-year adiposity gain in children at risk for obesity",
                    "yes - EVIDENCE + TEMPORAL + PARTIAL (association only)"])
        w.writerow(["33084253", "HUMAN n=31 multi-site pilot 2021 (Pediatr Obes)",
                    "no study-site differences in T2 relaxation across nine ROIs; regional differences present; MBH gliosis associated with increased adiposity in children",
                    "yes - EVIDENCE + PARTIAL (small multi-site pilot)"])
        w.writerow(["24914942", "MOUSE HFD 16 weeks + chow 4 weeks 2014 (Endocrinology)",
                    "astrocyte/microglial activation in arcuate nucleus largely REVERSED after diet reversal, but MRI T2 signal did NOT detect the reversal; POMC neuron number unchanged across groups",
                    "yes - ANIMAL + TEMPORAL + MEASUREMENT_ABSENT + POMC bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA267")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA267-kanonik-v192.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA266-matris-v202.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 100: hypothalamic gliosis 22 -> 25 sources; paediatric MRI predicts 1-year adiposity gain, multi-site T2 shows no site effect, and diet reversal normalises gliosis although MRI fails to detect it — VA267")
    with (C / "VA267-matris-v203.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA267-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 100)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "24914942 MRI T2 did NOT detect the histologically confirmed reversal of gliosis; MEASUREMENT_ABSENT"])
        w.writerow(["temporal", "34734493 1-year adiposity prediction; 24914942 diet-reversal window"])
        w.writerow(["reversibility", "24914942 HFD gliosis largely reversible, with POMC neuron number unchanged"])
        w.writerow(["already_in_graph", "40240914, 40741982, 38273035 present; not re-counted"])
        w.writerow(["human_triad", "paediatric MRI cohorts but no hypothalamic fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
