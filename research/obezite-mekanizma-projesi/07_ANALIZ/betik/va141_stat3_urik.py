"""VA141 — 4. DUSUK-DERECE TURU: STAT3(4), urik_asit(4).
  42564187: JAK2/STAT3 leptin sinyali; aldehit gida katki maddeleri
            leptin-induklu STAT3 transkripsiyonunu azaltiyor (hucre)
  42942356: INSAN, 147 kisi: serum urik asit + leptin/adiponektin
            orani HOMA-IR ile iliskili
  42883940: POMC noronlarinda a7nAChR knock-out, leptin-induklu
            anoreksijenik yanit bozuluyor (fare)
  43019150: 12 hafta yuksek fruktoz dieti (sican)
  42515672: iştah peptidleri review (leptin, ghrelin, GLP-1)

  12 yeni kenar, 5 yeni dugum, matris v77. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42564187": [("mek:STAT3", "EVIDENCE_LINK"), ("mek:leptin", "EVIDENCE_LINK")],
    "42883940": [("mek:POMC-AgRP", "ANIMAL_MECHANISM"), ("mek:leptin", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "42942356": [("mek:ürik_asit", "EVIDENCE_LINK"), ("mek:leptin", "EVIDENCE_LINK"),
                 ("mek:inflamasyon", "EVIDENCE_LINK")],
    "43019150": [("mek:fruktoz", "ANIMAL_MECHANISM")],
    "42515672": [("mek:leptin", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:STAT3", "mek:leptin", "EVIDENCE_LINK",
     "42564187: leptin-induced STAT3 transcriptional activity is the measured readout"),
    ("mek:ürik_asit", "mek:leptin", "EVIDENCE_LINK",
     "42942356: uric acid and leptin/adiponectin ratio jointly associated with HOMA-IR in humans"),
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
    with ((C / "VA140-kanonik-v65.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA141-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42564187", "CELL", "aldehyde food additives reduce leptin-induced STAT3 transcriptional activity (JAK2/STAT3)"])
        w.writerow(["42883940", "MOUSE", "POMC-neuron alpha7nAChR deletion impairs leptin-induced anorexigenic response"])
        w.writerow(["42942356", "HUMAN (147)", "serum uric acid, leptin/adiponectin ratio and TNF-alpha associated with HOMA-IR"])
        w.writerow(["43019150", "RAT", "12-week high-fructose diet: cardiometabolic parameters"])
        w.writerow(["42515672", "REVIEW", "appetite peptides: ghrelin, GLP-1, PYY, leptin, insulin"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA141")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA141")); added += 1
    with (C / "VA141-kanonik-v66.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA141-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target", "edge_type", "evidence"])
        for r in BRIDGES: w.writerow(r)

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
    with ((C / "VA140-matris-v76.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; STAT3 leptin-signalling readout and human uric-acid/leptin "
                "association added; POMC leptin response mouse model — VA141")
    with (C / "VA141-matris-v77.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA141-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["targets", "mek:STAT3(4);mek:ürik_asit(4)"])
        w.writerow(["stat3_degree_after", len(adj.get("mek:STAT3", set()))])
        w.writerow(["urik_degree_after", len(adj.get("mek:ürik_asit", set()))])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_records", "42942356 (n=147)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"STAT3 -> {len(adj.get('mek:STAT3',set()))}, uric acid -> {len(adj.get('mek:ürik_asit',set()))}")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
