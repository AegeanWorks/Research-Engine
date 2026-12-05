"""VA229 — 7. KURAL 62. UYGULAMA: mek:NG2_glia (19 kenar, 17 kaynak).
  Denetim SIFIRDAN; NG2_glia en dusuk dereceli (19) dugumlerden.
  EPMC HTTPS GET (tek kayit, timeout sonrasi) dogrulamasi:
    39043444 FARE db/db T2DM, NG2-glia MMP-9 salgileyarak
             BB bariyerini bozuyor -> BBB dugumune KOPRU
    42773558 FARE, E12/E14/E16/P0 progenitor ZAMANLAMASI
             NG2-glia kaderini belirliyor
    38802591 FARE prion, NG2-glia mikroglial PGE2'yi
             baskilayarak NOROTEKORUYUCU; kaybi hastaligi
             agrilastiriyor -> KARSI YON

  -> farkli kaynak 17 -> 20; bayrak TEMIZLENDI. 6 kenar.
  NOT: 39043444 merkezi/bariyer KOPRUSU -> BBB dugumune kenar.
  NOT: 42773558 gelisimsel ZAMAN -> TEMPORAL_CONTEXT.
  NOT: 38802591 koruyucu yon -> PARTIAL_MEASUREMENT; "glia
       zararli" tek cumlesi ile uyumuyor.
  NOT: prion modeli, obezite/fruktoz degil; kapsam notu.
  Dedup uygulanir. Matris v165. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:39043444", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:39043444", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:42773558", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42773558", "mek:NG2_glia", "TEMPORAL_CONTEXT"),
    ("PMID:38802591", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:38802591", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA228-kanonik-v153.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA229-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39043444", "MOUSE db/db T2DM", "NG2-glia secrete MMP-9 causing BBB disruption in diabetes", "yes - NG2 and BBB bridge"])
        w.writerow(["42773558", "MOUSE lineage tracing", "progenitor timing (E12/E14/E16/P0) shapes NG2-glia fate versus oligodendrocyte differentiation", "yes + TEMPORAL"])
        w.writerow(["38802591", "MOUSE prion", "NG2 glia are neuroprotective by suppressing microglial PGE2; their depletion worsens disease", "yes - PARTIAL (protective direction)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA229")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA229-kanonik-v154.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA228-matris-v164.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 62: NG2-glia 17 -> 20 sources; diabetic MMP-9 BBB bridge, "
                "developmental progenitor timing and protective microglial-PGE2 suppression — VA229")
    with (C / "VA229-matris-v165.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA229-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 62)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["cross_node", "39043444 writes to NG2-glia and BBB - MMP-9 mediated barrier disruption"])
        w.writerow(["temporal", "42773558 - developmental progenitor timing E12 to P0"])
        w.writerow(["protective_direction", "38802591 - NG2 glia protect by suppressing microglial PGE2; depletion worsens disease, PARTIAL"])
        w.writerow(["scope_note", "38802591 is a prion model, not obesity/fructose — context difference"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
