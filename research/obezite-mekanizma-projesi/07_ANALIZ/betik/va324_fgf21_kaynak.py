"""VA324 — 7. KURAL 157. UYGULAMA: mek:FGF21 (50 kenar, 32 kaynak).
  Denetim SIFIRDAN; 32-kaynak katmaninda FGF21 (alfabetik ilk; son hedef
  VA305'te 29→32 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42461584 2026 (Obesity) — Karaciger özgül ASK1 overexpression,
             ATF4 üzerinden FGF21 sentezini artirdi; HFD farelerde
             glukoz/enerji harcamasi iyilesti, kilo azaldi; FGF21
             knockdown faydayi KISMEN geri aldı; insan karaciger ASK1
             FGF21 ile pozitif, BMI/visseral yag ile NEGATIF korele
             -> ANIMAL + EVIDENCE(insan) + PARTIAL.
    41538425 2026 (Diabetes) — Karaciger PPA1 silinmesi GCN2/eIF2a/
             ATF4 ile FGF21'i artirdi, browning/termoregenez ve
             insülin duyarliligi iyilesti; FGF21 knockdown KORUMAYI
             KISMEN geri aldı -> ANIMAL + PARTIAL (KARŞI-YÖN).
    43056432 2026 (Diabetes) — Kas özgül DRP1 delesyonu obeziteye
             direnç, FGF21/GDF15 myokinleri artirdi AMA kas
             mitokondriyal morfoloji/solunum DEGISMEDI -> EVIDENCE +
             MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 32 -> 35; 10 kenar. K13 on-kayit: scratch/k13-va324.md.
  NOT: K5 aleyhte arama 42461584 (FGF21 knockdown faydayi geri aldi),
       41538425 (PPA1 korumasi kismen FGF21'e bagli), 43056432
       (morfoloji degismeden etki) ve 42100018'i (FGF21 nötralizasyonu
       PAC etkisini azaltti) getirdi; 42957849/42570698/42435974/
       42883860/43024104/42588053/42564630/41638650 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       fare karaciger/kas, insan karaciger korelasyonu; merkezi
       hipotalamik veya fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v260. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42461584", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42461584", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42461584", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:41538425", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41538425", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:41538425", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:43056432", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:43056432", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:43056432", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:43056432", "mek:FGF21", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA323-kanonik-v248.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA324-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42461584", "MOUSE liver-specific ASK1 overexpression plus human liver samples 2026 (Obesity)",
                    "hepatic ASK1 induced FGF21 via ATF4; high-fat-fed ASK1 mice had improved glucose metabolism, higher energy expenditure and lower body weight, and FGF21 knockdown blunted the benefit; human hepatic ASK1 correlated positively with FGF21 and negatively with BMI and visceral fat area",
                    "yes - ANIMAL_MECHANISM + EVIDENCE (human correlation) + PARTIAL"])
        w.writerow(["41538425", "MOUSE hepatocyte-specific PPA1 deletion 2026 (Diabetes)",
                    "PPA1 loss elevated FGF21 through the GCN2/eIF2alpha/ATF4 pathway, promoted adipose browning and thermogenesis, reduced high-fat-diet obesity and hepatic lipid deposition, and improved insulin sensitivity; hepatic FGF21 knockdown partially counteracted the protection",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction, partial reversal)"])
        w.writerow(["43056432", "MOUSE adult skeletal-muscle DRP1 deletion 2026 (Diabetes)",
                    "muscle DRP1 deficiency prevented age- and diet-induced obesity, raised energy expenditure and induced ATF4-dependent FGF21/GDF15 myokines, although mitochondrial morphology and respiratory capacity were unchanged in vivo and the in-vitro elongation phenotype did not translate",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no morphology/respiration change)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA324")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA324-kanonik-v249.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA323-matris-v259.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 157: FGF21 32 -> 35 sources; hepatic ASK1 induces FGF21 via ATF4 to protect against high-fat obesity, liver PPA1 deletion raises FGF21 through GCN2/eIF2alpha and muscle DRP1 loss raises FGF21/GDF15 myokines without changing mitochondrial morphology — VA324")
    with (C / "VA324-matris-v260.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA324-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 157)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42461584 and 41538425 FGF21 knockdown partially reversed the protective phenotype; 43056432 metabolic benefit occurred without mitochondrial morphology or respiration change"])
        w.writerow(["null_result", "43056432 no change in muscle mitochondrial morphology or respiratory capacity in vivo; MEASUREMENT_ABSENT"])
        w.writerow(["already_in_graph", "42957849, 42570698, 42435974, 42883860, 43024104, 42588053, 42564630, 41638650 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse liver/muscle plus human liver correlations; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
