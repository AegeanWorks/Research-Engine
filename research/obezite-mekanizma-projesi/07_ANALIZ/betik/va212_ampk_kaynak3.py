"""VA212 — 7. KURAL 45. UYGULAMA: mek:AMPK (19 kenar, 14 kaynak).
  Denetim SIFIRDAN; AMPK 14 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit, 503 sonrasi) dogrulamasi:
    43060730 DERLEME, p-AMPK Thr172 olcumu aktif alfa-beta-gamma
             heterotrimeri, hucresel kaynagi, lokalizasyonu
             GOSTEREMIYOR -> olcum siniri, PARTIAL_MEASUREMENT
    42490903 DERLEME, gut-AMPK ekseni; mikrobiyotanin AMPK
             modulator metabolitlerinin biyoyararlanimi
    42066046 FARE, sogukta AMPK Feimin'i fosforluyor, cekirdege
             gidip PGC1a ile termogenez; obezite bunu baskiliyor

  -> farkli kaynak 14 -> 17; bayrak TEMIZLENDI. 4 kenar.
  NOT: 43060730 AMPK kaniti OLMCU SINIRI — 'p-AMPK artmis'
       aktif kompleksi gostermez -> PARTIAL_MEASUREMENT.
  NOT: 42066046 obezite termogenezi baskiliyor -> KARSI/incelikli.
  Dedup uygulanir. Matris v148. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:43060730", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42490903", "mek:AMPK", "REVIEW_LINK"),
    ("PMID:42066046", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42066046", "mek:AMPK", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA211-kanonik-v136.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA212-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43060730", "REVIEW", "p-AMPK Thr172 cannot identify active heterotrimer, cellular source or location - measurement limit", "yes - PARTIAL"])
        w.writerow(["42490903", "REVIEW", "gut-AMPK axis: microbiome increases bioavailability of AMPK-modulating metabolites", "yes"])
        w.writerow(["42066046", "MOUSE", "cold activates AMPK-Feimin-PGC1alpha thermogenesis; obesity attenuates Feimin phosphorylation", "yes - ANIMAL + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA212")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA212-kanonik-v137.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA211-matris-v147.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 45: AMPK 14 -> 17 sources; measurement limit of p-Thr172 "
                "recorded as PARTIAL, gut-AMPK axis and obesity-attenuated thermogenesis — VA212")
    with (C / "VA212-matris-v148.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA212-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 45)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["measurement_limit", "43060730 - p-Thr172 does not identify active heterotrimer or source"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
