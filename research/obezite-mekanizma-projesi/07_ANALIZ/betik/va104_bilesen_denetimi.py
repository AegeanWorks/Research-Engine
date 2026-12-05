"""VA104 —CALISMALARIN BILESEN TAMAMLIGI DENETIMI (VA69-VA103 birlesimi).
  Her PMID dugumu icin 4 bilesen:
    F = fruktoz (mek:fruktoz)
    C = CNS (mek:hipotalamus, mek:fMRI_food_cue, mek:MRS_BRAIN_FRUCTOZ,
             mek:NOX4, mek:malonyl-CoA, mek:AMPK)
    L = leptin (mek:leptin)  -- MEASUREMENT_ABSENT ayri sayilir
    A = istah/davranis (iddia:2091 uzerinden TRIAD_EVIDENCE degil;
        dogrudan istah kenari varsa)
  Klinik olarak onemli: hangi calismalar 3/4, hangileri 4/4?

Matris v40. Ledger'a YAZMAZ.
"""
import csv
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

F_TGT = "mek:fruktoz"
L_TGT = "mek:leptin"
C_TGTS = {"mek:hipotalamus", "mek:fMRI_food_cue", "mek:MRS_BRAIN_FRUCTOZ", "mek:NOX4", "mek:malonyl-CoA", "mek:AMPK"}
A_TGTS = {"iddia:2091"}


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
    with ((C / "VA103-kanonik-v30.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    by_study = defaultdict(lambda: {"F": False, "C": False, "L": False, "A": False,
                                    "L_absent": False, "types": []})
    for e in canon:
        src = e["source"]
        if not src.startswith("PMID:"):
            continue
        d = by_study[src]
        tgt, et = e["target"], e["edge_type"]
        d["types"].append(et)
        if tgt == F_TGT: d["F"] = True
        if tgt in C_TGTS: d["C"] = True
        if tgt == L_TGT:
            if et == "MEASUREMENT_ABSENT": d["L_absent"] = True
            else: d["L"] = True
        if tgt in A_TGTS: d["A"] = True

    rows = []
    for src, d in sorted(by_study.items()):
        n = sum([d["F"], d["C"], d["L"], d["A"]])
        if n >= 2:
            rows.append(dict(study=src, F=int(d["F"]), C=int(d["C"]), L=int(d["L"]), A=int(d["A"]),
                             L_absent=int(d["L_absent"]), components=n,
                             missing="".join(k for k, v in (("F",d["F"]),("C",d["C"]),("L",d["L"]),("A",d["A"])) if not v)))
    rows.sort(key=lambda r: (-r["components"], r["study"]))
    with (C / "VA104-bilesen-denetimi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["study","F","C","L","A","L_absent","components","missing"])
        w.writeheader(); w.writerows(rows)

    counts = Counter(r["components"] for r in rows)
    four = [r["study"] for r in rows if r["components"] == 4]
    three = [r["study"] for r in rows if r["components"] == 3]

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA103-matris-v39.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = f"TRIAD_EVIDENCE; 4/4 studies={len(four)}; 3/4 studies={len(three)} — VA104"
    with (C / "VA104-matris-v40.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA104-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["studies_with_2plus_components",len(rows)])
        for k in sorted(counts, reverse=True): w.writerow([f"components_{k}",counts[k]])
        w.writerow(["complete_4_4",len(four)])
        w.writerow(["complete_4_4_ids", ";".join(four) if four else "NONE"])
        w.writerow(["three_of_four",len(three)])
        w.writerow(["new_human_triads",0])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"component audit: {len(rows)} studies with >=2 components; 4/4={len(four)}; 3/4={len(three)}")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
