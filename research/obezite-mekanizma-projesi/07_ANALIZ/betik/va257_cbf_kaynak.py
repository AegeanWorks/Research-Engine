"""VA257 — 7. KURAL 90. UYGULAMA: mek:CBF (33 kenar, 21 kaynak).
  Denetim SIFIRDAN; 21 kaynakli mek grubunda CBF (son hedef VA236).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42972888 2026 (Diabetes Obes Metab) — INSAN n=1233 Kailuan: kumulatif
             metabolik yuk (SKB, glukoz, LDL, BMI, CRP) ile daha dusuk
             butunbeyin/bolgesel CBF ve daha yuksek CSVD -> EVIDENCE + PARTIAL
             (fruktoz-a ozgu degil).
    40886675 2025 (J Diabetes Complications) — INSAN n=215 Look AHEAD:
             estradiol/testosteron ile CBF ILISKILI DEGIL; kadinlarda
             sadece beyin hacmi/testosteron iliskisi (yas/BMI ile zayiflayan)
             -> EVIDENCE + MEASUREMENT_ABSENT.
    42157314 2026 (Alz Res Ther) — INSAN n=1894: metabolik parametre
             degiskenligi daha dusuk CBF ile iliskili; coklu karsilastirma
             sonrasi SADECE total WM CBF anlamli kaldı, arabuluculuk
             -> EVIDENCE + PARTIAL.

  -> farkli kaynak 21 -> 24; 6 kenar. K13 on-kayit: scratch/k13-va257.md.
  NOT: K5 aleyhte arama 40886675 (hormon-CBF null) ve 42972888'i getirdi;
       42628375/38914735/41327603 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+CBF+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v193. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42972888", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42972888", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:40886675", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:40886675", "mek:CBF", "MEASUREMENT_ABSENT"),
    ("PMID:42157314", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42157314", "mek:CBF", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA256-kanonik-v181.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA257-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42972888", "HUMAN n=1233 Kailuan 2026 (Diabetes Obes Metab)",
                    "cumulative metabolic burden (cumulative SBP, fasting glucose, LDL, BMI, CRP) associated with lower whole-brain and regional CBF including hippocampus, lower GM volume and higher CSVD burden",
                    "yes - EVIDENCE + PARTIAL (multivariate burden, no fructose)"])
        w.writerow(["40886675", "HUMAN n=215 Look AHEAD T2D 2025 (J Diabetes Complications)",
                    "in postmenopausal women with T2D and overweight/obesity, detectable total testosterone associated with higher brain-volume/ICV ratio but the association attenuated after age/BMI adjustment; NEITHER WMH volume NOR CBF in females, nor any brain measure in males, associated with estradiol or testosterone",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (hormone-CBF null)"])
        w.writerow(["42157314", "HUMAN n=1894 Kailuan 2026 (Alz Res Ther)",
                    "higher variability in metabolic parameters associated with lower total brain, WM, temporal and hippocampal CBF and lower MoCA; after multiple-comparison correction only total WM CBF remained significant and mediated the variability-cognition link",
                    "yes - EVIDENCE + PARTIAL (correction leaves one region)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA257")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA257-kanonik-v182.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA256-matris-v192.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 90: CBF 21 -> 24 sources; cumulative metabolic burden lowers CBF in a large cohort, sex hormones show no CBF association, and metabolic variability survives correction only for white-matter CBF — VA257")
    with (C / "VA257-matris-v193.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA257-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 90)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40886675 estradiol and testosterone NOT associated with CBF in women or brain measures in men; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "42972888 multivariate cumulative burden, not fructose-specific; 42157314 only total WM CBF survived correction"])
        w.writerow(["already_in_graph", "42628375, 38914735, 41327603 present; not re-counted"])
        w.writerow(["human_triad", "all three human cohorts but none measures hypothalamic CBF with fructose and appetite/leptin"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
