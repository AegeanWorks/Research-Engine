"""VA346 — 7. KURAL 179. UYGULAMA: mek:poliyol_yolu (62 kenar, 35 kaynak).
  Denetim SIFIRDAN; 35-kaynak katmaninda yalnizca poliyol_yolu kaldi
  (son hedef VA328'de 32→35 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42616755 2026 (J Neuropathol Exp Neurol) — SORD (sorbitol
             dehidrojenaz) KO CMT2 hasta kas biyopsileri: mitokondri/
             SR bozuklugu, proteomik degisim, kompleman artisi AMA
             GDF-15/FGF-21 BIYOBELIRTEC DEGIL -> EVIDENCE + MEASUREMENT
             _ABSENT + PARTIAL + iltihap koprusu.
    40937330 2025 (Biochem Biophys Rep) — STZ erken DR: serum ve
             retinada glukoz/SORBITOL/mannitol degisti; AKR1B1 HK1/
             HKDC1 ile hiperglisemi+HIPERFRUKTOZEMI agini bağladi
             -> EVIDENCE + ANIMAL + PARTIAL + fruktoz/iltihap.
    40724989 2025 (IJMS) — insan MIO-M1 Müller hücresi akut yüksek
             glukoz: AKR1B1/sorbitol artti, NF-kB/COX-2 artti;
             Sorbinil ikisini azaltti AMA hücre canliligi DEGISMEDI
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL + iltihap.

  -> farkli kaynak 35 -> 38; 13 kenar. K13 on-kayit: scratch/k13-va346.md.
  NOT: K5 aleyhte arama 40724989 (Sorbinil iltihabi yaniti azaltti),
       42616755 (GDF-15/FGF-21 belirteç olamadi), 40937330 (sorbitol
       ve mannitol birlikte degisti) ve 41592892'yi (AKR1B1 baskisi
       TAM'yi yeniden programladi) getirdi; 40837338/41154825/
       41089670/41380895/42644122/42353810/42910225 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+poliyol_yolu+fruktoz+iştah/leptin beslisi
       acik; hasta kas/Müller hücresi ve fare diyabet modeli; merkezi
       hipotalamik ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v282. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42616755", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42616755", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:42616755", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:42616755", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:40937330", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:40937330", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:40937330", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:40937330", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40937330", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:40724989", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:40724989", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:40724989", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:40724989", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA345-kanonik-v270.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA346-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42616755", "HUMAN four genetically confirmed CMT-SORD muscle biopsies 2026 (J Neuropathol Exp Neurol)",
                    "sorbitol-dehydrogenase deficiency produced chronic denervation, mitochondrial and sarcoplasmic-reticulum abnormalities with 220 dysregulated muscle proteins including redox enzymes and complement factors, while serum GDF-15 and FGF-21 were not suitable biomarkers",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (biomarkers unsuitable) + PARTIAL + inflammation bridge"])
        w.writerow(["40937330", "MOUSE STZ early diabetic retinopathy with serum/retinal multi-omics and GWAS 2025 (Biochem Biophys Rep)",
                    "glucose, sorbitol and mannitol were altered in both serum and retina alongside retinal inflammation; AKR1B1, HK1 and HKDC1 were positioned in a network linking hyperglycaemia, hyperfructosaemia and disrupted lipid metabolism to early retinopathy",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/inflammation bridges"])
        w.writerow(["40724989", "HUMAN MIO-M1 Muller glial cells under acute high glucose 2025 (IJMS)",
                    "acute high glucose raised AKR1B1 activity and sorbitol accumulation and activated NF-kB/COX-2 without changing cell viability; the AKR1B1 inhibitor sorbinil reduced both inflammatory readouts",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (viability unchanged) + PARTIAL + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA346")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA346-kanonik-v271.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA345-matris-v281.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 179: polyol pathway 35 -> 38 sources; SORD deficiency remodels muscle beyond denervation without usable serum biomarkers, retinal sorbitol/mannitol link hyperglycaemia and hyperfructosaemia to inflammation, and aldose-reductase inhibition blocks acute glial inflammatory signalling — VA346")
    with (C / "VA346-matris-v282.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA346-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 179)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42616755 GDF-15 and FGF-21 were not suitable CMT-SORD biomarkers; 40724989 acute high glucose did not change cell viability"])
        w.writerow(["counter_direction", "40724989 sorbinil reduced NF-kB and COX-2 after AKR1B1 activation; 40937330 located AKR1B1 in a hyperglycaemia/hyperfructosaemia/inflammation network"])
        w.writerow(["bridges", "42616755, 40937330 and 40724989 -> inflammation; 40937330 -> fructose"])
        w.writerow(["already_in_graph", "40837338, 41154825, 41089670, 41380895, 42644122, 42353810, 42910225 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "patient muscle, human glial cells and mouse retinopathy; no hypothalamic polyol-pathway + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
