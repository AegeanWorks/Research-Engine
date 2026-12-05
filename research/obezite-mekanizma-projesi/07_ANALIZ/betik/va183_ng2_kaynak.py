"""VA183 — 7. KURAL 16. UYGULAMA: mek:NG2_glia (8 kenar, 7 kaynak;
  bunlardan BIRI preprint PPR:PPR911489).
  Denetim her tur yeniden calistirildi; kural hala uretken.
  EPMC core abstract dogrulamasi, 4 YENI kaynak — hepsi NG2/OPC:
    42742406 DERLEME, NG2-glia CNS hasarinda ZAMANSAL ikililik
             (patolojik -> onarim), 10 yillik sistematik tarama
    41801572 DERLEME, NG2 glia = OPC, NOROVASKULER butunluk,
             BBB stabilitesi, astrosit/mikroglia/perisit etkilesimi
    42475563 FARE, OPC'de glukokortikoid reseptor, hipokampus
             ag plasticitesi ve stres davranisi
    41881962 FARE 5xFAD, OPC-mikroglia BMP4 kaprisi, DAM genleri,
             amiloid azaltiyor

  -> farkli kaynak 7 -> 11; bayrak TEMIZLENDI. 5 kenar.
  NOT: hici fruktoz/metabolik yukleme icermiyor — NG2/OPC
       biyolojisini tasiyan kaynaklar; kapsam sınırli.
  Dedup uygulanir. Matris v119. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42742406", "mek:NG2_glia", "REVIEW_LINK"),
    ("PMID:42742406", "mek:NG2_glia", "TEMPORAL_CONTEXT"),
    ("PMID:41801572", "mek:NG2_glia", "REVIEW_LINK"),
    ("PMID:42475563", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:41881962", "mek:NG2_glia", "ANIMAL_MECHANISM"),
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
    with ((C / "VA182-kanonik-v107.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA183-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42742406", "REVIEW", "systematic review: NG2-glia roles in CNS injury shift temporally from pathological to reparative", "yes + TEMPORAL"])
        w.writerow(["41801572", "REVIEW", "NG2-glia = OPCs regulate neurovascular integrity, BBB stability, crosstalk with astrocytes/microglia/pericytes", "yes"])
        w.writerow(["42475563", "MOUSE", "glucocorticoid receptors in OPCs regulate hippocampal network plasticity and stress-induced behaviour", "yes"])
        w.writerow(["41881962", "MOUSE 5xFAD", "OPC-derived BMP4 drives microglial neuroprotective programme and reduces amyloid deposition", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA183")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA183-kanonik-v108.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA182-matris-v118.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 16: NG2-glia 7 -> 11 sources; temporal injury dichotomy "
                "and OPC neurovascular/BMP4 biology — none test fructose, scope limited — VA183")
    with (C / "VA183-matris-v119.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA183-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 16)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 4])
        w.writerow(["scope_limit", "none of the four new records tests fructose or metabolic load - NG2/OPC biology only"])
        w.writerow(["preprint_note", "one existing source is PPR:PPR911489, not a peer-reviewed record"])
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
