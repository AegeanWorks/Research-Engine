"""VA121 — ATIF KATMANININ SONU + KAVRAM ENVANTERI.
  7 kalan PMID'li atif eseri EPMC core ile dogrulandi:
    4'u baglandi (3 iştah davranisi + 1 fNIRS)
    3'u dogrulanip karsilik dugum olmadigi icin baglanmadi
  54 PMID'siz eser dogrulanamadi -> katman kapsam siniri.

  AYRI BULGU: 478 kenarlik grafikte fruktoz mekanizmasinin merkezi
  olan ChREBP, FGF21 ve urik asit DUGUM YOK (VA120 tam metinlerinde
  hepsi geciyor). 3 yeni dugum bu tam metinlerden kuruldu.
  KHK/poliyol dugumu hala YOK - dogrudan tam metin bulunamadi.

  15 yeni kenar, 8 yeni dugum, matris v57. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

CONNECTED = {
    "31126118": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "30576726": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "29056518": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "40478896": [("mek:fNIRS", "EVIDENCE_LINK")],
    # VA120 tam metinlerinden kavram dugumleri
    "28123933": [("mek:ChREBP", "FULLTEXT_VERIFIED"), ("mek:FGF21", "FULLTEXT_VERIFIED")],
    "27669460": [("mek:ChREBP", "EVIDENCE_LINK")],
    "33812993": [("mek:ChREBP", "FULLTEXT_VERIFIED")],
    "36413406": [("mek:ChREBP", "FULLTEXT_VERIFIED")],
    "34619074": [("mek:ürik_asit", "EVIDENCE_LINK")],
    "25496265": [("mek:ürik_asit", "EVIDENCE_LINK")],
}
UNMAPPED = {
    "42221942": "US infant formulas — added sugars (sucrose/maltose), not fructose-specific",
    "38904956": "vitamin A5/X — RXR/dopamine, unrelated to the mapped chain",
    "28698018": "semiopoiesis — theory of life origins, unrelated",
}
BRIDGES = [
    ("mek:fNIRS", "mek:CBF", "EVIDENCE_LINK", "both cortical hemodynamic measures"),
    ("mek:ChREBP", "mek:fruktoz", "EVIDENCE_LINK", "ChREBP is the fructose-sensing transcription factor"),
    ("mek:FGF21", "mek:ChREBP", "EVIDENCE_LINK", "28123933: ChREBP-mediated FGF21 secretion"),
    ("mek:ürik_asit", "mek:fruktoz", "EVIDENCE_LINK", "fructose phosphorylation -> ATP depletion -> uric acid"),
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
    raw = __import__('json').loads((C / "VA111-openalex-citing-raw.json").read_text(encoding="utf-8"))
    by_pmid = {w["pmid"]: w for w in raw["works"] if w["pmid"]}
    with ((C / "VA120-kanonik-v45.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA121-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "title", "connected", "edges_or_reason"])
        for pmid, links in CONNECTED.items():
            x = by_pmid.get(pmid, {})
            w.writerow([pmid, x.get("title", ""), 1, ";".join(f"{t}:{et}" for t, et in links)])
        for pmid, reason in UNMAPPED.items():
            x = by_pmid.get(pmid, {})
            w.writerow([pmid, x.get("title", ""), 0, reason])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in CONNECTED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA121")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA121")); added += 1
    with (C / "VA121-kanonik-v46.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA121-kavram-bosluklari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["concept", "status", "note"])
        w.writerow(["ChREBP", "NODE_ADDED", "VA120 full texts 28123933/33812993/36413406"])
        w.writerow(["FGF21", "NODE_ADDED", "28123933 full text: ChREBP-mediated FGF21 secretion"])
        w.writerow(["ürik asit", "NODE_ADDED", "25496265/34619074 verified abstracts"])
        w.writerow(["fNIRS", "NODE_ADDED", "40478896 verified abstract"])
        w.writerow(["KHK / poliyol", "STILL_MISSING", "no direct verified full-text quote located"])
        w.writerow(["SREBP/ACC/DNL/G6PC", "STILL_MISSING", "mentioned in VA120 abstracts but no dedicated nodes"])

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
    with ((C / "VA120-matris-v56.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; OpenAlex citing layer exhausted (7 final PMIDs, 3 unmapped, "
                "54 no-PMID); new ChREBP/FGF21/uric-acid nodes from verified full texts; "
                "KHK/polyol still node-less — VA121")
    with (C / "VA121-matris-v57.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA121-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["final_citing_pmids", 7])
        w.writerow(["connected", 4]); w.writerow(["verified_unmapped", len(UNMAPPED)])
        w.writerow(["no_pmid_works", 54])
        w.writerow(["new_concept_nodes", "mek:ChREBP;mek:FGF21;mek:ürik_asit;mek:fNIRS"])
        w.writerow(["still_missing", "KHK/poliyol, SREBP, ACC, DNL, G6PC"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"final batch: 7 verified, 4 connected, 3 unmapped; 54 no-PMID")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
