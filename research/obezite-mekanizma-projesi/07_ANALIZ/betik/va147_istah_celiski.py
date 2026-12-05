"""VA147 — CELISKI KURALI 4. UYGULAMA: mek:istah_davranis (4+/2-).
  Absans kenarlari:
    NCT03032120 REGISTERED_NO_RESULTS (portakal suyu leptin/istah)
    PMID 26184340 NEAR_MISS_PROTOCOL ('fruit sugar' etiketi, ALGI olcumu)
  Cozum aramasi: NCT03032120 yayini EPMC'de BULUNAMADI (absans korundu);
  26184340 icin DAVRANISSAL takip bulundu: 41245416 (willingness-to-pay).
  AMA 26184340 hala sadece algı olcuyor -> NEAR_MISS kenari korundu.

  Yeni insan kanitlari: 30326587 (n=77 crossover satiety), 41057614
  (SWEET RCT n=341), 34339507 (rare sugars review).

  6 yeni kenar, 4 yeni dugum, matris v83. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "30326587": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "41245416": [("mek:istah_davranis", "EVIDENCE_LINK")],
    "41057614": [("mek:istah_davranis", "EVIDENCE_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK")],
    "34339507": [("mek:istah_davranis", "REVIEW_LINK")],
}
BRIDGES = [
    ("mek:istah_davranis", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK",
     "41057614: sweetener substitution changed ad libitum intake and gut microbiota in RCT"),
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
    with ((C / "VA146-kanonik-v71.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA147-celiski-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["absence_edge", "status_after_search", "evidence"])
        w.writerow(["NCT03032120 REGISTERED_NO_RESULTS -> istah", "KEPT", "no EPMC publication found for this orange-juice trial"])
        w.writerow(["PMID 26184340 NEAR_MISS_PROTOCOL -> istah", "KEPT", "perception-only study; behavioural follow-up 41245416 exists but does not change what 26184340 measured"])

    with (C / "VA147-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["30326587", "HUMAN (77)", "double-blind crossover: sucrose vs isomaltulose trifle; satiety VAS, energy intake, glucose 0/1/2h"])
        w.writerow(["41245416", "HUMAN", "willingness-to-pay for sugar-free labels; behavioural follow-up to perception work"])
        w.writerow(["41057614", "HUMAN RCT (341)", "SWEET: sweetener substitution, ad libitum intake, weight and gut microbiota at 1 year"])
        w.writerow(["34339507", "HUMAN REVIEW", "50 controlled human trials of rare sugars, postprandial and longer-term"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA147")); added += 1
    for s, t, et, why in BRIDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA147")); added += 1
    with (C / "VA147-kanonik-v72.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA146-matris-v82.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; appetite contradiction audited: both absence edges KEPT; "
                "human satiety/energy-intake and willingness-to-pay records added — VA147")
    with (C / "VA147-matris-v83.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA147-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "contradiction pairs (application 4)"])
        w.writerow(["target", "mek:istah_davranis"])
        w.writerow(["absence_edges_kept", 2])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_primary", "30326587;41245416;41057614"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"appetite audit: 2 absence edges KEPT, {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
