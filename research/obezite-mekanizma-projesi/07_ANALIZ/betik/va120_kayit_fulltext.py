"""VA120 — KALAN 6 KAYIT YAYINININ TAM METIN DOGRULAMASI.
  EPMC fullTextXML sonuclari:
    25496265 PMC8032165  -> TAM METIN VAR
    28123933 PMC5220398  -> TAM METIN VAR
    27669460 PMC5096918  -> EPMC 500 (ozet duzeyinde kaldi)
    33812993 PMC8102921  -> TAM METIN VAR (O-GlcNAcylation)
    36413406 PMC9870088  -> TAM METIN VAR (HGFAC)
    34619074 PMC8665132  -> EPMC 500 (ozet duzeyinde kaldi)

  EN DEGERLI BAGLANTI: 33812993 tam metni ChREBP aktivitesinin
  'phosphorylation, acetylation, and O-GlcNAcylation' ile
  duzenlendigini soyliyor -> mek:heksosamin_yolu'na FULLTEXT_VERIFIED.
  Boylece VA112'de eklenen heksosamin dugumu, fruktoz duzleyicisi
  ChREBP'e dogrudan tam-metin kanitiyla baglaniyor.

  5 yeni FULLTEXT_VERIFIED kenar, matris v56. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# PMID, PMCID, tam metin? , ana bulgu, alintiq
FULLTEXT = [
    ("25496265", "PMC8032165", 1,
     "human 10-week sugar intervention; blood pressure and uric acid null",
     "There was no effect of sugar type on either blood pressure or uric acid (abstract + full text available)"),
    ("28123933", "PMC5220398", 1,
     "ChREBP-mediated FGF21 secretion in hepatic fructose metabolism; mouse + human conservation",
     "Hepatic ChREBP-beta and Fgf21 acutely increased after fructose gavage; circulating FGF21 increased"),
    ("27669460", "PMC5096918", 0,
     "ChREBP regulates fructose-induced glucose production; EPMC fullTextXML=500",
     "core abstract only: fructose increased hepatic hexose-phosphate, activated ChREBP"),
    ("33812993", "PMC8102921", 1,
     "ChREBP regulation by O-GlcNAcylation — direct bridge to hexosamine pathway",
     "carbohydrate metabolites and other metabolic signals may also regulate ChREBP activity via "
     "posttranslational modifications including phosphorylation, acetylation, and O-GlcNAcylation"),
    ("36413406", "PMC9870088", 1,
     "HGFAC is a ChREBP-regulated hepatokine improving glucose/lipid homeostasis",
     "HGFAC overexpression associated with markedly improved glucose tolerance, 30% reduction in incremental AUC"),
    ("34619074", "PMC8665132", 0,
     "fructose metabolism/metabolic disease review; EPMC fullTextXML=500",
     "core abstract only: fructose as physiological signal of dietary sugar consumption"),
]

UPGRADES = [
    ("PMID:25496265", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:28123933", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:33812993", "mek:heksosamin_yolu", "FULLTEXT_VERIFIED"),
    ("PMID:36413406", "mek:fruktoz", "FULLTEXT_VERIFIED"),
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
    with ((C / "VA119-kanonik-v44.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA120-fulltext-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "fulltext_ok", "finding", "quote"])
        for r in FULLTEXT: w.writerow(r)

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in UPGRADES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA120")); added += 1
    with (C / "VA120-kanonik-v45.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA119-matris-v55.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; remaining registry publications fulltext-checked: 4/6 available, "
                "ChREBP<->O-GlcNAcylation bridge to hexosamine node — VA120")
    with (C / "VA120-matris-v56.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA120-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["publications_checked", len(FULLTEXT)])
        w.writerow(["fulltext_available", sum(1 for r in FULLTEXT if r[2])])
        w.writerow(["abstract_only_epmc_500", sum(1 for r in FULLTEXT if not r[2])])
        w.writerow(["key_bridge", "PMID 33812993 ChREBP O-GlcNAcylation -> mek:heksosamin_yolu"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fulltext: {sum(1 for r in FULLTEXT if r[2])}/6 available, 2 EPMC-500 (abstract only)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
