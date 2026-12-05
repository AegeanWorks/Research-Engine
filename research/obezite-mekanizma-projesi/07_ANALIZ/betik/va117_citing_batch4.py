"""VA117 — OPENALEX ATIF KATMANI, FINAL DOGRULAMA PARTISI.
  21 kalan PMID'li eserden 14'u EPMC core abstract ile dogrulandi.
  13'u mevcut dugumlere baglandi (18 kenar). 35406040 dogrulandi ama
  (insulin/neurodegeneration) haritada karsiligi olan mekanizma dugumu
  olmadigi icin ZORLA BAGLANMADI -- bu, dogrulamanin baglanti demek
  olmadiginin acik bir ornegidir.

  Matris v53. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "26184340": [("mek:istah_davranis", "NEAR_MISS_PROTOCOL")],
    "33923531": [("mek:fruktoz", "REVIEW_LINK")],
    "31846028": [("mek:fruktoz", "REVIEW_LINK"),
                 ("mek:istah_davranis", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "29501837": [("mek:fruktoz", "REVIEW_LINK")],
    "28608806": [("mek:fruktoz", "REVIEW_LINK")],
    "33437204": [("mek:fruktoz", "ANIMAL_MECHANISM")],
    "28389137": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "40360019": [("mek:istah_davranis", "ANIMAL_MECHANISM"),
                 ("mek:fruktoz", "ANIMAL_MECHANISM")],
    "41914164": [("mek:fruktoz", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "42446595": [("mek:fruktoz", "ANIMAL_MECHANISM")],
    "39025460": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:inflamasyon", "ANIMAL_MECHANISM")],
    "31927758": [("mek:fMRI_food_cue", "REVIEW_LINK")],
    "27001641": [("mek:fruktoz", "REVIEW_LINK")],
}
# Dogrulandi ama karsilik dugum yok -> baglanmadi
UNMAPPED = {"35406040": "insulin/neurodegeneration review — no matching mechanism node"}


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
    with ((C / "VA116-kanonik-v41.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA117-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pmid", "title", "year", "cites", "connected", "edges", "detail_or_reason"])
        for pmid, links in VERIFIED.items():
            x = by_pmid[pmid]
            w.writerow([pmid, x["title"], x["year"], x["cites"], 1, len(links),
                        ";".join(f"{t}:{et}" for t, et in links)])
        for pmid, reason in UNMAPPED.items():
            x = by_pmid[pmid]
            w.writerow([pmid, x["title"], x["year"], x["cites"], 0, 0, reason])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        src = "PMID:" + pmid
        for tgt, et in links:
            if (src, tgt, et) not in existing:
                canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA117")); added += 1
    with (C / "VA117-kanonik-v42.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA116-matris-v52.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; citing-layer batch 4 (final): 14 verified, 13 connected, "
                "1 verified but unmapped (not forced) — VA117")
    with (C / "VA117-matris-v53.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA117-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["candidates_remaining", 21])
        w.writerow(["epmc_core_verified", len(VERIFIED) + len(UNMAPPED)])
        w.writerow(["connected", len(VERIFIED)])
        w.writerow(["verified_but_unmapped", ";".join(UNMAPPED)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"batch 4: {len(VERIFIED)+len(UNMAPPED)} verified, {len(VERIFIED)} connected, "
          f"edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
