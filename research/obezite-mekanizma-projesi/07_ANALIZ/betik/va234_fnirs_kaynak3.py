"""VA234 — 7. KURAL 67. UYGULAMA: mek:fNIRS (23 kenar, 17 kaynak).
  Denetim SIFIRDAN; fNIRS artik tek 17-kaynakli dugum.
  EPMC HTTPS GET (tek kayit, timeout sonrasi) dogrulamasi:
    36995567 INSAN N=32, obezite +/- bing yeme; fNIRS PFC
             aktivitesi, yemek sozlerini "direnmee" reappraisal
    34215149 INSAN BED, fNIRS go/nogo, tedavi oncesi/sonrasi
             ve 3 AY sonrası -> ZAMAN
    37512521 DERLEME, fNIRS diyabet/obezite; KARŞILIKLI
             sonuclar (hem daha guclu hem daha zayif yanit)

  -> farkli kaynak 17 -> 20; bayrak TEMIZLENDI. 6 kenar.
  NOT: 36995567 istah_davranis dugumune KOPRU (yemek
       inhibisyonu / reappraisal).
  NOT: 34215149 3 aylik takip -> TEMPORAL_CONTEXT.
  NOT: 37512521 ihtilaf -> PARTIAL_MEASUREMENT + REVIEW_LINK.
  NOT: hepsi INSAN/DERLEME; hayvan verisi yok.
  Dedup uygulanir. Matris v170. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:36995567", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:36995567", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:34215149", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:34215149", "mek:fNIRS", "TEMPORAL_CONTEXT"),
    ("PMID:37512521", "mek:fNIRS", "REVIEW_LINK"),
    ("PMID:37512521", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA233-kanonik-v158.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA234-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["36995567", "HUMAN N=32", "fNIRS prefrontal activity during food-reappraisal in obesity with and without binge eating", "yes - appetite bridge"])
        w.writerow(["34215149", "HUMAN BED", "diminished prefrontal activation on food go/no-go task, measured before, after CBT and at 3 months", "yes + TEMPORAL"])
        w.writerow(["37512521", "REVIEW", "fNIRS in diabetes and obesity: controversial results, some report greater and others reduced haemodynamic response", "yes - REVIEW + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA234")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA234-kanonik-v159.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA233-matris-v169.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 67: fNIRS 17 -> 20 sources; human food-reappraisal appetite "
                "bridge, 3-month follow-up and a review noting controversial haemodynamic results — VA234")
    with (C / "VA234-matris-v170.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA234-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 67)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["cross_node", "36995567 writes to fNIRS and appetite - food reappraisal and inhibition"])
        w.writerow(["temporal", "34215149 - before, after CBT and 3-month follow-up"])
        w.writerow(["controversy", "37512521 - greater vs reduced haemodynamic response reported; PARTIAL"])
        w.writerow(["human_evidence", "36995567 and 34215149 are human fNIRS studies; no animal data this turn"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
