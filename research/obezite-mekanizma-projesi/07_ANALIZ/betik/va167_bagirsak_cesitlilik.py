"""VA167 — 6. KURAL 4. UYGULAMA: mek:bagirsak_beyin_ekseni (24 kenar, 3 tip).
  Mevcut tipler: ANIMAL_MECHANISM, EVIDENCE_LINK, REVIEW_LINK
  Eksik: TEMPORAL_CONTEXT, FULLTEXT_VERIFIED
  EPMC core abstract dogrulamasi (hepsi ACIK ZAMAN TASARIMI):
    42997298 FARE, HFD 8 HAFTA + son 4 hafta mudahale, s-Siglec-9+egzersiz,
             depresif davranis + gut-brain degisimi, birincil mikroglia
    43034441 SISTEMATIK DERLEME, GLP-1/GLP-2 beslenme durumlarinda
             (besli/postprandial vs ac vs aglik) etkiler, insan/hayvan ayrimi
    42380611 FARE, 7 HAFTA glifosat maruziyeti, mikrobiyota/baryer/
             davranis, mikrobiyota transferi ile nedensellik

  -> bagirsak_beyin TEMPORAL_CONTEXT kazandi; 3 -> 4 tip; bayrak TEMIZLENDI.
  NOT: tam metin okumasi yapilmadi, FULLTEXT_VERIFIED eklenmedi — iddia edilmeyen
       seyi eklemek dogru degil. Core abstract zaman tasarimi icin yeterli.

  Yeni kenarlar dedup ile filtrelenir. Matris v103. Ledger'a YAZMAZ.
"""
import csv
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"

CANDIDATE_EDGES = [
    ("PMID:42997298", "mek:bagirsak_beyin_ekseni", "TEMPORAL_CONTEXT"),
    ("PMID:43034441", "mek:bagirsak_beyin_ekseni", "TEMPORAL_CONTEXT"),
    ("PMID:42380611", "mek:bagirsak_beyin_ekseni", "TEMPORAL_CONTEXT"),
    ("PMID:42997298", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:43034441", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42380611", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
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
    with ((C / "VA166-kanonik-v91.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    def types_of(node):
        return {e['edge_type'] for e in canon if node in (e['source'], e['target'])}
    before = types_of("mek:bagirsak_beyin_ekseni")

    with (C / "VA167-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42997298", "MOUSE", "HFD 8 weeks + interventions final 4 weeks; s-Siglec-9 + exercise; depressive-like behaviour and gut-brain changes"])
        w.writerow(["43034441", "REVIEW", "GLP-1/GLP-2 metabolic effects across fed, fasting and starvation states; human vs animal evidence separated"])
        w.writerow(["42380611", "MOUSE", "7-week glyphosate exposure; microbiota, gut barrier, behaviour; causality via microbiota transfer"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA167")); added += 1
            existing.add((s, t, et))
    after = types_of("mek:bagirsak_beyin_ekseni")

    with (C / "VA167-kanonik-v92.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA166-matris-v102.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; monoculture rule 4: gut-brain axis gains temporal design evidence — "
                "8+4-week HFD, fed/fasting/starvation GLP states, 7-week exposure — VA167")
    with (C / "VA167-matris-v103.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA167-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "evidence monoculture (application 4)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["edge_types_before", ";".join(sorted(before))])
        w.writerow(["edge_types_after", ";".join(sorted(after))])
        w.writerow(["predicate_clearable", int(len(after) > len(before))])
        w.writerow(["verified_records", 3])
        w.writerow(["not_attached", "FULLTEXT_VERIFIED not added - full text not read this turn, core abstract only"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"gut-brain types {len(before)} -> {len(after)}; edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
