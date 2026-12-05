"""VA393 — 7. KURAL 226. UYGULAMA: mek:hipotalamik_gliosis (43 kaynak).
  Denetim SIFIRDAN; hedef hipotalamik_gliosis (son doğrudan VA357,
  37→40; köprülerle 43'e çıktı).

  Adaylar explore alt-ajani (ses_dd886f861fferGUNxptSRdbRP1),
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    32659044 2021 (Glia) — HFD postprandiyal GFAP+/Iba1+ aktivasyonu,
             DREADD/PLX5622 ile iki hücre tipi -> ANIMAL + hipotalamus.
    23671260 2013 (Endocrinology) — yüksek sükroz IL-6/TNFα ve
             mikrogliayı artırdı AMA ASTROGLIOSIS YOK/GFAP azaldı ->
             MEASUREMENT_ABSENT + KARŞI-YÖN.
    42986751 2026 (Cell Reports) — ME mikroglia ApoE lipid işleme,
             sHDL-LXR leptine duyarlılık/yeme -> ANIMAL + CVO.

  -> farkli kaynak 43 -> 46; 21 kenar. K13: scratch/k13-va393.md.
  NOT: 31255176 hipokampal, 42709289 gliosis dışı, 41082168 derleme;
       30979678/37534400 yedekte tutuldu.
  NOT: insan+hipotalamus+gliosis+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan hipotalamus/ME; merkezi fruktoz ölçümü yok.
  Dedup uygulanir. Matris v329. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:32659044", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:32659044", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:32659044", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:32659044", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:32659044", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:32659044", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:32659044", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:23671260", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:23671260", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:23671260", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:23671260", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:23671260", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:23671260", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:23671260", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42986751", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:42986751", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:42986751", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:42986751", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42986751", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42986751", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42986751", "mek:CVO", "EVIDENCE_LINK"),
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
    with ((C / "VA392-kanonik-v317.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA393-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["32659044", "MOUSE 1/3/6 h standard versus high-fat diet with DREADD inhibition of GFAP cells and PLX5622 microglial depletion 2021 (Glia)",
                    "high-fat diet rapidly raised hypothalamic GFAP and Iba1 expression with microglial morphological remodeling, increased inflammatory genes and altered energy-balance neuropeptides; both glial types were implicated with distinct kinetics",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/inflammation/astrocyte/microglia bridges"])
        w.writerow(["23671260", "RAT neonatal overnutrition followed by 33% sucrose with hypothalamic cytokine and glial markers 2013 (Endocrinology)",
                    "sucrose raised serum IL-1beta/IL-6, hypothalamic IL-6 and TNFalpha mRNA and microglia number with IkappaB/JNK phosphorylation in control rats but not neonatally overfed rats, while GFAP decreased despite increased microglia and adiposity",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no astrogliosis; sucrose-induced adiposity not associated with hypothalamic astrogliosis) + PARTIAL (microgliosis present) + counter-direction + hypothalamus/inflammation/microglia/astrocyte bridges"])
        w.writerow(["42986751", "MOUSE ApoE-dependent median-eminence microglia under Western diet with APOE4 manipulation and sHDL-LXR activation 2026 (Cell Reports)",
                    "ApoE-associated microglial states in the median eminence carried lipid-handling, interferon and stress programs; Western diet increased microglial lipid accumulation and altered myelin remodeling, and sHDL-LXR activation improved lipid handling, hypothalamic leptin responsiveness, food intake and weight gain",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + hypothalamus/inflammation/microglia/circumventricular bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA393")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA393-kanonik-v318.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA392-matris-v328.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 226: hypothalamic gliosis 43 -> 46 sources; high-fat diet engages GFAP and Iba1 cells within hours, sucrose-driven adiposity occurs without astrogliosis, and median-eminence ApoE microglia link lipid handling to leptin responsiveness — VA393 (subagent research re-verified in main session)")
    with (C / "VA393-matris-v329.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA393-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 226)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "23671260 sucrose increased inflammation and microglia while GFAP decreased, dissociating adiposity from astrogliosis"])
        w.writerow(["null_result", "23671260 no hypothalamic astrogliosis despite sucrose-induced adiposity; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "32659044 -> hypothalamus/inflammation/astrocyte/microglia; 23671260 -> hypothalamus/inflammation/microglia/astrocyte; 42986751 -> hypothalamus/inflammation/microglia/circumventricular"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd886f861fferGUNxptSRdbRP1; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "30979678 and 37534400 held as reserves; reviews and hippocampal studies excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat hypothalamus and median eminence; no hypothalamic gliosis + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
