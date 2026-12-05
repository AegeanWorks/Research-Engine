"""VA219 — 7. KURAL 52. UYGULAMA: mek:ChREBP (23 kenar, 15 kaynak).
  Denetim SIFIRDAN; ChREBP 15 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    41983435 FARE, beta-hucre ChREBP KO; metabolik stres
             (S961/HFD) altinda proliferasyon, AMA GEBELIKTE
             prolifere etmiyor -> BAGIM/AYRIM
    42060612 INSAN LUAD hucre, ChREBP-alfa/beta izoformlari,
             dominant-negatif ChREBP koloni/migrasyonu azaltiyor
    40725179 FARE DEN karaciger, 4/12/36 HAFTA; sistemik ve
             hepatosit-spesifik ChREBP KO, izoformlar

  -> farkli kaynak 15 -> 18; bayrak TEMIZLENDI. 5 kenar.
  NOT: 41983435 ve 40725179 kosullu/bolgesel KO -> KISMI
       sonuc, PARTIAL_MEASUREMENT ile kaydedildi.
  NOT: ilac/kancer baglami, §A.4 tedavi onerisi DEGIL.
  Dedup uygulanir. Matris v155. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:41983435", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:41983435", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:42060612", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:40725179", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:40725179", "mek:ChREBP", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA218-kanonik-v143.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA219-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41983435", "MOUSE", "beta-cell ChREBP KO: proliferation under metabolic stress but NOT in pregnancy-induced expansion", "yes - ANIMAL + PARTIAL"])
        w.writerow(["42060612", "HUMAN LUAD cells", "ChREBP-alpha/beta isoforms; dominant-negative ChREBP reduces colony formation and migration", "yes"])
        w.writerow(["40725179", "MOUSE DEN model", "4/12/36-week time course: systemic vs hepatocyte-specific ChREBP KO in hepatocarcinogenesis", "yes + TEMPORAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA219")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA219-kanonik-v144.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA218-matris-v154.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 52: ChREBP 15 -> 18 sources; beta-cell context dissociation "
                "stored as PARTIAL, LUAD isoforms and 4/12/36-week liver time course — VA219")
    with (C / "VA219-matris-v155.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA219-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 52)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["partial", "41983435 - ChREBP drives beta-cell proliferation under stress but not in pregnancy"])
        w.writerow(["temporal", "40725179 - 4/12/36-week DEN hepatocarcinogenesis time course"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
