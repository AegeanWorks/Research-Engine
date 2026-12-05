"""VA220 — 7. KURAL 53. UYGULAMA: mek:mikroglia (24 kenar, 15 kaynak).
  Denetim SIFIRDAN; mikroglia 15 kaynakli SON dugum.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    42224300 FARE, uzun-zincir doymus yag asitleri mikroglial
             NF-kB iltihabini aktive; PCA ARC'de aktive
             mikroglia birikimini ve obeziteyi onluyor
    42565656 FARE, anne HFD yavrularda RETINA mikroglia/Muller
             glia CINSIYET ve OSTRUS DONGUSU ozgu
    42457861 FARE, >=10 HAFTA HFD, PUFA/omega-6 dengesizligi,
             prefrontal mikroglia aktivasyonu, depresif davranis

  -> farkli kaynak 15 -> 18; bayrak TEMIZLENDI. 4 kenar.
  NOT: 42224300 ve 42457861 ilac mudahalesi iceriyor;
       mekanizma kaniti, §A.4 tedavi onerisi DEGIL.
  NOT: 42565656 CINSIYET+DONGU boyutu -> PARTIAL_MEASUREMENT.
  Dedup uygulanir. Matris v156. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42224300", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:42565656", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:42565656", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:42457861", "mek:mikroglia", "ANIMAL_MECHANISM"),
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
    with ((C / "VA219-kanonik-v144.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:mikroglia")

    with (C / "VA220-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42224300", "MOUSE", "long-chain saturated fatty acids activate microglial NF-kB; PCA reduces activated microglia in ARC and obesity", "yes - mechanism not therapy advice"])
        w.writerow(["42565656", "MOUSE", "maternal HFD: retinal microglia and Muller glia dysregulation depends on offspring sex and estrous cycle", "yes - ANIMAL + PARTIAL"])
        w.writerow(["42457861", "MOUSE", ">=10-week HFD: omega-6/omega-3 PUFA imbalance, prefrontal microglial activation and depressive behaviour", "yes - mechanism not therapy advice"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA220")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:mikroglia")
    genuinely_new = after - before

    with (C / "VA220-kanonik-v145.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA219-matris-v155.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 53 (last 15-source node): microglia 15 -> 18 sources; "
                "LCSFA-NFkB, sex/estrous retinal glia and 10-week HFD PUFA imbalance — VA220")
    with (C / "VA220-matris-v156.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA220-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 53 - last 15-source node)"])
        w.writerow(["target", "mek:mikroglia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["partial", "42565656 - retinal glial dysregulation depends on sex and estrous cycle"])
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
