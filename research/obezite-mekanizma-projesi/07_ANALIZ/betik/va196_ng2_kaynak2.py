"""VA196 — 7. KURAL 29. UYGULAMA: mek:NG2_glia (13 kenar, 11 kaynak;
  10 hakemli + 1 preprint PPR:PPR911489). Son 11-kaynakli dugum.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    41125938 FARE/SICAN OPC, ALDOC asetilasyonu DUSUK GLUKOZ
             kaynakli AMPK aktivasyonunu BLOKE ediyor -> OPC
             proliferasyon/remiyelinasyon icin gerekli
             (AMPK dugumuyle meşru kopru)
    42839016 INSAN 3 hasta + fare, MSL2/H3K4me3 OPC hucre
             dongusu, beyaz madde defekti
    43016522 FARE, BMP/Wnt karsi yonlu sinyaller OPC'yi
             astrosit-benzeri fenotipe getiriyor

  -> farkli kaynak 11 -> 14; bayrak TEMIZLENDI. 4 kenar.
  NOT: 41125938 AMPK aktivasyonunun BLOKASYONUNUN gerekli
       oldugunu gosteriyor -> 'AMPK her zaman iyidir' iddiasina
       bir baska KARSI kanit (VA190 kronik PRKAG2 ile ayni cizgi).
  Dedup uygulanir. Matris v132. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41125938", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:41125938", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42839016", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:43016522", "mek:NG2_glia", "ANIMAL_MECHANISM"),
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
    with ((C / "VA195-kanonik-v120.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA196-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41125938", "MOUSE+RAT OPC", "ALDOC acetylation blocks low-glucose AMPK activation; this block is REQUIRED for OPC proliferation and remyelination", "yes - NG2 mechanism + AMPK contrary"])
        w.writerow(["42839016", "HUMAN(3)+MOUSE", "MSL2/H3K4me3 maintains OPC cell cycle; variants cause white-matter defects", "yes"])
        w.writerow(["43016522", "MOUSE", "opposing BMP and Wnt signalling drives astrocyte-like phenotypic transition of OPCs", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA196")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA196-kanonik-v121.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA195-matris-v131.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 29 (last 11-source node): NG2-glia 11 -> 14 sources; "
                "OPC glucose-sensing blocks AMPK, another contrary AMPK record — VA196")
    with (C / "VA196-matris-v132.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA196-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 29 - last 11-source node)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["metabolic_link", "41125938 - OPC glucose sensing via ALDOC/AMPK checkpoint"])
        w.writerow(["ampk_contrary", "blocking AMPK activation is REQUIRED for OPC differentiation - stored on AMPK node as PARTIAL"])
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
