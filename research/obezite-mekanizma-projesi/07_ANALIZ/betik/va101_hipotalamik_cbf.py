"""VA101 — PMID 23280226 TAM METIN (PMC4076145, ledger iddia): 20 insan,
  75g fruktoz/glukoz, cift-kor crossover, pulsed-ASL regional serebral kan akimi.
  Birincil sonuc: HIPOTALAMIK CBF glukozda anlamli azaldi (-5.45), fruktozda
  azalmadi (+2.84); fark 8.3, p=0.01. Glukoz hipotalamus-talamus+striatum
  baglantiligini artirdi; fruktoz sadece talamusu.
  Hormonlar: LEPTIN ve ghrelin FARK YOK (yazarlar 4-6h gerekli diyor).
  Istah: glukoz tokluk/dolgunluk artirdi, fruktoz etkisiz.
  Hayvan tamamlayici: periferik fruktoz infuzyonu VMH mikrodializat fruktozunu
  artirdi; hipotalamus GLUT5 + KHK mRNA eksprese ediyor.

4 yeni kenar, matris v37. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="design", detail="20 healthy adults, 75g fructose/glucose, blinded random-order crossover, pulsed ASL CBF", verdict="CONFIRMED"),
    dict(item="hypothalamic CBF", detail="glucose reduced -5.45 vs fructose +2.84 mL/g/min; mean difference 8.3 (95%CI 1.87-14.70), p=0.01", verdict="CONFIRMED"),
    dict(item="connectivity", detail="glucose increased hypothalamus-thalamus/caudate/putamen connectivity; fructose only hypothalamus-thalamus", verdict="CONFIRMED"),
    dict(item="leptin", detail="plasma leptin and ghrelin NOT different; authors: leptin typically changes 4-6 h, observation too short", verdict="MEASURED_NULL"),
    dict(item="appetite", detail="glucose increased fullness/satiety, fructose did not; no direct fructose-glucose difference in VAS", verdict="CONFIRMED"),
    dict(item="animal complement", detail="peripheral fructose raised ventromedial hypothalamic microdialysate fructose; GLUT5 and KHK mRNA in hypothalamus", verdict="CONFIRMED"),
    dict(item="link to VA100", detail="triad study (25941364) found cortical fMRI with null hypothalamic ROI; this study found hypothalamic CBF difference — same lab, different endpoint", verdict="COMPLEMENTARY"),
]
EDGES = [
    ("PMID:23280226", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:23280226", "mek:hipotalamus", "FULLTEXT_VERIFIED"),
    ("PMID:23280226", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:23280226", "mek:fMRI_food_cue", "FULLTEXT_VERIFIED"),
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
    with (C / "VA101-hipotalamik-cbf.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["item","detail","verdict"])
        for r in FINDINGS: w.writerow([r["item"], r["detail"], r["verdict"]])

    with ((C / "VA100-kanonik-v27.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA101")); added += 1
    with (C / "VA101-kanonik-v28.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA100-matris-v36.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; 23280226 full text: human hypothalamic CBF difference "
                                           "(glucose down, fructose not), leptin measured null — VA101")
    with (C / "VA101-matris-v37.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA101-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 23280226 (PMC4076145)"])
        w.writerow(["key_result","human hypothalamic CBF: glucose -5.45, fructose +2.84, diff 8.3 p=0.01"])
        w.writerow(["leptin","measured, no difference; too short (4-6h needed)"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("human hypothalamic CBF verified; leptin measured null (short window)")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
