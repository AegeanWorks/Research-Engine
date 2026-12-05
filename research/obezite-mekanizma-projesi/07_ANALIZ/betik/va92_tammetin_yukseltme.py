"""VA92 — PMID 19956534 (PMC2780353) TAM METIN ile dogrulandi; VA91'deki
abstract-duzyeyi kayit yukseltildi. Kilit nicelikler ve bir duzeltme:
  - oral fruktoz 15 dk'da mide suyu leptinini ~10 kat artirdi (galaktoz degil)
  - 15 dk'da PLAZMA leptin degismedi; AMA 4 saatte artti (1.50 -> 2.85 ng/mL, p<0.05)  <- duzeltme
  - leptin antagonist L39A/D40A/F41A etkiyi bloke etti -> reseptor-spesifik
  - GLUT5/GLUT2 BBM'ye yerlesimi, PKCbetaII/AMPKalpha fosforilasyonu
  - karaciger SREBP1c/ACC1/FAS ve Fiaf baskilanmasi

3 yeni FULLTEXT_VERIFIED kenari + 1 yeni dugum (mek:GLUT5), matris v28.
Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="gastric leptin", detail="oral fructose 2 g/kg -> gastric juice leptin ~10x at 15 min (galactose no effect)", verdict="CONFIRMED"),
    dict(item="plasma leptin 15 min", detail="no significant change at 15 min", verdict="CONFIRMED"),
    dict(item="plasma leptin 4 h", detail="1.50 -> 2.85 ng/mL (p<0.05) — CORRECTION to abstract-only note", verdict="CORRECTED"),
    dict(item="receptor specificity", detail="L39A/D40A/F41A leptin antagonist blocked GLUT2/5 stimulation", verdict="CONFIRMED"),
    dict(item="transporters", detail="GLUT5 BBM 2.2x with fructose, 3.4x with fructose+leptin; GLUT2 2x with leptin", verdict="CONFIRMED"),
    dict(item="signaling", detail="PKCbetaII and AMPKalpha phosphorylation; abolished in AMPKalpha2-/- mice", verdict="CONFIRMED"),
    dict(item="liver", detail="SREBP-1c/ACC-1/FAS up, Fiaf down; triglycerides up", verdict="CONFIRMED"),
    dict(item="CNS", detail="no hypothalamic/CNS measurement anywhere in paper", verdict="ABSENT"),
]
EDGES = [
    ("PMID:19956534", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:19956534", "mek:leptin", "FULLTEXT_VERIFIED"),
    ("PMID:19956534", "mek:GLUT5", "FULLTEXT_VERIFIED"),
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
    with (C / "VA92-tammetin.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["item","detail","verdict"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA91-kanonik-v18.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA92")); added += 1
    with (C / "VA92-kanonik-v19.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA91-matris-v27.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; PMID 19956534 full text: gut-leptin/GLUT5 loop, "
                                           "plasma leptin + at 4h, no CNS — VA92")
    with (C / "VA92-matris-v28.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA92-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_upgraded","PMID 19956534 (PMC2780353)"])
        w.writerow(["correction","plasma leptin unchanged at 15 min but + at 4h (1.50->2.85 ng/mL)"])
        w.writerow(["new_mechanism_node","mek:GLUT5"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("PMID 19956534 upgraded to full text; plasma-leptin timing corrected")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
