"""VA200 — 7. KURAL 33. UYGULAMA (200. TUR): mek:BBB (15 kenar, 13 kaynak).
  Denetim SIFIRDAN; BBB 13 kaynakli en dusuk dugum.
  EPMC HTTPS GET ile core abstract dogrulamasi, 3 YENI kaynak:
    40381494 FARE, AKUT HFD 1 SAAT SONRASINDA bolgesel BBB
             kacagi; dua kontrast ajan ve doksorubisin gecisi
             -> AKUT etki, TEMPORAL_CONTEXT
    41710590 FARE, YUKSEK GLISEMIK DIYET 12 HAFTA, hipokampal
             mikrovaskulatur transcriptomu, kurkumin modulasyonu
    42196588 FARE, insülin ve GLP-1 RA birbirlerinin BBB
             gecisini degistiriyor -> mekanizma, ilac onerisi DEGIL

  -> farkli kaynak 13 -> 16; bayrak TEMIZLENDI. 4 kenar.
  NOT: 40381494 akut (1 saat) vs VA179 kronik (21 gun) BBB —
       ZAMAN olcegi farki, TEMPORAL_CONTEXT ile kaydedildi.
  Dedup uygulanir. Matris v136. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40381494", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:40381494", "mek:BBB", "TEMPORAL_CONTEXT"),
    ("PMID:41710590", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:42196588", "mek:BBB", "EVIDENCE_LINK"),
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
    with ((C / "VA199-kanonik-v124.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:BBB")

    with (C / "VA200-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40381494", "MOUSE", "ACUTE high-fat high-sugar diet: region-specific BBB leakage within 1 HOUR, increased doxorubicin permeability", "yes + TEMPORAL"])
        w.writerow(["41710590", "MOUSE", "12-week high-glycaemic diet: hippocampal microvascular transcriptome, curcumin modulation", "yes"])
        w.writerow(["42196588", "MOUSE", "insulin and GLP-1 receptor agonists reciprocally alter each other's BBB transport", "yes - mechanism, not therapy advice"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA200")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:BBB")
    genuinely_new = after - before

    with (C / "VA200-kanonik-v125.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA199-matris-v135.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 33 (turn 200): BBB 13 -> 16 sources; acute 1-hour "
                "BBB leak adds a new time scale and insulin/incretin transport coupling — VA200")
    with (C / "VA200-matris-v136.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA200-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 33, turn 200)"])
        w.writerow(["target", "mek:BBB"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["time_scale", "40381494 - BBB leakage within 1 hour, acute vs chronic 21-day records"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"BBB sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
