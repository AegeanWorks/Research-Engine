"""VA119 — TAM METIN DOGRULAMA: 27207544 ve 25139883.
  Europe PMC fullTextXML okundu.

  PMID 27207544 (PMC5384636) — TEK OTURUMDA 4 BILESEN:
   1 fruktoz: glucose+fructose icecekleri; plazma fruktoz GC-MS/MS
   2 CNS: 3T baseline perfusion (CBF) scan; hipotalamus, ventral striatum
   3 leptin: -20 ve 0 dk serum leptin RIA; fasting leptin CBF ANCOVA'da
   4 istah: hunger ratings + acyl-ghrelin + 'homeostatic appetite
            regions (hypothalamus)'
  -> VA105 BILESEN-VARLIGI tanimina gore 4/4. ANCAK VA110'un
     >=12h leptin penceresi kosulu KARSILANMADI (sadece fasting bazal).
     Yani iki tanim arasindaki fark acikca korundu.

  PMID 25139883 (PMC4207200) — AYRI KOHORT/OTURUM:
    food-image fMRI + leptin VAR; fruktoz YOK, perfuzyon YOK.
    VA118'deki "iki yayin birlikte 4 bileşen" yorumu BU TURLDE
    DUZELTILIYOR: ayni NCT'ye bagli ama farkli alt-orneklem.

  7 yeni kenar, matris v55. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# PMID, PMCID, bilesen, durum, tam metin alintisi
EVIDENCE = [
    ("27207544", "PMC5384636", "fruktoz", "CONFIRMED",
     "glucose and fructose drinks; plasma fructose by gas chromatography-tandem mass spectrometry"),
    ("27207544", "PMC5384636", "CNS/CBF", "CONFIRMED",
     "A baseline perfusion (CBF) scan was performed in a 3-Tesla Trio scanner; hypothalamic and ventral striatal CBF"),
    ("27207544", "PMC5384636", "leptin", "CONFIRMED",
     "two baseline (-20 and 0 min) serum samples obtained for insulin, glucose, leptin, and adiponectin; leptin by RIA"),
    ("27207544", "PMC5384636", "istah/davranis", "CONFIRMED",
     "homeostatic appetite regions of the brain (hypothalamus); hunger ratings and acyl-ghrelin in CBF analyses"),
    ("27207544", "PMC5384636", "leptin >=12h", "NOT_MET",
     "only fasting baseline (-20 and 0 min) leptin; no postprandial or 12h leptin time course"),
    ("25139883", "PMC4207200", "leptin + food-image fMRI", "CONFIRMED",
     "leptin-centered analysis; fMRI during HCF/LCF/nonfood visual stimuli 2h after isocaloric meal"),
    ("25139883", "PMC4207200", "fruktoz", "ABSENT_IN_PAPER",
     "full text contains no fructose administration; separate cohort of 25 obese + 15 lean adolescents"),
    ("25139883", "PMC4207200", "CBF/perfusion", "ABSENT_IN_PAPER",
     "fMRI reward/emotion responses, not cerebral blood flow perfusion"),
]

EDGES = [
    ("PMID:27207544", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:27207544", "mek:CBF", "FULLTEXT_VERIFIED"),
    ("PMID:27207544", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:27207544", "mek:istah_davranis", "FULLTEXT_VERIFIED"),
    ("PMID:27207544", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:27207544", "iddia:2091", "FULLTEXT_VERIFIED"),
    ("PMID:25139883", "iddia:2091", "NEAR_MISS_PROTOCOL"),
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
    with ((C / "VA118-kanonik-v43.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA119-fulltext-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "component", "verdict", "fulltext_quote"])
        for r in EVIDENCE: w.writerow(r)

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA119")); added += 1
    with (C / "VA119-kanonik-v44.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA118-matris-v54.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; FULLTEXT single-session 4/4 presence PMID 27207544 "
                "(fructose+CBF/hypothalamus+leptin RIA+hunger/ghrelin), but strict >=12h "
                "leptin window NOT met; 25139883 is a separate cohort — VA119")
    with (C / "VA119-matris-v55.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA119-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["fulltext_verified_pmids", "27207544;25139883"])
        w.writerow(["single_session_4of4_presence", 1])
        w.writerow(["single_session_pmid", "27207544"])
        w.writerow(["strict_12h_leptin_window_met", 0])
        w.writerow(["separate_cohort_correction", "25139883 has no fructose and no perfusion"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("fulltext: 27207544 = single-session 4/4 PRESENCE (strict 12h window NOT met)")
    print("fulltext: 25139883 = separate cohort, no fructose/perfusion (VA118 correction)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
