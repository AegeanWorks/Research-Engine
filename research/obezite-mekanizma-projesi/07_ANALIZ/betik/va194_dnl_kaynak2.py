"""VA194 — 7. KURAL 27. UYGULAMA: mek:DNL (16 kenar, 11 kaynak).
  Denetim SIFIRDAN; DNL 11 kaynakli en dusuk grubun biri.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    41529695 INSAN MASLD, stabil izotop GECE/GUNDUZ DNL;
             gece DNL ve insulin direnci yukseliyor -> DOLULUK
             (VA162-163 zaman temasina donus)
    42012683 INSAN erken MASLD, 75g OGTT stabilize izotop,
             oral glukoz emilimi %34-52 daha yuksek
    42875375 DERLEME, ATP-sitrat liyaz (ACLY), asetil-CoA
             DNL ve histone asetilasyonunda ortak substrat

  -> farkli kaynak 11 -> 14; bayrak TEMIZLENDI. 4 kenar.
  NOT: 41529695 fruktoz vermiyor ama DNL'IN ZAMAN dinamigini
       insanda olcuyor — yontem/zaman kaniti.
  Dedup uygulanir. Matris v130. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41529695", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41529695", "mek:DNL", "TEMPORAL_CONTEXT"),
    ("PMID:42012683", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42875375", "mek:DNL", "REVIEW_LINK"),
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
    with ((C / "VA193-kanonik-v118.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:DNL")

    with (C / "VA194-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41529695", "HUMAN MASLD", "stable-isotope phenotyping by DAY and NIGHT: hepatic DNL and insulin resistance rise at night", "yes + TEMPORAL"])
        w.writerow(["42012683", "HUMAN early MASLD", "75g OGTT with stable isotopes: oral glucose appearance 34% higher at 1h, total absorption +52%", "yes"])
        w.writerow(["42875375", "REVIEW", "ATP-citrate lyase supplies acetyl-CoA shared by de novo lipogenesis and histone acetylation", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA194")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:DNL")
    genuinely_new = after - before

    with (C / "VA194-kanonik-v119.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA193-matris-v129.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 27: DNL 11 -> 14 sources; human stable-isotope diurnal "
                "DNL measurement and enhanced glucose absorption — VA194")
    with (C / "VA194-matris-v130.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA194-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 27)"])
        w.writerow(["target", "mek:DNL"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_records", "41529695 and 42012683 - stable-isotope DNL/glucose flux"])
        w.writerow(["temporal", "41529695 - DNL higher at night, measured by stable isotopes in humans"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"DNL sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
