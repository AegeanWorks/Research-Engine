"""VA406 — 7. KURAL 239. UYGULAMA: mek:tanycit (45 kaynak).
  Denetim SIFIRDAN; dalga-4 tanycit raporu (ses_dd843dddcffemPuxiIDzdVZm3e)
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    32513737 2020 (PNAS) — tanycit CatCh aktivasyonu NPY/AgRP ve
             POMC'yi ATP ile depolarize etti; sadece besli fazda
             akut hipofaji -> POMC-AgRP/purinergik + PARTIAL.
    34931084 2021 (Nat Metab) — tanycit insulin reseptörü KO:
             sistemik IR AMA yeme/enerji NORMAL; ghrelin etkisi kayıp,
             leptin korundu -> MEASUREMENT_ABSENT + POMC/BBB/leptin.
    40422228 2025 (Cells) — Trhde KO bazal HPT'yi DEĞİŞTIRMEDİ,
             vimentin+ tanycit örtüsü arttı -> CVO + MEASUREMENT_ABSENT.

  -> farkli kaynak 45 -> 48; 21 kenar. K13: scratch/k13-va406.md.
  NOT: 34970803 yedek, 41176453 derleme, 37733593 protokol,
       42040903 zaten grafikte, 41078373/40335095/42823730 ölçüm yok.
  NOT: insan+hipotalamus+tanycit+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan 3V/ME; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v342. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:32513737", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:32513737", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:32513737", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:32513737", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:32513737", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:32513737", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:32513737", "iplik:A_purinergik_ATP_adenozin", "EVIDENCE_LINK"),
    ("PMID:34931084", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:34931084", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:34931084", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:34931084", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:34931084", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:34931084", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:34931084", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:34931084", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:40422228", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:40422228", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:40422228", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:40422228", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:40422228", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:40422228", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA403-kanonik-v330.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA406-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["32513737", "MOUSE tanycyte-specific CatCh optogenetic activation 2020 (PNAS)",
                    "tanycyte activation depolarised both orexigenic NPY/AgRP and anorexigenic POMC neurons through an ATP-dependent mechanism and triggered acute hyperphagia in vivo only in the fed state during the inactive light phase, showing state-gated rather than unconditional feeding drive",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (state-gated) + POMC/hypothalamus/purinergic/appetite bridges"])
        w.writerow(["34931084", "MOUSE tanycyte-specific insulin receptor knockout 2021 (Nature Metabolism)",
                    "tanycyte insulin receptors rather than brain endothelial receptors were required for insulin access to the arcuate nucleus; knockout mice developed systemic insulin resistance yet had normal food intake and energy expenditure, lost ghrelin-induced feeding but retained leptin-induced anorexia, and showed increased AgRP activity with blunted adaptations to feeding stimuli",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (intake/energy expenditure normal) + PARTIAL + POMC/barrier/appetite/leptin bridges"])
        w.writerow(["40422228", "RAT and MOUSE median-eminence TRH-degrading ectoenzyme manipulation 2025 (Cells)",
                    "TRH-DE localised near putative TRH release sites in the median eminence, but global Trhde knockout left basal hypothalamic-pituitary-thyroid parameters unchanged while increasing vimentin-positive tanycyte coverage of portal vessels; viral overexpression in the third ventricle reduced cold-stress TSH with minimal basal effects",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no basal HPT change) + PARTIAL + circumventricular/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA406")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA406-kanonik-v331.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA403-matris-v341.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 239: tanycytes 45 -> 48 sources; tanycyte activation drives state-gated hyperphagia through ATP-dependent ARC neuron depolarisation, tanycyte insulin receptors gate hypothalamic insulin access without changing intake, and median-eminence TRH-degrading ectoenzyme is dispensable for basal thyroid axis — VA406 (subagent research re-verified in main session)")
    with (C / "VA406-matris-v342.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA406-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 239)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "32513737 acute hyperphagia only in fed inactive phase; 34931084 ghrelin effect lost while leptin effect preserved despite systemic insulin resistance"])
        w.writerow(["null_result", "34931084 normal intake and energy expenditure in knockout; 40422228 basal HPT axis unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "32513737 -> POMC/hypothalamus/purinergic/appetite; 34931084 -> POMC/barrier/appetite/leptin; 40422228 -> circumventricular/hypothalamus"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd843dddcffemPuxiIDzdVZm3e; all 3 PMIDs and the purinergic bridge node verified in main session"])
        w.writerow(["already_in_graph", "42040903 present; 34970803 reserve, 41176453 review, 37733593 protocol; off-target mapping studies excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat third-ventricle and median-eminence models; no hypothalamic tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
