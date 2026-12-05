"""VA218 — 7. KURAL 51. UYGULAMA: mek:CBF (23 kenar, 15 kaynak).
  Denetim SIFIRDAN; CBF 15 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit, timeout sonrasi) dogrulamasi:
    42642885 INSAN n=22 MetS, 4 HAFTA nitrate (pancar suyu)
             RCT, fNIRS-turevli serebral oksijenasyon/dCA
    42483938 DERLEME, Akdeniz diyeti + fiziksel aktivite,
             CBF artisi bilişsel koruma mekanizmasi
    42908099 INSAN n=148, APOE4 tasiciyilarinda MTL CBF
             REZILYANS ya da disfonksiyon? pTau217 ile

  -> farkli kaynak 15 -> 18; bayrak TEMIZLENDI. 4 kenar.
  NOT: 42642885 diyet mudahalesi, mekanizma kaniti, §A.4
       tedavi onerisi DEGIL. 42483938 derleme.
  NOT: 42908099 CBF'nin "yuksek" olmasinin iyi mi kotu mu
       oldugu belirsiz -> PARTIAL_MEASUREMENT.
  Dedup uygulanir. Matris v154. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42642885", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42642885", "mek:CBF", "TEMPORAL_CONTEXT"),
    ("PMID:42483938", "mek:CBF", "REVIEW_LINK"),
    ("PMID:42908099", "mek:CBF", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA217-kanonik-v142.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA218-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42642885", "HUMAN (22)", "4-week nitrate RCT in metabolic syndrome: dynamic cerebral autoregulation via fNIRS-derived cerebral oxygenation", "yes + TEMPORAL"])
        w.writerow(["42483938", "REVIEW", "Mediterranean diet plus physical activity: physical activity boosts cerebral blood flow supporting cognition", "yes"])
        w.writerow(["42908099", "HUMAN (148)", "APOE4 carriers have higher MTL CBF; resilience vs dysfunction depends on pTau217 status", "yes - PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA218")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA218-kanonik-v143.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA217-matris-v153.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 51: CBF 15 -> 18 sources; 4-week nitrate RCT, "
                "diet/exercise review and APOE4 resilience ambiguity as PARTIAL — VA218")
    with (C / "VA218-matris-v154.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA218-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 51)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "42642885 - 4-week nitrate intervention on CBF autoregulation"])
        w.writerow(["partial", "42908099 - higher CBF may be resilience or dysfunction depending on pTau217"])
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
