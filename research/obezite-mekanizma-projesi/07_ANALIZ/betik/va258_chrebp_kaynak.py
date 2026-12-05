"""VA258 — 7. KURAL 91. UYGULAMA: mek:ChREBP (28 kenar, 21 kaynak).
  Denetim SIFIRDAN; 21 kaynakli mek grubunda ChREBP (son hedef VA239).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39518998 2024 (IJMS) — FARE ChREBP KO: bobrekte tumorsupresif etki;
             KO diyabetik farelerde CCT ve tümor daha erken/ Sik,
             diyabetik olmayan KO farelerde spontan renal tümor
             -> ANIMAL + PARTIAL (beklenmeyen koruyucu yon).
    38101397 2024 (Cell Metab) — INSAN GWAS + fare: GCKR-reduksiyon stresi
             ChREBP'yi aktive ediyor, hepatik yag/FGF21/acilgliserol
             ozelliklerini uretiyor; signature insanda bariatrik cerrahi
             sonrasi azaliyor -> EVIDENCE + PARTIAL + FGF21 koprusu.
    29107286 2017 (Mol Metab) — FARE karaciger-ozgu ChREBP KO: glukoz
             infuzyon orani chow'da %25, HFD'de %33 dusuk; hepatik
             ChREBP insulin duyarliligi icin KORUYUCU -> ANIMAL + PARTIAL.

  -> farkli kaynak 21 -> 24; 7 kenar. K13 on-kayit: scratch/k13-va258.md.
  NOT: K5 aleyhte arama 39518998 (tumorsupresif) ve 29107286'yi getirdi;
       41973151/40076869/40725179 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+ChREBP+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v194. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39518998", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:39518998", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:38101397", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:38101397", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:38101397", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:29107286", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:29107286", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA257-kanonik-v182.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA258-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39518998", "MOUSE ChREBP knockout 2024 (IJMS)",
                    "unexpected tumour-suppressive role: ChREBP-KO diabetic mice developed clear-cell tubules more frequently and renal tumours earlier; spontaneous renal neoplasms appeared in non-diabetic KO but not wildtype; human ccRCC showed reduced ChREBP",
                    "yes - ANIMAL + PARTIAL (protective direction)"])
        w.writerow(["38101397", "HUMAN GWAS + mouse 2024 (Cell Metabolism)",
                    "GCKR/reductive stress activates ChREBP and drives hepatic fat, circulating FGF21 and acylglycerols; signature upregulated in human fatty liver and downregulated after bariatric surgery",
                    "yes - EVIDENCE + PARTIAL + FGF21 bridge"])
        w.writerow(["29107286", "MOUSE liver-specific ChREBP KO 2017 (Mol Metab)",
                    "glucose infusion rate during hyperinsulinaemic-euglycaemic clamp was 25% lower on chow and 33% lower on high-fat diet; hepatic ChREBP concluded protective for insulin sensitivity and glucose homeostasis",
                    "yes - ANIMAL + PARTIAL (protective direction)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA258")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA258-kanonik-v183.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA257-matris-v193.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 91: ChREBP 21 -> 24 sources; knockout reveals unexpected tumour-suppressive and insulin-protective roles, GCKR-reductive stress drives human traits with FGF21, and bariatric surgery lowers the signature — VA258")
    with (C / "VA258-matris-v194.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA258-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 91)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "39518998 ChREBP KO promotes renal tumours; 29107286 liver ChREBP KO impairs insulin sensitivity - ChREBP can be protective"])
        w.writerow(["human_evidence", "38101397 GCKR/reductive-stress signature in human fatty liver, lowered after bariatric surgery"])
        w.writerow(["bridges", "38101397 -> FGF21 (circulating FGF21 measured)"])
        w.writerow(["already_in_graph", "41973151, 40076869, 40725179 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic ChREBP + fructose + appetite/leptin measurement"])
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
