"""VA279 — 7. KURAL 112. UYGULAMA: mek:tanycit (35 kenar, 24 kaynak).
  Denetim SIFIRDAN; 24-kaynak katmaninda tanycit (son hedef VA260).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42350670 2026 (Diabetologia) — Tanycit-spesifik GLP-1R knockdown:
             liraglutide'nin insulin salgilama etkisi normal kosullarda
             tanycit aracili hipotalamik erisime BAGLI; 12 hafta HFD'de
             dogrudan pankreas etkisi tanycit'ten BAGIMSIZ geri geldi
             -> EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (duruma bagli).
    39087621 2024 (Eur J Neurosci) — Fgfr1 cKO tanycitlerde kisa beta
             tanycit, HFD'de bozulmus glukoz toleransi AMA ek kilo alimi
             YOK; FGF21/FGF2 tanycit proliferasyonunu uyarir
             -> ANIMAL + PARTIAL + FGF21 koprusu.
    38641253 2024 (Mol Metab?) — Tanycit G6pt knockdown: kilo, WAT,
             lipogenez genleri, yemek alimi ve Npy azaldi; hipoglisemide
             tanycitler G6Pase sistemiyle glukoz salgiladi
             -> ANIMAL + PARTIAL + G6PC/istah/POMC-AgRP koprusti.

  -> farkli kaynak 24 -> 27; 11 kenar. K13 on-kayit: scratch/k13-va279.md.
  NOT: K5 aleyhte arama 42350670 (HFD'de tanycit gerekmiyor) ve 39087621'i
       (kilo alimi yok) getirdi; 41807678/40316705/39047908/32173924/
       41945430/36949050/35198055 zaten grafikte, tekrar sayilmadi.
       'Tanycytic ciliary calcium...' ve 'annexinA1 EV...' baski öncesi
       (PMID yok) nedeniyle elendi.
  NOT: tanycit hipotalamusun median eminensinde; fruktoz olcumu yok.
       Besleme/GLP-1/glukoz var, fruktoz eksik -> besli acik (K12e korundu).
  Dedup uygulanir. Matris v215. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42350670", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:42350670", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:42350670", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:39087621", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:39087621", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:39087621", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:38641253", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:38641253", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:38641253", "mek:G6PC", "EVIDENCE_LINK"),
    ("PMID:38641253", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:38641253", "mek:POMC-AgRP", "EVIDENCE_LINK"),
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
    with ((C / "VA278-kanonik-v203.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA279-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42350670", "HUMAN islets + MOUSE tanycyte GLP-1R knockdown 2026 (Diabetologia)",
                    "liraglutide-enhanced glucose-stimulated insulin secretion required tanycyte-mediated hypothalamic access in chow-fed mice, but direct islet responsiveness emerged independent of tanycyte function after 12-week high-fat diet",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (tanycyte dispensable under HFD)"])
        w.writerow(["39087621", "MOUSE Fgfr1 conditional knockout, HFD vs NFD 2024 (Eur J Neurosci)",
                    "FGFR1 loss produced shorter beta tanycytes and altered alpha/beta morphology; cKO mice had impaired glucose tolerance on HFD without gaining more weight; FGF21/FGF2 stimulate tanycyte proliferation",
                    "yes - ANIMAL + PARTIAL (no excess weight gain) + FGF21 bridge"])
        w.writerow(["38641253", "MOUSE tanycyte G6pt knockdown (AAV-shG6PT) 2024",
                    "tanycytic G6Pase system released glucose in hypoglycaemia; in-vivo G6pt knockdown reduced body weight, white adipose mass, lipogenesis genes, food intake, ARC c-Fos and Npy mRNA",
                    "yes - ANIMAL + PARTIAL + G6PC/appetite/POMC-AgRP bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA279")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA279-kanonik-v204.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA278-matris-v214.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 112: tanycyte 24 -> 27 sources; tanycyte GLP-1R access dominates in health but is dispensable under HFD, FGFR1 shapes tanycyte morphology without extra weight gain, and tanycytic G6pt knockdown reduces adiposity and Npy-driven feeding — VA279")
    with (C / "VA279-matris-v215.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA279-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 112)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["state_dependence", "42350670 tanycyte GLP-1R required in chow but dispensable after 12-week HFD; MEASUREMENT_ABSENT"])
        w.writerow(["null_result", "39087621 Fgfr1 cKO impaired glucose tolerance without extra weight gain"])
        w.writerow(["bridges", "39087621 -> FGF21; 38641253 -> G6PC, appetite and POMC-AgRP (Npy)"])
        w.writerow(["rejected", "preprints without PMID (ciliary calcium, annexinA1 EV) excluded; 41807678/40316705/39047908/32173924/41945430/36949050/35198055 already in graph"])
        w.writerow(["human_triad", "tanycyte is hypothalamic; glucose/GLP-1/G6P measured but fructose not; five-element triad remains open"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycyte sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
