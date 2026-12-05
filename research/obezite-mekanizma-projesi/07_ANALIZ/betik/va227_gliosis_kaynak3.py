"""VA227 — 7. KURAL 60. UYGULAMA: mek:hipotalamik_gliosis (24 kenar, 16 kaynak).
  Denetim SIFIRDAN; hipotalamik gliosis 16 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    33741533 SIÇAN RYGB, kilo KAYBI BAGIMSIZ hipotalamik
             iltihap/ER stresi iyilesmesi, leptin sinyali,
             mikroglia reaktivitesi
    31695063 SIÇAN ARC RNA-seq, RYGB glial belirteçleri
             (Gfap/Aif1/Timp1) GERI CEVIRIYOR — AMA kilo
             eslesmis sham ayni imzayi gosteriyor
    37559092 SIÇAN 3xTg-AD, hipotalamik iltihapta
             CINSIYET farklari

  -> farkli kaynak 16 -> 19; bayrak TEMIZLENDI. 5 kenar.
  NOT: ÇELISKI — 33741533 "kilo kaybi bagimsiz" diyor,
       31695063 ise kilo-eslesmis sham'in ayni geri dönüşümü
       gosterdigini bildiriyor. PARTIAL_MEASUREMENT: geri
       dönüşüm gercek ama nedeni (ameliyat vs kilo) belirsiz.
  NOT: 37559092 CINSIYET -> PARTIAL_MEASUREMENT.
  NOT: cerrahi/model mekanizmasi, §A.4 tedavi onerisi DEGIL.
  Dedup uygulanir. Matris v163. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:33741533", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:31695063", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:31695063", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:37559092", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:37559092", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA226-kanonik-v151.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA227-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["33741533", "RAT RYGB", "weight-loss-independent improvement in hypothalamic inflammation/ER stress; leptin signalling and microglia reactivity", "yes - reversibility"])
        w.writerow(["31695063", "RAT ARC RNA-seq", "RYGB reverses glial markers Gfap/Aif1/Timp1, but weight-matched sham shows the same signature", "yes - PARTIAL (cause ambiguous)"])
        w.writerow(["37559092", "MOUSE 3xTg-AD", "sex differences in metabolic phenotype and hypothalamic inflammation", "yes - PARTIAL (sex)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA227")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA227-kanonik-v152.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA226-matris-v162.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 60: hypothalamic gliosis 16 -> 19 sources; reversibility "
                "after bariatric surgery with conflicting cause (weight loss vs surgery) plus sex differences — VA227")
    with (C / "VA227-matris-v163.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA227-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 60)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["contradiction", "33741533 claims weight-loss-independent reversal; 31695063 finds weight-matched sham shows the same signature - cause ambiguous, PARTIAL"])
        w.writerow(["partial", "37559092 - hypothalamic inflammation differs by sex"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
