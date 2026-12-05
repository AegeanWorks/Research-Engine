"""VA127 — KALAN 5 CNS KAYDININ TAM METIN DOGRULAMASI.
  4/5 tam metin erisilebilir:
    40089786 PMC11910010  -> mikroglia/astr/hipokampus; 'peripheral fructose MAY reach CNS'
    42658300 PMC13522079  -> primer sıçan astrositleri fruktoz tuketiyor
    42589311 PMC13465542  -> fullTextXML bos (ozet duzeyinde kaldi)
    40297675 PMC12037248  -> fruktoz + iştah + hipokampus
    43043510 PMC13777772  -> endojen fruktoz + hipokampus + AD

  GERCILIM: 40089786 'peripheral fructose may indeed reach the CNS'
  diyor; VA126'daki 41873554 'fruktoz BBB'yi gecmez' diyordu.
  Ikisi de dogrulanmis kaynak; CELISKI HYPOTHESIS_LINK ile kaydedildi,
  halledilmis gibi davranilmadi.

  8 yeni kenar, 0 yeni dugum, matris v63. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("PMID:40089786", "mek:mikroglia", "FULLTEXT_VERIFIED"),
    ("PMID:40089786", "mek:hipokampus", "FULLTEXT_VERIFIED"),
    ("PMID:42658300", "mek:astrosit", "FULLTEXT_VERIFIED"),
    ("PMID:40297675", "mek:istah_davranis", "FULLTEXT_VERIFIED"),
    ("PMID:40297675", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:43043510", "mek:hipokampus", "FULLTEXT_VERIFIED"),
    ("PMID:43043510", "mek:endojen_fruktoz_yolu", "FULLTEXT_VERIFIED"),
    ("PMID:40089786", "mek:BBB", "HYPOTHESIS_LINK"),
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
    with ((C / "VA126-kanonik-v51.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA127-fulltext-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "fulltext_ok", "quote"])
        w.writerow(["40089786", "PMC11910010", 1,
                    "short-term fructose feeding -> hippocampal inflammation (LPS, TNF-alpha); peripheral fructose may indeed reach the CNS"])
        w.writerow(["42658300", "PMC13522079", 1,
                    "cultured primary rat astrocytes consumed fructose time- and concentration-dependently; KM 2.8 +/- 0.9 mM"])
        w.writerow(["42589311", "PMC13465542", 0, "fullTextXML empty — core abstract only"])
        w.writerow(["40297675", "PMC12037248", 1,
                    "fructose impacts brain with focus on hippocampus; satiety signaling and increased food intake"])
        w.writerow(["43043510", "PMC13777772", 1,
                    "endogenous fructose survival pathway; disrupts brain energy metabolism, beta-amyloid in hippocampus"])

    with (C / "VA127-celiski.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["claim_a", "source_a", "claim_b", "source_b", "resolution"])
        w.writerow(["peripheral fructose may reach CNS", "PMID 40089786 full text",
                    "fructose does not cross BBB", "PMID 41873554 (VA126)",
                    "UNRESOLVED — recorded as HYPOTHESIS_LINK on mek:BBB, not silently reconciled"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA127")); added += 1
    with (C / "VA127-kanonik-v52.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA126-matris-v62.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; remaining CNS records fulltext-verified; UNRESOLVED tension on "
                "peripheral fructose reaching CNS vs BBB exclusion — VA127")
    with (C / "VA127-matris-v63.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA127-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["records_checked", 5])
        w.writerow(["fulltext_available", 4])
        w.writerow(["abstract_only", "42589311"])
        w.writerow(["unresolved_conflict", "peripheral fructose CNS access (40089786) vs BBB exclusion (41873554)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fulltext 4/5; edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("UNRESOLVED: peripheral fructose CNS access vs BBB exclusion")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
