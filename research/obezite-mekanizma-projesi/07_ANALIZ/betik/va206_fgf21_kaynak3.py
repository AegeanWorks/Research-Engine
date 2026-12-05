"""VA206 — 7. KURAL 39. UYGULAMA: mek:FGF21 (19 kenar, 13 kaynak).
  Denetim SIFIRDAN; FGF21 13 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    41638650 FARE, FGF21 -> PVH oksitosin noronlari geri
             beslemesi SEKER ISTAHINI BASKILIYOR; nadir sekerler
             FGF21'indukleyip obeziteyi azaltiyor (1 ay)
    42200816 INSAN 31 postmenopozal kadin, plazma FGF21 ve
             metabolik sendrom, 12 hafta cok modlu program
    42230515 DERLEME+meta-analiz n=2963, dolasimdaki FGF21
             koroner arter hastaliginda yuksek -> biyomarker

  -> farkli kaynak 13 -> 16; bayrak TEMIZLENDI. 4 kenar.
  NOT: 41638650 FGF21'in BEYIN devresi uzerinden iştah
       baskilamasi — VA177 hipotalamus-disi bulgusuyla
       birlikte okunmali: FGF21 farkli bolgelerde farkli.
  NOT: nadir seker mudahalesi mekanizma kaniti, tedavi onerisi DEGIL.
  Dedup uygulanir. Matris v142. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41638650", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41638650", "mek:istah_davranis", "ANIMAL_MECHANISM"),
    ("PMID:42200816", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42230515", "mek:FGF21", "REVIEW_LINK"),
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
    with ((C / "VA205-kanonik-v130.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA206-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41638650", "MOUSE", "FGF21-PVH oxytocin neuron feedback suppresses sugar appetite; rare sugars induce FGF21 and reduce obesity over 1 month", "yes - FGF21 and appetite nodes"])
        w.writerow(["42200816", "HUMAN (31)", "plasma FGF21 and metabolic syndrome in postmenopausal women, 12-week multimodal program", "yes"])
        w.writerow(["42230515", "META-ANALYSIS (2963)", "circulating FGF21 elevated in coronary artery disease - biomarker role", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA206")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA206-kanonik-v131.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA205-matris-v141.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 39: FGF21 13 -> 16 sources; hepatic FGF21-to-hypothalamic "
                "oxytocin circuit suppresses sugar appetite, human MetS cohort and CAD biomarker — VA206")
    with (C / "VA206-matris-v142.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA206-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 39)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["brain_circuit", "41638650 - FGF21 to PVH oxytocin neurons suppresses sugar appetite"])
        w.writerow(["human_record", "42200816 - postmenopausal women MetS cohort"])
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
