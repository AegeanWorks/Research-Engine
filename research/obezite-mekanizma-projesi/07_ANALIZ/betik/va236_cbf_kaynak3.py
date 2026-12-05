"""VA236 — 7. KURAL 69. UYGULAMA: mek:CBF (27 kenar, 18 kaynak).
  Denetim SIFIRDAN; CBF 18 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit, timeout sonrasi) dogrulamasi:
    38914735 INSAN n=75, yas ve insulin direncinin bolgesel
             CBF/glukoz metabolizmasi iliskisine etkisi
    41327603 KADIN PCOS, CBF/perfuzyon, testosteron ve
             insulin direnci etkisi
    42628375 INSAN n=355, HOMA-IR ile WMH/biliş iliskili
             AMA GLOBAL CBF ile ILISKILI DEGIL (p=0.74)

  -> farkli kaynak 18 -> 21; bayrak TEMIZLENDI. 6 kenar.
  NOT: 42628375 GERCEK NULL SONUC -> MEASUREMENT_ABSENT.
       Insulin direnci var, ama global CBF'de etki YOK.
  NOT: 38914735 yas boyutu; kontrol sonrasi 95->36 bolge.
  NOT: 41327603 KADIN+PCOS -> PARTIAL_MEASUREMENT.
  NOT: hepsi INSAN; kohort/kesitsel, nedensellik siniri.
  Dedup uygulanir. Matris v172. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:38914735", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:38914735", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:41327603", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41327603", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:42628375", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42628375", "mek:CBF", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA235-kanonik-v160.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA236-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38914735", "HUMAN n=75", "regional CBF and glucose metabolism in ageing and insulin resistance; age effect shrinks from 95 to 36 regions after controlling atrophy and blood pressure", "yes - EVIDENCE + PARTIAL"])
        w.writerow(["41327603", "HUMAN women PCOS", "cerebrovascular perfusion, pulsatility and reactivity in women with PCOS; testosterone and insulin resistance influence", "yes - EVIDENCE + PARTIAL"])
        w.writerow(["42628375", "HUMAN n=355", "HOMA-IR associated with white-matter hyperintensities and lower cognition but NOT with global CBF (beta=-0.019, p=0.74)", "yes - MEASUREMENT_ABSENT"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA236")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA236-kanonik-v161.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA235-matris-v171.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 69: CBF 18 -> 21 sources; age-dependent regional flow, "
                "PCOS women and an explicit null result for insulin resistance versus global CBF — VA236")
    with (C / "VA236-matris-v172.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA236-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 69)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42628375 - HOMA-IR not associated with global CBF (beta=-0.019, p=0.74); MEASUREMENT_ABSENT"])
        w.writerow(["partial", "38914735 age effect shrinks after controlling atrophy and BP; 41327603 women with PCOS"])
        w.writerow(["human_evidence", "all three human cohorts, cross-sectional — causality limited"])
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
