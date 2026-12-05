"""VA288 — 7. KURAL 121. UYGULAMA: mek:CB1 (40 kenar, 26 kaynak).
  Denetim SIFIRDAN; 26-kaynak katmaninda CB1 (son hedef VA258).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    21799481 2011 (Obesity) — CNS-spesifik CB1 knockdown: kilo/yag/
             besleme verimliligi azaldi, insulin/leptin dustu, adiponektin
             artti; RIMONABANT etkisi belirgin sekilde AZALDI
             -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus/leptin/istah.
    34754376 2021 (World J Diabetes) — CB1-/- farelerde kilo/yag azaldi,
             enerji harcamasi/BAT termogenezi artti AMA gida alimi
             DEGISMEDI; adiponektin enflamasyonu aracilar, metabolizmayi
             degil -> EVIDENCE + MEASUREMENT_ABSENT + iltihap/istah.
    31634502 2020 (Neurosci Lett) — Hipotalamik CB1R ark/paraventriküler/
             lateral çekirdeklerde yaygin; SADECE HFD+nikotin KOMBINASYONU
             CB1R'yi artirdi, tek basina HFD veya nikotin ETKILEMEDI
             -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus koprusu.

  -> farkli kaynak 26 -> 29; 13 kenar. K13 on-kayit: scratch/k13-va288.md.
  NOT: K5 aleyhte arama 21799481 (rimonabant etkisi KD'de azaldi),
       34754376 (gida alimi degismedi) ve 31634502'yi (tekli maruziyet
       etkisiz) getirdi; 39366030/42004545 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       fare/sican modelleri, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v224. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:21799481", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:21799481", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:21799481", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:21799481", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:21799481", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:34754376", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:34754376", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:34754376", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:34754376", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:34754376", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:31634502", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:31634502", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:31634502", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA287-kanonik-v212.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA288-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["21799481", "MOUSE CNS-specific CB1 knockdown (Thy1.2-AMIR) 2011 (Obesity)",
                    "central CB1 knockdown reduced body weight, adiposity and feeding efficiency with lower insulin, leptin and cholesterol and higher adiponectin; rimonabant's effects on food intake, body weight and serum parameters were markedly diminished",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (rimonabant efficacy lost) + hypothalamus/leptin/appetite bridges"])
        w.writerow(["34754376", "MOUSE CB1-null and CB1/adiponectin double-knockout 2021 (World J Diabetes)",
                    "CB1-null mice had lower body weight and fat mass with higher energy expenditure and BAT thermogenesis but no change in total daily food intake; adiponectin mediated the inflammatory but not the metabolic phenotype",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no food-intake change) + PARTIAL + inflammation/appetite bridges"])
        w.writerow(["31634502", "MOUSE hypothalamic nuclei qPCR/immunostaining, HFD + nicotine 2020 (Neurosci Lett)",
                    "CB1R was widely distributed in arcuate, paraventricular and lateral hypothalamic nuclei; neither high-fat diet nor nicotine alone altered CB1R, but the combination significantly increased it",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (single exposure ineffective) + hypothalamus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA288")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA288-kanonik-v213.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA287-matris-v223.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 121: CB1 26 -> 29 sources; central CB1 knockdown reproduces anti-obesity effects and diminishes rimonabant efficacy, CB1-null mice lose fat without eating less via adiponectin-dependent inflammation, and hypothalamic CB1R rises only under combined diet and nicotine — VA288")
    with (C / "VA288-matris-v224.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA288-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 121)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "21799481 rimonabant efficacy diminished after central CB1 KD; 34754376 no food-intake change in CB1-null; 31634502 HFD or nicotine alone did not alter hypothalamic CB1R"])
        w.writerow(["bridges", "21799481 -> hypothalamus/leptin/appetite; 34754376 -> inflammation/appetite; 31634502 -> hypothalamus"])
        w.writerow(["already_in_graph", "39366030, 42004545 present; reviews/preprints excluded"])
        w.writerow(["human_triad", "mouse studies; no fructose; no human hypothalamic CB1 + fructose + appetite/leptin measurement"])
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
