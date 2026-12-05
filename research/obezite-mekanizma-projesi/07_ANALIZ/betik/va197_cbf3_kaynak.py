"""VA197 — 7. KURAL 30. UYGULAMA: mek:CBF (18 kenar, 12 kaynak).
  Denetim SIFIRDAN; CBF 12 kaynakli en dusuk grubun biri.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    42554911 FARE, obezite BASLANGIC YASI ve SURESINE gore
             farkli serebral perfuzyon; erken yas+uzun sure
             kortikal perfuzyon ve hipokampal damar azligi
    42321267 FARE Apoe-/-, hiperlipidemi hipokampal iltihap
             ve damar kaybi, RIPK1 mekanizmasi
    41017546 SIÇAN TgF344-AD, YUKSEK KALORILI DIYET AD'de
             hipokampal CBF eksikliklerini DUZELTIYOR
             -> KARSI sonuc, PARTIAL_MEASUREMENT

  -> farkli kaynak 12 -> 15; bayrak TEMIZLENDI. 5 kenar.
  NOT: 41017546 'obezite risk faktor' anlatisina karsi —
       yuksek kalorili diyet bu AD modelinde KORUYUCU.
       §A.4 tedavi onerisi DEGIL, karsit mekanizma kaniti.
  NOT: 42554911 ZAMAN/sure boyutu -> TEMPORAL_CONTEXT.
  Dedup uygulanir. Matris v133. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42554911", "mek:CBF", "ANIMAL_MECHANISM"),
    ("PMID:42554911", "mek:CBF", "TEMPORAL_CONTEXT"),
    ("PMID:42321267", "mek:CBF", "ANIMAL_MECHANISM"),
    ("PMID:41017546", "mek:CBF", "ANIMAL_MECHANISM"),
    ("PMID:41017546", "mek:CBF", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA196-kanonik-v121.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA197-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42554911", "MOUSE", "age of obesity onset and duration differentially impact cortical perfusion and hippocampal vascular complexity", "yes + TEMPORAL"])
        w.writerow(["42321267", "MOUSE Apoe-/-", "hyperlipidaemia causes hippocampal inflammation and loss of vascularity via RIPK1", "yes"])
        w.writerow(["41017546", "RAT TgF344-AD", "high-caloric (HCHF) diet IMPROVES hippocampal CBF deficits in AD rats - contrary to obesity-as-risk framing", "yes - ANIMAL + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA197")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA197-kanonik-v122.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA196-matris-v132.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 30: CBF 12 -> 15 sources; age-of-onset timing and a "
                "contrary high-caloric-diet rescue recorded as PARTIAL — VA197")
    with (C / "VA197-matris-v133.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA197-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 30)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "42554911 - obesity onset age and duration change perfusion outcomes"])
        w.writerow(["contrary", "41017546 - high-caloric diet improves CBF in AD model, stored as PARTIAL"])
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
