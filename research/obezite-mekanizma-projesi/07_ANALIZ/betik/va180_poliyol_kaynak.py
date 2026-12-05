"""VA180 — 7. KURAL 13. UYGULAMA: mek:poliyol_yolu (9 kenar, 5 kaynak;
  bunlardan BIRI preprint DOI — hakemli bagimsiz kaynak az).
  EPMC core abstract dogrulamasi, 4 YENI kaynak — hepsi poliyol
  yolu enzimlerini dogrudan calisiyor:
    40973819 INSAN CRC hucre + fare, sekerli iceceklerdeki
             fruktoz+glukoz -> SORD TERS REAKSIYONU ile NAD+/NADH
             artisi, metastaz; POLIYOL YOLU FRUKTOZ'A BAGLI
    42548485 INSAN U87MG tumor, LDHA'nin sorbitol/fruktoz
             katalitik aktivitesi, dusuk SDH ekspresyonu
    41897445 INSAN noroblastoma, AKR1B1/SORD aktivasyonu,
             sorbitol birikimi, Sorbinil/rutin
    41154825 DERLEME, aldose reduktaz (AKR1B1) poliyol yolu
             ve EMT

  -> farkli kaynak 5 -> 9; bayrak TEMIZLENDI. 4 kenar.
  NOT: 4 kaynagin TUMU kanser/hucere modeli — norometabolik
       iddiaya dogrudan destek DEGIL, kapsam sinirli.
  Dedup uygulanir. Matris v116. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:40973819", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42548485", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41897445", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41154825", "mek:poliyol_yolu", "REVIEW_LINK"),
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
    with ((C / "VA179-kanonik-v104.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA180-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40973819", "HUMAN CRC + MOUSE", "SSB-like fructose+glucose raises NAD+/NADH via REVERSE sorbitol dehydrogenase reaction in polyol pathway; enhances metastasis", "yes - fructose-linked polyol mechanism"])
        w.writerow(["42548485", "HUMAN U87MG", "LDHA shows sorbitol/fructose catalytic activity, contributes to polyol metabolism under hypoxia with low SDH", "yes"])
        w.writerow(["41897445", "HUMAN neuroblastoma", "hyperglycaemia activates AKR1B1/SORD and sorbitol accumulation; Sorbinil/rutin tested", "yes"])
        w.writerow(["41154825", "REVIEW", "aldose reductase (AKR1B1) in polyol pathway and EMT", "yes"])
        w.writerow(["SCOPE", "NOTE", "all four new records are cancer/cell models - indirect support for the neuro-metabolic polyol claim", "scope limited"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA180")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA180-kanonik-v105.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA179-matris-v115.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 13: polyol pathway 5 -> 9 sources incl. 4 peer-reviewed "
                "records; SORD reverse-reaction links fructose to redox — but all cancer models, scope limited — VA180")
    with (C / "VA180-matris-v116.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA180-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 13, threshold>=8)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 4])
        w.writerow(["fructose_specific_record", "40973819 - SORD reverse reaction, NAD+/NADH shift from fructose+glucose"])
        w.writerow(["scope_limit", "all 4 new records are cancer/cell models, not neuro-metabolic in vivo"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"polyol sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
