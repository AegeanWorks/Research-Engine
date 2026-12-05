"""VA292 — 7. KURAL 125. UYGULAMA: mek:poliyol_yolu (37 kenar, 26 kaynak).
  Denetim SIFIRDAN; 26-kaynak katmaninin SON düğümü poliyol_yolu
  (son hedef VA276'da 23→26 olmustu). Bu turdan sonra 26 katmani biter.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39569553 2025 (J Clin Pharmacol) — İnsan n=47 klasik galaktozemi RCT,
             CNS-geçen AR inhibitörü govorestat: plazma galaktitolü
             surdurulebilir azaltti, davranis/bilis/ince motor iyilesti
             AMA KONUSMA ve KABA MOTOR'da fayda GOSTERMEDI
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL (insan RCT).
    37111385 2023 (Pharmaceuticals) — Fare/cemtirestat: diyabetik olmayan
             hayvanlarda etki YOK; diyabetik kemikte yetersiz etki
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    36978133 2023 (Cardiovasc Diabetol) — Fare AT-001 AR inhibitörü
             diyabetik kardiyomiyopatiyi düzeltti, miyokardiyal yag
             oksidasyonu AZALDI AMA glukoz oksidasyonu DEGISMEDI
             -> ANIMAL + MEASUREMENT_ABSENT + PARTIAL + KORUYUCU.

  -> farkli kaynak 26 -> 29; 9 kenar. K13 on-kayit: scratch/k13-va292.md.
  NOT: K5 aleyhte arama 39569553 (konusma/kaba motor null), 37111385
       (yetersiz etki) ve 36978133'ü (glukoz oksidasyonu degismedi)
       getirdi; 42926079/42511318/41897445/41154825/42480131/42940272/
       40040471/40837338/37014713 zaten grafikte, tekrar sayilmadi.
       Baski ÖNCESI 'Hepatic aldose reductase...' (10.1101) elendi.
  NOT: insan+hipotalamus+poliyol+fruktoz+iştah/leptin beslisi acik;
       kompartman galaktozemi/kemik/kalp, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v228. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39569553", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:39569553", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:39569553", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:37111385", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:37111385", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:37111385", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:36978133", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:36978133", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:36978133", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA291-kanonik-v216.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA292-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39569553", "HUMAN n=47 classic galactosemia, govorestat RCT 2025 (J Clin Pharmacol)",
                    "CNS-penetrant aldose-reductase inhibitor rapidly and sustainably reduced plasma galactitol and stabilised or improved behaviour, daily-living, adaptive, cognition, tremor and fine-motor measures, but showed no benefit over placebo on speech or gross-motor outcomes",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (speech/gross-motor null) + PARTIAL (human RCT)"])
        w.writerow(["37111385", "RAT non-diabetic and STZ-diabetic, cemtirestat 2023 (Pharmaceuticals)",
                    "cemtirestat had no effect on any bone parameter in non-diabetic rats; in diabetic rats it reduced triglycerides and slightly but insignificantly improved bone mineral content, with insufficient effect on diabetic bone disease",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (insufficient effect) + PARTIAL"])
        w.writerow(["36978133", "MOUSE T2D cardiomyopathy, AT-001 aldose-reductase inhibitor 2023 (Cardiovasc Diabetol)",
                    "AT-001 improved diastolic function and cardiac efficiency with reduced myocardial fatty-acid oxidation and mitigated fibrosis/hypertrophy, while glucose oxidation rates were unchanged",
                    "yes - EVIDENCE + ANIMAL_MECHANISM (protective) + MEASUREMENT_ABSENT (no glucose-oxidation change)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA292")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA292-kanonik-v217.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA291-matris-v227.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 125: polyol pathway 26 -> 29 sources; CNS-penetrant AR inhibition lowers galactitol but not speech or gross-motor outcomes, cemtirestat shows insufficient diabetic bone benefit, and AT-001 improves cardiac efficiency via reduced fatty-acid oxidation without changing glucose oxidation — VA292")
    with (C / "VA292-matris-v228.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA292-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 125)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "39569553 no benefit on speech or gross motor; 37111385 insufficient diabetic bone effect; 36978133 no glucose-oxidation change; all MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "none added: galactosemia, bone and cardiac compartments without hypothalamic/fructose measures"])
        w.writerow(["already_in_graph", "42926079, 42511318, 41897445, 41154825, 42480131, 42940272, 40040471, 40837338, 37014713 present; 10.1101 preprint excluded"])
        w.writerow(["human_triad", "one human RCT (galactosemia) plus two mouse studies; no hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 26-source mek nodes remain after VA292"])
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
