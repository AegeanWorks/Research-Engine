"""VA251 — 7. KURAL 84. UYGULAMA: mek:CB1 (27 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli kalan mek grubunda CB1 (son hedef VA230).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    38968406 2025 (Cannabis Cannabinoid Res) — INSAN n=189: CNR1 rs1049353
             GA/AA, yuksek kisitli yeme skoru RISKINI azaltti; stres
             algisiyla ILISKILI DEGIL -> EVIDENCE + MEASUREMENT_ABSENT
             + istah koprusu.
    41186286 2026 (Nutritional neuroscience) — FARE: lezzetli diyet ve
             aerobic egzersiz hipotalamusta CB1/NAPE-PLD'yi AZALTTI,
             frontal kortekste ARTIRDI -> bolgesel ters yon, ANIMAL + PARTIAL
             + hipotalamus koprusu.
    39366030 2024 (Biomed Pharmacother) — Fare: periferik-kisitli CB1
             antagonistleri obezite-NAFLD'yi iyilestirdi, BBGecisini
             sinirli tutarak CNS yan etkilerden kacindi -> ANIMAL + PARTIAL
             (periferik, merkezi CB1 kaniti degil).

  -> farkli kaynak 20 -> 23; 8 kenar. K13 on-kayit: scratch/k13-va251.md.
  NOT: K5 aleyhte arama 38968406 (CNR1-stress null) ve 41186286'yi getirdi;
       40777046/40141063 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+CB1+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v187. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:38968406", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:38968406", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:38968406", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41186286", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:41186286", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:41186286", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:39366030", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:39366030", "mek:CB1", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA250-kanonik-v175.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA251-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["38968406", "HUMAN n=189 2025 (Cannabis Cannabinoid Res)",
                    "CNR1 rs1049353 GA/AA carriers had lower risk of high cognitive-restriction eating scores (OR=0.11); no significant association with perceived stress; FAAH variant related to stress but not eating patterns",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT + appetite bridge"])
        w.writerow(["41186286", "RAT 8 weeks 2026 (Nutritional neuroscience)",
                    "palatable diet and aerobic training both reduced CB1 and NAPE-PLD in hypothalamus but increased them in frontal cortex; plasma leptin increased with palatable diet",
                    "yes - ANIMAL + PARTIAL (region-specific reversal) + hypothalamus bridge"])
        w.writerow(["39366030", "MOUSE obesity-NAFLD 2024 (Biomed Pharmacother)",
                    "peripherally restricted CB1 antagonists PMG-505-010/-013 improved glucose, dyslipidaemia, steatosis, inflammation and fibrosis while limiting brain exposure to avoid CNS side effects",
                    "yes - ANIMAL + PARTIAL (peripheral, not central CB1 evidence)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA251")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA251-kanonik-v176.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA250-matris-v186.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 84: CB1 20 -> 23 sources; human CNR1 variant links to restrained eating but not stress, hypothalamic CB1 falls while cortical CB1 rises, and peripherally restricted antagonists work without CNS exposure — VA251")
    with (C / "VA251-matris-v187.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA251-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 84)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "38968406 CNR1 rs1049353 NOT associated with perceived stress; MEASUREMENT_ABSENT"])
        w.writerow(["reverse_direction", "41186286 hypothalamic CB1/NAPE-PLD down while frontal cortex up"])
        w.writerow(["boundary", "39366030 peripherally restricted antagonists; no central CB1 measurement"])
        w.writerow(["bridges", "38968406 -> appetite; 41186286 -> hypothalamus"])
        w.writerow(["human_triad", "human genetics but no hypothalamic CB1 + fructose + leptin measurement"])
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
