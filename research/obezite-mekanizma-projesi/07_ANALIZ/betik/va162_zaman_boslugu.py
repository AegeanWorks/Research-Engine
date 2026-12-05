"""VA162 — 5. KESIF KURALI: en yuksek dereceli, TEMPORAL_CONTEXT'siz dugum.
  Hedef: mek:hipotalamus (derece 84, 0 zaman kenari).
  4 kayit dogrulandi, 10 kenar eklendi:
    42002224 AgRP noron aktivitesi (fiber photometry) + arteriyel
             glukoz, OG oncesi/sonrasi; IKI FONKSIYONEL FAZ
    42345444 HFD 1/3/14/28 gun, hipotalamik kemokin profili
    42258747 insan fMRI, 5 DAKIKA ICINDE hipotalamik baskilanma
    42581816 yemek zamanlamasi review

  -> hipotalamus ZAMAN kenari kazandi; kural bayragi TEMIZLENDI.

  10 yeni kenar, 3 yeni dugum, matris v98. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

NEW_EDGES = [
    ("PMID:42002224", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42002224", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42002224", "mek:hipotalamus", "TEMPORAL_CONTEXT"),
    ("PMID:42002224", "mek:POMC-AgRP", "TEMPORAL_CONTEXT"),
    ("PMID:42345444", "mek:hipotalamus", "ANIMAL_MECHANISM"),
    ("PMID:42345444", "mek:inflamasyon", "ANIMAL_MECHANISM"),
    ("PMID:42345444", "mek:hipotalamus", "TEMPORAL_CONTEXT"),
    ("PMID:42258747", "mek:hipotalamus", "TEMPORAL_CONTEXT"),
    ("PMID:42581816", "mek:istah_davranis", "REVIEW_LINK"),
    ("PMID:42581816", "mek:istah_davranis", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA161-kanonik-v86.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    def temp_count(rows, node):
        return sum(1 for e in rows if e['edge_type'] == 'TEMPORAL_CONTEXT' and node in (e['source'], e['target']))
    before = temp_count(canon, "mek:hipotalamus")

    with (C / "VA162-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42002224", "MOUSE", "AgRP photometry + arterial glucose before/after oral glucose; two functional phases, anticipatory phase predicts glycaemia"])
        w.writerow(["42345444", "MOUSE", "HFD for 1/3/14/28 days: hypothalamic chemokine profile evolves with duration and sex"])
        w.writerow(["42258747", "HUMAN (41)", "intranasal insulin fMRI: posterior hypothalamic signal suppressed within 5 min in controls, not T2D"])
        w.writerow(["42581816", "REVIEW", "timing of food intake impacts cardiovascular and neuroendocrine physiology"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in NEW_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA162")); added += 1
    after = temp_count(canon, "mek:hipotalamus")

    with (C / "VA162-kanonik-v87.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA161-matris-v97.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 5: hypothalamic temporal gap closed — AgRP two-phase glucose "
                "tracking, 1/3/14/28-day chemokine course, human 5-min insulin fMRI — VA162")
    with (C / "VA162-matris-v98.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA162-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "highest-degree mek node with zero TEMPORAL_CONTEXT"])
        w.writerow(["target", "mek:hipotalamus"])
        w.writerow(["temporal_edges_before", before])
        w.writerow(["temporal_edges_after", after])
        w.writerow(["predicate_clearable", int(after > before)])
        w.writerow(["verified_records", 4])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hypothalamus TEMPORAL_CONTEXT {before} -> {after}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
