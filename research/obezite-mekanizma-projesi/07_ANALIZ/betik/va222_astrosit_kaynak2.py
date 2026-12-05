"""VA222 — 7. KURAL 55. UYGULAMA: mek:astrosit (19 kenar, 16 kaynak).
  Denetim SIFIRDAN; astrosit 16 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit, 503 sonrasi) dogrulamasi:
    40710585 FARE, 12 hafta HFD + 4 hafta standart diyete
             gecis; vHPC astrosit glutamaterjik geri donusum
    41044791 FARE T2DM, elektroakupunktur astrosit polarizasyonu
             ve Wnt/beta-katenin, hipokampal enerji
    43037139 FARE, CeA astrosit DREADD, DIYET ve CINSIYET
             bing yeme davranisini duzenliyor

  -> farkli kaynak 16 -> 19; bayrak TEMIZLENDI. 5 kenar.
  NOT: 40710585 diyet degisimi -> TEMPORAL_CONTEXT; GERI
       DONUSUM oldugunu gosteriyor (karşı yonlu kanit).
  NOT: 43037139 DIYET+CINSIYET -> PARTIAL_MEASUREMENT.
  NOT: ilac/akupunktur mekanizmasi, §A.4 tedavi onerisi DEGIL.
  Dedup uygulanir. Matris v158. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40710585", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:40710585", "mek:astrosit", "TEMPORAL_CONTEXT"),
    ("PMID:41044791", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:43037139", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:43037139", "mek:astrosit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA221-kanonik-v146.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")

    with (C / "VA222-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40710585", "MOUSE", "12-week HFD then 4-week standard diet: reversible ventral-hippocampal astrocyte glutamatergic maladaptation and depressive behaviour", "yes + TEMPORAL"])
        w.writerow(["41044791", "RAT T2DM", "electroacupuncture modulates astrocyte polarization via Wnt/beta-catenin and hippocampal energy metabolism", "yes - mechanism not therapy advice"])
        w.writerow(["43037139", "MOUSE", "central amygdala astrocyte chemogenetics: diet and sex influence binge-like intake", "yes - ANIMAL + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA222")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before

    with (C / "VA222-kanonik-v147.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA221-matris-v157.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 55: astrocyte 16 -> 19 sources; reversible HFD vHPC "
                "maladaptation, Wnt/beta-catenin polarization and diet/sex CeA control — VA222")
    with (C / "VA222-matris-v158.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA222-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 55)"])
        w.writerow(["target", "mek:astrosit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["reversible", "40710585 - astrocyte maladaptation reverses after diet normalization"])
        w.writerow(["partial", "43037139 - amygdala astrocyte effect depends on diet and sex"])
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
