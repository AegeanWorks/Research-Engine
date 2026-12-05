"""VA232 — 7. KURAL 65. UYGULAMA: mek:ürik_asit (22 kenar, 17 kaynak).
  Denetim SIFIRDAN; ürik asit en dusuk kaynakli dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    42243132 FARE FMT, fruktoz kaynakli hiperurisemi
             bagsak mikrobiyotasi N-Asetil-L-lösin ile
             P300-UR yolu uzerinden
    42983278 SIÇAN, 3 AY %10 fruktoz, ATP/pirofosfat
             dengesizligi, vasküler kalsifikasyon
    42995395 INSAN n=10217, serum ürik asit ve SUA/Kreatinin
             orani MetS gostergesi olarak karsilastirildi

  -> farkli kaynak 17 -> 20; bayrak TEMIZLENDI. 5 kenar.
  NOT: 42983278 3 AY -> TEMPORAL_CONTEXT.
  NOT: 42995395 olcum secimi (SUA vs SUA/Cr) sonucu
       etkiliyor -> PARTIAL_MEASUREMENT.
  NOT: graf'ta mikrobiyota dugumu yok; 42243132niz sadece
       ürik asit dugumune yazildi, bagsak mekanizmasi not.
  NOT: 42983278 damar; merkezi iddiaya dolayli.
  Dedup uygulanir. Matris v168. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42243132", "mek:ürik_asit", "ANIMAL_MECHANISM"),
    ("PMID:42983278", "mek:ürik_asit", "ANIMAL_MECHANISM"),
    ("PMID:42983278", "mek:ürik_asit", "TEMPORAL_CONTEXT"),
    ("PMID:42995395", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42995395", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA231-kanonik-v156.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA232-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42243132", "MOUSE FMT", "fructose-induced hyperuricemia transferred via gut microbiota N-acetyl-L-leucine / P300-UR pathway", "yes - gut mechanism noted, no microbiota node"])
        w.writerow(["42983278", "RAT 3 months", "10% fructose for 3 months disrupts ATP-pyrophosphate homeostasis and promotes vascular calcification", "yes + TEMPORAL"])
        w.writerow(["42995395", "HUMAN n=10217", "serum uric acid and uric-acid-to-creatinine ratio both indicate metabolic syndrome", "yes - EVIDENCE + PARTIAL (measure choice)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA232")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA232-kanonik-v157.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA231-matris-v167.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 65: uric acid 17 -> 20 sources; microbiota-transferred "
                "fructose hyperuricemia, 3-month ATP-pyrophosphate vascular effects and human SUA/SUACr comparison — VA232")
    with (C / "VA232-matris-v168.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA232-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 65)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "42983278 - 3-month 10% fructose exposure"])
        w.writerow(["partial", "42995395 - serum uric acid and SUA/creatinine ratio both track MetS; measure choice matters"])
        w.writerow(["scope_note", "no microbiota node exists in graph; 42243132 attaches to uric acid only with gut mechanism in metadata"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"uric acid sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
