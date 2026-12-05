"""VA269 — 7. KURAL 102. UYGULAMA: mek:CB1 (33 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda CB1 (son hedef VA263/VA251).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42113966 2026 (J Physiol) — FARE DIO: kronik THC/cannabis extract
             vucut agirligi/yagini AZALTTI, extract glukozu normallestirdi
             (THC tek basina yapmadi) -> EVIDENCE + PARTIAL (ters yon).
    30776574 2019 (Psychoneuroendocrinology) — FARE maternal HFD:
             dogumda hipotalamik CB1/CB2 ve leptin-STAT3 degisimi
             CINSIYETE OZEL, obezite oncesi -> ANIMAL + TEMPORAL + PARTIAL
             + leptin/hipotalamus koprusti.
    39788291 2025 (Mol Metab) — FARE CB1'i CaMKII+ nöronlarda yeniden
             ifade etmek yeme/duygusalligi geri getirdi, adiposit CB1
             yapmadi -> ANIMAL + PARTIAL + istah koprusu.

  -> farkli kaynak 23 -> 26; 10 kenar. K13 on-kayit: scratch/k13-va269.md.
  NOT: K5 aleyhte arama 30776574 (cinsiyet) ve 21799481'i getirdi;
       38968406/41186286/42004545 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+CB1+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v205. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42113966", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:42113966", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:30776574", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:30776574", "mek:CB1", "TEMPORAL_CONTEXT"),
    ("PMID:30776574", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:30776574", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:30776574", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:39788291", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:39788291", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:39788291", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA268-kanonik-v193.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA269-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42113966", "MOUSE DIO chronic cannabinoids 2026 (J Physiol)",
                    "chronic THC and THC-matched cannabis extracts reduced body weight and fat mass in diet-induced obese mice; extracts but not THC normalised glucose clearance; 3T3-L1 anti-adipogenic effects",
                    "yes - EVIDENCE + PARTIAL (chronic exposure counter-direction)"])
        w.writerow(["30776574", "RAT maternal HFD newborn offspring 2019 (Psychoneuroendocrinology)",
                    "at birth maternal HFD downregulated hypothalamic STAT3, caused hypoleptinaemia only in males and reduced pSTAT3 only in females, with sex-specific Cnr1 promoter histone acetylation and androgen-receptor binding",
                    "yes - ANIMAL + TEMPORAL + PARTIAL + leptin/hypothalamus bridges"])
        w.writerow(["39788291", "MOUSE CB1 rescue in CaMKII neurons vs adipocytes 2025 (Mol Metab)",
                    "CB1 re-expression in CaMKII+ neurons but not adipocytes restored fasting hyperphagia, motivation and impulsivity for palatable food and largely restored DIO weight gain; no effect on HFD glucose intolerance",
                    "yes - ANIMAL + PARTIAL (compartment specificity) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA269")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA269-kanonik-v194.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA268-matris-v204.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 102: CB1 23 -> 26 sources; chronic cannabinoids improve DIO metabolism, maternal HFD programs sex-specific hypothalamic leptin/CB1 before obesity, and neuronal but not adipocyte CB1 drives compulsive feeding — VA269")
    with (C / "VA269-matris-v205.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA269-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 102)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["reverse_direction", "42113966 chronic cannabinoids reduce adiposity despite acute appetite stimulation"])
        w.writerow(["temporal", "30776574 sex-specific hypothalamic programming at birth, before obesity"])
        w.writerow(["bridges", "30776574 -> leptin and hypothalamus; 39788291 -> appetite"])
        w.writerow(["already_in_graph", "38968406, 41186286, 42004545 present; not re-counted"])
        w.writerow(["human_triad", "all animal studies; no human hypothalamic CB1 + fructose + appetite/leptin"])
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
