"""VA244 — 7. KURAL 77. UYGULAMA: mek:KHK (25 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli kalan mek grubunda KHK (son hedef VA225).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42844400 2026 (Nat Metab) — INSAN n=15 MASLD, 6 hafta PF-06835919
             randomize plasebo crossover: hepatik insulin duyarliligi ve
             intrahepatik lipid iyilesti AMA kilo degismedi -> EVIDENCE + PARTIAL.
    43094694 2026 (Front Nephrol) — INSAN 24 bobrek biyopsisi + kemirgen:
             KHK-C/KHK protein ve mRNA CKD'de BEKLENENIN TERSINE azaldi
             -> PARTIAL (hipotez yanlisi, koruyucu adaptasyon olabilir).
    42336330 2026 (J Nutr Biochem) — FARE barsak-ozgu Khk delesyonu %20
             fruktozda MetS'i azaltti; urik asit uretimi azaldi
             -> ANIMAL + PARTIAL (barsak/karaciger/bobrek) + urik asit koprusu.

  -> farkli kaynak 19 -> 22; 6 kenar. K13 on-kayit: scratch/k13-va244.md.
  NOT: 40358849 ve 42178306 zaten grafikte; tekrar sayilmadi.
  NOT: insan+hipotalamus+KHK+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v180. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42844400", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:42844400", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:43094694", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:42336330", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:42336330", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:42336330", "mek:ürik_asit", "EVIDENCE_LINK"),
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
    with ((C / "VA243-kanonik-v168.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA244-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42844400", "HUMAN n=15 MASLD crossover RCT 2026 (Nat Metab)",
                    "6-week PF-06835919 KHK inhibition improved hepatic insulin sensitivity, lowered intrahepatic lipid and saturated fatty acids, improved glucose disposal and nocturnal fat oxidation; body weight UNCHANGED",
                    "yes - EVIDENCE + PARTIAL (small human trial, liver compartment)"])
        w.writerow(["43094694", "HUMAN 24 kidney biopsies + RODENTS 2026 (Front Nephrol)",
                    "hypothesis predicted KHK-C upregulation in CKD; instead KHK protein and mRNA were significantly DECREASED in adenine-treated rats and in human kidney biopsies; KHK correlated positively with creatinine clearance",
                    "yes - PARTIAL (hypothesis falsified; contrary direction)"])
        w.writerow(["42336330", "MOUSE intestine-specific Khk deletion 2026 (J Nutr Biochem)",
                    "20% fructose drinking water; intestinal Khk deletion reduced hepatic steatosis/liver injury, improved glucose/insulin resistance and barrier integrity, lowered uric acid production across gut-liver-kidney axis, preserved jejunal zinc",
                    "yes - ANIMAL + PARTIAL (peripheral) + uric-acid bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA244")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA244-kanonik-v169.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA243-matris-v179.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 77: KHK 19 -> 22 sources; human crossover inhibitor trial improves liver insulin sensitivity without weight change, human CKD kidneys show KHK DOWN not up, and intestine-specific deletion lowers uric acid — VA244")
    with (C / "VA244-matris-v180.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA244-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 77)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_evidence", "42844400 n=15 inhibitor RCT; 43094694 human kidney biopsies; neither measures brain/appetite"])
        w.writerow(["contrary_direction", "43094694 KHK decreased in CKD, opposite to the stated hypothesis"])
        w.writerow(["boundary", "42336330 intestine-specific deletion; peripheral gut-liver-kidney, not CNS"])
        w.writerow(["already_in_graph", "40358849 and 42178306 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
