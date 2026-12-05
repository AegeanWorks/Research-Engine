"""VA272 — 7. KURAL 105. UYGULAMA: mek:NG2_glia (30 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda NG2_glia (son hedef VA259).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    25100858 2016 (Cereb Cortex) — NG2 KO: nöron-NG2 sinapslari NORMAL
             olustu, AMPAR kinetigi/baglanma etkilenmedi
             -> EVIDENCE + MEASUREMENT_ABSENT + hipokampus koprusu.
    37686294 2023 (IJMS) — Hipokampal NG2 glia: P10-60 arasinda
             innervasyon azaldi, eriskinde sinaptikten ekstrasinaptik
             GABA-A'ya gecis (gamma2↓, alpha5↑) -> EVIDENCE + TEMPORAL
             + PARTIAL + hipokampus koprusu.
    42493478 2026 (Adv Sci) — RLIM/SLC7A11/GSH ekseni OL/OPC'de
             ferroptoz direncini sagliyor; GSH takviyesi miyelini kurtardi
             -> ANIMAL + PARTIAL (gelisimsel) .

  -> farkli kaynak 23 -> 26; 9 kenar. K13 on-kayit: scratch/k13-va272.md.
  NOT: K5 aleyhte arama 25100858 (NG2 gerekli degil) ve 37686294'u getirdi;
       NG2+fructose 0 hit. 27166944/42782771 zaten grafikte, sayilmadi.
  NOT: insan+hipotalamus+NG2+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v208. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:25100858", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:25100858", "mek:NG2_glia", "MEASUREMENT_ABSENT"),
    ("PMID:25100858", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:37686294", "mek:NG2_glia", "EVIDENCE_LINK"),
    ("PMID:37686294", "mek:NG2_glia", "TEMPORAL_CONTEXT"),
    ("PMID:37686294", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
    ("PMID:37686294", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42493478", "mek:NG2_glia", "ANIMAL_MECHANISM"),
    ("PMID:42493478", "mek:NG2_glia", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA271-kanonik-v196.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:NG2_glia")

    with (C / "VA272-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["25100858", "MOUSE NG2 KO hippocampus 2016 (Cereb Cortex)",
                    "neuron-NG2 synapses formed normally without NG2; short-term plasticity, connectivity, AMPAR current kinetics and density unaffected; NG2-independent developmental acceleration",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT + hippocampus bridge"])
        w.writerow(["37686294", "MOUSE juvenile/adult hippocampus 2023 (IJMS)",
                    "innervation of hippocampal NG2 glia decreased between postnatal day 10 and 60; adults showed extrasynaptic GABA-A activation with gamma2 down and alpha5 up",
                    "yes - EVIDENCE + TEMPORAL + PARTIAL + hippocampus bridge"])
        w.writerow(["42493478", "MOUSE OL-lineage Rlim ablation 2026 (Adv Sci)",
                    "RLIM polyubiquitinates SLC7A11 to sustain membrane localisation; lineage ablation reduced SLC7A11, impaired OPC proliferation and caused ferroptosis with myelination defects; GSH supplementation rescued",
                    "yes - ANIMAL + PARTIAL (neurodevelopmental model)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA272")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:NG2_glia")
    genuinely_new = after - before

    with (C / "VA272-kanonik-v197.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA271-matris-v207.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 105: NG2-glia 23 -> 26 sources; NG2 protein is dispensable for neuron-glia synapses, hippocampal innervation switches postnatally to extrasynaptic GABA-A, and RLIM-SLC7A11-GSH gates OPC ferroptosis — VA272")
    with (C / "VA272-matris-v208.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA272-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 105)"])
        w.writerow(["target", "mek:NG2_glia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "25100858 NG2 deletion did not affect synapse formation or AMPAR properties; MEASUREMENT_ABSENT"])
        w.writerow(["temporal", "37686294 postnatal day 10-60 switch to extrasynaptic GABA-A in hippocampal NG2 glia"])
        w.writerow(["bridges", "25100858 and 37686294 -> hippocampus (same cells measured)"])
        w.writerow(["already_in_graph", "27166944, 42782771 present; not re-counted"])
        w.writerow(["human_triad", "NG2+fructose search returned 0 hits; no human hypothalamic NG2 + fructose + appetite/leptin"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"NG2 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
