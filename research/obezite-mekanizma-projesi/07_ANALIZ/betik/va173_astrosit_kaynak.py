"""VA173 — 7. KURAL 6. UYGULAMA: mek:astrosit (11 kenar, 8 kaynak).
  EPMC core abstract dogrulamasi, 5 YENI kaynak:
    40055943 INSAN postmortem, PWS SCN'de GFAP+ ASTROSIT secici
             degisimi (ilk insan birincil astrosit kaydi)
    41082168 DERLEME, hipotalamik astrositler besin/hormon/sirkadiyen
             sinyalleri aliyor, enerji dengesini duzenliyor
    42332783 DERLEME, astrosit-noron metabolik kupleme, laktat
    42037991 DERLEME, obezite adipose-brain ekseni; hipotalamus/
             hipokampusta astrosit reaktivitesi
    42188030 DERLEME, PPP/PFK1; astrosit vs noron glikoliz ayrimi

  NOT: 42188030 astrosit merkezli degil (noron PPP), ama astrosit
       karsilastirmasi iceriyor -> REVIEW_LINK, abartilmadi.
  RET: 42782771 (T2D hipotalamus snRNA-seq) dogrulandi ama abstract'ta
       'astrocyte' gecmedigi icin EKLENMEDI (VA170'de de reddedilmisti).

  -> farkli kaynak 8 -> 13; bayrak TEMIZLENDI. 5 kenar.
  Dedup uygulanir. Matris v109. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40055943", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41082168", "mek:astrosit", "REVIEW_LINK"),
    ("PMID:42332783", "mek:astrosit", "REVIEW_LINK"),
    ("PMID:42037991", "mek:astrosit", "REVIEW_LINK"),
    ("PMID:42188030", "mek:astrosit", "REVIEW_LINK"),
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
    with ((C / "VA172-kanonik-v97.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")

    with (C / "VA173-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40055943", "HUMAN POSTMORTEM", "Prader-Willi syndrome SCN: selective changes in GFAP-expressing astrocytes and AVP neurons", "yes - first human primary astrocyte record"])
        w.writerow(["41082168", "REVIEW", "hypothalamic astrocytes sense nutrient, hormonal and circadian signals; regulate energy balance", "yes"])
        w.writerow(["42332783", "REVIEW", "astrocyte-neuron metabolic coupling in ageing brain; glucose, lipid, glutamate, lactate shuttle", "yes"])
        w.writerow(["42037991", "REVIEW", "obesity adipose-brain axis; astrocyte reactivity across hypothalamus, hippocampus, reward circuits", "yes"])
        w.writerow(["42188030", "REVIEW", "PPP/PFK1 metabolism; neuronal vs astrocytic glycolysis compared (not astrocyte-centric)", "yes - REVIEW_LINK only"])
        w.writerow(["42782771", "MOUSE", "T2D hypothalamus snRNA-seq; abstract does not mention astrocytes", "NO - not attached (also refused in VA170)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA173")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before

    with (C / "VA173-kanonik-v98.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA172-matris-v108.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 6: astrocyte 8 -> 13 sources; first HUMAN postmortem "
                "GFAP-astrocyte record; four reviews on metabolic coupling — VA173")
    with (C / "VA173-matris-v109.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA173-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 6)"])
        w.writerow(["target", "mek:astrosit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 6])
        w.writerow(["human_primary", "40055943 - postmortem PWS SCN, GFAP astrocytes (circadian, not fructose-driven)"])
        w.writerow(["not_attached", "42782771 - no astrocyte in abstract, refused for second time"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"astrocyte sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
