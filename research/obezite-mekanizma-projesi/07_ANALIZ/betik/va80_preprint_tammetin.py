"""VA80 — Qeios KHK-Poliyol preprint'inin TAM METNI dogrulandi (DOI
10.32388/r2nfg9 -> qeios.com/read/R2NFG9). Hipotez olarak siniflandirildi,
3 HYPOTHESIS_LINK kenari eklendi; onceki PREPRINT_MECHANISM kenari
yukseltildi. OpenAlex cited-by rotalari 429 (gunluk anahtarsiz butce
tukendi — API key gerekiyor) olarak kaydedildi.

Matris v16 uretilir. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFICATION = [
    dict(claim="KHK = unregulated stoichiometric ATP/Pi sink; dietary AND endogenous fructose converge",
         section="1.4, 3.1", tier="ESTABLISHED (KHK ADP/AMP/urate arm)", evidence="Section 3.1 / Fig 1"),
    dict(claim="Human brain synthesizes fructose from glucose via polyol pathway (AR -> sorbitol -> SDH)",
         section="3.2", tier="CITED PRIMARY (PMID 28239653, 13C NMR)", evidence="Section 3.2, ref [8]"),
    dict(claim="Hypothalamic polyol flux creates localized endogenous fructose pulses -> endocrine triage",
         section="3.2, 4.3", tier="HYPOTHESIZED (tier 3)", evidence="Section 3.8 confidence tiers"),
    dict(claim="Whether postprandial normoglycemic excursions meaningfully impair hypothalamic energy sensing",
         section="3.2", tier="OPEN EMPIRICAL QUESTION", evidence="verbatim: 'remains an open empirical question'"),
    dict(claim="Leptin / same-protocol human triad measurement", section="(absent)", tier="NOT MEASURED",
         evidence="no leptin arm; hypothesis paper, no primary protocol"),
    dict(claim="Model scope limitation", section="6.3", tier="SELF-LIMITED",
         evidence="'high-leverage energetic amplifier ... not the sole cause'; KHK-independent failures exist"),
]

OPENALEX = [
    dict(route="api.openalex.org/works?filter=cites:W1854089373", result="HTTP 429", verdict="RATE_LIMIT"),
    dict(route="...&mailto=research@example.org (polite pool)", result="HTTP 429", verdict="RATE_LIMIT"),
    dict(route="r.jina.ai reader cache of the same URL", result="HTTP 429 + explicit message",
         verdict="BLOCKED_ON_CREDENTIAL",
         note="keyless daily budget exhausted, resets midnight UTC; free API key required (user-provided)"),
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
    with (C / "VA80-preprint-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["claim","section","tier","evidence"])
        w.writeheader(); w.writerows(VERIFICATION)
    with (C / "VA80-openalex-durum.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["route","result","verdict","note"])
        w.writeheader(); w.writerows(OPENALEX)

    with ((C / "VA79-kanonik-v6.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    # tam metin dogrulandigi icin onceki kenari yukselt
    for e in canon:
        if e["source"] == "PPR:1155779" and e["target"] == "mek:fruktoz":
            e["edge_type"] = "HYPOTHESIS_LINK"
            e["origin"] = "VA80"
    targets = [("mek:hipotalamus", "hipotalamik poliol -> icsel fruktoz (tier 3 hipotez)"),
               ("iddia:2263", "preprint'in acik empirik sorusu = projenin merkezi boslugu")]
    for tgt, _ in targets:
        key = ("PPR:1155779", tgt, "HYPOTHESIS_LINK")
        if key not in {(e["source"], e["target"], e["edge_type"]) for e in canon}:
            canon.append(dict(source=key[0], target=key[1], edge_type=key[2], origin="VA80"))
    with (C / "VA80-kanonik-v7.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source","target","edge_type","origin"])
        w.writeheader(); w.writerows(canon)

    adj = defaultdict(set)
    for e in canon:
        adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
    bet = brandes(adj)
    rk = sorted(adj, key=lambda v: (-bet[v], v))

    cols = ["claim","pmid","primary_component","CNS-fruktoz/poliyol","istah-ornegi",
            "leptin-veya-ogl-Ahormon","same_protocol_triad","supporting_communities"]
    with ((C / "VA79-matris-v15.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = ("TRIAD_EVIDENCE; SS/EPMC differenced; "
                                           "Qeios KHK-polyol preprint = HYPOTHESIS (VA80)")
    with (C / "VA80-matris-v16.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA80-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric","value"])
        w.writerow(["preprint_fulltext_verified","yes (qeios.com/read/R2NFG9)"])
        w.writerow(["preprint_verdict","HYPOTHESIS — no primary triad measurement"])
        w.writerow(["openalex_blocker","keyless daily budget exhausted -> API key needed"])
        w.writerow(["hypothesis_links",3])
        w.writerow(["canonical_edges",len(canon)]); w.writerow(["map_nodes",len(adj)])
        w.writerow(["triad_cell","FILLED — PMID 25941364"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print("Qeios preprint full text verified: HYPOTHESIS, no triad measurement")
    print(f"canonical {len(canon)} edges / {len(adj)} nodes")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
