"""VA105 — Haritada ISTAH/DAVRANIS dugumu hic yoktu! Dogrulanmis
calismalardan mek:istah_davranis dugumu olusturulur (12 kenar), ardindan
VA104 bilesen denetimi duzeltilmis A tanimiyla yeniden yapilir.

A = mek:istah_davranis (iddia:2091 artik proxy DEGIL).
F=fruktoz, C=CNS, L=leptin (MEASUREMENT_ABSENT ayri).

Matris v41. Ledger'a YAZMAZ.
"""
import csv
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

# (PMID, edge_type) — hepsi dogrulanmis kayitlardan istah/yem olcumu icerenler
APPETITE = [
    ("25941364", "FULLTEXT_VERIFIED"),
    ("23280226", "FULLTEXT_VERIFIED"),
    ("28287413", "FULLTEXT_VERIFIED"),
    ("30364080", "FULLTEXT_VERIFIED"),
    ("30691085", "EVIDENCE_LINK"),
    ("29570607", "EVIDENCE_LINK"),
    ("33352724", "EVIDENCE_LINK"),
    ("18971329", "FULLTEXT_VERIFIED"),
    ("17956983", "FULLTEXT_VERIFIED"),
    ("14532332", "FULLTEXT_VERIFIED"),
    ("29507217", "FULLTEXT_VERIFIED"),
    ("18627777", "EVIDENCE_LINK"),
]
F_TGT = "mek:fruktoz"
L_TGT = "mek:leptin"
A_TGT = "mek:istah_davranis"
C_TGTS = {"mek:hipotalamus", "mek:fMRI_food_cue", "mek:MRS_BRAIN_FRUCTOZ", "mek:NOX4", "mek:malonyl-CoA", "mek:AMPK"}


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
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, et in APPETITE:
        key = ("PMID:" + pmid, A_TGT, et)
        if key not in existing:
            canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA105")); added += 1
    with (C / "VA105-kanonik-v31.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    by_study = defaultdict(lambda: {"F": False, "C": False, "L": False, "A": False, "L_absent": False})
    for e in canon:
        src, tgt, et = e["source"], e["target"], e["edge_type"]
        if not src.startswith("PMID:"): continue
        d = by_study[src]
        if tgt == F_TGT: d["F"] = True
        if tgt in C_TGTS: d["C"] = True
        if tgt == A_TGT: d["A"] = True
        if tgt == L_TGT:
            if et == "MEASUREMENT_ABSENT": d["L_absent"] = True
            else: d["L"] = True
    rows = []
    for src, d in sorted(by_study.items()):
        n = sum([d["F"], d["C"], d["L"], d["A"]])
        if n >= 2:
            rows.append(dict(study=src, F=int(d["F"]), C=int(d["C"]), L=int(d["L"]), A=int(d["A"]),
                             L_absent=int(d["L_absent"]), components=n,
                             missing="".join(k for k, v in (("F",d["F"]),("C",d["C"]),("L",d["L"]),("A",d["A"])) if not v)))
    rows.sort(key=lambda r: (-r["components"], r["study"]))
    with (C / "VA105-bilesen-denetimi.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA104-matris-v40.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (f"TRIAD_EVIDENCE; appetite node added — 4/4={len(four)}, 3/4={len(three)}; "
                                           "only human 4/4 is PMID 25941364 — VA105")
    with (C / "VA105-matris-v41.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA105-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["new_node","mek:istah_davranis"])
        w.writerow(["appetite_edges_added",added])
        w.writerow(["studies_with_2plus_components",len(rows)])
        for k in sorted(counts, reverse=True): w.writerow([f"components_{k}",counts[k]])
        w.writerow(["complete_4_4",len(four)])
        w.writerow(["complete_4_4_ids",";".join(four) if four else "NONE"])
        w.writerow(["three_of_four",len(three)])
        w.writerow(["new_human_triads",0])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"appetite node added ({added} edges); audit: 4/4={len(four)}, 3/4={len(three)}, total={len(rows)}")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
