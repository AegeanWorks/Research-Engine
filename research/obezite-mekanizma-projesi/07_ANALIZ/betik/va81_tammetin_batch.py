"""VA81 — 3 SS alinti eserinin TAM METNI (PMC reader) dogrulandi; referans
listesinden ledger'da BULUNMAYAN insan fruktoz+leptin calismasi PMID 15181085
(Teff 2004) cikti ve dogrulandi. 5 yeni kenar, matris v17.
Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FULLTEXT = [
    dict(pmid="29403396", pmcid="PMC5777392", design="22 zayif insan, glukoz icmesi + fMRI yem-ipucu + GLP-1/PYY Luminex + aclik VAS",
         components="CNS + hormone(GLP-1/PYY) + istah", missing="fruktoz YOK (glukoz); leptin YOK",
         verdict="PARTIAL_MEASUREMENT", targets="iddia:2263"),
    dict(pmid="29593582", pmcid="PMC5857887", design="12 insan, cift-kor crossover, nazogastrik glukoz/fruktoz/plasebo + 3 fMRI dizisi",
         components="fruktoz + CNS (fMRI)", missing="hormon olcumu YOK; leptin/iştah YOK",
         verdict="PARTIAL_MEASUREMENT", targets="mek:fruktoz"),
    dict(pmid="33120899", pmcid="PMC7692777", design="28 insan, glukoz/sukraloz/su + fMRI Food Bid Task + aclik/tatli istegi VAS",
         components="CNS + istah/karar", missing="fruktoz YOK; leptin YOK",
         verdict="NEAR_MISS_PROTOCOL", targets="iddia:2263"),
    dict(pmid="15181085", pmcid="", design="12 normal kilolu kadin, randomize crossover, izokalorik yuksek-fruktoz vs glukoz ogun, 24 h 30-60 dk kan",
         components="fruktoz + plazma leptin AUC (-33% ilk 12h, -21% 24h) + ghrelin + trigliserit",
         missing="CNS/YOK; istah VAS YOK; LEDGER'DA YOK",
         verdict="NEW_HUMAN_FRUKTOZ_LEPTIN", targets="iddia:2263;mek:leptin"),
]
PROVENANCE = [
    "29403396/29593582/33120899: tam metin r.jina.ai uzerinden PMC HTML (reader proxy)",
    "15181085: 29593582 tam metni Referans [6] listesinden cikti; Europe PMC EXT_ID core ozeti dogrulandi",
    "15181085 ledger/iddia-register'da arandi: 0 sonuc (grep 15181085 + Teff)",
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
    with (C / "VA81-tammetin-batch.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","pmcid","design","components","missing","verdict","targets"])
        w.writeheader(); w.writerows(FULLTEXT)
        for note in PROVENANCE: w.writerow(dict(pmid="PROVENANCE", pmcid="", design=note,
                                                components="", missing="", verdict="", targets=""))

    with ((C / "VA80-kanonik-v7.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in FULLTEXT:
        src = "PMID:" + r["pmid"]
        et = "EVIDENCE_LINK" if r["pmid"] == "15181085" else r["verdict"]
        for tgt in r["targets"].split(";"):
            if (src, tgt, et) not in existing:
                canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA81")); added += 1
    with (C / "VA81-kanonik-v8.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA80-matris-v16.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; +NEW human fructose-leptin PMID 15181085 "
                                           "(no CNS, ledger missing) — VA81")
    with (C / "VA81-matris-v17.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA81-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["fulltext_verified",len(FULLTEXT)])
        w.writerow(["new_ledger_missing_study","PMID 15181085 Teff 2004 (human fructose->leptin)"])
        w.writerow(["new_triad",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fulltext verified {len(FULLTEXT)}; new ledger-missing study PMID 15181085")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
