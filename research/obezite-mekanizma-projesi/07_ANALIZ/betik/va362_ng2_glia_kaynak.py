"""VA362 — 7. KURAL 195. UYGULAMA: mek:NG2_glia (70 kenar, 38 kaynak).
  Denetim SIFIRDAN; 38-kaynak katmaninda NG2_glia (alfabetik ilk;
  son hedef VA344'te 35→38 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40812310 2025 (Cell Metab) — Oligodendrosit GIPR sinyali GLP-1R
             agonistinin kilo kaybini ARTIRDI; PVH vazopressin
             nöronlari gerekli, beyin erişimi artti -> EVIDENCE +
             ANIMAL + PARTIAL + hipotalamus/iştah/BBB kopru.
    40110018 2025 (World J Psychiatry) — Hv1 KO diyabetik farelerde
             oligodendrosit apoptozu/demiyelinasyonu ve iltihabi
             faktörleri AZALTTI -> ANIMAL + PARTIAL (KARŞI-YÖN)
             + mikroglia/iltihap kopru.
    41639152 2026 (Sci Rep) — HFD App farelerde oligodendrosit gen
             ifadesi değişMEDI (lipid profili değişse de); HFD bilişsel
             bozulmayı kötüleştirmedi, öğrenmeyi iyileştirdi, astrosit
             aktivasyonu azaldi -> MEASUREMENT_ABSENT + KARŞI-YÖN
             + astrosit/iltihap kopru.

  -> farkli kaynak 38 -> 41; 14 kenar. K13 on-kayit: scratch/k13-va362.md.
  NOT: K5 aleyhte arama 41639152 (lipid/gen uyumsuzluğu, HFD kötüleştirmedi),
       40110018 (KO faydali), 40812310 (oligodendrosit sinyali faydali)
       ve 43040568/43037734'ü getirdi; 39043444/39325695/38802591/
       41508773/40774956/42562142/42782771 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin beslisi acik;
       fare KO/AD modelleri; fruktoz aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v298. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40812310", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:40812310", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:40812310", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:40812310", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40812310", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40812310", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:40110018", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:40110018", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:40110018", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:40110018", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:40110018", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:41639152", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41639152", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:41639152", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:41639152", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41639152", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA361-kanonik-v286.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA362-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40812310", "MOUSE adult-onset oligodendrocyte-specific GIPR deletion, GLP-1R/GIPR agonism 2025 (Cell Metabolism)",
                    "GIPR is enriched in oligodendrocytes and bidirectionally regulates oligodendrogenesis; oligodendrocyte GIPR deletion abolished the enhancement of GLP-1R-agonist weight loss by GIPR agonism, which normally increases brain access of the agonist via paraventricular hypothalamic vasopressin neurons",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/appetite/BBB bridges"])
        w.writerow(["40110018", "MOUSE high-fat diet plus streptozotocin diabetes, microglial Hv1 knockout 2025 (World Journal of Psychiatry)",
                    "diabetic mice showed increased Hv1 in corpus callosum, oligodendrocyte apoptosis, thicker myelin loss and elevated IL-1/TNF-alpha; Hv1 knockout alleviated cognitive impairment, reduced oligodendrocyte apoptosis and inflammatory factors and reversed myelin thinning",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: channel loss beneficial) + microglia/inflammation bridges"])
        w.writerow(["41639152", "MOUSE AppNL-G-F Alzheimers model on normal versus high-fat diet 2026 (Scientific Reports)",
                    " brain lipid profiles changed with diet but oligodendrocyte gene-expression patterns including myelin lipid pathways did not differ between NCD- and HFD-fed mice; HFD did not worsen cognitive impairment or neuroinflammation and instead improved learning and reduced astrocytic activation",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + MEASUREMENT_ABSENT (no transcriptional response) + PARTIAL (counter-direction) + astrocyte/inflammation bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA362")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA362-kanonik-v287.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA361-matris-v297.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 195: NG2 glia 38 -> 41 sources; oligodendrocyte GIPR signalling enables GLP-1R agonist brain access and weight loss via hypothalamic vasopressin neurons, microglial Hv1 loss protects diabetic myelin, and high-fat diet leaves oligodendrocyte transcription unchanged despite altered brain lipids — VA362")
    with (C / "VA362-matris-v298.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA362-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 195)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40812310 oligodendrocyte GIPR signalling supports weight loss; 40110018 Hv1 knockout protects myelin; 41639152 high-fat diet improved learning and reduced astrocytic activation"])
        w.writerow(["null_result", "41639152 oligodendrocyte gene expression did not differ between normal- and high-fat-fed Alzheimers mice; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "40812310 -> hypothalamus/appetite/BBB; 40110018 -> microglia/inflammation; 41639152 -> astrocyte/inflammation"])
        w.writerow(["already_in_graph", "39043444, 39325695, 38802591, 41508773, 40774956, 42562142, 42782771 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse oligodendrocyte/GIPR/Hv1/Alzheimers models; no hypothalamic NG2 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2_glia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
