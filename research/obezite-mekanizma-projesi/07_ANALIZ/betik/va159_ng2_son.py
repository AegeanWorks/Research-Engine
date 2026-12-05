"""VA159 — ZAYIF-MERKEZ KURALI 9. VE SON UYGULAMA: mek:NG2_glia (5, 0 fulltext).
  4 kayit dogrulandi, 10 kenar eklendi:
    PPR911489 (bioRxiv preprint) eriskin oligodendrogenezi ME
             blood-hypothalamus bariyerini ADAMTS4 ile yeniden
             modelleyip ARH glukoz algisini kontrol ediyor
    39325695 Sox3 null farelerde ME NG2-glia degisimi + guts mikrobiyotasi
    35966104 ME glia hucreleri (OPC, tanycit) glukoz VE LEPTIN tasiyor
    41974704 POMC-lineage TOX3 / PTEN-AKT, enerji dengesi

  10 yeni kenar, 4 yeni dugum, matris v95. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "PPR911489": [("mek:NG2_glia", "PREPRINT_MECHANISM"),
                  ("mek:BBB", "PREPRINT_MECHANISM"),
                  ("mek:hipotalamus", "PREPRINT_MECHANISM")],
    "39325695": [("mek:NG2_glia", "ANIMAL_MECHANISM"),
                 ("mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM")],
    "35966104": [("mek:NG2_glia", "REVIEW_LINK"), ("mek:tanycit", "REVIEW_LINK"),
                 ("mek:leptin", "REVIEW_LINK")],
    "41974704": [("mek:POMC-AgRP", "ANIMAL_MECHANISM"),
                 ("mek:istah_davranis", "ANIMAL_MECHANISM")],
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
    with ((C / "VA158-kanonik-v83.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA159-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "type", "finding"])
        w.writerow(["PPR911489", "PREPRINT (bioRxiv)", "adult oligodendrogenesis remodels ME blood-hypothalamus barrier via ADAMTS4, gating arcuate glucose sensing"])
        w.writerow(["39325695", "MOUSE", "Sox3-null: altered ME NG2-glia renewal; influenced by aspirin and gut microbiota"])
        w.writerow(["35966104", "REVIEW", "median eminence OPCs and tanycytes sense/transport glucose and leptin"])
        w.writerow(["41974704", "MOUSE", "TOX3 in hypothalamic POMC-lineage cells regulates energy balance via PTEN-AKT"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, links in VERIFIED.items():
        node = "PPR:PPR911489" if src == "PPR911489" else "PMID:" + src
        for tgt, et in links:
            key = (node, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA159")); added += 1
    with (C / "VA159-kanonik-v84.csv").open("w", encoding="utf-8", newline="") as f:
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

    # ucuncu kuralin tukenip tukenmedigini yeniden olc
    fv = defaultdict(int)
    for e in canon:
        for n in (e['source'], e['target']):
            if e['edge_type'] == 'FULLTEXT_VERIFIED': fv[n] += 1
    remaining = sorted([(len(adj[n]), n) for n in adj
                        if n.startswith('mek:') and len(adj[n]) >= 5 and fv[n] == 0], reverse=True)

    cols = ["claim", "pmid", "primary_component", "CNS-fruktoz/poliyol", "istah-ornegi",
            "leptin-veya-ogl-Ahormon", "same_protocol_triad", "supporting_communities"]
    with ((C / "VA158-matris-v94.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; NG2-glia/OPC layer closes weak-hub rule: oligodendrogenesis gates "
                "hypothalamic glucose sensing at the blood-hypothalamus barrier — VA159")
    with (C / "VA159-matris-v95.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA159-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 9 — FINAL)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["preprint", "PPR911489 (bioRxiv, PREPRINT_MECHANISM)"])
        w.writerow(["remaining_weak_hubs", len(remaining)])
        w.writerow(["remaining_list", ";".join(n for _, n in remaining)])
        visited = {"mek:inflamasyon", "mek:bagirsak_beyin_ekseni", "mek:ürik_asit", "mek:fNIRS",
                   "mek:PET_beyin_metabolizma", "mek:CB1", "mek:STAT3", "mek:RS_fMRI", "mek:NG2_glia"}
        w.writerow(["all_remaining_previously_targeted", all(n in visited for _, n in remaining)])
        w.writerow(["rule_fixed_point", "applying the rule adds non-fulltext edges, so the zero-FULLTEXT_VERIFIED condition never clears"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2 hub: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("remaining weak hubs:", remaining)
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
