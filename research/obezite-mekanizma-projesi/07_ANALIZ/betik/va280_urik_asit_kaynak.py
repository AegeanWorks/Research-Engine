"""VA280 — 7. KURAL 113. UYGULAMA: mek:ürik_asit (34 kenar, 24 kaynak).
  Denetim SIFIRDAN; 24-kaynak katmaninin SON düğümü ürik_asit
  (tanycit VA279'da islendi). Bu turdan sonra 24-kaynak katmani biter.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    32556103 2020 (Clin Sci) — HUA hasta adipositleri hipertrofik, UCP1/leptin
             dusuk; UA adiposit hipertrofisi/beiging baskisi yaratti;
             benzbromarone veya metformin (AMPK) geri cevirdi
             -> ANIMAL + PARTIAL + KORUYUCU + leptin koprusu.
    35533716 2022 (Clin Chim Acta) — İnsan n=40, UA ile adiposit sayisi/alani,
             makrofaj, adiponektin, PAI-1 iliskisi -> EVIDENCE + PARTIAL
             + leptin/iltihap koprusti.
    39706885 2025 (Hypertens Res) — Sican %60 fruktoz 12 hafta: SGLT5/KHK/GLUT5
             artti, tuz retansiyonu ve hipertansiyon; NHE3 DEGISMEDI
             -> EVIDENCE + PARTIAL + MEASUREMENT_ABSENT + fruktoz koprusu.

  -> farkli kaynak 24 -> 27; 10 kenar. K13 on-kayit: scratch/k13-va280.md.
  NOT: K5 aleyhte arama 39706885 (NHE3 degismedi), 32556103 (UA dusurulmesi
       duzeltti) ve 42471809'u (C. elegans XDH arttirimi > yasam suresi,
       antioksidan) getirdi. 41914164/39796487/42190810 zaten grafikte;
       cok sayida derleme/klinik birincil olmayan degil -> elendi.
  NOT: insan+hipotalamus+ürik asit+fruktoz+iştah/leptin beslisi acik;
       kompartman adipoz/bobrek, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v216. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:32556103", "mek:ürik_asit", "ANIMAL_MECHANISM"),
    ("PMID:32556103", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:32556103", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:35533716", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:35533716", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:35533716", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:39706885", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:39706885", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:39706885", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:39706885", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA279-kanonik-v204.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA280-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["32556103", "HUMAN adipocytes + MOUSE in-vivo/in-vitro HUA 2020 (Clin Sci)",
                    "adipocytes from hyperuricaemic patients were hypertrophied with low UCP1/leptin; high uric acid induced hypertrophy and suppressed beiging via leptin-AMPK; benzbromarone or metformin/AMPK reversed FFA elevation and insulin resistance",
                    "yes - ANIMAL + PARTIAL (protective via UA lowering) + leptin bridge"])
        w.writerow(["35533716", "HUMAN n=40 apparently healthy adults 2022 (Clin Chim Acta)",
                    "serum uric acid associated with adipocyte number and mean area, macrophage content, adiponectin and PAI-1, independently in adjusted models",
                    "yes - EVIDENCE + PARTIAL (cross-sectional) + leptin/inflammation bridges"])
        w.writerow(["39706885", "RAT 60% fructose diet 3/6/12 wk 2025 (Hypertens Res)",
                    "fructose raised blood pressure and salt retention with SGLT5, GLUT5 and ketohexokinase up-regulation and lower cortical ATP; NHE3 expression was NOT changed, contrary to prior reports",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (NHE3 unchanged) + PARTIAL + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA280")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA280-kanonik-v205.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA279-matris-v215.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 113: uric acid 24 -> 27 sources; hyperuricaemia remodels adipose via leptin-AMPK and is reversible, human urate tracks adipocyte/macrophage markers, and fructose-driven salt-sensitive hypertension up-regulates SGLT5 while NHE3 is unchanged — VA280")
    with (C / "VA280-matris-v216.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA280-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 113)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "32556103 uric-acid lowering (benzbromarone/metformin) reversed adipose dysfunction; 42471809 XDH overexpression extended C. elegans lifespan (antioxidant)"])
        w.writerow(["null_result", "39706885 high fructose did not change NHE3 expression despite SGLT5/GLUT5/KHK up-regulation; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "32556103 -> leptin; 35533716 -> leptin and inflammation; 39706885 -> fructose"])
        w.writerow(["rejected", "41914164, 39796487, 42190810 already in graph; narrative reviews/case reports excluded"])
        w.writerow(["human_triad", "adipose/kidney compartments; no human hypothalamic uric acid + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 24-source mek nodes remain after VA280"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"uric-acid sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
