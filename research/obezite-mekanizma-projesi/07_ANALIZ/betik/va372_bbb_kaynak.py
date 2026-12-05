"""VA372 — 7. KURAL 205. UYGULAMA: mek:BBB (52 kenar, 40 kaynak).
  Denetim SIFIRDAN; 40-kaynak katmaninda BBB (alfabetik ilk; son
  hedef VA354'te 37→40 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42585680 2026 (Phytomedicine) — HFD fare, pericit LRP1 düşüşü,
             CypA/NF-kB/MMP-9 aktivasyonu, ZO-1/Claudin-5 kaybı,
             hipokampal sodyum fluorescein sızıntısı; ZXYF düzeltti
             -> ANIMAL + PARTIAL + KARŞI-YÖN + hipokampus/iltihap.
    43081858 2026 (J Diabetes Investig) — Diyabetik nöropati fare,
             kan-sinir bariyeri: Mcam yükseldi, tight junction
             parçalandı; Mcam susturması bariyeri KURTARDI ->
             ANIMAL + PARTIAL + KARŞI-YÖN (kan-sinir kapsami).
    43091954 2026 (Int J Mol Sci) — 40 ADHD çocuk + 40 kontrol,
             serum claudin-12/25 yüksek AMA çoklu düzeltmeye DAYANMADI
             ve BBB disfonksiyonu KANITLANMADI ->
             EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 40 -> 43; 11 kenar. K13 on-kayit: scratch/k13-va372.md.
  NOT: K5 aleyhte arama 43091954 (düzeltme sonrası anlam kayboldu),
       43081858 (Mcam susturması koruyucu), 42585680 (ZXYF bariyeri
       düzeltti) ve 42914897'i (itaconat TBI kapsami) getirdi;
       42642765/42196588/42742987 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+BBB+fruktoz+iştah/leptin beslisi acik;
       fare HFD/diyabet ve insan serum claudin; hipotalamik fruktoz
       ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v308. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42585680", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42585680", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:42585680", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:42585680", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42585680", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:43081858", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:43081858", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:43081858", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:43091954", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:43091954", "mek:BBB", "MEASUREMENT_ABSENT"),
    ("PMID:43091954", "mek:BBB", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA371-kanonik-v296.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:BBB")

    with (C / "VA372-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42585680", "MOUSE 16-week high-fat diet plus Zexieyin formula or atorvastatin, pericyte LRP1 and hippocampal BBB 2026 (Phytomedicine)",
                    "HFD mice showed cognitive deficits, disrupted BBB ultrastructure, reduced ZO-1 and claudin-5, hippocampal sodium-fluorescein leakage, reduced pericyte LRP1 and activated CypA/NF-kappaB/MMP-9; the formula restored LRP1 and suppressed the cascade, and LRP1 knockdown in brain microvascular pericytes abolished that suppression",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: intervention restored barrier) + hippocampus/inflammation bridges"])
        w.writerow(["43081858", "MOUSE diabetic peripheral neuropathy with high-glucose bEnd.3 cells and Mendelian randomisation 2026 (Journal of Diabetes Investigation)",
                    "DPN mice developed sensory deficits, microangiopathy and tight-junction fragmentation with strong endothelial Mcam upregulation; MCAM downregulated Tjp1/Cldn5/Ocln and efflux transporters Abcb1a/Abcg2, while Mcam silencing rescued junctional integrity and efflux in vitro, and MR supported a protective effect of ABCG2",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: silencing rescued barrier; blood-nerve rather than blood-brain barrier)"])
        w.writerow(["43091954", "HUMAN 40 children with ADHD and 40 age-matched controls, serum claudin-5/11/12/25 ELISA 2026 (International Journal of Molecular Sciences)",
                    "serum claudin-12 and claudin-25 were higher in ADHD, but the claudin-25 result did not withstand multiple-comparison correction; after BMI adjustment only claudin-12 stayed associated, and the authors explicitly stated these findings do not establish BBB dysfunction or diagnostic utility",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no established BBB dysfunction) + PARTIAL (exploratory serum marker)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA372")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:BBB")
    genuinely_new = after - before

    with (C / "VA372-kanonik-v297.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA371-matris-v307.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 205: BBB 40 -> 43 sources; high-fat diet disrupts the hippocampal barrier through pericyte LRP1 loss, diabetic blood-nerve barrier breakdown is rescued by Mcam silencing, and paediatric serum claudins do not establish BBB dysfunction — VA372")
    with (C / "VA372-matris-v308.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA372-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 205)"])
        w.writerow(["target", "mek:BBB"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42585680 LRP1 restoration and 43081858 Mcam silencing both repair barrier integrity rather than disrupt it"])
        w.writerow(["null_result", "43091954 claudin-25 did not survive multiple-comparison correction and the authors state BBB dysfunction was not established; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42585680 -> hippocampus/inflammation; blood-nerve and serum-claudin studies kept at their own compartment scope"])
        w.writerow(["scope_note", "43081858 is blood-nerve barrier in diabetic neuropathy; 43091954 is serum claudin in ADHD, not a direct BBB permeability measure"])
        w.writerow(["already_in_graph", "42642765, 42196588, 42742987 present; reviews and TBI itaconate study 42914897 excluded as out-of-scope"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse HFD/diabetes models and a human paediatric serum cohort; no hypothalamic BBB + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"BBB sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
