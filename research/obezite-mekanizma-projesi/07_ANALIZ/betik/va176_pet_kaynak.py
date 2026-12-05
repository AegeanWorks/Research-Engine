"""VA176 — 7. KURAL 9. UYGULAMA: mek:PET_beyin_metabolizma (12 kenar, 10 kaynak).
  Bu, derecesi>=10 olan son konsantre goruntuleme dugumu.
  EPMC core abstract dogrulamasi, 5 YENI kaynak — hepsi insan PET:
    41908279 INSAN n=822 ADNI, FDG-PET kortisol x cinsiyet;
             CINSIYET ETKILESIMI ANLAMSIZ (p=0.157) -> kismi kayit
    41927952 INSAN, total-vucut FDG PET/CT, T2DM'de beyin
             glukoz alimi %15.3 DUSUK (p<0.001)
    42816435 INSAN, dinamik FDG-PET + resting-state fMRI
             fonksiyonel-metabolik bagimsal baglanti
    43019186 INSAN n=223, FDG PET, preklinik AD'de PARADOKSAL
             glukoz fosforilasyonu artisi -> zamansal yoriinge
    41882925 DERLEME, organ-ozgu insulin direnci (beyin dahil)

  -> farkli kaynak 10 -> 15; bayrak TEMIZLENDI. 6 kenar.
  NOT: 41908279'un cinsiyet etkilesimi anlamsiz; olumlu bulguyu
       abartmamak icin PARTIAL_MEASUREMENT eklendi.
  Dedup uygulanir. Matris v112. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41908279", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41908279", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:41927952", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42816435", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42816435", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:43019186", "mek:PET_beyin_metabolizma", "TEMPORAL_CONTEXT"),
    ("PMID:41882925", "mek:PET_beyin_metabolizma", "REVIEW_LINK"),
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
    with ((C / "VA175-kanonik-v100.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA176-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41908279", "HUMAN (822)", "ADNI FDG-PET: cortisol and cerebral glucose metabolism; sex-specific patterns but formal cortisol*sex interaction NOT significant (p=0.157)", "yes - PARTIAL for null interaction"])
        w.writerow(["41927952", "HUMAN", "total-body FDG PET/CT: T2DM patients show 15.3% lower brain glucose uptake (p<0.001)", "yes"])
        w.writerow(["42816435", "HUMAN", "dynamic FDG-PET + resting-state fMRI: functional-metabolic coupling across networks", "yes (PET and RS nodes)"])
        w.writerow(["43019186", "HUMAN (223)", "FDG PET kinetic modelling: paradoxical increase in glucose phosphorylation in preclinical AD; spatiotemporal trajectory", "yes - TEMPORAL_CONTEXT"])
        w.writerow(["41882925", "REVIEW", "organ-specific insulin resistance including brain via FDG PET", "yes"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA176")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA176-kanonik-v101.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA175-matris-v111.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 9 (final degree>=10 target): brain PET 10 -> 15 sources; "
                "five human PET records incl. null sex interaction and preclinical paradoxical phosphorylation — VA176")
    with (C / "VA176-matris-v112.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA176-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 9 - final degree>=10 target)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 5])
        w.writerow(["human_records", "41908279;41927952;42816435;43019186 - all human PET"])
        w.writerow(["null_interaction", "41908279 - cortisol*sex interaction p=0.157, stored as PARTIAL_MEASUREMENT"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"brain PET sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
