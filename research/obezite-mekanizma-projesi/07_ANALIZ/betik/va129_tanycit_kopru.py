"""VA129 — TANYCIT/ÇVO CEVRESINDE YENI KAYNAK AGI.
  7 yeni kayit EPMC core abstract ile dogrulandi. İki ANA KOPRU:

  1) PMID 41476944: G6Pase sistemi astrosit ve tanycitlerde;
     'In tanycytes, G6Pase is essential for promoting food...'
     -> VA123'te eklenen mek:G6PC, artık CNS hücrelerine bağlı.

  2) PMID 36949050: median eminence tanycitleri diaphragmed
     endothelial fenestrasyonlara uzanıyor ve LEPTIN'e yanıt veriyor
     -> VA128 BBB istisnası ile leptin algısı aynı devrede.

  3) PMID 35198055 / 28623340: tanycit monokarboksilatları POMC
     nöronlarını etkiliyor; GK knockdown yem davranışını değiştiriyor.

  20 yeni kenar, 7 yeni dugum, matris v65. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "41476944": [("mek:G6PC", "REVIEW_LINK"), ("mek:tanycit", "REVIEW_LINK"),
                 ("mek:astrosit", "REVIEW_LINK")],
    "36949050": [("mek:tanycit", "ANIMAL_MECHANISM"), ("mek:CVO", "ANIMAL_MECHANISM"),
                 ("mek:leptin", "ANIMAL_MECHANISM")],
    "35198055": [("mek:tanycit", "ANIMAL_MECHANISM"), ("mek:POMC-AgRP", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "34063911": [("mek:leptin", "ANIMAL_MECHANISM"), ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "30983961": [("mek:tanycit", "ANIMAL_MECHANISM")],
    "28623340": [("mek:tanycit", "ANIMAL_MECHANISM"), ("mek:POMC-AgRP", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
    "25859240": [("mek:tanycit", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:tanycit", "mek:leptin", "EVIDENCE_LINK", "36949050: tanycytes respond to metabolic signals including leptin"),
    ("mek:G6PC", "mek:tanycit", "EVIDENCE_LINK", "41476944: G6Pase essential in tanycytes for feeding"),
    ("mek:tanycit", "mek:POMC-AgRP", "EVIDENCE_LINK", "35198055/28623340: tanycyte metabolites act on POMC neurons"),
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
    with ((C / "VA128-kanonik-v53.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA129-yeni-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "title", "edges", "detail"])
        titles = {
            "41476944": "The unanticipated role of the glial-associated glucose-6-phosphatase system in brain homeostasis",
            "36949050": "Bitter taste cells in the ventricular walls of the murine brain regulate glucose homeostasis",
            "35198055": "GKRP-dependent modulation of feeding behavior by tanycyte-released monocarboxylates",
            "34063911": "Deficient Leptin Cellular Signaling and Brain Ultrastructural Remodeling",
            "30983961": "GKRP determines GK subcellular localization in tanycytes",
            "28623340": "Adenovirus-mediated suppression of hypothalamic glucokinase affects feeding behavior",
            "25859240": "Role of non-neuronal cells in body weight and appetite control",
        }
        for pmid, links in VERIFIED.items():
            w.writerow([pmid, titles[pmid], len(links), ";".join(f"{t}:{et}" for t, et in links)])

    with (C / "VA129-kopuler.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "target", "edge_type", "evidence"])
        for r in BRIDGES: w.writerow(r)

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA129")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA129")); added += 1
    with (C / "VA129-kanonik-v54.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA128-matris-v64.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; tanycyte bridges: G6PC->tanycyte, leptin-sensing tanycyte->POMC; "
                "7 records, 20 edges — VA129")
    with (C / "VA129-matris-v65.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA129-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["key_bridges", "G6PC->tanycyte; leptin->tanycyte->POMC"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycyte/CVO sweep: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
