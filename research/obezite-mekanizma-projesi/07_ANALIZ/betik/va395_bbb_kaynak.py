"""VA395 — 7. KURAL 228. UYGULAMA: mek:BBB (44 kaynak).
  Denetim SIFIRDAN; 44-kaynak katmaninda BBB (alfabetik ilk; son
  hedef VA372'de 40→43 oldu).

  Adaylar explore alt-ajani (ses_dd85fdd6dffeS2MkPYU0WbyuCf),
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    30616618 2019 (Fluids Barriers CNS) — DIO T2DM fare, hipotalamus/
             hipokampus BBB geçirgenliği arttı; topiramat ZO-1/claudin-12
             ile düzeltti -> KARŞI-YÖN + hipotalamus/hipokampus.
    30498224 2018 (Sci Rep) — Ins2AKITA genetik hiperglisemi: BBB
             geçirgenliği/perisit DEĞİŞMEDİ -> MEASUREMENT_ABSENT.
    36907120 2023 (Mult Scler Relat Disord) — obezite EAE'yi
             BBB bozulmasıyla ağırlaştırdı -> iltihap/mikroglia.

  -> farkli kaynak 44 -> 47; 14 kenar. K13: scratch/k13-va395.md.
  NOT: 38678254/43023262/42730797 derleme; 29284375/42642765/
       40381494/39043444/40418654 zaten grafikte; 39754250 doğrudan
       geçirgenlik ölçmedi.
  NOT: insan+hipotalamus+BBB+fruktoz+iştah/leptin beslisi acik;
       fare modelleri; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v331. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:30616618", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:30616618", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:30616618", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:30616618", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:30616618", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:30498224", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:30498224", "mek:BBB", "MEASUREMENT_ABSENT"),
    ("PMID:30498224", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:36907120", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:36907120", "mek:BBB", "ANIMAL_MECHANISM"),
    ("PMID:36907120", "mek:BBB", "PARTIAL_MEASUREMENT"),
    ("PMID:36907120", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:36907120", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:36907120", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA394-kanonik-v319.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:BBB")

    with (C / "VA395-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["30616618", "MOUSE diet-induced obese type-2-diabetic mice with topiramate prevention and treatment 2019 (Fluids and Barriers of the CNS)",
                    "high-fat feeding increased brain entry of 14C-sucrose and 99mTc-albumin, with sucrose permeability rising specifically in hypothalamus and hippocampus; topiramate attenuated the leak, lowered oxidative stress and raised ZO-1 and claudin-12, with distinct retinal timing",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: intervention restored barrier) + hypothalamus/hippocampus bridges"])
        w.writerow(["30498224", "MOUSE genetic Ins2-AKITA hyperglycaemia with tracer, transcriptional and morphological BBB assessment 2018 (Scientific Reports)",
                    "using a genetic model avoiding streptozotocin artefacts, prolonged systemic hyperglycaemia produced neither altered BBB permeability nor morphological changes in brain vasculature or pericytes, dissociating hyperglycaemia from barrier leakage",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no permeability or pericyte change) + PARTIAL"])
        w.writerow(["36907120", "MOUSE high-fat-diet obesity in experimental autoimmune encephalomyelitis 2023 (Multiple Sclerosis and Related Disorders)",
                    "obese mice had worse EAE clinical scores and spinal-cord lesions with BBB disruption, elevated pro-inflammatory monocytes/macrophages and IFN-gamma CD4 T cells, and resident microglia activation; immune infiltrates showed no pre-onset compartment differences",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + inflammation/microglia/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA395")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:BBB")
    genuinely_new = after - before

    with (C / "VA395-kanonik-v320.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA394-matris-v330.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 228: BBB 44 -> 47 sources; diet-induced diabetes increases hypothalamic and hippocampal tracer permeability with topiramate restoring tight junctions, genetic hyperglycaemia alone causes no barrier leak, and obesity aggravates EAE through BBB disruption — VA395 (subagent research re-verified in main session)")
    with (C / "VA395-matris-v331.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA395-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 228)"])
        w.writerow(["target", "mek:BBB"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "30616618 topiramate restored tight junctions and reduced tracer leak; 36907120 obesity-driven BBB disruption aggravated EAE"])
        w.writerow(["null_result", "30498224 prolonged genetic hyperglycaemia produced no BBB permeability or pericyte changes; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "30616618 -> hypothalamus/hippocampus; 36907120 -> inflammation/microglia/hypothalamus"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd85fdd6dffeS2MkPYU0WbyuCf; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "29284375, 42642765, 40381494, 39043444, 40418654 present; reviews and no-tracer studies excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse diet-diabetes and EAE models; no hypothalamic BBB + fructose + appetite/leptin measurement"])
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
