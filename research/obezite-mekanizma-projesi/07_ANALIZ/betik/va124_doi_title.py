"""VA124 — PMID'SIZ 54 ATIF ESERI IÇIN DOI/BASLIK DOGRULAMA.
  EPMC DOI aramasi: 45 DOI'den yalnizca 1'i cozuldu:
    10.32388/r2nfg9 -> PPR (preprint), 'The KHK-Polyol Axis...'
  Crossref 3 ornek DOI icin KIMLIK dogruladi (baslik+yil+tip),
  ama icerik dogrulamasi yapilamadi (EPMC'de PMID/PMCID yok).

  Preprint acikca CLAIM/HYPOTHESIS ve falsifiye edilebilir; bu yuzden
  PREPRINT_MECHANISM kenariyla, kanit gibi degil baglandi.

  5 yeni kenar, 1 yeni dugum, matris v60. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

DOI = "10.32388/r2nfg9"
NODE = "DOI:" + DOI
EDGES = [
    (NODE, "mek:KHK", "PREPRINT_MECHANISM"),
    (NODE, "mek:poliyol_yolu", "PREPRINT_MECHANISM"),
    (NODE, "mek:ürik_asit", "PREPRINT_MECHANISM"),
    (NODE, "mek:hipotalamus", "PREPRINT_MECHANISM"),
    (NODE, "iplik:A_purinergik_ATP_adenozin", "PREPRINT_MECHANISM"),
]
CROSSREF_CHECK = [
    ("10.1016/j.cobeha.2016.03.002", "Brain, hormone and appetite responses to glucose versus fructose", "journal-article", 2016),
    ("10.5772/intechopen.88366", "Carbohydrates and the Brain: Roles and Impact", "book-chapter", 2019),
    ("10.37349/edd.2022.00005", "Fructose, a trigger of metabolic diseases?—a narrative review", "journal-article", 2022),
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
    raw = json.loads((C / "VA111-openalex-citing-raw.json").read_text(encoding="utf-8"))
    npm = [w for w in raw["works"] if not w["pmid"]]
    with_doi = [w for w in npm if w["doi"]]

    with ((C / "VA123-kanonik-v48.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA124-doi-tarama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["doi", "title", "year", "cites", "epmc_resolved", "crossref_identity_ok"])
        crossref = {x[0] for x in CROSSREF_CHECK}
        for x in sorted(with_doi, key=lambda z: -z["cites"]):
            w.writerow([x["doi"], x["title"], x["year"], x["cites"],
                        int(x["doi"] == DOI), int(x["doi"] in crossref)])
        for w0 in npm:
            if not w0["doi"]:
                w.writerow(["", w0["title"], w0["year"], w0["cites"], 0, 0])

    with (C / "VA124-crossref-kimlik.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["doi", "crossref_title", "type", "year", "note"])
        for doi, title, typ, year in CROSSREF_CHECK:
            w.writerow([doi, title, typ, year, "metadata confirmed; CONTENT not verifiable in EPMC"])

    with (C / "VA124-preprint-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["doi", "title", "claim", "falsifier", "edge_type"])
        w.writerow([DOI, "The KHK–Polyol Axis as a Convergent Energetic Bottleneck in Chronic Disease Persistence",
                    "KHK phosphorylation as energetic sink: ATP/Pi depletion, AMP-deaminase purine loss to uric acid, hypothalamic downshift",
                    "would be falsified if metabolic syndrome/hypothalamic energetic failure persists in KHK-deficient essential fructosuria",
                    "PREPRINT_MECHANISM"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA124")); added += 1
    with (C / "VA124-kanonik-v49.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA123-matris-v59.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; 54 PMID-less citing works: 1 DOI resolved (falsifiable KHK-polyol "
                "preprint), 3 Crossref identity-only; 50 not content-verifiable — VA124")
    with (C / "VA124-matris-v60.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA124-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["pmid_less_works", len(npm)])
        w.writerow(["with_doi", len(with_doi)])
        w.writerow(["epmc_doi_resolved", 1])
        w.writerow(["crossref_identity_checked", len(CROSSREF_CHECK)])
        w.writerow(["content_unverifiable", len(npm) - 1])
        w.writerow(["preprint_added", DOI])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PMID-less: {len(npm)} ({len(with_doi)} DOIs); EPMC resolved 1; Crossref identity 3")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
