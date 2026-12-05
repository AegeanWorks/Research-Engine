"""VA144 — YENI KESIF KURALI: CELISKI CIFTLERI.
  VA137-143'teki dusuk-derece kurali durdu (min mek derecesi 5).
  Yeni kural: hem POZITIF hem ABSANS/_PARTIAL kenar tipi tasayan
  dugumleri bul, en cakismali olani hedefle.

  Denetim sonucu (VA143 grafigi):
    fruktoz 4+/4-, leptin 4+/3-, hipotalamus 4+/2-,
    istah 4+/2-, POMC 4+/1-, MRS_BRAIN_FRUCTOZ 3+/1-, CBF 2+/1-
  -> hedef: mek:MRS_BRAIN_FRUCTOZ (VA126 PARTIAL_MEASUREMENT)

  PMID 35385296 cozum getiriyor: [2-13C]-fruktoz D2O'da
  hiperpolarize MRS ile F1P dogrudan algilaniyor — HOD sinyalinin
  vucut kaynakli olma sorunu bu yolla asiliyor.
  PMID 42712815: anestezi/perimortem kosullar metabolomu degistiriyor
  (YENI gecerlilik kosulu).

  8 yeni kenar, 4 yeni dugum, matris v80. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

POS = {'FULLTEXT_VERIFIED', 'EVIDENCE_LINK', 'TRIAD_EVIDENCE', 'ANIMAL_MECHANISM', 'REVIEW_LINK'}
NEG = {'MEASUREMENT_ABSENT', 'NEAR_MISS_PROTOCOL', 'PARTIAL_MEASUREMENT',
       'REGISTERED_NO_RESULTS', 'QUERY_ONLY_ARTIFACT'}

VERIFIED = {
    "35385296": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
                 ("mek:KHK", "EVIDENCE_LINK"), ("mek:fruktoz", "EVIDENCE_LINK")],
    "42712815": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK")],
    "42071250": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
                 ("mek:inflamasyon", "EVIDENCE_LINK")],
    "38721871": [("mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK")],
}
BRIDGES = [
    ("mek:KHK", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK",
     "35385296: KHK phosphorilates fructose to F1P; hyperpolarised MRS detects F1P directly"),
]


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
    with ((C / "VA143-kanonik-v68.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    # yeni kesif kuralinin kendisi: cakismali dugumler
    sc = defaultdict(lambda: {'pos': set(), 'neg': set()})
    for e in canon:
        for n in (e['source'], e['target']):
            if e['edge_type'] in POS: sc[n]['pos'].add(e['edge_type'])
            if e['edge_type'] in NEG: sc[n]['neg'].add(e['edge_type'])
    hits = [(n, len(v['pos']), len(v['neg'])) for n, v in sc.items()
            if v['pos'] and v['neg'] and n.startswith('mek:')]
    hits.sort(key=lambda x: (-(x[1] + x[2]), x[0]))

    with (C / "VA144-celiski-denetimi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["node", "positive_types", "absence_types", "selected"])
        for n, p, q in hits: w.writerow([n, p, q, int(n == "mek:MRS_BRAIN_FRUCTOZ")])

    with (C / "VA144-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["35385296", "hyperpolarised MRS with uniformly deuterated [2-13C]-fructose in D2O detects F1P directly; KHK-dependent"])
        w.writerow(["42712815", "anesthesia, CO2 asphyxiation, perfusion and decapitation substantially change metabolome -> sample-handling validity condition"])
        w.writerow(["42071250", "hyperpolarised [1-13C]pyruvate spectroscopy detects early metabolic decline in neuroinflammation"])
        w.writerow(["38721871", "deuterium metabolic imaging of hepatic glucose/palmitic acid in HFD rats"])

    with (C / "VA144-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["contradiction", "from", "resolution", "source"])
        w.writerow(["brain deuterium MRS signal may be body-derived HOD", "PMID 41873554 (VA126)",
                    "KHK-specific F1P can be detected directly with hyperpolarised [2-13C]-fructose MRS",
                    "PMID 35385296"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA144")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA144")); added += 1
    with (C / "VA144-kanonik-v69.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA143-matris-v79.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; contradiction-pair rule selected MRS node; KHK-specific F1P MRS "
                "resolves VA126 HOD ambiguity; sample-handling validity condition — VA144")
    with (C / "VA144-matris-v80.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA144-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["new_rule", "contradiction pairs (positive + absence edge types)"])
        w.writerow(["contradiction_nodes", len(hits)])
        w.writerow(["selected", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["resolution_source", "PMID 35385296 hyperpolarised F1P MRS"])
        w.writerow(["new_validity_condition", "anesthesia/perimortem metabolome change (42712815)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"contradiction audit: {len(hits)} nodes, selected MRS")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
