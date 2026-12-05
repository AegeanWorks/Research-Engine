"""VA413 — 7. KURAL 246. UYGULAMA: mek:NG2_glia (47 kaynak).
  Denetim SIFIRDAN; dalga-6 NG2 raporu
  (ses_dd82d78b2ffeF37x87UmYD0xVy) EPMC core ile dogrulandi.
  ONEMLI: 42562142 zaten VA130/VA185'te (BBB/hipotalamus/CVO)
  mevcut oldugu icin HARIC tutuldu; yerine 39492773 dogrulandi.
    41946562 2026 (J Neurosci) — OPC Scd1 KO miyelinleşmeyi geciktirdi
             AMA olgun OL'de KO etkisiz -> MEASUREMENT_ABSENT + DNL.
    42567160 2026 (Neuron) — yaşlı OPC'de Bmal1/metabolizma bozuldu,
             SIRT2 kronoterapisi dinamiği geri getirdi.
    39492773 2025 (Curr Neuropharmacol) — anne HFD OPC sayısını azalttı,
             omega-3 geri döndürdü (dişi etkisi sınırlı).

  -> farkli kaynak 47 -> 50; 13 kenar. K13: scratch/k13-va413.md.
  NOT: 40933142 yorum, 42746370 metabolik sonuç yok, 41274925/
       42811396/43027286/41933839/41118118 derleme.
  NOT: insan+hipotalamus+NG2_glia+fruktoz+iştah/leptin beslisi
       acik; fare/sıçan OPC; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v349. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41946562", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:41946562", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:41946562", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:41946562", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:41946562", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42567160", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:42567160", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42567160", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:42567160", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:39492773", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:39492773", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:39492773", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:39492773", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA412-kanonik-v337.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA413-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41946562", "MOUSE OPC-specific and mature-OL-specific Scd1 deletion 2026 (Journal of Neuroscience)",
                    "OPC-specific loss of the monounsaturated-fatty-acid synthesis enzyme delayed oligodendrocyte maturation and caused hypomyelination in forebrain and optic nerve, yet deletion in mature oligodendrocytes had no effect on myelin maintenance or OL survival despite high enzyme expression there",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no effect in mature cells) + PARTIAL + DNL bridge"])
        w.writerow(["42567160", "MOUSE aged OPCs with Bmal1 loss and Sirt2 chronotherapy plus human iPSC-derived OPCs 2026 (Neuron)",
                    "aged OPCs showed dysregulated circadian-clock and metabolic genes, OPC-targeted Bmal1 loss drove metabolic dysfunction, senescence and impaired dynamics, and Sirt2-dependent chronotherapy restored OPC dynamics after demyelination with human iPSC OPCs recapitulating the disruption",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no fructose/leptin/hypothalamic readout)"])
        w.writerow(["39492773", "RAT maternal high-fat diet with post-weaning omega-3 diet and OPC/OL quantification 2025 (Current Neuropharmacology)",
                    "maternal high-fat diet reduced the quantity of oligodendrocyte precursor cells and mature oligodendrocytes in prelimbic, infralimbic and cingulate cortex of male offspring, and post-weaning omega-3 normalised these counts with a less pronounced effect in females, alongside reversal of depressive-like behaviour and myelin-marker changes",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (sex-limited normalization) + MEASUREMENT_ABSENT (no direct fructose/leptin measurement)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA413")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA413-kanonik-v338.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA412-matris-v348.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 246: NG2 glia 47 -> 50 sources; Scd1 is required only during oligodendrocyte differentiation, aged OPCs lose circadian-metabolic control reversible by Sirt2 chronotherapy, and maternal high-fat diet reduces OPC counts that omega-3 partly restores — VA413 (subagent research re-verified in main session; already-graphed 42562142 excluded)")
    with (C / "VA413-matris-v349.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA413-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 246)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41946562 Scd1 dispensable in mature oligodendrocytes despite early requirement; 39492773 sex-limited rescue by omega-3"])
        w.writerow(["null_result", "41946562 no maintenance phenotype; 42567160 and 39492773 lacked fructose/leptin readouts; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41946562 -> DNL via fatty-acid desaturation"])
        w.writerow(["already_in_graph", "42562142 already at VA130/VA185 (BBB/hypothalamus/CVO) and excluded; 40933142 comment, 42746370 no metabolic endpoint, reviews excluded"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd82d78b2ffeF37x87UmYD0xVy; 3 PMIDs re-verified and one duplicate removed in main session"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse and rat OPC models plus human iPSC OPCs; no hypothalamic NG2 + fructose + appetite/leptin measurement"])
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
