"""VA122 — KHK/POLIYOL BOSLUGU KAPATILDI.
  VA114 ve VA121'de "proje adinda poliyol var ama grafikte KHK/poliyol
  dugumu yok" raporlanmisti. Bu tur EPMC tam metin ile dogrudan kaynak bulundu:
    42910225 (PMC13685710): "fructose may also be synthesized endogenously
                             from glucose through the polyol pathway"
    41555787 (PMC13448992): glucose->fructose conversion mediated by
                             aldose reductase; attenuated in KHK-A/C-deficient mice

  2 YENI DUGUM: mek:KHK, mek:poliyol_yolu
  8 yeni kenar, matris v58. Ledger'a YAZMAZ.
"""
import csv
import json
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

EDGES = [
    ("PMID:42910225", "mek:KHK", "FULLTEXT_VERIFIED"),
    ("PMID:42910225", "mek:poliyol_yolu", "FULLTEXT_VERIFIED"),
    ("PMID:41555787", "mek:KHK", "FULLTEXT_VERIFIED"),
    ("PMID:41555787", "mek:poliyol_yolu", "FULLTEXT_VERIFIED"),
    ("mek:poliyol_yolu", "mek:fruktoz", "EVIDENCE_LINK"),
    ("mek:poliyol_yolu", "mek:endojen_fruktoz_yolu", "EVIDENCE_LINK"),
    ("mek:KHK", "mek:fruktoz", "EVIDENCE_LINK"),
    ("mek:KHK", "mek:poliyol_yolu", "EVIDENCE_LINK"),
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
    raw = json.loads((C / "VA122-khk-kaynaklar.json").read_text(encoding="utf-8"))
    with ((C / "VA121-kanonik-v46.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA122-kaynak-kanit.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "pmcid", "fulltext_ok", "quote", "concepts"])
        for s in raw["sources"]:
            w.writerow([s["pmid"], s["pmcid"], int(s["fulltext_ok"]), s["quote"],
                        ";".join(s["concepts"])])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA122")); added += 1
    with (C / "VA122-kanonik-v47.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "target", "edge_type", "origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj); rk = sorted(adj, key=lambda v: (-bet[v], v))
    seen, comps = set(), []
    for n in sorted(adj):
        if n in seen: continue
        q = deque([n]); seen.add(n); c = []
        while q:
            u = q.popleft(); c.append(u)
            for v in adj[u]:
                if v not in seen: seen.add(v); q.append(v)
        comps.append(len(c))

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA121-matris-v57.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; KHK/polyol gap CLOSED via fulltext 42910225+41555787: "
                "glucose -> polyol pathway -> endogenous fructose -> KHK — VA122")
    with (C / "VA122-matris-v58.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA122-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["fulltext_sources", 2])
        w.writerow(["abstract_only_source", "40040471 (fullTextXML empty)"])
        w.writerow(["new_nodes", "mek:KHK;mek:poliyol_yolu"])
        w.writerow(["khk_gap", "CLOSED — was open since VA114"])
        w.writerow(["remaining_concept_gaps", "SREBP;ACC;DNL;G6PC"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("KHK/polyol gap CLOSED from full text (42910225, 41555787)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
