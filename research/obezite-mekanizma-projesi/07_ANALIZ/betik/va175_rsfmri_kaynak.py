"""VA175 — 7. KURAL 8. UYGULAMA: mek:RS_fMRI (10 kenar, 9 kaynak).
  EPMC core abstract dogrulamasi, 5 YENI kaynak:
    41906407 INSAN n=83 cocuk, rsfMRI, anne BMI <-> frontostriatal
             baglanti (birincil insan verisi)
    40893427 INSAN, rsfMRI, SCFA turnover ile mezolimbik baglanti
             ARASINDA ILISKI YOK -> OLUMUSUZ, PARTIAL_MEASUREMENT
    42104858 INSAN n=83, eszamanli PET/MRI, BF subregion FC + FDG
             glukoz metabolizmasi (PET dugumune de cagrildi)
    42787490 SIÇAN n=34, istirahat fMRI, interosepsiyon agi,
             TOK/AClik fazlarinda DINAMIK degisim, vagus bagimli
    42762879 DERLEME, insan nörogörüntüleme, resting-state + zaman
             dinamikleri (grafte ZATEN VAR, RS dugumune kenar YOK)

  -> farkli kaynak 9 -> 14; bayrak TEMIZLENDI. 7 kenar.
  Dedup uygulanir. Matris v111. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41906407", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:40893427", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42104858", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42104858", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42787490", "mek:RS_fMRI", "ANIMAL_MECHANISM"),
    ("PMID:42787490", "mek:RS_fMRI", "TEMPORAL_CONTEXT"),
    ("PMID:42762879", "mek:RS_fMRI", "REVIEW_LINK"),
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
    with ((C / "VA174-kanonik-v99.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA175-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41906407", "HUMAN (83)", "rs-fMRI: maternal pre-pregnancy BMI associated with child frontostriatal (NAcc-frontal) connectivity", "yes"])
        w.writerow(["40893427", "HUMAN", "rs-fMRI: intestinal SCFA turnover NOT associated with mesolimbic resting-state connectivity -> NULL", "yes (PARTIAL_MEASUREMENT)"])
        w.writerow(["42104858", "HUMAN (83)", "simultaneous PET/MRI: basal forebrain resting-state FC + FDG glucose metabolism in AD", "yes (also PET node)"])
        w.writerow(["42787490", "RAT (34)", "resting-state fMRI interoception network dynamically coupled to fed vs fasted state; vagus-dependent", "yes"])
        w.writerow(["42762879", "REVIEW", "human neuroimaging systematic review incl. resting-state fMRI and temporal dynamics", "yes - re-used source, new node edge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA175")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA175-kanonik-v100.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA174-matris-v110.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 8: resting-state fMRI 9 -> 14 sources; human primary "
                "rs-fMRI, human NULL result (SCFA), and rat fed/fasted network dynamics — VA175")
    with (C / "VA175-matris-v111.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA175-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 8)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 5])
        w.writerow(["human_primary", "41906407 and 42104858 - human rs-fMRI; 40893427 - human NULL result"])
        w.writerow(["contrary_result", "40893427 - no SCFA/mesolimbic connectivity association, PARTIAL_MEASUREMENT"])
        w.writerow(["temporal_dynamics", "42787490 - rat interoception network, fed vs fasted states"])
        w.writerow(["reused_source", "42762879 - already in graph via other nodes, new RS_fMRI edge"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS_fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
