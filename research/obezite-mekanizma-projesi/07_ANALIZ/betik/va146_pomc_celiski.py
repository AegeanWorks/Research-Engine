"""VA146 — CELISKI KURALI 3. UYGULAMA: mek:POMC-AgRP (4+/1-).
  Absans kenari iddia:2250'den: ALDOLAZ/G3BP1 beta-hucre
  kondensatlari; kayit acikca 'Pankreas beta-hucre, hipotalamus
  degil ... aktarim yok (K12e)' diyor. Yani absans kenari DOGRU,
  cakisma YANLIS POZITIF. 'aldolase G3BP1 POMC AgRP hypothalamus'
  aramasi 0 sonuc verdi -> transfer yok.

  Yeni dogrulamalar POMC-AgRP'yi bagirsak-BBB-mikroglia-leptin
  agina bagladi:
    42942979, 42941247, 41978183, 41897931

  12 yeni kenar, 4 yeni dugum, matris v82. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "42942979": [("mek:POMC-AgRP", "REVIEW_LINK"), ("mek:leptin", "REVIEW_LINK"),
                 ("mek:mikroglia", "REVIEW_LINK"), ("mek:BBB", "REVIEW_LINK"),
                 ("mek:bagirsak_beyin_ekseni", "REVIEW_LINK")],
    "42941247": [("mek:POMC-AgRP", "ANIMAL_MECHANISM"), ("mek:leptin", "ANIMAL_MECHANISM"),
                 ("mek:hipotalamus", "ANIMAL_MECHANISM")],
    "41978183": [("mek:hipotalamus", "REVIEW_LINK")],
    "41897931": [("mek:bagirsak_beyin_ekseni", "REVIEW_LINK"),
                 ("mek:hipotalamus", "REVIEW_LINK"), ("mek:istah_davranis", "REVIEW_LINK")],
}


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
    with ((C / "VA145-kanonik-v70.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    have = set()
    for e in canon:
        have.add(e["source"]); have.add(e["target"])

    with (C / "VA146-celiski-cozum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["flag", "source", "finding", "verdict"])
        w.writerow(["MEASUREMENT_ABSENT from iddia:2250", "ledger claim 2250",
                    "aldolase/G3BP1 condensates are pancreatic beta-cell; claim text explicitly says 'hipotalamus degil, aktarim yok (K12e)'",
                    "FALSE POSITIVE — absence edge is CORRECT; no cross-tissue transfer"])
        w.writerow(["EPMC query 'aldolase G3BP1 POMC AgRP hypothalamus'", "OPEN_ACCESS:Y", "0 hits", "no aldolase/G3BP1-hypothalamic POMC record found"])

    with (C / "VA146-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42942979", "REVIEW", "dysbiosis -> microglia/astrocyte activation, impaired leptin/insulin, disrupted POMC and AgRP/NPY, BBB integrity"])
        w.writerow(["42941247", "RAT", "HFD+quercetin: hypothalamic m6A/leptin-insulin/melanocortin transcription panel"])
        w.writerow(["41978183", "REVIEW", "SCN light-entrainable vs food-entrainable clocks"])
        w.writerow(["41897931", "REVIEW", "SCFAs regulate hypothalamic feeding centres via receptor, epigenetic and neuroimmune pathways"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA146")); added += 1
    with (C / "VA146-kanonik-v71.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA145-matris-v81.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; POMC-AgRP contradiction was a FALSE POSITIVE (beta-cell claim, K12e "
                "transfer explicitly forbidden); new gut-BBB-microglia-leptin POMC links — VA146")
    with (C / "VA146-matris-v82.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA146-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "contradiction pairs (application 3)"])
        w.writerow(["target", "mek:POMC-AgRP"])
        w.writerow(["verdict", "FALSE POSITIVE — absence edge correct, cross-tissue transfer forbidden"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["zero_hit_query", "aldolase G3BP1 POMC AgRP hypothalamus"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("POMC-AgRP flag = FALSE POSITIVE (beta-cell claim; K12e forbids transfer)")
    print(f"edges +{added} -> {len(canon)}; nodes {len(adj)}; components={len(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
