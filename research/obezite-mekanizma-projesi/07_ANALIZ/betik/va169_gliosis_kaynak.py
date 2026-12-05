"""VA169 — 7. KURAL 2. UYGULAMA: mek:hipotalamik_gliosis (11 kenar, 6 kaynak).
  EPMC core abstract dogrulamasi, 4 YENI kaynak:
    42443271 INSAN n=159 cocuk 4-7 yas, RSI; BMI z-skoru ile SOL
             HYPOTALAMUS'ta degismis difuzyon (KEŞIFSEL bulgu)
    41065953 DERLEME, hipotalamik mikroinflamasyonun UC FAZLI
             zamansal cercevesi, mikroglia/astrosit/tanycit
    40001261 FARE, HFD 3/7/14/28 GUN + 14 HAFTA, cinsiyete bagli
             hipotalamik glial/inflamatuar marker, arkuat nukleus morfoloji
    40603647 DERLEME, hipotalamik noron-glial etkilesim (glia merkezli)

  -> farkli kaynak 6 -> 10; bayrak TEMIZLENDI.
  DURUST NOT: 42443271 kesifsel, kucuk ve yalnizca sol hipotalamus;
              abartilmadi. 41065953/40001261 zaman kenari tasiyor.
  Dedup uygulanir. Matris v105. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42443271", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:41065953", "mek:hipotalamik_gliosis", "REVIEW_LINK"),
    ("PMID:41065953", "mek:hipotalamik_gliosis", "TEMPORAL_CONTEXT"),
    ("PMID:40001261", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:40001261", "mek:hipotalamik_gliosis", "TEMPORAL_CONTEXT"),
    ("PMID:40603647", "mek:hipotalamik_gliosis", "REVIEW_LINK"),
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
    with ((C / "VA168-kanonik-v93.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA169-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42443271", "HUMAN (159)", "children aged 4-7: BMI z-score associated with altered diffusion in LEFT hypothalamus on RSI; exploratory, localized only"])
        w.writerow(["41065953", "REVIEW", "three-phase temporal framework of hypothalamic microinflammation; microglia, astrocytes, tanycytes, neurons"])
        w.writerow(["40001261", "MOUSE", "HFD 3/7/14/28 days and 14 weeks; sex-dependent hypothalamic glial/inflammatory markers and arcuate nucleus morphology"])
        w.writerow(["40603647", "REVIEW", "hypothalamic neuron-glia crosstalk in metabolic disease; glia-centric update"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA169")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA169-kanonik-v94.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA168-matris-v104.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 2: hypothalamic gliosis 6 -> 10 independent sources; "
                "first human pediatric microstructural record (exploratory, left hypothalamus only) — VA169")
    with (C / "VA169-matris-v105.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA169-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 2)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 4])
        w.writerow(["human_primary_record", "42443271 - exploratory, left hypothalamus only, not generalized"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic-gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
