"""VA192 — 7. KURAL 25. UYGULAMA: mek:fNIRS (13 kenar, 11 kaynak).
  Denetim SIFIRDAN; fNIRS 11 kaynakli en dusuk grubun biri.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    42428241 INSAN GLUT1 eksikligi, fNIRS gorev-bagimli
             kortikal oksijenasyon azaligi — glukoz tasima
             ile fNIRS arasinda dogrudan mekanizma
    41498449 INSAN n=47 BED, rtfNIRS nörofeedback RCT,
             onceden prefrontal oksijenasyon yaniti sonucu öngörüyor
    43027547 INSAN n=60, tuzluluk fNIRS; test edilen
             tuz artiricilarin CSTIRMA etkisi YOK
             -> OLUMUSUZ, PARTIAL_MEASUREMENT

  -> farkli kaynak 11 -> 14; bayrak TEMIZLENDI. 4 kenar.
  NOT: 41498449 tedavi calismasi — mekanizma/biyomarker kaniti,
       §A.4 uyarinca tedavi onerisi DEGIL.
  NOT: 43027547 olumsuz sonuc, PARTIAL_MEASUREMENT.
  Dedup uygulanir. Matris v128. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42428241", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:41498449", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43027547", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:43027547", "mek:fNIRS", "EVIDENCE_LINK"),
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
    with ((C / "VA191-kanonik-v116.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA192-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42428241", "HUMAN G1D", "GLUT1 deficiency: fNIRS shows reduced task-dependent cortical oxygenation, linking glucose transport to measured haemodynamics", "yes"])
        w.writerow(["41498449", "HUMAN (47)", "preregistered RCT in binge-eating disorder: baseline prefrontal fNIRS oxygenation as neurofeedback outcome predictor", "yes - biomarker, not therapy advice"])
        w.writerow(["43027547", "HUMAN (60)", "fNIRS saltiness study: tested saltiness enhancers and package cues showed NO significant effect on ratings", "yes - PARTIAL (null)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA192")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA192-kanonik-v117.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA191-matris-v127.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 25: fNIRS 11 -> 14 sources; GLUT1-deficiency haemodynamics "
                "and a null saltiness-fNIRS result stored as PARTIAL — VA192")
    with (C / "VA192-matris-v128.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA192-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 25)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_records", "all three - 42428241, 41498449, 43027547"])
        w.writerow(["null_result", "43027547 - no significant saltiness-enhancer or package-cue effect"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
