"""VA154 — ZAYIF-MERKEZ KURALI 4. UYGULAMA: mek:ürik_asit (8, 0 fulltext).
  5 kayit dogrulandi, 7 kenar eklendi:
    41323133 7 klinik calismanin meta-analizi, fruktozlu sekerler
             ve urik asit sonucu (7 saat - 49 gun)
    42930531 insan urat transportomu, UOX pseudogenizasyonu
    43032500 insan kohort n=5643, UPF ve serum urik asit
    42513352 insan n=370, obezite/hipertansiyon ve urik asit
    42724211 insan n=1312, agir metal karmasi -> hiperurisemi,
             insulin direnci araciligi

  7 yeni kenar, 5 yeni dugum, matris v90. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

VERIFIED = {
    "41323133": [("mek:ürik_asit", "EVIDENCE_LINK"), ("mek:fruktoz", "EVIDENCE_LINK")],
    "42930531": [("mek:ürik_asit", "REVIEW_LINK"), ("mek:fruktoz", "REVIEW_LINK")],
    "43032500": [("mek:ürik_asit", "EVIDENCE_LINK")],
    "42513352": [("mek:ürik_asit", "EVIDENCE_LINK")],
    "42724211": [("mek:ürik_asit", "EVIDENCE_LINK")],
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
    with ((C / "VA153-kanonik-v78.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    with (C / "VA154-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["41323133", "META-ANALYSIS (7 trials)", "fructose/F-G/honey/sucrose vs comparators, 7h-49d; uric acid outcome"])
        w.writerow(["42930531", "HUMAN REVIEW", "urate transportosome; UOX pseudogenization, fructose-driven lipid deposition"])
        w.writerow(["43032500", "HUMAN (5643)", "ultra-processed food intake and serum uric acid; Tehran cohort"])
        w.writerow(["42513352", "HUMAN (370)", "obesity/hypertension as determinants of serum uric acid"])
        w.writerow(["42724211", "HUMAN (1312)", "heavy-metal mixture -> hyperuricemia; insulin resistance (TyG) mediation"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for pmid, links in VERIFIED.items():
        for tgt, et in links:
            key = ("PMID:" + pmid, tgt, et)
            if key not in existing:
                canon.append(dict(source=key[0], target=key[1], edge_type=et, origin="VA154")); added += 1
    with (C / "VA154-kanonik-v79.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA153-matris-v89.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; uric-acid hub: 7-trial meta-analysis and 3 human cohorts "
                "(n=5643/370/1312) added — VA154")
    with (C / "VA154-matris-v90.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA154-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "weak-evidence hub (application 4)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["verified_records", len(VERIFIED)])
        w.writerow(["human_cohorts", "43032500(5643);42513352(370);42724211(1312)"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"uric-acid hub: {len(VERIFIED)} verified, edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
