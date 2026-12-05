"""VA171 — 7. KURAL 4. UYGULAMA: mek:GLUT5 (10 kenar, 7 kaynak).
  EPMC core abstract dogrulamasi, 6 YENI kaynak — HEPSI abstract'ta
  acikca GLUT5 / SLC2A5 adini geciyor:
    40500435 FARE, yasamın ilk doneminde yuksek fruktoz -> mikroglial
             fagositoz bozuklugu; GLUT5/SLC2A5 delesyonu bunu TAMAMEN
             GERI CEVIRIYOR (nedensel kanit)
    41408829 FARE, kahverengi yağ dokusu fruktozu GLUT5'ten BAGIMSIZ
             alıyor -> OLUMUSUZ/karsit bulgu, PARTIAL_MEASUREMENT
    37674366 DERLEME (2023), GLUT5 yapisi/fonksiyon/hastaliklar
    34884473 FARE mikroglia SIM-A9 + birincil mikroglia, glukoz
             SLC2A5/GLUT5 ekspresyonunu duzenliyor
    33008107 DERLEME (2020), koroid pleksus GLUT5/GLUT9 fruktoz/urat tasima
    28740135 MAYA, insan GLUT5 inhibitor/aktivator tarama sistemi

  RET: 43030183, 42664326, 42658300 dogrulandi AMA tam abstract'ta
       GLUT5 gecmedigi icin EKLENMEDI.

  -> farkli kaynak 7 -> 13; bayrak TEMIZLENDI. 8 kenar.
  Dedup uygulanir. Matris v107. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40500435", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:40500435", "mek:GLUT5", "TEMPORAL_CONTEXT"),
    ("PMID:41408829", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:37674366", "mek:GLUT5", "REVIEW_LINK"),
    ("PMID:34884473", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:33008107", "mek:GLUT5", "REVIEW_LINK"),
    ("PMID:28740135", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:40500435", "mek:mikroglia", "ANIMAL_MECHANISM"),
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
    with ((C / "VA170-kanonik-v95.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA171-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40500435", "MOUSE", "early-life high fructose impairs microglial phagocytosis; GLUT5/SLC2A5 deletion in neonatal microglia FULLY REVERSES the defect (causal)", "yes"])
        w.writerow(["41408829", "MOUSE", "brown adipose tissue fructose uptake is INDEPENDENT of ChREBP and GLUT5 -> contrary/partial finding", "yes (PARTIAL_MEASUREMENT)"])
        w.writerow(["37674366", "REVIEW", "GLUT5 structure, functions, diseases, potential applications", "yes"])
        w.writerow(["34884473", "MOUSE", "glucose regulates Slc2a5/GLUT5 expression in SIM-A9 and primary microglia", "yes"])
        w.writerow(["33008107", "REVIEW", "choroid plexus epitheliium fructose/urate transporters GLUT5, GLUT8, GLUT9", "yes"])
        w.writerow(["28740135", "YEAST", "whole-cell screening system for human GLUT5 inhibitors/activators", "yes"])
        for p in ["43030183", "42664326", "42658300"]:
            w.writerow([p, "VARIOUS", "verified but GLUT5/SLC2A5 absent from full abstract", "NO - not attached"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA171")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA171-kanonik-v96.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA170-matris-v106.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 4: GLUT5 7 -> 13 independent sources; "
                "causal microglial GLUT5 deletion reverses fructose-induced phagocytosis defect; "
                "contrary BAT result recorded as PARTIAL_MEASUREMENT — VA171")
    with (C / "VA171-matris-v107.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA171-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 4)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 9])
        w.writerow(["causal_record", "40500435 - GLUT5 deletion fully reverses microglial phagocytosis defect"])
        w.writerow(["contrary_result", "41408829 - BAT fructose uptake independent of GLUT5, recorded as PARTIAL_MEASUREMENT"])
        w.writerow(["not_attached", "43030183;42664326;42658300 - no GLUT5 in full abstract"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
