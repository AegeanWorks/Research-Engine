"""VA215 — 7. KURAL 48. UYGULAMA: mek:hipokampus (22 kenar, 14 kaynak).
  Denetim SIFIRDAN; hipokampus 14 kaynakli SON dugum.
  EPMC HTTPS GET (tek kayit, timeout/503 sonrasi) dogrulamasi:
    42421661 FARE, 14 gun HSHF + 48h diyet cekilmesi;
             hipokampal oksidatif stres ve iltihap geri donusumu
    42763948 FARE, BVRA eksikligi CINSIYET ve BEYIN BOLGESI
             ozgu; 1 hafta HFD kortikal insulin direnci (8 haftayi
             fenokopy) -> ZAMAN + KARSI (disi farede koruyucu)
    42483706 SIÇAN, %30 sukroz, hipokampal insulin yolu ve
             oksidatif stres; Amiloid/tau ve koku iliskisi

  -> farkli kaynak 14 -> 17; bayrak TEMIZLENDI. 5 kenar.
  NOT: 42763948 BOLGE+CINSIYET+ZAMAN ayrismasi ve DISI farede
       adaptif karaciger yeniden modelleme -> PARTIAL_MEASUREMENT.
  NOT: 42421661 ve 42483706 seker/yag diyet, fruktoz ozgu degil.
  Dedup uygulanir. Matris v151. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42421661", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:42421661", "mek:hipokampus", "TEMPORAL_CONTEXT"),
    ("PMID:42763948", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:42763948", "mek:hipokampus", "PARTIAL_MEASUREMENT"),
    ("PMID:42483706", "mek:hipokampus", "EVIDENCE_LINK"),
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
    with ((C / "VA214-kanonik-v139.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipokampus")

    with (C / "VA215-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42421661", "RAT", "14-day high-sugar/high-fat diet plus 48h withdrawal: hippocampal oxidative stress and inflammation", "yes + TEMPORAL"])
        w.writerow(["42763948", "MOUSE", "BVRA loss: sex- and brain-region-specific; 1-week HFD cortical insulin resistance phenocopies 8 weeks; adaptive liver remodelling in females", "yes - ANIMAL + PARTIAL"])
        w.writerow(["42483706", "RAT", "30% sucrose water: hippocampal insulin pathway and oxidative stress linked to amyloid/tau and olfactory changes", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA215")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipokampus")
    genuinely_new = after - before

    with (C / "VA215-kanonik-v140.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA214-matris-v150.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 48 (last 14-source node): hippocampus 14 -> 17 sources; "
                "48h withdrawal, sex/region-specific 1-week vulnerability, sucrose amyloid axis — VA215")
    with (C / "VA215-matris-v151.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA215-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 48 - last 14-source node)"])
        w.writerow(["target", "mek:hipokampus"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["dissociation", "42763948 - sex and brain region specific, 1-week cortical IR phenocopies 8 weeks"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hippocampus sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
