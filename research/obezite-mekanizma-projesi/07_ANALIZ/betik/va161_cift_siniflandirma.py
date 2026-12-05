"""VA161 — 4. KURALIN SINIRI: kalan 14 ciftin siniflandirmasi.
  EPMC dogrulamasi:
    31540870? hayir -> 33024433 ve 40089786 core abstract OKUNDU,
    IKisi de acik hipotez/derleme: HYPOTHESIS_LINK DOGRU, yukseltilemez.
    Qeios PPR1155779 VA80'de tam metin okundu, hipotez sentezi.
  -> 14 ciftin TUMU meşru hipotez/preprint; bayrak TEMIZLENEMEZ.
  Bu, VA160'da duzeltilen 3. kural sabit noktasinin 4. kuralda
  daha dar ama gercek bir sekli: hipotez ciftleri hipotez kalir.

  Yine de mekanizma kopruleri hakemli kaynakla destekleniyor:
    PMID 35385296 (VA144 dogrulamali) -> mek:poliyol_yolu
    hyperpolarized MRS ile KHK'ya ozgu F1P algilama

  2 yeni kenar, 0 yeni dugum, matris v97. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

HYP = {'HYPOTHESIS_LINK', 'PREPRINT_MECHANISM'}
NEW_EDGES = [
    ("PMID:35385296", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:35385296", "mek:endojen_fruktoz_yolu", "EVIDENCE_LINK"),
]
CORROBORATION = ("PMID 35385296: peer-reviewed hyperpolarised [2-13C]-fructose MRS detects "
                 "KHK-specific fructose-1-phosphate; corroborates the KHK-polyol axis claims of "
                 "the Qeios preprint without upgrading the preprint itself")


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
    with ((C / "VA160-kanonik-v85.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    types = defaultdict(set)
    for e in canon:
        types[frozenset((e["source"], e["target"]))].add(e["edge_type"])
    pairs = []
    for p, ts in types.items():
        if ts <= HYP:
            a, b = sorted(p)
            cls = "Qeios preprint (VA80 fulltext = hypothesis synthesis)" if any("PPR" in x or "r2nfg9" in x for x in p) else "peer-reviewed hypothesis/review"
            pairs.append((a, b, ",".join(sorted(ts)), cls))

    with (C / "VA161-cift-sinifi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["a", "b", "edge_types", "class", "verdict"])
        for a, b, ts, cls in pairs:
            w.writerow([a, b, ts, cls, "legitimate hypothesis/preprint — NOT upgradeable to evidence"])
    with (C / "VA161-dogrulama.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "verdict", "finding"])
        w.writerow(["33024433", "HYPOTHESIS_CONFIRMED", "cerebral fructose metabolism proposed as AD mechanism; no primary MRS measurement"])
        w.writerow(["40089786", "HYPOTHESIS_CONFIRMED", "question paper: do microglia metabolise fructose in AD? no primary measurement"])
        w.writerow(["35385296", "PEER_REVIEWED_EVIDENCE", CORROBORATION])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in NEW_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA161")); added += 1
    with (C / "VA161-kanonik-v86.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA160-matris-v96.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 4 limit: 14 remaining pairs are legitimate hypotheses; "
                "KHK-polyol corroborated by peer-reviewed F1P imaging — VA161")
    with (C / "VA161-matris-v97.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA161-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "unvalidated pairs (application 2)"])
        w.writerow(["pairs_classified", len(pairs)])
        w.writerow(["upgradeable_pairs", 0])
        w.writerow(["verified_papers", "33024433;40089786;35385296"])
        w.writerow(["corroboration", CORROBORATION])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"classified {len(pairs)} pairs; 0 upgradeable; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
