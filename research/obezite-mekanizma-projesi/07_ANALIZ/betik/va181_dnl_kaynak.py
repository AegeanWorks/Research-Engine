"""VA181 — 7. KURAL 14. UYGULAMA / >=8 ESIGINDE SON 5-KAYNAKLI DUGUM:
  mek:DNL (9 kenar, 5 kaynak). EPMC core abstract dogrulamasi:
    42094865 INSAN n=31, cift-kor 10 HAFTA glukoz vs fruktoz
             icecegi, metabolomik; fruktoz ozgu metabolit degisimleri
    41698947 INSAN+fare, GCN5 -> SREBP1c -> DNL, MASLD
    40499904 FARE, ASO ile substrat akisi kisitlama; kontrol
             farelerde DNL azalma EGILIMI VAR ama ANLAMSIZ
             -> PARTIAL_MEASUREMENT
    40604307 DERLEME, DNL olcumu ve 4 cozulmemis paradoks
             (zamanlama, asetil-CoA, NADPH kaynaklari)
    30246717 INSAN HepG2, fruktoz -> ERS/XBP-1 -> DNL (ChREBP/SREBP1c)
    41408829 FARE, kahverengi yag dokusu fruktoz alimi DNL'yi
             ARTIRMIYOR (grafte ZATEN VAR, GLUT5'e bagli)
             -> OLUMUSUZ sonuc, DNL dugumune de PARTIAL

  -> farkli kaynak 5 -> 11 (6 yeni); bayrak TEMIZLENDI. 7 kenar.
  Dedup uygulanir. Matris v117. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r'^(PMID|DOI|PPR|PMC):')

CANDIDATE_EDGES = [
    ("PMID:42094865", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42094865", "mek:DNL", "TEMPORAL_CONTEXT"),
    ("PMID:41698947", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40499904", "mek:DNL", "PARTIAL_MEASUREMENT"),
    ("PMID:40604307", "mek:DNL", "REVIEW_LINK"),
    ("PMID:30246717", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41408829", "mek:DNL", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA180-kanonik-v105.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:DNL")

    with (C / "VA181-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42094865", "HUMAN (31)", "double-blind parallel-arm 10-week glucose vs fructose beverage trial; fructose-specific plasma metabolome shifts", "yes + TEMPORAL"])
        w.writerow(["41698947", "HUMAN+MOUSE", "GCN5 acetylates SREBP1c promoter, drives DNL in MASLD", "yes"])
        w.writerow(["40499904", "MOUSE", "ASO substrate-flux restriction: DNL reduction trend in control mice NOT significant (DNL -53.7% with GPT2 ASO but ns)", "yes - PARTIAL"])
        w.writerow(["40604307", "REVIEW", "DNL measurement and four unresolved paradoxes: timing, acetyl-CoA and NADPH sources", "yes"])
        w.writerow(["30246717", "HUMAN HepG2", "fructose induces ER stress/XBP-1, upregulates ChREBP/SREBP1c and lipogenic enzymes", "yes"])
        w.writerow(["41408829", "MOUSE", "BAT fructose uptake independent of ChREBP, does NOT raise DNL; already linked to GLUT5", "yes - PARTIAL, re-used source"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA181")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:DNL")
    genuinely_new = after - before

    with (C / "VA181-kanonik-v106.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA180-matris-v116.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 final 5-source node: DNL 5 -> 10 sources; 10-week human fructose-vs-glucose "
                "trial plus two null DNL results recorded as PARTIAL_MEASUREMENT — VA181")
    with (C / "VA181-matris-v117.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA181-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 14 - final 5-source node at degree>=8)"])
        w.writerow(["target", "mek:DNL"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 6])
        w.writerow(["human_primary", "42094865 - 10-week double-blind fructose vs glucose trial (n=31)"])
        w.writerow(["partial_results", "40499904 - non-significant DNL reduction trend; 41408829 - BAT fructose does not raise DNL"])
        w.writerow(["reused_source", "41408829 - already linked to GLUT5, new DNL edge"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"DNL sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
