"""VA401 — 7. KURAL 234. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (45 kaynak).
  Denetim SIFIRDAN; kaynaklar MRS alt-ajani raporundan
  (ses_dd8531c6dffedEogqrqgwooNGJ), EPMC core ile dogrulandi:
    41633023 2026 (Psychiatry Res Neuroimaging, RCT) — keton ester
             FDG-PET+MRS: beyin glukozu %17 düştü, BHB üç kat arttı,
             AUD-kontrol FARKI YOK -> MEASUREMENT_ABSENT + PET.
    42689174 2026 (Imaging Neurosci) — HP 13C bikarbonat/PDH akısı
             eksitatör nöron dağılımıyla ilişkili -> PET köprüsü.
    41731302 2026 (Magn Reson Med) — 7T deuteriyum MRSI mutlak
             kantitasyon, glioblastoma laktat/Glx -> PET köprüsü.
  NOT: 37465695 sadece fare KARACİĞER fruktoz DMI; 40500435/
       41873554/42216701/41712132 zaten grafikte; derlemeler.
  NOT: fruktoz-ağırlıklı beyin MRS birincili YOK; bu tur insan
       beyin-metabolizma MRS/PET yöntemleri, K12e beşlisi açık.
  -> farkli kaynak 45 -> 48; 10 kenar. K13: scratch/k13-va401.md.
  Dedup uygulanir. Matris v337. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41633023", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41633023", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:41633023", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41633023", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42689174", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42689174", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:42689174", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41731302", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41731302", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41731302", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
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
    with ((C / "VA400-kanonik-v325.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA401-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41633023", "HUMAN 10 participants with alcohol-use disorder and controls, ketone-ester FDG-PET and cingulate BHB MRS 2026 (Psychiatry Research: Neuroimaging)",
                    "a single ketone-ester dose lowered blood glucose, raised beta-hydroxybutyrate and reduced brain glucose metabolism by about 17% across frontal, occipital, cingulate, hippocampal, amygdalar and insular regions, tripled cingulate BHB and reduced craving, with no major differences between diagnostic groups",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no AUD-control difference) + PARTIAL (counter-direction: ketone substitution lowered glucose metabolism) + brain-metabolic-imaging bridge"])
        w.writerow(["42689174", "HUMAN 40 healthy volunteers, hyperpolarised 13C-pyruvate MRI with Allen Human Brain Atlas transcriptomics 2026 (Imaging Neuroscience)",
                    "regions with higher excitatory-neuron transcript expression showed a higher bicarbonate-to-pyruvate ratio indicating greater pyruvate-dehydrogenase flux, robust across two parcellations and spatial-autocorrelation controls",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (oxidative flux, not fructose) + brain-metabolic-imaging bridge"])
        w.writerow(["41731302", "HUMAN 12 healthy volunteers and 5 treatment-naive glioblastoma patients, absolute 7T deuterium MRSI quantification 2026 (Magnetic Resonance in Medicine)",
                    "calibrated 7T 2H MRSI yielded absolute HDO, glucose, glutamate and lactate maps with higher tumour lactate production and altered glutamine-glutamate relative to healthy tissue and inter-patient heterogeneity",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (methodological, tumour compartment, only two glucose-loaded controls) + brain-metabolic-imaging bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA401")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA401-kanonik-v326.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA400-matris-v336.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 234: brain MRS node 45 -> 48 sources; a ketone ester lowers brain glucose while raising cingulate BHB, hyperpolarised bicarbonate flux tracks excitatory-neuron distribution, and absolute 7T deuterium MRSI quantifies tumor metabolism — VA401 (subagent research re-verified in main session; no fructose-specific brain MRS primary)")
    with (C / "VA401-matris-v337.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA401-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 234)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "41633023 no major AUD-versus-control differences; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "41633023 ketone substitution reduced brain glucose metabolism while raising cingulate BHB"])
        w.writerow(["bridges", "all three -> brain metabolic imaging via same-subject PET/MRS or quantitative MRSI"])
        w.writerow(["scope_note", "No fructose-specific brain MRS primary exists; the node remains supplied by human brain metabolic spectroscopy studies, with the five-element gap explicitly open"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8531c6dffedEogqrqgwooNGJ; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "37465695 mouse liver fructose DMI only; 40500435, 41873554, 42216701, 41712132, 40273422 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human brain spectroscopy cohorts; no hypothalamic fructose MRS + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
