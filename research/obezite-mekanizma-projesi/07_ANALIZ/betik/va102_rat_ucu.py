"""VA102 — PMID 18627777 core abstract (Regul Pept 2008), LEDGER'DA YOK:
  Sicanlar 2 hafta sukroz/glukoz/fruktoz cozeltisi + standart yem.
  AYNI PROTOKOLDE: serum LEPTIN↑, PYY↓, ghrelin↑(fruktoz),
  hipotalamik NPY mRNA↓, CB1 mRNA↑(sukroz/fruktoz), POMC mRNA↓(glukoz/fruktoz).
  -> kemirgende uculu benzeri kombinasyon OLCOLEBILIYOR; insan boslugu tur ÖZGÜ.

4 yeni kenar, matris v38. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

FINDINGS = [
    dict(item="design", detail="rats, 2 weeks sucrose/glucose/fructose solution + chow; water control", verdict="CONFIRMED"),
    dict(item="intake", detail="all sugar groups increased total caloric intake and body weight", verdict="CONFIRMED"),
    dict(item="peripheral", detail="serum leptin elevated; PYY decreased; ghrelin increased in fructose group", verdict="CONFIRMED"),
    dict(item="central", detail="hypothalamic NPY mRNA down; CB1 mRNA up with sucrose/fructose; POMC mRNA down with glucose/fructose", verdict="CONFIRMED"),
    dict(item="implication", detail="rodent protocol measures peripheral leptin AND hypothalamic neuropeptides together — human triad gap is species-specific, not biologically impossible", verdict="TRIAD_ANALOGUE_IN_RODENT"),
    dict(item="limits", detail="rat; no fMRI; no human; abstract-level verification", verdict="ABSENT_HUMAN"),
]
EDGES = [
    ("PMID:18627777", "mek:fruktoz", "ANIMAL_MECHANISM"),
    ("PMID:18627777", "mek:leptin", "ANIMAL_MECHANISM"),
    ("PMID:18627777", "mek:hipotalamus", "ANIMAL_MECHANISM"),
    ("PMID:18627777", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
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
    with (C / "VA102-rat-ucu.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["item","detail","verdict"])
        for r in FINDINGS: w.writerow([r["item"], r["detail"], r["verdict"]])

    with ((C / "VA101-kanonik-v28.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VA102")); added += 1
    with (C / "VA102-kanonik-v29.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA101-matris-v37.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; rodent analogue (18627777) measures leptin + "
                                           "hypothalamic POMC/NPY in one protocol — VA102")
    with (C / "VA102-matris-v38.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA102-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["verified","PMID 18627777 (core abstract)"])
        w.writerow(["new_ledger_missing_study","PMID 18627777"])
        w.writerow(["key_point","rodent triad analogue measurable in one protocol; human gap is species-specific"])
        w.writerow(["new_human_triads",0])
        w.writerow(["edges_added",added])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("rodent triad analogue verified (leptin + hypothalamic POMC/NPY in one protocol)")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes (+{added})")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
