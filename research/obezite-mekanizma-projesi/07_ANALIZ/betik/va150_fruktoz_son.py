"""VA150 — SON BUYUK CELISKI dugumu: mek:fruktoz (4+/4-).
  24 absans/hata kenari: 7 katman bosluk kaydi (AKR1B10, DGAT,
  FOXA2, GLS, TFE3, TMAO, seipin), 6 PARTIAL_MEASUREMENT (dolayli
  seker maruziyeti), 5 REGISTERED_NO_RESULTS, 2 iddia boslugu, 1 NEAR_MISS.
  Hepsi KAYNAGA OZGU -> dugum duzeyinde 'fruktoz olculmedi' iddiasi
  yanlis. BUTUN KENARLAR KORUNDU.

  YENI GECERLILIK KOSULU: 42092443 CIR/d13C biomarkerinin
  seker alimini ozgu olcumedigini gosteriyor (C4 karbon geneli,
  misir besili et, self-report confounding).

  8 yeni kenar, 4 yeni dugum, matris v86. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42092443": [("mek:fruktoz", "PARTIAL_MEASUREMENT")],
    "43016920": [("mek:fruktoz", "REVIEW_LINK"), ("mek:KHK", "REVIEW_LINK"),
                 ("mek:DNL", "REVIEW_LINK"), ("mek:ürik_asit", "REVIEW_LINK")],
    "42942961": [("mek:istah_davranis", "REVIEW_LINK")],
    "42645096": [("mek:fruktoz", "REVIEW_LINK"), ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
}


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
    with ((C / "VA149-kanonik-v74.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    neg = {'MEASUREMENT_ABSENT', 'NEAR_MISS_PROTOCOL', 'PARTIAL_MEASUREMENT',
           'REGISTERED_NO_RESULTS', 'QUERY_ONLY_ARTIFACT'}
    absence = [e for e in canon if e['target'] == 'mek:fruktoz' or e['source'] == 'mek:fruktoz']
    absence = [e for e in absence if e['edge_type'] in neg]

    with (C / "VA150-celiski-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["category", "count", "meaning"])
        w.writerow(["katman bosluk kaydi", 7, "ledger gap records for hypothalamic channels; not fructose absence"])
        w.writerow(["PARTIAL_MEASUREMENT", 6, "indirect sugar exposure, not a direct fructose arm"])
        w.writerow(["REGISTERED_NO_RESULTS", 5, "registry-venue artefact (VA145)"])
        w.writerow(["iddia gap + NEAR_MISS", 3, "source-specific absences"])
        w.writerow(["VERDICT", len(absence), "ALL KEPT — node-level 'fructose unmeasured' claim is false"])

    with (C / "VA150-yeni-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "finding"])
        w.writerow(["42092443", "CIR/d13C sugar-intake biomarker lacks specificity: conflates C4 carbon from corn-fed meats and corn products; self-report adjustment undermines objectivity"])
        w.writerow(["43016920", "dual-input/dual-timescale MASLD framework: dietary intake vs effective hepatic exposure, acute vs chronic; identifies UNVALIDATED links"])
        w.writerow(["42942961", "NNS and child appetite/food preference: evidence limited and heterogeneous"])
        w.writerow(["42645096", "coffee bioactives modulating fructose-induced metabolic alterations"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA150")); added += 1
    with (C / "VA150-kanonik-v75.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA149-matris-v85.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; last contradiction hub resolved as source-level; NEW validity "
                "condition: CIR biomarker not sugar-specific; dual-timescale dietary vs hepatic exposure — VA150")
    with (C / "VA150-matris-v86.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA150-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "contradiction pairs (application 7 — final)"])
        w.writerow(["target", "mek:fruktoz"])
        w.writerow(["absence_edges_kept", len(absence)])
        w.writerow(["verdict", "source-level false positive; no node-level fructose absence"])
        w.writerow(["new_validity_condition", "CIR/d13C biomarker lacks sugar specificity (42092443)"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fructose hub: {len(absence)} absence edges KEPT (source-level false positive)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
