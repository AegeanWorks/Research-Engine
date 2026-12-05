"""VA160 — 4. KESIF KURALI: DOGRULANMAMIS ILISKI CIFTLERI.
  Kural: aralarinda SADECE HYPOTHESIS_LINK veya PREPRINT_MECHANISM
  kenari bulunan dugum ciftleri. 16 cift bulundu; en merkezi:
    PMID:31540873 <-> mek:fruktoz       (HYPOTHESIS_LINK)
    PMID:31540873 <-> mek:istah_davranis(HYPOTHESIS_LINK)
  PMID 31540873 EPMC core abstract ile dogrulandi: yillik ABD
  seker tuketimi verisiyle kurulan MODEL, obezite artisinin
  GECIKMELI etkisini (1970-80 cocukluk sekeri -> 1990 sonrasi
  yetiskin obezitesi) 3 ayri veri ozelliginide uretiyor.
  -> HYPOTHESIS_LINK korundu, EVIDENCE_LINK + TEMPORAL_CONTEXT eklendi.
  -> cift artik 'sadece hipotez' degil; kuralin bayragi TEMIZLENDI.

  4 yeni kenar, 0 yeni dugum, matris v96. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEW_EDGES = [
    ("PMID:31540873", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:31540873", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:31540873", "mek:fruktoz", "TEMPORAL_CONTEXT"),
    ("mek:fruktoz", "mek:istah_davranis", "TEMPORAL_CONTEXT"),
]
HYP = {'HYPOTHESIS_LINK', 'PREPRINT_MECHANISM'}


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


def count_pairs(rows):
    types = defaultdict(set)
    for e in rows:
        types[frozenset((e['source'], e['target']))].add(e['edge_type'])
    return sum(1 for ts in types.values() if ts <= HYP)


def main():
    with ((C / "VA159-kanonik-v84.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    pairs_before = count_pairs(canon)

    with (C / "VA160-kayit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["31540873",
                    "quantitative model from annual U.S. sugar consumption data; reproduces delayed obesity rise, age-gradient and child trends; sugar effects materialise years later"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in NEW_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA160")); added += 1
    pairs_after = count_pairs(canon)

    with (C / "VA160-kanonik-v85.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA159-matris-v95.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 4 (unvalidated pairs): 31540873 quantitative model adds "
                "population-level delayed sugar->obesity evidence — VA160")
    with (C / "VA160-matris-v96.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA160-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "unvalidated relational pairs (application 1)"])
        w.writerow(["target_pair", "PMID:31540873 <-> mek:fruktoz"])
        w.writerow(["verified_source", "PMID 31540873 (EPMC core abstract)"])
        w.writerow(["unvalidated_pairs_before", pairs_before])
        w.writerow(["unvalidated_pairs_after", pairs_after])
        w.writerow(["predicate_clearable", int(pairs_after < pairs_before)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"unvalidated pairs {pairs_before} -> {pairs_after}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
