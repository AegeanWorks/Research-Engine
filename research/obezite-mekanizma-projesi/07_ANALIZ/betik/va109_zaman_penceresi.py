"""VA109 — LEPTIN SONUCUNUN ZAMAN PENCERESIYLE ILISKISI.
  Dogrulanmis kayitlardaki plazma leptin ornekleme suresi ve sonuc:
    1h  (0/30/60 dk)  -> AUC FARK YOK
    1h  (0-60 dk/10)  -> FARK YOK (yazar: 4-6h gerekli)
    1h  (0-60 dk)     -> AUC FARK YOK
    7h  (0/1/4/7 h)   -> FARK YOK (yazar: daha uzun izlem fark yaratabilirdi)
    24h (30-60 dk aralik) -> 12h AUC -33%, 24h AUC -21%  (POZITIF)
    2 hafta           -> 24h leptin AUC -14 ng/mL*24h     (POZITIF)
    8 hafta + 7 h     -> fruktoz 24h leptin AUC azaldi    (POZITIF)
    30 hafta (fare)   -> hiperleptinemi + direnc          (POZITIF)

  Deterministik kategori sayimi: kisa (<7h) vs uzun (>=24h/kronik).
  Matris v45. Ledger'a YAZMAZ.
"""
import csv
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

RECORDS = [
    dict(pmid="25941364", species="HUMAN", window="1h", hours=1, result="NULL",
         detail="0/30/60 dk; leptin AUC fruktoz-glukoz fark yok", source="VA69/VA100 tam metin"),
    dict(pmid="23280226", species="HUMAN", window="1h", hours=1, result="NULL",
         detail="0-60 dk/10; yazar: leptin 4-6h'da degisir", source="VA101 tam metin"),
    dict(pmid="28287413", species="HUMAN", window="1h", hours=1, result="NULL",
         detail="0-60 dk Luminex; iAUC fark yok", source="VA89 tam metin"),
    dict(pmid="23746558", species="HUMAN", window="7h", hours=7, result="NULL",
         detail="0/1/4/7h RIA; yazar: uzun izlemde ayrisma olabilirdi", source="VA90/VA93 tam metin"),
    dict(pmid="15181085", species="HUMAN", window="24h", hours=24, result="POSITIVE",
         detail="24h 30-60 dk aralik; 12h AUC -33%, 24h AUC -21%", source="VA72 tam metin"),
    dict(pmid="33352724", species="HUMAN", window="2 hafta", hours=336, result="POSITIVE",
         detail="2 hafta sekerli icecek; 24h leptin AUC -14 ng/mL*24h", source="VA81 tam metin"),
    dict(pmid="23512943", species="HUMAN", window="8 hafta", hours=1344, result="POSITIVE",
         detail="8 hafta + 7h ogun; fruktoz 24h leptin AUC dususu", source="VA82/VA90"),
    dict(pmid="29507217", species="MOUSE", window="30 hafta", hours=5040, result="POSITIVE",
         detail="hiperleptinemi 24.3 vs 6.3 ng/mL + hipotalamik direnc", source="VA99 tam metin"),
]

SHORT_MAX = 7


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
    for r in RECORDS:
        rows.append(dict(pmid=r["pmid"], species=r["species"], window=r["window"], hours=r["hours"],
                         category="SHORT" if r["hours"] <= SHORT_MAX else "LONG",
                         result=r["result"], detail=r["detail"], source=r["source"]))
    with (C / "VA109-zaman-penceresi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid","species","window","hours","category","result","detail","source"])
        w.writeheader(); w.writerows(rows)

    cross = Counter((r["category"], r["result"]) for r in rows)
    summary = dict(cross)
    human = [r for r in rows if r["species"] == "HUMAN"]
    hcross = Counter((r["category"], r["result"]) for r in human)

    with ((C / "VA108-kanonik-v33.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    src, tgt, et = "iddia:2263", "mek:leptin", "TEMPORAL_CONTEXT"
    if (src, tgt, et) not in existing:
        canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA109"))
    with (C / "VA109-kanonik-v34.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA108-matris-v44.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; leptin result tracks sampling window: "
                                           "short(<=7h)=all NULL, long(>=24h)=all POSITIVE — VA109")
    with (C / "VA109-matris-v45.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA109-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["records",len(rows)])
        w.writerow(["short_null",summary.get(("SHORT","NULL"),0)])
        w.writerow(["short_positive",summary.get(("SHORT","POSITIVE"),0)])
        w.writerow(["long_null",summary.get(("LONG","NULL"),0)])
        w.writerow(["long_positive",summary.get(("LONG","POSITIVE"),0)])
        w.writerow(["human_short_null",hcross.get(("SHORT","NULL"),0)])
        w.writerow(["human_long_positive",hcross.get(("LONG","POSITIVE"),0)])
        w.writerow(["edges",len(canon)]); w.writerow(["nodes",len(adj)])
        w.writerow(["new_human_triads",0]); w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"temporal pattern: SHORT null={summary.get(('SHORT','NULL'),0)} positive={summary.get(('SHORT','POSITIVE'),0)} | "
          f"LONG null={summary.get(('LONG','NULL'),0)} positive={summary.get(('LONG','POSITIVE'),0)}")
    print(f"edges={len(canon)} nodes={len(adj)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
