"""VA325 — 7. KURAL 158. UYGULAMA: mek:NG2_glia (51 kenar, 32 kaynak).
  Denetim SIFIRDAN; 32-kaynak katmaninda NG2_glia (alfabetik ilk; son
  hedef VA306'da 29→32 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41102947 2026 (Glia) — NG2/Sox10+ OPC'lerde hM3Dq aktivasyonu
             proliferasyonu ARTIRDI AMA olgunlasma/miyelin proteinini
             AZALTTI; eriskinde miyelin kaybi/apoptoz -> ANIMAL +
             PARTIAL + KARŞI-YÖN (aktivasyon geciktiriyor).
    41714323 2026 (Nat Commun) — Mediobazal hipotalamus snRNA-seq,
             disi/erkek, farkli beslenme: Agrp en duyarli, COK GLIAL
             POPULASYON STABIL, mikroglia/oligodendrosit orta degisim
             -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus koprusu.
    42522778 2026 (FASEB J) — Oligodendroglial Tango2 KO: serebellar
             miyelin kaybi, fosfolipit metabolizmasi DOWN, B5 takviyesi
             motor/miyelin kusurunu hafifletti -> ANIMAL + PARTIAL + DNL.

  -> farkli kaynak 32 -> 35; 11 kenar. K13 on-kayit: scratch/k13-va325.md.
  NOT: K5 aleyhte arama 41102947 (aktivasyon olgunlasmayi GECIKTIRDI),
       41714323 (glial popülasyonlar beslenmeye KARŞI stabil) ve
       42522778'i (B5 takviyesi geri çevirdi) getirdi; 41065953/
       40603647/39325695/35966104/42742406/41801572/39043444/
       42562142/42811021/42782771 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin beslisi acik;
       fare OPC/miyelin ve hipotalamik snRNA-seq; fruktoz yok (K12e).
  Dedup uygulanir. Matris v261. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41102947", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:41102947", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41102947", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41714323", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41714323", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41714323", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:41714323", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42522778", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42522778", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42522778", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42522778", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA324-kanonik-v249.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA325-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41102947", "MOUSE NG2/Sox10-positive OPC chemogenetic hM3Dq activation 2026 (Glia)",
                    "activating hM3Dq in NG2- or Sox10-lineage cells raised intracellular calcium, promoted OPC proliferation and reduced oligodendrocyte maturation and myelin-protein synthesis; in vivo it delayed postnatal myelination and in adults caused myelin loss and oligodendrocyte apoptosis",
                    "yes - ANIMAL + PARTIAL (counter-direction: activation delays maturation)"])
        w.writerow(["41714323", "MOUSE mediobasal hypothalamic snRNA-seq across sex and nutritional states 2026 (Nat Commun)",
                    "42 cell types were profiled; Agrp neurons were most nutrition-sensitive and dopaminergic/KNDy neurons showed sex-specific responses, while most glial populations including oligodendrocytes were stable and only microglia/oligodendrocytes varied moderately",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (glial stability) + hypothalamus bridge"])
        w.writerow(["42522778", "MOUSE constitutive and oligodendrocyte-specific Tango2 knockout 2026 (FASEB J)",
                    "oligodendroglial Tango2 loss caused cerebellar myelin loss, increased synapse number and downregulated phospholipid-metabolism programs; vitamin B5 supplementation alleviated motor deficits and myelin defects",
                    "yes - ANIMAL_MECHANISM + PARTIAL + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA325")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA325-kanonik-v250.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA324-matris-v260.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 158: NG2 glia 32 -> 35 sources; chemogenetic activation of NG2-lineage OPCs promotes proliferation but delays maturation, hypothalamic single-nucleus profiling shows most glia remain stable across nutritional states, and oligodendroglial Tango2 loss disrupts phospholipid metabolism and myelin — VA325")
    with (C / "VA325-matris-v261.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA325-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 158)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41102947 chemogenetic activation of NG2-lineage cells delayed myelination and reduced maturation instead of improving it"])
        w.writerow(["null_result", "41714323 most hypothalamic glial populations were stable across nutritional states; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41714323 -> hypothalamus; 42522778 -> DNL"])
        w.writerow(["already_in_graph", "41065953, 40603647, 39325695, 35966104, 42742406, 41801572, 39043444, 42562142, 42811021, 42782771 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse OPC/myelin and hypothalamic snRNA-seq; no hypothalamic NG2-glia + fructose + appetite/leptin measurement"])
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
