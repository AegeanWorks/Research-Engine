"""VA344 — 7. KURAL 177. UYGULAMA: mek:NG2_glia (60 kenar, 35 kaynak).
  Denetim SIFIRDAN; 35-kaynak katmaninda NG2_glia (alfabetik ilk; son
  hedef VA325'te 32→35 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42493540 2026 (npj Drug Discov) — 20.000 molekül taramasinda CN045
             OPC farklilasmasini artirdi (EC50 40 nM), insan/siçan
             OPC'lerde miyelin benzeri sarma, cuprizone modelinde
             remiyelinasyon; KISA YARI ÖMÜR -> ANIMAL + EVIDENCE + PARTIAL.
    40774956 2025 (Transl Psychiatry) — GDM + prenatal VPA: yavru
             miyelinasyonu/OPC olgunlasmasi azaldi AMA BIRLESIK etki
             VPA tek başina gore DAHA HAFIF (ERK antagonizmasi);
             clemastine iyilestirdi -> EVIDENCE + ANIMAL + KARŞI-YÖN.
    42936164 2026 (Aging Brain) — Kuprizone: genç farelerde forebrain
             hasari, YAŞLI farelerde HEM HEM DEĞİŞİM YOK ama serebellar
             çekirdekler her iki yaşta duyarli -> MEASUREMENT_ABSENT +
             bölge farkı + mikroglia/astrosit.

  -> farkli kaynak 35 -> 38; 11 kenar. K13 on-kayit: scratch/k13-va344.md.
  NOT: K5 aleyhte arama 40774956 (GDM VPA etkisini ZAYIFLATTI),
       42936164 (yaşlı forebrain'de değişim yok), 42493540 (kısa
       yarı ömür) ve 41118118'i (review) getirdi; 41065953/40603647/
       39325695/35966104/42562142/42742406/41957643 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin beslisi acik;
       fare OPC/miyelin modelleri; fruktoz aynı protokolde yok (K12e).
  Dedup uygulanir. Matris v280. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42493540", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42493540", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42493540", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:40774956", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:40774956", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:40774956", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42936164", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42936164", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42936164", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42936164", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:42936164", "mek:mikroglia", "EVIDENCE_LINK"),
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
    with ((C / "VA343-kanonik-v268.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA344-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42493540", "MOUSE and human OPC assays plus cuprizone/rapamycin mice 2026 (npj Drug Discovery)",
                    "a 20,000-compound phenotypic screen identified CN045 (EC50 40 nM) that drove OPC differentiation more potently than T3, produced myelin-like ensheathment of nanofibres by mouse and human OPCs and increased remyelination in mouse white and grey matter; the compound was CNS-penetrable but had a short in-vivo half-life",
                    "yes - EVIDENCE (human OPCs) + ANIMAL_MECHANISM + PARTIAL (pharmacokinetic limitation)"])
        w.writerow(["40774956", "MOUSE gestational-diabetes model with prenatal valproate and OPC cultures 2025 (Transl Psychiatry)",
                    "offspring of dams with leptin-receptor deficiency on a high-fat diet plus prenatal valproate showed reduced social interaction, myelination and OPC maturation, but the combined exposure was less severe than valproate alone through antagonistic ERK phosphorylation in fetal OPCs; clemastine promoted OPC progression and remyelination",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: antagonistic GDM/VPA effects)"])
        w.writerow(["42936164", "MOUSE adult and aged cuprizone demyelination with longitudinal MRI and histology 2026 (Aging Brain)",
                    "adult mice developed corpus-callosum MTR decreases, T2 increases, microgliosis and astrocytosis with partial recovery, whereas aged mice showed little or no forebrain change; the cerebellar nuclei stayed vulnerable at both ages and T1 increases appeared only in adults",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (aged forebrain) + PARTIAL + microglia bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA344")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA344-kanonik-v269.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA343-matris-v279.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 177: NG2 glia 35 -> 38 sources; a small molecule drives human and mouse OPC differentiation and remyelination, gestational diabetes antagonises prenatal valproate effects on fetal OPC ERK, and cuprizone vulnerability shifts with age and region sparing the aged forebrain — VA344")
    with (C / "VA344-matris-v280.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA344-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 177)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42936164 aged mice showed little or no cuprizone-induced forebrain change while cerebellar nuclei remained vulnerable; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "40774956 combined gestational diabetes and valproate caused milder dysmyelination than valproate alone through antagonistic OPC ERK signalling"])
        w.writerow(["bridges", "42936164 -> microglia via demyelination-associated microgliosis"])
        w.writerow(["already_in_graph", "41065953, 40603647, 39325695, 35966104, 42562142, 42742406, 41957643 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human OPC assays and mouse demyelination/GDM models; no hypothalamic NG2-glia + fructose + appetite/leptin measurement"])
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
