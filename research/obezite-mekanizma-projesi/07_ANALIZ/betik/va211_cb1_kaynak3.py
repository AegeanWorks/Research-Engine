"""VA211 — 7. KURAL 44. UYGULAMA: mek:CB1 (18 kenar, 14 kaynak).
  Denetim SIFIRDAN; CB1 14 kaynakli en dusuk dugumlerden.
  EPMC HTTPS GET (tek kayit) dogrulamasi, 3 YENI kaynak:
    42559446 DERLEME, monoasilgliserol (MAG) CB1/CB2/GPR119
             ile etkilesimi; dokuzel metabolik roller:
             besin emilimi, iştah, obezite, glukoz/lipid
    42243316 INSAN UK Biobank + fare + omik, HIPERURISEMI
             CNR1 aracili iltihapla akut pankreatiti agravite
             -> URiK ASIT dugumuyle meşru kopru
    42589284 DERLEME, endokannabinoid immünomodulasyonda
             TERAPOTIK PARADOKS: CB1/CB2 anti-enflamatuar
             etkiler gecici immünosupresyona bagli

  -> farkli kaynak 14 -> 17; bayrak TEMIZLENDI. 4 kenar.
  NOT: 42243316 hem CB1 hem ürik_asit dugumune kenar yaziyor
       (VA196/VA206 gibi yerel hedef, kuresel etki).
  NOT: 42589284 'paradoks' kisimli sonuc -> PARTIAL_MEASUREMENT.
  Dedup uygulanir. Matris v147. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42559446", "mek:CB1", "REVIEW_LINK"),
    ("PMID:42243316", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42243316", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42589284", "mek:CB1", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA210-kanonik-v135.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA211-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42559446", "REVIEW", "monoacylglycerol interacts with CB1/CB2/GPR119; tissue-specific metabolic roles in nutrient absorption, appetite, obesity, glucose/lipid", "yes"])
        w.writerow(["42243316", "HUMAN UK Biobank + MOUSE", "hyperuricaemia aggravates acute pancreatitis via CNR1-mediated inflammatory signalling and gut-pancreas axis", "yes - CB1 and urate nodes"])
        w.writerow(["42589284", "REVIEW", "therapeutic paradox: endocannabinoid anti-inflammatory effects linked to transient immunosuppression; CB1 contributes", "yes - PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA211")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA211-kanonik-v136.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA210-matris-v146.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 44: CB1 14 -> 17 sources; MAG tissue roles, hyperuricaemia-CNR1 "
                "pancreatitis bridge to urate node, and therapeutic paradox as PARTIAL — VA211")
    with (C / "VA211-matris-v147.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA211-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 44)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["cross_node", "42243316 - writes edges to CB1 and urate nodes"])
        w.writerow(["partial", "42589284 - endocannabinoid therapeutic paradox stored as PARTIAL"])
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
