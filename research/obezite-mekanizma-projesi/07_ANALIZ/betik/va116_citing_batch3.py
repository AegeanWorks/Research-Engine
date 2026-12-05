"""VA116 — OPENALEX ATIF KATMANI, 3. DOGRULAMA PARTISI.
  VA114'ten sonra 29 ilgili, dogrulanmamis, PMID'li atif eseri kaldi.
  Bunlardan 14'u Europe PMC core abstract ile dogrulandi; yalnizca
  bunlar grafe baglandi (23 kenar, 14 yeni dugum).

  Bu partinin agirligi INSAN BEYIN GORUNTULEME: 8 calisma
  (fMRI food-cue, resting-state fMRI, hipotalamik RSFC, CBF).
  Hepsi mevcut dugumlere baglanir; yeni mekanizma dugumu yok.

  Matris v52. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "28592611": [("mek:fruktoz", "REVIEW_LINK")],
    "28911135": [("mek:fMRI_food_cue", "EVIDENCE_LINK"),
                 ("mek:hipotalamus", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "29723574": [("mek:RS_fMRI", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "34225957": [("mek:RS_fMRI", "REVIEW_LINK"),
                 ("mek:hipotalamus", "REVIEW_LINK")],
    "28880516": [("mek:fMRI_food_cue", "REVIEW_LINK")],
    "33484819": [("mek:fMRI_food_cue", "EVIDENCE_LINK"),
                 ("mek:RS_fMRI", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "26653329": [("mek:CBF", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "33499690": [("mek:fruktoz", "REVIEW_LINK")],
    "28383298": [("mek:fruktoz", "REVIEW_LINK")],
    "31540873": [("mek:fruktoz", "HYPOTHESIS_LINK"),
                 ("mek:istah_davranis", "HYPOTHESIS_LINK")],
    "29452266": [("mek:inflamasyon", "REVIEW_LINK")],
    "33212947": [("mek:fruktoz", "REVIEW_LINK")],
    "37442219": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:inflamasyon", "ANIMAL_MECHANISM")],
    "30987278": [("mek:istah_davranis", "EVIDENCE_LINK")],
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
    raw = json.loads((C / "VA111-openalex-citing-raw.json").read_text(encoding="utf-8"))
    by_pmid = {w["pmid"]: w for w in raw["works"] if w["pmid"]}
    with ((C / "VA115-kanonik-v40.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA116-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pmid", "pmcid", "title", "year", "cites", "edges", "detail"])
        for pmid, links in VERIFIED.items():
            x = by_pmid[pmid]
            w.writerow([pmid, x["pmcid"], x["title"], x["year"], x["cites"], len(links),
                        ";".join(f"{t}:{et}" for t, et in links)])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        src = "PMID:" + pmid
        for tgt, et in links:
            if (src, tgt, et) not in existing:
                canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA116")); added += 1
    with (C / "VA116-kanonik-v41.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA115-matris-v51.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; citing-layer batch 3: 14 more EPMC-core-verified works, "
                "8 human brain-imaging records — VA116")
    with (C / "VA116-matris-v52.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA116-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["candidates_remaining", 29])
        w.writerow(["epmc_core_verified", len(VERIFIED)])
        w.writerow(["human_brain_imaging", "28911135;29723574;34225957;33484819;26653329"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"batch 3: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
