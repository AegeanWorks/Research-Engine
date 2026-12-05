"""VA86 — SS sayfalarindan 3 adayin dogrulanmasi (core abstract):
  30691085: 32 erkek cocuk, SSB on-yuk + istah/ad libitum — fruktoz-ozgu kol YOK, leptin YOK
  29570607: 28 kiz cocuk, ayni desen — fruktoz-ozgu kol YOK, leptin YOK
  29107295: 40 obez insan, 75g fruktoz tolerans + FGF21 — leptin YOK, CNS YOK

8 yeni kenar, matris v22. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = [
    dict(pmid="30691085", kind="HUMAN RCT (Nutrients 2019, PMC6412575)",
         claim="32 erkek cocuk (9-14 y), 350 mL meyve icecegi/kola/cikolatali süt/su, 60 dk ad libitum pizza + istah VAS",
         result="kola ve cikolatali süt 60 dk yemi bastirdi; meyve icecegi kumulatif alimi artirdi",
         missing="FRUKTOZ-OZGU KOL YOK; LEPTIN YOK; CNS YOK", ledger="YOK",
         edges="iddia:2263|NEAR_MISS_PROTOCOL;mek:fruktoz|MEASUREMENT_ABSENT;mek:leptin|MEASUREMENT_ABSENT"),
    dict(pmid="29570607", kind="HUMAN RCT (Nutrients 2018, PMC5946179)",
         claim="28 kiz cocuk (9-14 y), ayni 4 icecek, istah VAS + 60 dk yem",
         result="cikolatali süt (-15%) ve kola (-11%) yemi bastirdi; kumulatif enerji fark yok",
         missing="FRUKTOZ-OZGU KOL YOK; LEPTIN YOK; CNS YOK", ledger="YOK",
         edges="iddia:2263|NEAR_MISS_PROTOCOL;mek:fruktoz|MEASUREMENT_ABSENT;mek:leptin|MEASUREMENT_ABSENT"),
    dict(pmid="29107295", kind="HUMAN PRIMARY (Mol Metab 2017, PMC5681276)",
         claim="40 obez hasta, 75g fruktoz tolerans testi + FGF21 + 2-asamali klamp + karaciger biyopsisi",
         result="fruktoz FGF21'i 3 kat artirdi; metabolik saglikla iliskili; 1 yil sonra dinamik degismedi",
         missing="LEPTIN YOK; CNS YOK; istah YOK (FGF21 baska bir hormon)", ledger="YOK",
         edges="mek:fruktoz|EVIDENCE_LINK;mek:leptin|MEASUREMENT_ABSENT"),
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
    with (C / "VA86-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","kind","claim","result","missing","ledger","edges"])
        w.writeheader(); w.writerows(VERIFIED)

    with ((C / "VA85-kanonik-v12.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for r in VERIFIED:
        src = "PMID:" + r["pmid"]
        for spec in r["edges"].split(";"):
            tgt, et = spec.split("|")
            key = (src, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA86")); added += 1
    with (C / "VA86-kanonik-v13.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA85-matris-v21.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; absence map extended: children SSB appetite studies "
                                           "and human fructose-FGF21 lack leptin/CNS — VA86")
    with (C / "VA86-matris-v22.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA86-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["candidates_verified",len(VERIFIED)])
        w.writerow(["new_human_triads",0])
        w.writerow(["ledger_missing_added",3])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"verified {len(VERIFIED)} candidates; 0 new triads")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
