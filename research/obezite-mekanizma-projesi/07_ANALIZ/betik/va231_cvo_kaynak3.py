"""VA231 — 7. KURAL 64. UYGULAMA: mek:CVO (21 kenar, 17 kaynak).
  Denetim SIFIRDAN; CVO en dusuk kaynakli dugumlerden.
  EPMC HTTPS GET (tek kayit, timeout sonrasi) dogrulamasi:
    39456189 FARE SFO (sensory CVO), insulin reseptörleri
             birden fazla hucre tipinde; dolasima dogrudan
             maruziyet
    39112471 FARE ME/ARH, aggrekan difüzyon bariyeri,
             ORUÇ tutunca daha dorsalde birikiyor -> BARIYER
             gucleniyor, metastatik sinyal erisimi kapaniyor
    35681242 DERLEME, median eminence perivasküler
             makrofajlar, uzun sureli HFD iltihabi adaptasyon

  -> farkli kaynak 17 -> 20; bayrak TEMIZLENDI. 5 kenar.
  NOT: 39112471 ORUC/Cevre enerji durumu -> TEMPORAL_CONTEXT;
       oreksijenik ARH nöronlari aggrekan biriktiriyor ->
       istah dugumune KOPRU.
  NOT: 35681242 derleme -> REVIEW_LINK.
  NOT: hepsi fare/derleme; insansal CVO verisi yok.
  Dedup uygulanir. Matris v167. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:39456189", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:39112471", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:39112471", "mek:CVO", "TEMPORAL_CONTEXT"),
    ("PMID:39112471", "mek:istah_davranis", "ANIMAL_MECHANISM"),
    ("PMID:35681242", "mek:CVO", "REVIEW_LINK"),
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
    with ((C / "VA230-kanonik-v155.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA231-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39456189", "MOUSE SFO", "sensory circumventricular organ insulin receptors across multiple cell types, directly exposed to circulation", "yes"])
        w.writerow(["39112471", "MOUSE ME/ARH", "aggrecan diffusion barrier gating metabolic-signal access; fasting reinforces the barrier", "yes + TEMPORAL + appetite bridge"])
        w.writerow(["35681242", "REVIEW", "perivascular macrophages in the median eminence adapt to long-term high-fat diet inflammation", "yes - REVIEW_LINK"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA231")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA231-kanonik-v156.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA230-matris-v166.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 64: CVO 17 -> 20 sources; SFO insulin sensing, "
                "fasting-modulated aggrecan barrier with appetite bridge and perivascular macrophages — VA231")
    with (C / "VA231-matris-v167.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA231-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 64)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "39112471 - fasting strengthens the aggrecan diffusion barrier"])
        w.writerow(["cross_node", "39112471 writes to CVO and appetite - orexigenic neurons gate metabolic-signal access"])
        w.writerow(["review", "35681242 stored as REVIEW_LINK"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
