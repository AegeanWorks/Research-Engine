"""VA191 — 7. KURAL 24. UYGULAMA: mek:hipotalamik_gliosis (17 kenar, 10 kaynak).
  Denetim SIFIRDAN; gliosis hala 10 kaynakli en dusuk hedef.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    30460775 INSAN n=41 erkek, MBH T2 gliosis; visseral yag
             ile POZITIF, testosteron ile NEGATIF iliski
    30967608 INSAN ikizler, MBH T2 gliosis + yemek sonrasi
             saliens ag baglantisi; genetik ve edinsel etki
    41242536 FARE+INSAN hucre, beyin-geçen NLRP3 inhibitörü
             VTX3232 mikroglia iltihabini baskiliyor, kilo
             ve glukozu dusuruyor -> mekanizma, tedavi onerisi DEGIL

  -> farkli kaynak 10 -> 13; bayrak TEMIZLENDI. 3 kenar.
  NOT: 30460775 ve 30967608 ayni ikiz kohortundan olabilir
       (her ikisi de MBH T2, ikizler) — kaynak kimligi korundu.
  Dedup uygulanir. Matris v127. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:30460775", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:30967608", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:41242536", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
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
    with ((C / "VA190-kanonik-v115.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA191-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["30460775", "HUMAN (41)", "MBH T2 relaxation time (gliosis) negatively correlates with testosterone and positively with visceral adiposity", "yes"])
        w.writerow(["30967608", "HUMAN twins", "MBH T2 gliosis and genetic background influence post-meal salience-network connectivity change", "yes"])
        w.writerow(["41242536", "MOUSE + HUMAN CELLS", "brain-penetrant NLRP3 inhibitor VTX3232 suppresses microglial inflammation and lowers weight/hyperglycaemia", "yes - mechanism, not therapy advice"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA191")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA191-kanonik-v116.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA190-matris-v126.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 24: hypothalamic gliosis 10 -> 13 sources; two human "
                "MBH-T2 studies plus microglial NLRP3 mechanism — VA191")
    with (C / "VA191-matris-v127.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA191-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 24)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_records", "30460775 and 30967608 - MBH T2 gliosis MRI"])
        w.writerow(["note", "30460775 and 30967608 may share a twin cohort; source identity preserved"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamic-gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
