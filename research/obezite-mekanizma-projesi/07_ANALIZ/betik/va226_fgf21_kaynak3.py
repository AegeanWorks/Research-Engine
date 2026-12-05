"""VA226 — 7. KURAL 59. UYGULAMA: mek:FGF21 (22 kenar, 16 kaynak).
  Denetim SIFIRDAN; FGF21 16 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    41090371 FARE, FGF21-indükleyen nadir sekerler (D-allüloz,
             D-tagatose, D-sorbitol) oksitosin nöronlarini
             aktive edip SEKER ISTAHINI BASKILIYOR
    36235821 INSAN RCT (ikincil analiz), 7 hafta SSB, fasting
             FGF21 artiyor — SEKER TURUNDEN BAGIMSIZ
    42588053 INSAN UK Biobank n=29386, FGF21 UPF-MASLD
             iliskisine ARACILIK ediyor

  -> farkli kaynak 16 -> 19; bayrak TEMIZLENDI. 5 kenar.
  NOT: 41090371 merkezi geri bildirim (FGF21 -> PVN oksitosin
       -> istah) KOPRUSU -> istah_davranis dugumune de kenar.
  NOT: 36235821 "seker turunden bagimsiz" -> PARTIAL: fruktoz
       ozel degil, iddianin fruktoz-ozgullugunu sinirliyor.
  NOT: 42588053 UK Biobank; ilac/müdahale yok, kohort.
  Dedup uygulanir. Matris v162. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41090371", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41090371", "mek:istah_davranis", "ANIMAL_MECHANISM"),
    ("PMID:36235821", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:36235821", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42588053", "mek:FGF21", "EVIDENCE_LINK"),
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
    with ((C / "VA225-kanonik-v150.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA226-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41090371", "MOUSE", "FGF21-inducing rare sugars activate oxytocin neurons and suppress sugar intake", "yes - FGF21 and appetite bridge"])
        w.writerow(["36235821", "HUMAN RCT", "7-week sugar-sweetened beverages raise fasting FGF21 irrespective of sugar type", "yes - EVIDENCE + PARTIAL"])
        w.writerow(["42588053", "HUMAN cohort n=29386", "UK Biobank: FGF21 mediates the ultra-processed-food to MASLD association", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA226")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA226-kanonik-v151.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA225-matris-v161.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 59: FGF21 16 -> 19 sources; FGF21-oxytocin appetite "
                "feedback bridge, human RCT showing effect irrespective of sugar type, UK Biobank mediation — VA226")
    with (C / "VA226-matris-v162.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA226-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 59)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["cross_node", "41090371 writes to FGF21 and appetite nodes - FGF21-oxytocin feedback"])
        w.writerow(["partial", "36235821 - fasting FGF21 rises irrespective of sugar type; fructose not specific"])
        w.writerow(["human_evidence", "36235821 RCT and 42588053 UK Biobank n=29386"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
