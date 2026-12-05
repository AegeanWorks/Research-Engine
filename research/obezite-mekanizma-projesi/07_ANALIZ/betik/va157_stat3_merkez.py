"""VA157 — ZAYIF-MERKEZ KURALI 7. UYGULAMA: mek:STAT3 (5, 0 fulltext).
  3 kayit dogrulandi, 8 kenar eklendi:
    42908474 LepRb hipotalamik hucre modeli, leptin sinyalinin
             ZAMANSAL organizasyonu: 0 / 30 / 180 dk, JAK2->STAT3
             + ETV6. VA109 zaman penceresinin mekanik karsiligi.
    42794469 ICV Maresin-1, HFD sican ARC AgRP/POMC + hormon profili
    41986508 sepsis anoreksisi, hipotalamik AgRP/NPY vs POMC/CART
             sitokin ve hormonal sinyal derlemesi
  42613859 EPMC yaniti bos -> dogrulanamadi, baglanmadi.

  8 yeni kenar, 3 yeni dugum, matris v93. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42908474": [("mek:STAT3", "EVIDENCE_LINK"), ("mek:leptin", "EVIDENCE_LINK"),
                 ("mek:hipotalamus", "EVIDENCE_LINK"), ("mek:STAT3", "TEMPORAL_CONTEXT")],
    "42794469": [("mek:POMC-AgRP", "ANIMAL_MECHANISM"), ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "41986508": [("mek:POMC-AgRP", "REVIEW_LINK"), ("mek:inflamasyon", "REVIEW_LINK")],
}
UNVERIFIED = {"42613859": "EPMC returned empty response — not verified, not attached"}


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
    with ((C / "VA156-kanonik-v81.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA157-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42908474", "CELL MODEL", "LepRb hypothalamic cells; leptin transcription/proteome at 0/30/180 min; JAK2-STAT3 vs ETV6 temporal roles"])
        w.writerow(["42794469", "RAT", "ICV Maresin-1 under STD/HFD alters ARC AgRP/POMC and metabolic hormone profiles"])
        w.writerow(["41986508", "REVIEW", "hypothalamic AgRP/NPY vs POMC/CART signalling by cytokines and hormones in sepsis anorexia"])
        w.writerow(["42613859", "", UNVERIFIED["42613859"]])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA157")); added += 1
    with (C / "VA157-kanonik-v82.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA156-matris-v92.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; temporal STAT3/leptin signalling (0/30/180 min) gives a mechanism "
                "for VA109 sampling-window rule; POMC/AgRP glia links added — VA157")
    with (C / "VA157-matris-v93.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA157-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 7)"])
        w.writerow(["target", "mek:STAT3"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["temporal_context_source", "PMID 42908474 (0/30/180 min leptin)"])
        w.writerow(["unverified", ";".join(UNVERIFIED)])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"STAT3 hub: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
