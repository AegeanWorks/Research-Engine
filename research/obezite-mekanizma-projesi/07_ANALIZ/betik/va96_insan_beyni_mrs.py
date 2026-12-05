"""VA96 — 28239653 TAM METIN (PMC5313070): insan beyni glukozdan poliyol
yoluyla fruktoz uretiyor (8 kisi, 4T 1H-MRS, 4h hiperglisemik klamp).
Kilit sinirlamalar: oksipital lob tarandi (HIPOTALAMUS DEGIL), leptin/istah
olculmedi, sorbitol sinyali glukoz/fruktoz ile ortustu, mutlak konsantrasyon yok.

31166222 core abstract: endojen fruktoz uretimi derlemesi, hipotalamik bolgeler
dahil. IKKISI DE LEDGER'DA VAR -> tam metin/iliski yukseltmesi.

6 yeni kenar (1 yeni dugum: mek:MRS_BRAIN_FRUCTOZ), matris v32.
Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(pmid="28239653", level="TAM METIN (PMC5313070)", ledger="VAR (iddia 2257)",
         claim="8 saglikli insan, 4T 1H-MRS, 4 saat hiperglisemik klamp (~12 mmol/L), oksipital lob",
         result="beyin glukozu 10 dk'dan, beyin fruktozu 20 dk'dan itibaren artti; fruktoz degisimi glukozun ~%30-35'i; beyin fruktozu ~ beyin glukozu ile korele (beta=0.18,p<0.0001), PLAZMA fruktozu ile DEGIL (p=0.36)",
         missing="leptin/iştah YOK; HIPOTALAMUS degil oksipital lob; sorbitol sinyali ayirt edilemedi; mutlak konsantrasyon yok"),
    dict(pmid="31166222", level="core abstract", ledger="VAR",
         claim="endojen fruktoz uretimi derlemesi: karaciger, renal korteks ve beyin hipotalamik bolgeleri",
         result="poliyol yolu aktivasyonu metabolik sendrom/bobrek hastaliginda; KHK blokaji farelerde iyilestiriyor",
         missing="derleme; birincil olcum yok"),
]
EDGES = [
    ("PMID:28239653", "mek:fruktoz", "FULLTEXT_VERIFIED"),
    ("PMID:28239653", "mek:MRS_BRAIN_FRUCTOZ", "FULLTEXT_VERIFIED"),
    ("PMID:28239653", "mek:leptin", "MEASUREMENT_ABSENT"),
    ("PMID:28239653", "PMID:25941364", "CITATION_LINK"),
    ("PMID:31166222", "mek:fruktoz", "REVIEW_LINK"),
    ("PMID:31166222", "mek:hipotalamus", "REVIEW_LINK"),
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
    with (C / "VA96-insan-beyni-mrs.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","level","ledger","claim","result","missing"])
        w.writeheader(); w.writerows(FINDINGS)

    with ((C / "VA95-kanonik-v22.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA96")); added += 1
    with (C / "VA96-kanonik-v23.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA95-matris-v31.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; 28239653 full text: human brain fructose via polyol "
                                           "(occipital, no leptin) — VA96")
    with (C / "VA96-matris-v32.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA96-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified","PMID 28239653 (PMC5313070)"])
        w.writerow(["key_result","human brain fructose rises with brain glucose, not plasma fructose"])
        w.writerow(["limitation","occipital lobe scanned, not hypothalamus; no leptin/appetite"])
        w.writerow(["new_mechanism_node","mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("28239653 full text: human brain fructose from glucose, no leptin, occipital not hypothalamic")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
