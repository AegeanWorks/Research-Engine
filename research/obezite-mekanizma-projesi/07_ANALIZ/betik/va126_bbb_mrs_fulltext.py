"""VA126 — VA125 CNS KAYITLARININ TAM METIN YUKSELTMESE + YENI BBB/MRS KATMANI.
  Tam metin dogrulanan 3 kayit:
    42519336: 'GLUT5 (SLC2A5) stands out as a selective and conserved microglial marker'
    41843684: 'Microglia are the only cells ... that express GLUT5; GLUT5-null mice resistant to GBM'
    42429375: 'Hippocampal neurons exhibited strong sodium-sensitive, phlorizin-responsive fructose uptake'

  YENI ARAYUZ BULGUSU (PMID 41873554):
    - [6,6-2H2]glukoz BBB'yi gecer, [6,6-2H2]fruktoz GECMEZ
    - fruktozun vucut metabolizmasi HOD uretip MRS sinyali veriyor;
      baslangic hizi glukozdan SUBSTANSIYEL YUKSEK
  -> MRS_BRAIN_FRUCTOZ dugumune PARTIAL_MEASUREMENT kenari
     (sinyal yerel fruktoz metabolizmasina atfedilemez)
  -> yeni mek:BBB dugumu

  10 yeni kenar, 1 yeni dugum, matris v62. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FULLTEXT_UPGRADES = [
    ("PMID:42519336", "mek:mikroglia", "FULLTEXT_VERIFIED"),
    ("PMID:42519336", "mek:GLUT5", "FULLTEXT_VERIFIED"),
    ("PMID:41843684", "mek:mikroglia", "FULLTEXT_VERIFIED"),
    ("PMID:41843684", "mek:GLUT5", "FULLTEXT_VERIFIED"),
    ("PMID:42429375", "mek:mikroglia", "FULLTEXT_VERIFIED"),
    ("PMID:42429375", "mek:hipokampus", "FULLTEXT_VERIFIED"),
]
NEW = [
    ("PMID:41873554", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41873554", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42793217", "mek:GLUT5", "REVIEW_LINK"),
    ("mek:BBB", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA125-kanonik-v50.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA126-fulltext-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "quote"])
        w.writerow(["42519336", "PMC13381259",
                    "GLUT5 (SLC2A5) stands out as a selective and conserved microglial marker across homeostatic and disrupted CNS states"])
        w.writerow(["41843684", "PMC13012084",
                    "Microglia are the only cells in both the CNS and GBM microenvironment that express GLUT5; mice lacking GLUT5 show increased resistance to GBM"])
        w.writerow(["42429375", "PMC13360499",
                    "Hippocampal neurons exhibited strong sodium-sensitive, phlorizin-responsive fructose uptake, selective induction of Sglt1"])

    with (C / "VA126-mrs-uyari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding", "implication"])
        w.writerow(["41873554",
                    "[6,6-2H2]glucose crosses BBB; [6,6-2H2]fructose does not; body metabolism of fructose produces brain HOD with initial rate substantially greater than glucose",
                    "brain deuterium MRS signal after fructose cannot be attributed to local brain fructose metabolism -> PARTIAL_MEASUREMENT"])
        w.writerow(["42793217", "SLC2/SLC5 transporter review: GLUT1/2/3/4, SGLT1/2, less-characterized GLUT family", "REVIEW_LINK to GLUT5"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in FULLTEXT_UPGRADES + NEW:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA126")); added += 1
    with (C / "VA126-kanonik-v51.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA125-matris-v61.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; BBB constraint: fructose does not cross BBB; brain MRS deuterium "
                "signal after fructose may reflect BODY metabolism (41873554) — VA126")
    with (C / "VA126-matris-v62.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA126-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["fulltext_upgraded_records", 3])
        w.writerow(["new_interface_records", "41873554;42793217"])
        w.writerow(["new_node", "mek:BBB"])
        w.writerow(["mrs_caveat", "PARTIAL_MEASUREMENT — signal may be body-derived"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fulltext upgrades + interface layer: edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("MRS caveat: fructose does not cross BBB; deuterium signal may be body-derived")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
