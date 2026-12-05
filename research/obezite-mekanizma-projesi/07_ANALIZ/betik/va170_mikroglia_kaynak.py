"""VA170 — 7. KURAL 3. UYGULAMA: mek:mikroglia (12 kenar, 6 kaynak).
  EPMC core abstract dogrulamasi, 4 YENI kaynak:
    43024513 SIÇAN, aralikli lezzetli gida -> obez OLMAYAN disilerde
             bing-benzeri yeme + HIPOTALAMIK MIKROGLIAL REAKTIVITE
             + degismis LEPTIN sinyal yolu
    42440439 FARE, anne HFD -> erkek yavruda hipotalamik mikroglial
             gelisim bozulmasi, TGFb1/SMAD3, ZAMAN cozunurluklu IHC
    35474339 DERLEME (2022), MBH mikroglia HFD'yi alglar, besin/
             hormonal/immun sinyallere yanit
    34720877 DERLEME (2021), mikroglia sinaptik budama, hipotalamus
             enerji dengesi baglantisi

  KURALIN SINIRI: 42782771 (snRNA-seq) ve 42380768 (celastrol) de
  dogrulandi AMA abstract'larinda 'microglia' gecmedigi icin bu dugume
  EKLENMEDI. Ilgisiz kaynakla bayrak temizlenmez.

  -> farkli kaynak 6 -> 10; bayrak TEMIZLENDI. 6 kenar.
  Dedup uygulanir. Matris v106. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:43024513", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:43024513", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42440439", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:42440439", "mek:mikroglia", "TEMPORAL_CONTEXT"),
    ("PMID:35474339", "mek:mikroglia", "REVIEW_LINK"),
    ("PMID:34720877", "mek:mikroglia", "REVIEW_LINK"),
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
    with ((C / "VA169-kanonik-v94.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:mikroglia")

    with (C / "VA170-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43024513", "RAT", "intermittent palatable food -> binge-like eating in NON-OBESE females; hypothalamic microglial reactivity and altered leptin signalling", "yes"])
        w.writerow(["42440439", "MOUSE", "maternal HFD -> altered hypothalamic microglial development in male offspring; TGFb1/SMAD3; temporally resolved IHC", "yes"])
        w.writerow(["35474339", "REVIEW", "MBH microglia sense and respond to high-fat diet; nutritional, hormonal and immune signals", "yes"])
        w.writerow(["34720877", "REVIEW", "microglia in synaptic pruning; hypothalamic energy-balance link", "yes"])
        w.writerow(["42782771", "MOUSE", "snRNA-seq of T2D hypothalamus; glia remodelling but abstract does not name microglia", "NO - not attached"])
        w.writerow(["42380768", "MOUSE", "celastrol in DIO mice; cerebral inflammation but abstract does not name microglia", "NO - not attached"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA170")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:mikroglia")
    genuinely_new = after - before

    with (C / "VA170-kanonik-v95.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA169-matris-v105.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 3: microglia 6 -> 10 independent sources; "
                "binge-like eating without obesity links microglial reactivity to altered leptin signalling — VA170")
    with (C / "VA170-matris-v106.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA170-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 3)"])
        w.writerow(["target", "mek:mikroglia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 6])
        w.writerow(["not_attached", "42782771 and 42380768 verified but no microglia in abstract - not attached to this node"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"microglia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
