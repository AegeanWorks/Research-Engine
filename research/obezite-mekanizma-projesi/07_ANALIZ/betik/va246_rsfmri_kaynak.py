"""VA246 — 7. KURAL 79. UYGULAMA: mek:RS_fMRI (22 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli kalan mek grubunda RS_fMRI (son hedef VA216).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39877891 2025 (Int J Clin Health Psychol) — cocuk n=90, rs-fMRI+spDCM:
             sag hipokampus-sol postcentral girdaki cift yonlu inhibitor
             etkilesim 1 yil sonraki BMI ve yeme-yaklasma davranisini
             ongoruyor -> EVIDENCE + TEMPORAL + hipokampus/istah koprusu.
    41128009 2025 (Obesity) — kadin n=60 abdominal obezite, gucLu vs
             orta iştah alt tipleri: SA'da FPN/angular FC azaldi, MA'da
             DMN-FPN FNC ARTTI (adaptive) -> EVIDENCE + PARTIAL (cinsiyet/kesitsel).
    42780438 2026 (Front Aging Neurosci) — insan n=223, orta yas MetS:
             DMN icinde kucuk FC azalma (partial eta2=0.035), yas/cinsiyet
             etkilesimleri -> EVIDENCE + PARTIAL (kucuk etki, fruktoz yok).

  -> farkli kaynak 19 -> 22; 8 kenar. K13 on-kayit: scratch/k13-va246.md.
  NOT: K5 aleyhte arama 41128009 (MA'da artan FNC) ve 40893427 (SCFA-rsFC
       iliskisi YOK) sonuclarini getirdi; ikincisi zaten grafikte (VA175).
  NOT: insan+hipotalamus+fruktoz+rs-fMRI+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v182. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39877891", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:39877891", "mek:RS_fMRI", "TEMPORAL_CONTEXT"),
    ("PMID:39877891", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:39877891", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41128009", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:41128009", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42780438", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42780438", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA245-kanonik-v170.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA246-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39877891", "HUMAN children n=90, 1-year follow-up 2025 (Int J Clin Health Psychol)",
                    "resting-state fMRI plus spectral DCM: excess-weight children showed stronger inhibitory hippocampus->postcentral and weaker postcentral->hippocampus effective connectivity at baseline, predicting BMI and food-approach behavior one year later",
                    "yes - EVIDENCE + TEMPORAL + hippocampus/appetite bridges"])
        w.writerow(["41128009", "HUMAN women n=60 abdominal obesity 2025 (Obesity)",
                    "strong-appetite subtype showed reduced frontoparietal and angular-gyrus FC; moderate-appetite subtype showed INCREASED DMN-left FPN connectivity, framed as adaptive; cross-sectional, female-only",
                    "yes - EVIDENCE + PARTIAL (adaptive increase versus reduction)"])
        w.writerow(["42780438", "HUMAN n=223 midlife metabolic syndrome 2026 (Front Aging Neurosci)",
                    "MetS associated with modestly reduced within-network DMN connectivity (adjusted p=0.038, partial eta2=0.035), driven by abdominal obesity and low HDL; age and sex interacted with MetS group",
                    "yes - EVIDENCE + PARTIAL (small effect, no fructose exposure)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA246")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA246-kanonik-v171.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA245-matris-v181.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 79: RS-fMRI 19 -> 22 sources; hippocampal effective connectivity predicts food approach one year later, moderate-appetite females show adaptive connectivity increase, and midlife MetS shows only modest DMN reductions — VA246")
    with (C / "VA246-matris-v182.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA246-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 79)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "39877891 baseline connectivity predicts BMI and food approach at 1-year follow-up"])
        w.writerow(["partial", "41128009 female-only cross-sectional with adaptive increase in moderate-appetite subtype; 42780438 partial eta2=0.035"])
        w.writerow(["bridges", "39877891 -> hippocampus and appetite (food-approach behavior measured)"])
        w.writerow(["human_triad", "all three human but no fructose exposure and no hypothalamic RS-fMRI measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS-fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
