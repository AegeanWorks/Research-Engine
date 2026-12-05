"""VA228 — 7. KURAL 61. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (19 kenar, 17 kaynak).
  Denetim SIFIRDAN; MRS_BRAIN_FRUCTOZ en dusuk dereceli (19) dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    30670942 FARE, 6 AY 10/45/60% yag; hipokampus, korteks ve
             hipotalamus 1H-MRS; obezite, leptin, glukoz, insulin
    42216701 INSAN n=30, 3T DMI normatif beyin glukoz atlası,
             YAS ve CINSIYET'e gore degisim
    33445747 13C-MRS, hipotalamus vs hipokampus bolgesel
             glukoz metabolizmasi farki, GABAerjik/astrocytic

  -> farkli kaynak 17 -> 20; bayrak TEMIZLENDI. 5 kenar.
  NOT: 30670942 doz+sure boyutu -> TEMPORAL_CONTEXT.
  NOT: 42216701 yas/cinsiyet normlari -> PARTIAL_MEASUREMENT
       (ölçüm taban çizgisi degisken).
  NOT: 33445747 bolge farki -> beyin bolgesi boyutu.
  NOT: hepsi GLUKOZ/aglik MRS, fruktoz dogrudan ölçülmedi;
       kapsam notu kaydedildi.
  Dedup uygulanir. Matris v164. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:30670942", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:30670942", "mek:MRS_BRAIN_FRUCTOZ", "TEMPORAL_CONTEXT"),
    ("PMID:42216701", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42216701", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:33445747", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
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
    with ((C / "VA227-kanonik-v152.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA228-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["30670942", "MOUSE", "6-month 10/45/60% fat diet; 1H-MRS of hippocampus, cortex, hypothalamus; obesity, leptin, glucose, insulin", "yes + TEMPORAL"])
        w.writerow(["42216701", "HUMAN n=30", "3T deuterium metabolic imaging normative brain-glucose atlas varying by age and sex", "yes - EVIDENCE + PARTIAL"])
        w.writerow(["33445747", "in vivo 13C-MRS", "hypothalamus vs hippocampus show distinct regional glucose metabolism and GABAergic/astrocytic dependence", "yes - brain-region dimension"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA228")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA228-kanonik-v153.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA227-matris-v163.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 61: MRS brain-fructose node 17 -> 20 sources; 6-month HFD dose MRS, human DMI atlas with age/sex norms and region-specific 13C MRS — VA228")
    with (C / "VA228-matris-v164.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA228-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 61)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "30670942 - 6-month HFD dose series 10/45/60% fat"])
        w.writerow(["partial", "42216701 - DMI atlas baseline varies by age and sex"])
        w.writerow(["brain_region", "33445747 - hypothalamus and hippocampus differ in glucose metabolism"])
        w.writerow(["scope_note", "all three measure glucose or general MRS metabolites, not fructose directly"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
