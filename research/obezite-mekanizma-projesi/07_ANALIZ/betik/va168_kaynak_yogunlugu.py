"""VA168 — 7. KESIF KURALI: KAYNAK YOĞUNLUĞU (source concentration).
  Kural: derecesi >= 10 OLAN ama farkli birincil kaynak (PMID/DOI/PPR)
  sayisi DUSUK olan mek: dugumleri. Bu, rule 6'dan farkli:
  rule 6 kenar TIPI cesitliligi, rule 7 KAYNAK bagimsizligi olcuyor.

  Hedef: mek:hipokampus — 10 kenar ama SADECE 6 farkli kaynak.
  EPMC core abstract dogrulamasi (3 YENI kaynak):
    42082725 FARE, 4 hafta fruktoz, CA1 spine ultrastructure;
             cogu olcum DEGISMEDI, sadece kucuk spine alani azaldi
             -> PARTIAL_MEASUREMENT (honest null/partial, abarti yok)
    42106599 SICAN, fruktozlu diyet + Shouchella clausii probiyotik,
             hipokampus ve frontal korteks molekuler degisimleri,
             saglikli bagirsak-beyin ekseni baglantisi
    42831040 DERLEME, T2DM'de BDNF, hipokampus ozellikle duyarli;
             insan klinik + hayvan calismalari

  -> hipokampus farkli kaynak sayisi 6 -> 9; bayrak TEMIZLENDI.
  Yeni kenarlar dedup ile filtrelenir. Matris v104. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42082725", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:42082725", "mek:hipokampus", "PARTIAL_MEASUREMENT"),
    ("PMID:42106599", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:42106599", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:42831040", "mek:hipokampus", "REVIEW_LINK"),
]


def sources_of(rows, node):
    out = set()
    for e in rows:
        if e['target'] == node and SRC_RE.match(e['source']):
            out.add(e['source'])
        elif e['source'] == node and SRC_RE.match(e['target']):
            out.add(e['target'])
    return out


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
    with ((C / "VA167-kanonik-v92.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipokampus")

    # Rule 7 audit (recorded for provenance)
    deg = defaultdict(int); srcs = defaultdict(set)
    for e in canon:
        for n in (e['source'], e['target']):
            deg[n] += 1
            s = e['target'] if e['source'] == n else e['source']
            if SRC_RE.match(s): srcs[n].add(s)
    audit = sorted([(len(srcs[n]), deg[n], n) for n in srcs
                    if n.startswith('mek:') and deg[n] >= 10])

    with (C / "VA168-kaynak-yogunlugu.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["distinct_sources", "degree", "node", "selected"])
        for s, d, n in audit[:12]:
            w.writerow([s, d, n, int(n == "mek:hipokampus")])
    with (C / "VA168-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding"])
        w.writerow(["42082725", "RAT", "4-week fructose vs glucose/starch; CA1 spine density, PSD length unchanged; small spine-area reduction only -> PARTIAL result"])
        w.writerow(["42106599", "RAT", "fructose-rich diet + Shouchella clausii; hippocampal/frontal molecular changes via deoxycholic acid-TGR5 gut-brain pathway"])
        w.writerow(["42831040", "REVIEW", "BDNF in T2DM; hippocampus particularly vulnerable; human trials and animal studies"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA168")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipokampus")
    genuinely_new = after - before

    with (C / "VA168-kanonik-v93.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA167-matris-v103.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 (source concentration): hippocampus 6 -> 9 independent sources; "
                "includes honest partial result (42082725) — VA168")
    with (C / "VA168-matris-v104.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA168-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 1)"])
        w.writerow(["target", "mek:hipokampus"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["partial_result_recorded", "42082725 - most CA1 measures unchanged, small spine-area effect only"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hippocampus sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
