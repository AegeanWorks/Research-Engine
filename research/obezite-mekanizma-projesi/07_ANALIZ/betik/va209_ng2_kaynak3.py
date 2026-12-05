"""VA209 — 7. KURAL 42. UYGULAMA: mek:NG2_glia (16 kenar, 14 kaynak).
  Denetim SIFIRDAN; NG2_glia 14 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit, 503'lerden sonra) dogrulamasi:
    42902401 FARE, yaslanma ile fibroblast birikimi OPC/oligodendrosit
             onarimini disliyor (demiyelinizasyon lezyonu)
    42600544 INSAN hOPC + fare, diosgenin MMP-9/2 -> TGFb-Smad2/3
             mikroglia ve OPC'de, remiyelinasyonu artiriyor
    43001639 SIÇAN/hucre, P2X7-NLRP3 OPC piroptoze,
             kostunolid P2X7'i module ediyor

  -> farkli kaynak 14 -> 17; bayrak TEMIZLENDI. 3 kenar.
  NOT: 42600544 ve 43001639 ilac mekanizmasi; tedavi onerisi DEGIL.
  NOT: hici FRUKTOZ/METABOLIK yuk icermiyor — OPC biyolojisi,
       merkezi iddiaya baglanti DOLAYLI, kapsam notu kaydedildi.
  Dedup uygulanir. Matris v145. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42902401", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42600544", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:43001639", "mek:NG2_glia", "ANIMAL_MECHANISM"),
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
    with ((C / "VA208-kanonik-v133.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA209-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42902401", "MOUSE", "aging-enhanced fibroblast accumulation excludes oligodendrocytes from demyelinated lesions", "yes"])
        w.writerow(["42600544", "HUMAN OPC + MOUSE", "diosgenin via MMP-9/2 and TGFbeta-Smad2/3 in microglia and OPCs promotes remyelination", "yes - mechanism not therapy advice"])
        w.writerow(["43001639", "RAT + cells", "P2X7-NLRP3 complex drives OPC pyroptosis; costunolide modulates P2X7", "yes - mechanism not therapy advice"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA209")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA209-kanonik-v134.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA208-matris-v144.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 42: NG2-glia 14 -> 17 sources; aging and inflammatory "
                "OPC biology, no fructose load - indirect link recorded — VA209")
    with (C / "VA209-matris-v145.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA209-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 42)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["scope_note", "none of the three tests fructose/metabolic load - OPC biology, indirect core-claim link"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2-glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
