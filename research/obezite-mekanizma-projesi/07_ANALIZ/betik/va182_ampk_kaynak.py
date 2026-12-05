"""VA182 — 7. KURAL 15. UYGULAMA: mek:AMPK (15 kenar, 6 kaynak).
  Duzeltme: VA181'de kuralin >=8 esiginde tukendigi iddia edilmisti,
  YANLIS. Kendi denetim ciktiisi AMPK'yi 6 kaynak/9 derece ile
  gosteriyordu. Kural calismaya devam ediyor.

  EPMC core abstract dogrulamasi, 4 YENI kaynak:
    41525196 SIÇAN, 21 HAFTA yuksek fruktoz, p-AMPK aktivasyonu,
             fruktoz kinaz baskilanmasi, karaciger/bobrek
    42943554 INSAN 16S (275 kontrol + 352 hasta), MASLD,
             TGR5-AMPK sinyali, Bifidobacterium depletion
    42336065 SIÇAN, 8 HAFTA kalori kisiti + tek yuzme, AMPK
             subhucresel lokalizasyon (sitezol/cekirdek/mitokondri)
    41775972 INSAN AC16 kardiyomiyosit, AMPK aktivasyonu ZAMAN
             ve derisime bagli, PFKFB2 fosforilasyonu

  -> farkli kaynak 6 -> 10; bayrak TEMIZLENDI. 5 kenar.
  NOT: 41525196 fruktoz+balik yagi mudahalesi; mekanizma kaniti,
       tedavi onerisi DEGIL (§A.4).
  Dedup uygulanir. Matris v118. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41525196", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:41525196", "mek:AMPK", "TEMPORAL_CONTEXT"),
    ("PMID:42943554", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42336065", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:41775972", "mek:AMPK", "EVIDENCE_LINK"),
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
    with ((C / "VA181-kanonik-v106.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA182-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41525196", "RAT", "21-week high-fructose diet: fish oil suppresses fructokinase, activates p-AMPK in liver and kidney", "yes - mechanism, not therapy advice"])
        w.writerow(["42943554", "HUMAN (627)", "integrated 16S analysis of MASLD (275 controls, 352 patients); TGR5-AMPK signalling link", "yes"])
        w.writerow(["42336065", "RAT", "8-week calorie restriction + single swim; AMPK phosphorylation across cytosolic, nuclear and mitochondrial fractions", "yes + TEMPORAL"])
        w.writerow(["41775972", "HUMAN AC16", "AMPK activation is time- and concentration-dependent; PFKFB2 phosphorylation follows", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA182")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA182-kanonik-v107.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA181-matris-v117.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 15: AMPK 6 -> 10 sources; correction - the rule was NOT "
                "exhausted at degree>=8 (audit still showed 6-source nodes) — VA182")
    with (C / "VA182-matris-v118.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA182-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 15)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["correction", "VA181 claimed rule 7 exhausted at degree>=8 - FALSE, own audit showed AMPK at 6 sources/degree 9"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 4])
        w.writerow(["human_data", "42943554 - MASLD cohort n=627; 41775972 - human AC16 cardiomyocytes"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
