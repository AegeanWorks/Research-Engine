"""VA230 — 7. KURAL 63. UYGULAMA: mek:CB1 (21 kenar, 17 kaynak).
  Denetim SIFIRDAN; CB1 en dusuk kaynakli dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    36499556 SIÇAN DISI, tekrarlayan bing yeme; hipotalamik
             CB1 gen ifadesi ARTMIŞ, DNA metilasyonu azalmiş
    25352999 FARE VMN SF1 nöronlarinda CB1 silinmesi:
             chow'da adipozite azaliyor, HFD'de LEPTIN
             DIRENCİ yapiyor -> DIYETE BAGLI ZIT SONUC
    42414306 INSAN plak + FARE, endotelyal CB1,
             periferik antagonizm; etki DISILARDA daha guclu

  -> farkli kaynak 17 -> 20; bayrak TEMIZLENDI. 7 kenar.
  NOT: 25352999 ayni manipulasyon chow'da koruyucu, HFD'de
       zararli -> PARTIAL_MEASUREMENT + leptin dugumune KOPRU.
  NOT: 36499556 ve 42414306 CINSIYET boyutu -> PARTIAL.
  NOT: antagonist/ilaç mekanizmasi, §A.4 tedavi onerisi DEGIL.
  NOT: 42414306 damar/perifer; merkezi iddiya dolayli.
  Dedup uygulanir. Matris v166. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:36499556", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:36499556", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:25352999", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:25352999", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:25352999", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:42414306", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42414306", "mek:CB1", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA229-kanonik-v154.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA230-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["36499556", "RAT female", "recurrent binge eating upregulates hypothalamic CB1 and endocannabinoid enzymes with reduced DNA methylation", "yes - PARTIAL (sex/epigenetic)"])
        w.writerow(["25352999", "MOUSE VMN SF1", "CB1 deletion lowers adiposity on chow but causes leptin resistance under high-fat diet - diet-dependent opposite outcomes", "yes - PARTIAL + leptin bridge"])
        w.writerow(["42414306", "HUMAN plaques + MOUSE", "endothelial CB1 promotes vascular inflammation; peripheral antagonism improves metabolic parameters, stronger in females", "yes - EVIDENCE + PARTIAL (sex)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA230")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA230-kanonik-v155.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA229-matris-v165.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 63: CB1 17 -> 20 sources; diet-dependent opposite VMN effects "
                "with leptin bridge, female binge-eating epigenetic regulation and human vascular CB1 — VA230")
    with (C / "VA230-matris-v166.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA230-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 63)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["diet_dependence", "25352999 - same VMN CB1 deletion protective on chow but causes leptin resistance on HFD, PARTIAL"])
        w.writerow(["cross_node", "25352999 writes to CB1 and leptin nodes - VMN CB1 determines leptin action"])
        w.writerow(["sex_dimension", "36499556 female rats and 42414306 stronger effects in females"])
        w.writerow(["scope_note", "42414306 is vascular/peripheral — indirect link to central claim"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
