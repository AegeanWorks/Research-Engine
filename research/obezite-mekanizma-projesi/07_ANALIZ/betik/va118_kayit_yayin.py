"""VA118 — KAYIT -> YAYIN IZLEME (VA115'in 6 NCT protokolu).
  ClinicalTrials.gov referencesModule'unden 8 yayin izlendi, tamami
  EPMC core abstract ile dogrulandi.

  EN ONEMLI BULGU: NCT01808846 (Neural Functioning of Feeding Centers
  in Obese Youth) iki DERIVED yayin bagliyor:
    27207544 -> glukoz VE fruktoz ile brain perfusion, hipotalamik CBF
    25139883 -> leptin + food-image fMRI reward/istemek
  Kayit kaydi ayrica primary=glukoz CBF, SECONDARY=fruktoz CBF,
  ozetinde 'relative low leptin levels' ve 'food seeking behaviors'.
  Yani VA110'un 4 bileseni BIR KAYIT PROTOKOLUNDE ilk kez bir arada.
  DURUST KAYIT: leptin listed outcome degil, stratifikasyon/derivasyon
  yayin konusu; sonuclar CTG'ye post edilmemis, dergilerde yayinlanmis.
  Bu bir ADAY, temiz 4/4 kaniti degil. Onceki '4/4=0' anlatisi
  BU TURDE DUZELTILIYOR (VA105'teki turle ayni tus).

  14 yeni kenar, 8 yeni dugum, matris v54. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# NCT -> (PMID, reference type) — ClinicalTrials.gov referencesModule
LINKS = [
    ("NCT01797042", "25496265", "DERIVED"),
    ("NCT01808846", "27207544", "DERIVED"),
    ("NCT01808846", "25139883", "DERIVED"),
    ("NCT06671756", "28123933", "BACKGROUND"),
    ("NCT06671756", "27669460", "BACKGROUND"),
    ("NCT06671756", "33812993", "BACKGROUND"),
    ("NCT06671756", "36413406", "BACKGROUND"),
    ("NCT06671756", "34619074", "BACKGROUND"),
]

VERIFIED = {
    "25496265": [("mek:fruktoz", "EVIDENCE_LINK")],
    "27207544": [("mek:fruktoz", "EVIDENCE_LINK"), ("mek:CBF", "EVIDENCE_LINK"),
                 ("mek:hipotalamus", "EVIDENCE_LINK"), ("mek:istah_davranis", "EVIDENCE_LINK")],
    "25139883": [("mek:fMRI_food_cue", "EVIDENCE_LINK"), ("mek:leptin", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "28123933": [("mek:fruktoz", "ANIMAL_MECHANISM")],
    "27669460": [("mek:fruktoz", "ANIMAL_MECHANISM")],
    "33812993": [("mek:fruktoz", "REVIEW_LINK"), ("mek:heksosamin_yolu", "REVIEW_LINK")],
    "36413406": [("mek:fruktoz", "ANIMAL_MECHANISM")],
    "34619074": [("mek:fruktoz", "REVIEW_LINK")],
}

CANDIDATE = [
    dict(criterion="1. fruktoz maruziyeti", met=1,
         evidence="NCT01808846 SECONDARY outcome: 'measure of cerebral blood flow response to fructose ingestion'; 27207544 confirmed glucose+fructose"),
    dict(criterion="2. CNS olcumu", met=1,
         evidence="PRIMARY outcome: cerebral blood flow response to glucose ingestion; fMRI perfusion, hypothalamic region"),
    dict(criterion="3. leptin", met=1,
         evidence="Registry brief: 'relative low leptin levels'; DERIVED 25139883 is a leptin-centered fMRI analysis"),
    dict(criterion="4. istah/davranis", met=1,
         evidence="Registry brief: 'food seeking behaviors'; 25139883 food-image reward/craving"),
]
CAVEAT = ("Leptin is a rationale/stratification variable and the subject of a derived publication, "
          "not a listed outcome measure; results were published in journals, not posted to CTG. "
          "Therefore a registry-level 4/4 CANDIDATE, not a clean single-session proof.")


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
    with ((C / "VA117-kanonik-v42.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA118-kayit-yayin.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["nct", "pmid", "reference_type", "epmc_core_verified", "edges"])
        for nct, pmid, typ in LINKS:
            w.writerow([nct, pmid, typ, 1, len(VERIFIED[pmid])])

    with (C / "VA118-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "edges", "detail"])
        for pmid, links in VERIFIED.items():
            w.writerow([pmid, len(links), ";".join(f"{t}:{et}" for t, et in links)])

    with (C / "VA118-protokol-adayi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["criterion", "met", "evidence"])
        for r in CANDIDATE: w.writerow([r["criterion"], r["met"], r["evidence"]])
        w.writerow(["CAVEAT", "", CAVEAT])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        src = "PMID:" + pmid
        for tgt, et in links:
            if (src, tgt, et) not in existing:
                canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA118")); added += 1
    with (C / "VA118-kanonik-v43.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA117-matris-v53.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; FIRST registry-level 4-component candidate NCT01808846 "
                "(fructose CBF secondary + fMRI + leptin + food-seeking; caveat: leptin not a "
                "listed outcome, results in journals) — VA118")
    with (C / "VA118-matris-v54.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA118-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["nct_protocols_traced", 6])
        w.writerow(["linked_publications", len(LINKS)])
        w.writerow(["epmc_core_verified", len(VERIFIED)])
        w.writerow(["derived_publications", sum(1 for x in LINKS if x[2] == "DERIVED")])
        w.writerow(["four_component_registry_candidates", 1])
        w.writerow(["candidate_nct", "NCT01808846"])
        w.writerow(["candidate_caveat", CAVEAT])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"registry->publication: {len(LINKS)} links, {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("FIRST 4-component registry candidate: NCT01808846 (caveat applies)")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
