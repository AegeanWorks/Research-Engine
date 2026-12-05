"""VA247 — 7. KURAL 80. UYGULAMA: mek:poliyol_yolu (24 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli kalan mek grubunda poliyol_yolu (son hedef VA223).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    35380232 2022 (Diabetologia) — INSAN BOS n=30: yukselmis BOS glukozu ve
             T2D'de BOS fruktoz/sorbitol artti -> EVIDENCE + PARTIAL + endojen
             fruktoz koprusu. Merkezi kompartman, nörolojik hastalık yok.
    42480131 2026 (Mol Genet Metab) — INSAN HFI n=14 + Aldob-/- fare:
             AR inhibitoru hepatik fruktozu dusurdu (p=0.002) AMA intrahepatik
             lipidi DUSURMEDI (p=0.71) -> EVIDENCE + MEASUREMENT_ABSENT.
    38879006 2024 (J Biol Chem) — INSAN T2D serum glukozelizin (poliyol
             kaynakli AGE) yuksek; AR KO Schwann hucreleriyle dogrulama
             -> EVIDENCE + PARTIAL (surrogate biyomarker, vaskuler sonlanim).

  -> farkli kaynak 19 -> 22; 7 kenar. K13 on-kayit: scratch/k13-va247.md.
  NOT: K5 aleyhte arama 42480131'in IHL null sonucunu ve 35380232'yi getirdi.
       28239653/40973819/42511318/37014713 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+poliyol+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v183. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:35380232", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:35380232", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:35380232", "mek:endojen_fruktoz_yolu", "EVIDENCE_LINK"),
    ("PMID:42480131", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42480131", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:38879006", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:38879006", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA246-kanonik-v171.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA247-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["35380232", "HUMAN CSF cohort n=30 2022 (Diabetologia)",
                    "patients without major neurological disease: elevated CSF glucose and type 2 diabetes groups had significantly higher CSF fructose; first indication of upregulated cerebral polyol pathway in diabetes",
                    "yes - EVIDENCE + PARTIAL (CSF, observational) + endogenous-fructose bridge"])
        w.writerow(["42480131", "HUMAN HFI n=14 + Aldob-/- mice 2026 (Mol Genet Metab)",
                    "serum fructose rose during OGTT; 13C6-glucose incorporated into F1P; aldose-reductase inhibitor reduced hepatic fructose (p=0.002) but did NOT reduce intrahepatic lipid (p=0.71) under fructose-free diet",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (lipid endpoint)"])
        w.writerow(["38879006", "HUMAN T2D serum + AR-KO Schwann cells 2024 (J Biol Chem)",
                    "glucoselysine, a fructose-derived AGE, quantified in serum reflects downstream polyol pathway activity; higher in T2D and higher still with vascular complications; stable under several diabetes drugs",
                    "yes - EVIDENCE + PARTIAL (surrogate biomarker)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA247")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA247-kanonik-v172.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA246-matris-v182.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 80: polyol pathway 19 -> 22 sources; human CSF polyol activation, AR inhibition lowers hepatic fructose but not lipid, and serum glucoselysine as a surrogate AGE marker — VA247")
    with (C / "VA247-matris-v183.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA247-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 80)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["cns_evidence", "35380232 human CSF fructose and sorbitol rise with CSF glucose and T2D"])
        w.writerow(["null_result", "42480131 AR inhibitor reduced hepatic fructose p=0.002 but NOT intrahepatic lipid p=0.71; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "38879006 serum glucoselysine is a surrogate marker, not direct pathway flux measurement"])
        w.writerow(["already_in_graph", "28239653, 40973819, 42511318, 37014713 present; not re-counted"])
        w.writerow(["human_triad", "human CNS and human metabolic data but no hypothalamic fructose + appetite/leptin together"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"polyol sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
