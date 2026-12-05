"""VA385 — 7. KURAL 218. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (82 kenar, 42 kaynak).
  Denetim SIFIRDAN; 42-kaynak katmaninda MRS_BRAIN_FRUCTOZ (alfabetik
  ilk; son hedef VA367'de 39→42 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42122474 2026 (Sensors) — İlk insan HP [1-13C]aKG MRS, n=3:
             aKG rezonansı ve glutamat sinyali, tekrarlanabilir ->
             EVIDENCE + PARTIAL (yöntemsel) + PET görüntüleme.
    42384016 2026 (Diabetes) — T1DM hipoglisemi, MRS: BHB katkısı
             yüksek, MCT diyeti çalışma belleğini iyileştirdi AMA
             kontraregülatör hormonlar DEĞİŞMEDİ -> MEASUREMENT_ABSENT
             + PARTIAL (KARŞI-YÖN).
    42951684 2026 (Schizophr Bull) — 7T MRS psikoz, 64+42+43:
             oksipital NAA düşük, NAAG sadece EĞİLİM, beyin glukozu
             yüksek -> MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 42 -> 45; 10 kenar. K13 on-kayit: scratch/k13-va385.md.
  NOT: K5 aleyhte arama 42384016 (hormon yanıtı değişmedi), 42951684
       (NAAG eğilim düzeyinde), 42122474 (yöntemsel uygulanabilirlik)
       ve 42026769'u (tekrarlanabilirlik) getirdi; 42613015/
       42216701/41934329/40273422 zaten grafikte, derlemeler birincil
       olmadigi icin elendi.
  NOT: insan+hipotalamus+MRS_BRAIN_FRUCTOZ+fruktoz+iştah/leptin
       beslisi acik; insan MRS çalışmaları; merkezi fruktoz ölçümü
       yok (K12e korundu).
  Dedup uygulanir. Matris v321. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42122474", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42122474", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:42122474", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42384016", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42384016", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:42384016", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:42384016", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42951684", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42951684", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:42951684", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA384-kanonik-v309.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA385-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42122474", "HUMAN three healthy volunteers, first-in-human hyperpolarised [1-13C]alpha-ketoglutarate brain MR spectroscopy 2026 (Sensors)",
                    "a sterile polarisation protocol reached reproducible 30.5% polarisation, and time-resolved spectra showed HP alpha-ketoglutarate and measurable downstream glutamate signals across repeat acquisitions, establishing feasibility and safety",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (methodological, n=3) + brain-metabolic-imaging bridge"])
        w.writerow(["42384016", "HUMAN type-1 diabetes and healthy participants, magnetic resonance spectroscopy during clamped hypoglycaemia plus a randomised medium-chain-triglyceride dietary trial 2026 (Diabetes)",
                    "infused beta-hydroxybutyrate contributed more to brain metabolism in type-1 diabetes than in controls, and medium-chain triglycerides raised working-memory performance and regional brain activation during hypoglycaemia, but counterregulatory hormone responses were unchanged",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (counter-direction: ketone support beneficial) + MEASUREMENT_ABSENT (hormones unchanged) + brain-metabolic-imaging bridge"])
        w.writerow(["42951684", "HUMAN 64 people with psychotic psychopathology, 42 first-degree relatives and 43 controls, 7 T ultra-short-echo MRS 2026 (Schizophrenia Bulletin)",
                    "occipital N-acetyl-aspartate was lower in patients and relatives and brain glucose was higher in patients, while the prefrontal N-acetyl-aspartylglutamate difference was only a trend; metabolite clusters tracked symptoms, cognition and task performance",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (NAAG only a trend) + PARTIAL (exploratory clustering)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA385")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA385-kanonik-v310.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA384-matris-v320.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 218: brain MRS 42 -> 45 sources; hyperpolarised alpha-ketoglutarate spectroscopy is feasible in humans, ketone bodies support brain metabolism during hypoglycaemia without changing counterregulation, and psychotic psychopathology shows lower NAA with only trend-level NAAG differences — VA385")
    with (C / "VA385-matris-v321.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA385-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 218)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42384016 ketone availability improved working-memory and brain activation during hypoglycaemia rather than worsening it"])
        w.writerow(["null_result", "42384016 counterregulatory hormone responses unchanged; 42951684 prefrontal NAAG difference only a trend; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42122474 and 42384016 -> brain metabolic imaging; no fructose-specific MRS measurement in this turn"])
        w.writerow(["already_in_graph", "42613015, 42216701, 41934329, 40273422, 41219687 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human MRS cohorts only; no hypothalamic fructose MRS + appetite/leptin measurement"])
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
