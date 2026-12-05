"""VA349 — 7. KURAL 182. UYGULAMA: mek:POMC-AgRP (69 kenar, 36 kaynak).
  Denetim SIFIRDAN; 36-kaynak katmaninda POMC-AgRP (alfabetik ilk; son
  hedef VA326'da 33→36 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42522895 2026 (FASEB J) — CtBP2 oksitoresigenik nöropeptid
             promoterlerinin baskilayicisi; obezitede allosterik
             inaktiflestigi için promoterden ayrilip ifadeyi
             DEREPRESSE ediyor -> ANIMAL + KARŞI-YÖN + iştah/hipotalamus.
    42265978 2026 (J Neuroendocrinol) — Gebelikte ghrelin yeme yaniti
             YOK, laktasyonda ARTIK; AgRP ghrelin'e yanit veriyor AMA
             yemeyle baskilanmasi GEÇERLI DEGIL -> MEASUREMENT_ABSENT +
             TEMPORAL + iştah/hipotalamus.
    42759884 2026 (Mol Metab) — Global GPR75 KO korumali AMA enerji
             harcamasi DÜŞTÜ; AgRP-özgül KO 10-12% kilo azaltti,
             karaciger/barsak/endotel KO'su ayni etkiyi VERMEDI
             -> MEASUREMENT_ABSENT + KARŞI-YÖN + iştah.

  -> farkli kaynak 36 -> 39; 17 kenar. K13 on-kayit: scratch/k13-va349.md.
  NOT: K5 aleyhte arama 42522895 (homeostatik baskı obezitede kayboldu),
       42265978 (gebelikte ghrelin direnci), 42759884 (periferik KO
       etkisiz) ve 42958748'ü (UBE3A/UTX AgRP) getirdi; 42827204/
       42883940/42741020/42469283/42269609/42941247 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+POMC-AgRP+fruktoz+iştah/leptin beslisi acik;
       farehipotalamus; fruktoz aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v285. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42522895", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42522895", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42522895", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42522895", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42522895", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42265978", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42265978", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42265978", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42265978", "mek:POMC-AgRP", "MEASUREMENT_ABSENT"),
    ("PMID:42265978", "mek:POMC-AgRP", "TEMPORAL_CONTEXT"),
    ("PMID:42265978", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42265978", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42759884", "mek:POMC-AgRP", "ANIMAL_MECHANISM"),
    ("PMID:42759884", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:42759884", "mek:POMC-AgRP", "PARTIAL_MEASUREMENT"),
    ("PMID:42759884", "mek:POMC-AgRP", "MEASUREMENT_ABSENT"),
    ("PMID:42759884", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA348-kanonik-v273.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:POMC-AgRP")

    with (C / "VA349-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42522895", "MOUSE hypothalamic CtBP2 ChIP-seq and neuronal deletion 2026 (FASEB J)",
                    "CtBP2 acts as a corepressor at orexigenic neuropeptide promoters; obesity-associated metabolic abnormalities allosterically inactivate it and dissociate it from promoters, derepressing orexigenic neuropeptides, and hypothalamic CtBP2 loss increases feeding",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: homeostatic repression lost in obesity) + appetite/hypothalamus bridges"])
        w.writerow(["42265978", "MOUSE ghrelin and AgRP fibre photometry across virgin, pregnant and lactating states 2026 (J Neuroendocrinol)",
                    "pregnant mice lacked the acute ghrelin-induced feeding increase seen in virgins while lactating mice showed a greater response; AgRP neurons still responded to ghrelin in all states but the expected food-induced suppression of AgRP activity was absent in late pregnancy and lactation",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (food-induced inhibition absent) + TEMPORAL_CONTEXT + appetite/hypothalamus bridges"])
        w.writerow(["42759884", "MOUSE global and tissue-specific Gpr75 knockouts under high-fat diet 2026 (Mol Metab)",
                    "global GPR75 loss protected from obesity despite reduced energy expenditure and elevated respiratory exchange ratio; hepatocyte, intestinal-epithelial or endothelial/hematopoietic deletion did not reproduce protection, whereas AgRP-neuronal deletion lowered body weight 10-12% and fat mass 27-50%",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (peripheral deletions ineffective) + PARTIAL (counter-direction) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA349")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:POMC-AgRP")
    genuinely_new = after - before

    with (C / "VA349-kanonik-v274.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA348-matris-v284.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 182: POMC/AgRP 36 -> 39 sources; obesity inactivates CtBP2 corepression at orexigenic promoters, pregnancy and lactation dissociate AgRP ghrelin responses from food-induced inhibition, and GPR75 protection localises to AgRP neurons rather than peripheral tissues — VA349")
    with (C / "VA349-matris-v285.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA349-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 182)"])
        w.writerow(["target", "mek:POMC-AgRP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42265978 food-induced suppression of AgRP activity absent in late pregnancy/lactation; 42759884 peripheral Gpr75 deletions did not reproduce protection"])
        w.writerow(["counter_direction", "42522895 obesity derepresses orexigenic neuropeptides by inactivating CtBP2; 42759884 protection came with lower energy expenditure"])
        w.writerow(["bridges", "42522895 and 42265978 -> appetite/hypothalamus; 42759884 -> appetite"])
        w.writerow(["already_in_graph", "42827204, 42883940, 42741020, 42469283, 42269609, 42941247 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse hypothalamic circuitry; no human POMC-AgRP + fructose + appetite/leptin measurement in one protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"POMC-AgRP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
