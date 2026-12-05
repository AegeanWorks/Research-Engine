"""VA177 — 7. KURAL 10. UYGULAMA: ESIK >= 10 -> >= 8'E INDIMLENDI.
  Hedef: mek:FGF21 (8 kenar, SADECE 4 farkli kaynak).
  EPMC core abstract dogrulamasi, 5 YENI kaynak:
    41238906 INSAN+FARE, G3P -> ChREBP -> FGF21 transkripsiyonu; FGF21 beyinde
             TATLI/alcohol alimini sinirliyor; karaciger-beyin iletimi
    42669966 INSAN n=75, GDM'de perinatal FGF21; T1->T2 artan,
             T3'te yuksek kalan; postpartum insulin direnci ile iliski
    41920739 FARE, farmakolojik FGF21 obeziteyi NTS/AP KLB noronlari
             ve PBN projeksiyonu ile tersine ceviriyor; HYPOTALAMUS
             GEREKLI DEGIL -> hipotalamus-merkezli anlatiya KARSI
    41920734 FARE, NTS-KLB noronlari FGF21 etkisi icin gerekli;
             SCN/PVN/VMH (hipotalamus) GEREKLI DEGIL -> KARSI
    42957849 DERLEME, FGF21/GDF15 stres mediatorleri, obezite/T2D

  -> farkli kaynak 4 -> 9; bayrak TEMIZLENDI. 7 kenar.
  KARSI SONUC: iki ayri calisma FGF21'nin hipotalamus uzerinden
  calismadigini gosteriyor -> PARTIAL_MEASUREMENT ile kaydedildi.
  Dedup uygulanir. Matris v113. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41238906", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42669966", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42669966", "mek:FGF21", "TEMPORAL_CONTEXT"),
    ("PMID:41920739", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41920739", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:41920734", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42957849", "mek:FGF21", "REVIEW_LINK"),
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
    with ((C / "VA176-kanonik-v101.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA177-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41238906", "HUMAN+MOUSE", "glycerol-3-phosphate activates ChREBP to transcribe FGF21; FGF21 acts in brain to restrain sweet/alcohol intake; liver-brain signalling", "yes"])
        w.writerow(["42669966", "HUMAN (75)", "perinatal serum FGF21 rises T1->T2, stays elevated postpartum; association with postpartum insulin resistance", "yes + TEMPORAL"])
        w.writerow(["41920739", "MOUSE", "pharmacological FGF21 reverses obesity via NTS/AP KLB neurons projecting to parabrachial nucleus; NOT hypothalamus", "yes - ANIMAL + PARTIAL (contrary)"])
        w.writerow(["41920734", "MOUSE", "NTS-KLB neurons mediate FGF21 effects; SCN, PVN, VMH (hypothalamic nuclei) NOT required", "yes - PARTIAL (contrary)"])
        w.writerow(["42957849", "REVIEW", "FGF21 and GDF15 as stress mediators in metabolic disease and aging", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA177")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA177-kanonik-v102.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA176-matris-v112.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 threshold lowered to degree>=8: FGF21 4 -> 9 sources; "
                "two studies show hindbrain (not hypothalamic) FGF21 action — recorded as contrary — VA177")
    with (C / "VA177-matris-v113.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA177-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 10 - threshold lowered to degree>=8)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 5])
        w.writerow(["contrary_evidence", "41920739;41920734 - FGF21 acts via hindbrain NTS/AP, hypothalamic nuclei NOT required"])
        w.writerow(["human_records", "41238906 (human+mouse); 42669966 (human, n=75)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
