"""VA152 — ZAYIF-MERKEZ KURALI 2. UYGULAMA: bagirsak_beyin_ekseni (16, 0 fulltext).
  5 kayit dogrulandi, 12 kenar eklendi.

  ONMLI NEGATIF BULGU: 43042492 sicanlarda yuksek fruktoz/galaktoz
  WESTERN diet 8 hafta SONRASI LAKAR/INTESTINAL ILTIHAP YOK (IL-1b,
  IL-6, TNF-a, LPS, zonulin, occludin olcumu). Sadece FOS+fruktoz
  karaciger iltihabina katkida bulunabilir.
  -> 'fruktoz -> bagirsak iltihabi' zinciri otomatik degil.
  NULL sonuc EVIDENCE_LINK olarak eklendi, kayit CSV'de acikca NULL.

  43041658 INSAN n=48, mikrobiyom + MRI; 42525211 gut-brain-adipose
  sentezi; 42662784 KHK/ATP/urik asit/NLRP3 + disbiyoz derlemesi.

  12 yeni kenar, 5 yeni dugum, matris v88. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "43042492": [("mek:fruktoz", "ANIMAL_MECHANISM"),
                 ("mek:inflamasyon", "EVIDENCE_LINK")],
    "42662784": [("mek:fruktoz", "REVIEW_LINK"), ("mek:KHK", "REVIEW_LINK"),
                 ("mek:ürik_asit", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "42903485": [("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "43041658": [("mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK")],
    "42525211": [("mek:bagirsak_beyin_ekseni", "REVIEW_LINK"),
                 ("mek:hipotalamik_gliosis", "REVIEW_LINK"),
                 ("mek:inflamasyon", "REVIEW_LINK")],
}
NULL_RESULT = "43042492: high-fructose/galactose Western diet did NOT induce overt liver or intestinal inflammation in rats (8 weeks)"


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
    with ((C / "VA151-kanonik-v76.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA152-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "result", "finding"])
        w.writerow(["43042492", "RAT", "NULL", NULL_RESULT])
        w.writerow(["42662784", "REVIEW", "POSITIVE_MECHANISM", "fructose->KHK->ATP depletion->uric acid/ROS->NLRP3/NF-kB->DNL; butyrate-depleting dysbiosis"])
        w.writerow(["42903485", "REVIEW", "MECHANISM", "intestinal permeability/zonulin pathway, tight junctions, dietary modulators"])
        w.writerow(["43041658", "HUMAN (48)", "ASSOCIATION", "gut microbiome associated with structural/functional brain alterations in adolescents"])
        w.writerow(["42525211", "SYNTHESIS", "MECHANISM", "gut microbial disruption + hypothalamic inflammation + adipose dysfunction as one system"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA152")); added += 1
    with (C / "VA152-kanonik-v77.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA151-matris-v87.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; gut-brain hub strengthened with human MRI and zonulin data, but "
                "rat NULL result challenges automatic fructose->gut inflammation — VA152")
    with (C / "VA152-matris-v88.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA152-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 2)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["verified_records", 5])
        w.writerow(["null_result", NULL_RESULT])
        w.writerow(["human_records", "43041658 (n=48)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("gut-brain hub: 5 verified incl. a NULL rat result; edges +{0} -> {1}".format(added, len(canon)))
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
