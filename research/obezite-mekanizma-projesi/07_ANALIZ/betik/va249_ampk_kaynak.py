"""VA249 — 7. KURAL 82. UYGULAMA: mek:AMPK (26 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli en dusuk mek grubunda AMPK (son hedef VA233).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39922455 2025 (Metabolism) — Fare Mat1a KO + hepatosit: ALDOB R173
             hipometilasyonu AMPK sinyalini degistiriyor; fruktoz
             GLUKOZDEN BAGIMSIZ AMPK'yi baskilayip lipit birikimini artirdi
             -> ANIMAL + PARTIAL (karaciger, genetik model).
    32492936 2020 (IJMS) — INSAN pankreas adaciklari + INS-1E: kronik
             fruktoz AMPK mRNA'sini DEGISTIRMEDI ama protein duzeyinde
             fasting-like aktivasyon verdi -> EVIDENCE + MEASUREMENT_ABSENT
             (transkript vs protein ayrimi).
    43103266 2026 (Tissue Cell) — Fare karaciger-ozgu FFAR2 KO: AMPK
             fosforilasyonu azaldi, ER stresi artti; AICAR kurtardi
             -> ANIMAL + PARTIAL (koruyucu yon, HFD+fruktoz, karaciger).

  -> farkli kaynak 20 -> 23; 6 kenar. K13 on-kayit: scratch/k13-va249.md.
  NOT: K5 aleyhte arama 32492936 (AMPK mRNA degismedi) ve 43103266
       (AMPK koruyucu yon) sonuclarini getirdi; 41525196/43030109/
       41775972/39403317 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+AMPK+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v185. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39922455", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:39922455", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:32492936", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:32492936", "mek:AMPK", "MEASUREMENT_ABSENT"),
    ("PMID:43103266", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:43103266", "mek:AMPK", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA248-kanonik-v173.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA249-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39922455", "MOUSE Mat1a-KO + primary hepatocytes 2025 (Metabolism)",
                    "ALDOB R173 hypomethylation favours active tetramer and higher AMPK activation; fructose inhibited AMPK independently of glucose and accelerated steatohepatitis in Mat1a-KO mice",
                    "yes - ANIMAL_MECHANISM + PARTIAL (liver, genetic model)"])
        w.writerow(["32492936", "HUMAN islets + INS-1E cells 2020 (IJMS)",
                    "3-day fructose 5.5 mM did NOT change AMPK mRNA or six subunit transcripts in human islets, but chronic fructose favoured a fasting-like phenotype at the protein level (pAMPK activation)",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT at transcript level"])
        w.writerow(["43103266", "MOUSE liver-specific FFAR2 KO 2026 (Tissue Cell)",
                    "high-fat/high-fructose diet; hepatic FFAR2 loss aggravated steatosis, lowered AMPK phosphorylation and raised ER stress; AICAR activation rescued the molecular changes",
                    "yes - ANIMAL_MECHANISM + PARTIAL (protective direction, liver)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA249")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA249-kanonik-v174.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA248-matris-v184.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 82: AMPK 20 -> 23 sources; ALDOB methylation sets fructose-driven AMPK suppression, human islets show protein activation without transcript change, and hepatic FFAR2 loss lowers AMPK with AICAR rescue — VA249")
    with (C / "VA249-matris-v185.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA249-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 82)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "32492936 chronic fructose did not change AMPK mRNA or subunit transcripts in human islets; MEASUREMENT_ABSENT at transcript level"])
        w.writerow(["human_evidence", "32492936 human islets, but pancreatic not hypothalamic and no appetite/leptin outcome"])
        w.writerow(["partial", "39922455 liver genetic model; 43103266 protective direction with HFD+fructose"])
        w.writerow(["already_in_graph", "41525196, 43030109, 41775972, 39403317 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic AMPK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
