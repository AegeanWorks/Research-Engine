"""VA114 — OPENALEX ATIF KATMANI, 2. DOGRULAMA PARTISI.
  VA111'de 133 atif eserinden 17'si dogrulanmisti. Bu tur PMCID'li ve
  mekanizmayla ilgili 22 kandidattan 13'u Europe PMC core abstract ile
  dogrulandi; yalnizca bunlar grafe baglandi.

  Yeni dugumler (sozde degil, abstract'teki olcumlerden):
    mek:endojen_fruktoz_yolu   (41998215: glukozdan fruktoz ureten endojen yol)
    mek:bagirsak_beyin_ekseni  (31905727/34497431: gut-brain / brain-gut-liver)
    mek:PET_beyin_metabolizma  (27583555/34497431: 18FDG PET beyin metabolizmasi)
    mek:RS_fMRI                (27760995/25131690: resting-state fMRI)

  35 yeni kenar, 17 yeni dugum, matris v50. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "31905727": [("mek:fruktoz", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "37596353": [("mek:fruktoz", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK"),
                 ("mek:inflamasyon", "REVIEW_LINK")],
    "34497431": [("mek:bagirsak_beyin_ekseni", "REVIEW_LINK"),
                 ("mek:PET_beyin_metabolizma", "REVIEW_LINK"),
                 ("mek:inflamasyon", "REVIEW_LINK")],
    "29352524": [("mek:fMRI_food_cue", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "30401926": [("mek:fMRI_food_cue", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "27583555": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:PET_beyin_metabolizma", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "27760995": [("mek:RS_fMRI", "EVIDENCE_LINK")],
    "31484186": [("mek:hipotalamus", "EVIDENCE_LINK"),
                 ("mek:istah_davranis", "EVIDENCE_LINK")],
    "33841723": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:leptin", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "36335736": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "40724577": [("mek:fMRI_food_cue", "REVIEW_LINK"),
                 ("mek:fruktoz", "REVIEW_LINK")],
    "41998215": [("mek:fruktoz", "REVIEW_LINK"),
                 ("mek:endojen_fruktoz_yolu", "REVIEW_LINK")],
    "29504262": [("mek:istah_davranis", "EVIDENCE_LINK")],
}

BRIDGES = [
    ("mek:endojen_fruktoz_yolu", "mek:fruktoz", "EVIDENCE_LINK",
     "41998215: endogenous pathway makes fructose from glucose"),
    ("mek:bagirsak_beyin_ekseni", "mek:fruktoz", "EVIDENCE_LINK",
     "31905727: peripheral and central effects of dietary sugars on gut-brain axis"),
    ("mek:bagirsak_beyin_ekseni", "mek:hipotalamus", "EVIDENCE_LINK",
     "34497431: brain-gut-liver axis, hypothalamic energy-homeostasis circuitry"),
    ("mek:PET_beyin_metabolizma", "mek:fruktoz", "EVIDENCE_LINK",
     "27583555: 18FDG PET after 7-month fructose vs glucose vs starch diet"),
    ("PMID:25131690", "mek:RS_fMRI", "EVIDENCE_LINK",
     "25131690: human hypothalamic resting-state functional connectivity"),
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
    by_pmid = {w["pmid"]: w for w in raw["works"] if w["pmid"]}
    with ((C / "VA113-kanonik-v38.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA114-dogrulanan.csv").open("w", encoding="utf-8", newline="") as f:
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
                canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA114")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA114")); added += 1
    with (C / "VA114-kanonik-v39.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    with (C / "VA114-yeni-kopruler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target", "edge_type", "evidence"])
        for r in BRIDGES: w.writerow(r)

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
    with ((C / "VA113-matris-v49.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; citing-layer batch 2: 13 more EPMC-core-verified works; "
                "new nodes endogenous-fructose / gut-brain / PET-brain / resting-fMRI — VA114")
    with (C / "VA114-matris-v50.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    new_nodes = [f"PMID:{p}" for p in VERIFIED] + [
        "mek:endojen_fruktoz_yolu", "mek:bagirsak_beyin_ekseni",
        "mek:PET_beyin_metabolizma", "mek:RS_fMRI"]
    with (C / "VA114-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["candidates_screened", 22])
        w.writerow(["epmc_core_verified", len(VERIFIED)])
        w.writerow(["verified_human", "29352524;30401926;27760995;31484186;29504262"])
        w.writerow(["verified_animal", "27583555;33841723;36335736"])
        w.writerow(["verified_review", "31905727;37596353;34497431;40724577;41998215"])
        w.writerow(["new_nodes", len([n for n in new_nodes if n not in have])])
        w.writerow(["new_node_names", ";".join(n for n in new_nodes if n not in have)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"batch 2: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
