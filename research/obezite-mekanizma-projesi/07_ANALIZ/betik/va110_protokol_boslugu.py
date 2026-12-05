"""VA110 — EKSIK PROTOKOLUN TANIMI (VA105 + VA109 sentezi).
  Hedef: INSAN, TEK PROTOKOLDE:
    (1) fruktoz maruziyeti
    (2) CNS olcumu (hipotalamik fMRI/CBF veya MRS)
    (3) plazma leptin, UZUN pencerede (>=12h)
    (4) istah/davranis sonlanimi
  Mevcut 4 ana insan calismasi hangi kosulu karsiliyor, hangisi eksik?
  Her calismaya "en kucuk ek" (minimal addition) hesaplanir.

Matris v46. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

CRITERIA = ["fructose", "cns", "leptin_long", "appetite"]
STUDIES = [
    dict(pmid="25941364", name="Luo 2015 PNAS", fructose=1, cns=1, leptin_long=0, appetite=1,
         detail="75g, fMRI kortikal, leptin 1h AUC (null), VAS+WTP", missing="leptin >=12h + hipotalamik ROI"),
    dict(pmid="23280226", name="Page 2013 JAMA", fructose=1, cns=1, leptin_long=0, appetite=1,
         detail="75g, hipotalamik ASL-CBF, leptin 1h (null), VAS", missing="leptin >=12h"),
    dict(pmid="15181085", name="Teff 2004 JCEM", fructose=1, cns=0, leptin_long=1, appetite=0,
         detail="30% kcal fruktoz 24h leptin AUC -33%/-21%, kadin", missing="CNS görüntüleme + iştah VAS"),
    dict(pmid="33352724", name="Sigala 2020 Nutrients", fructose=1, cns=0, leptin_long=1, appetite=1,
         detail="2 hafta sekerli icecek, 24h leptin AUC -14, ad libitum yem", missing="CNS görüntüleme"),
    dict(pmid="23512943", name="Rezvani 2013 J Nutr", fructose=1, cns=0, leptin_long=1, appetite=1,
         detail="8 hafta, 24h leptin profili, ASP/adiponektin", missing="CNS görüntüleme"),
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
    rows = []
    for s in STUDIES:
        met = sum(s[c] for c in CRITERIA)
        rows.append(dict(pmid=s["pmid"], name=s["name"], fructose=s["fructose"], cns=s["cns"],
                         leptin_long=s["leptin_long"], appetite=s["appetite"], criteria_met=met,
                         minimal_addition=s["missing"], detail=s["detail"]))
    with (C / "VA110-protokol-boslugu.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","name","fructose","cns","leptin_long","appetite","criteria_met","minimal_addition","detail"])
        w.writeheader(); w.writerows(rows)

    # hangi kriter hicbirinde CNS+uzun-leptin birlikte yok?
    both = [r["pmid"] for r in rows if r["cns"] and r["leptin_long"]]
    full = [r["pmid"] for r in rows if r["criteria_met"] == 4]

    with ((C / "VA109-kanonik-v34.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    key = ("iddia:2263", "mek:istah_davranis", "TEMPORAL_CONTEXT")
    if key not in existing:
        canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA110"))
    with (C / "VA110-kanonik-v35.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA109-matris-v45.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; required protocol: fructose + hypothalamic CNS + "
                                           "leptin >=12h + appetite in ONE human study; none exists — VA110")
    with (C / "VA110-matris-v46.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA110-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["criteria", ";".join(CRITERIA)])
        w.writerow(["studies_assessed",len(rows)])
        w.writerow(["cns_and_long_leptin_together",len(both)])
        w.writerow(["all_four_criteria",len(full)])
        w.writerow(["edges",len(canon)]); w.writerow(["nodes",len(adj)])
        w.writerow(["new_human_triads",0]); w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"protocol gap: CNS+long-leptin together={len(both)}, all-4={len(full)}")
    for r in rows: print(f"  {r['pmid']}: {r['criteria_met']}/4 — add: {r['minimal_addition']}")
    print(f"edges={len(canon)} nodes={len(adj)}")


if __name__ == "__main__":
    main()
