"""VA84 — Semantic Scholar offset sayfalariyla EPMC cap'i asildi (400 kayit,
offset 100-400; toplam ~500). 2 aday dogrulandi:
  26107810: TAM METIN — insan fruktoz+beyin+istah VAR, leptin YOK (near-miss)
  24828025: core abstract — insan SSB+leptin (kesitsel), CNS YOK (ledger'da yok)

5 yeni kenar, matris v20. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

META = [
    dict(item="SS offset 100-400", value="400 kayit indirildi (next=500)", verdict="CAP_BYPASS_OK"),
    dict(item="Europe PMC cap", value="offSet<=49; ~350 kayit erisilemez", verdict="NON_ANSWER"),
    dict(item="toplam SS alinti kaydi", value="~500 (offset 0-500)", verdict="SCANNED_TITLES"),
    dict(item="yeni insan uculusu", value="0 — 26107810'da leptin olcumu yok", verdict="NEAR_MISS"),
]
VERIFIED = [
    dict(pmid="26107810", kind="HUMAN PRIMARY, TAM METIN (PLoS One 2015, PMC4481317)",
         claim="12 saglikli erkek, cift-kor crossover, 75g glukoz / 25g fruktoz / plasebo, istirahat fMRI + VAS",
         result="GLP-1, insulin, glukoz, GIP olculdu; fruktozda amigdala/hipokampus/OFC rsFC degisimi; insulin ile korelasyon",
         missing="LEPTIN OLCULMEDI (Laboratory analysis bolumunde yok) -> ucu degil", ledger="YOK (grep 0)",
         edges="iddia:2263|PARTIAL_MEASUREMENT;mek:fruktoz|PARTIAL_MEASUREMENT;mek:leptin|MEASUREMENT_ABSENT"),
    dict(pmid="24828025", kind="HUMAN CROSS-SECTIONAL (J Nutr 2014)",
         claim="7842 Ispanyol eriskin, SSB tuketimi vs plazma leptin/insulin/HOMA-IR",
         result="1 porsiyon/gun SSB -> erkeklerde leptin +2.73% (p=0.01), normal kilolu kadinlarda +4.57%",
         missing="CNS YOK; kesitsel, nedensel degil", ledger="YOK (grep 0)",
         edges="mek:leptin|EVIDENCE_LINK;iddia:2263|PARTIAL_MEASUREMENT"),
]
CANDIDATES = [
    ("27207544", "Altered Brain Response to Drinking Glucose and Fructose in Obese Adolescents", "LEDGER'DA VAR — tekrar eklenmedi"),
    ("23280226", "Fructose vs Glucose regional cerebral blood flow, appetite/reward", "LEDGER'DA VAR (3 atif)"),
    ("25449399", "Effects of sugar solutions on hypothalamic appetite regulation", "TAM METIN OKUNMADI — aday olarak kayitli"),
    ("26537945", "No difference in ad libitum energy intake, fructose/glucose/HFCS", "LEDGER'DA VAR"),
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
    with (C / "VA84-ss-sayfalari.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["item","value","verdict"])
        w.writeheader(); w.writerows(META)
        for pmid, title, note in CANDIDATES:
            w.writerow(dict(item="CANDIDATE:" + pmid, value=title, verdict=note))
    with (C / "VA84-dogrulananlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edges"])
        w.writeheader(); w.writerows(VERIFIED)

    with ((C / "VA83-kanonik-v10.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in VERIFIED:
        src = "PMID:" + r["pmid"]
        for spec in r["edges"].split(";"):
            tgt, et = spec.split("|")
            key = (src, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA84")); added += 1
    with (C / "VA84-kanonik-v11.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA83-matris-v19.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; 26107810 = human CNS+fructose+appetite but NO leptin "
                                           "(near-miss); 24828025 = human SSB+leptin cross-sectional — VA84")
    with (C / "VA84-matris-v20.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA84-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["ss_pages_loaded",400]); w.writerow(["ss_total_citing","~500"])
        w.writerow(["epmc_cap_bypassed","yes (titles only)"])
        w.writerow(["fulltext_verified","PMID 26107810 — leptin NOT measured"])
        w.writerow(["new_ledger_missing_study","PMID 24828025 (cross-sectional SSB+leptin)"])
        w.writerow(["new_triad",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"SS 400 pages loaded; verified 26107810 (leptin absent) + 24828025 (ledger-missing)")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
