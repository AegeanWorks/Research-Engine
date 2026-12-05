"""VA331 — 7. KURAL 164. UYGULAMA: mek:RS_fMRI (49 kenar, 33 kaynak).
  Denetim SIFIRDAN; 33-kaynak katmaninda RS_fMRI (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42322676 2026 (Psychiatry Res Neuroimaging) — SZ ve adiposity-esislik
             kontrol, aç/tok RS-fMRI: FC modelleri her iki grupta ödül/
             yeme bölgelerinden etkilendi AMA ağlar tanı ve duruma göre
             degisti -> EVIDENCE + TEMPORAL + PARTIAL + fMRI koprusu.
    39914619 2025 (Neuropharmacology) — Uyanik siçan rsfMRI: GLP-1 ve
             amilin FC/aktivite etkileri CINSIYETE GÖRE AYRIŞTI; yeme
             azalmasini suren bölgeler erkek/diside farkli -> EVIDENCE +
             ANIMAL + PARTIAL (KARŞI-YÖN) + iştah/hipotalamus koprusti.
    39873400 2025 (Obesity) — LSG sonrasi 12 ay: mOFC RSFC ARTTI, GMV
             azaldi, kilo kaybi ile iliskili AMA GENEL BILIŞSEL
             iyileşme YOK -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 33 -> 36; 13 kenar. K13 on-kayit: scratch/k13-va331.md.
  NOT: K5 aleyhte arama 39914619 (cinsiyete gore zit ag etkileri),
       39873400 (bilissel iyilesme yok), 42322676 (ag deseni taniya/
       açlik durumuna gore degisiyor) ve 40893427'yi (SCFA ile RS FC
       iliskisi yok) getirdi; 43030110/43012903/42230985/41906407/
       41128009/40893427/42058712/40878593 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+RS_fMRI+fruktoz+iştah/leptin beslisi acik;
       insan kortikal aglar ve siçan rsfMRI; fruktoz/leptin ayni
       protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v267. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42322676", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42322676", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:42322676", "mek:RS_fMRI", "TEMPORAL_CONTEXT"),
    ("PMID:42322676", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:39914619", "mek:RS_fMRI", "ANIMAL_MECHANISM"),
    ("PMID:39914619", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:39914619", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:39914619", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:39914619", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:39873400", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:39873400", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:39873400", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
    ("PMID:39873400", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA330-kanonik-v255.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA331-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42322676", "HUMAN 46 schizophrenia and 46 adiposity-matched controls, fasted/fed resting-state fMRI 2026 (Psychiatry Res Neuroimaging)",
                    "machine-learning resting-state connectivity patterns predicted percent body fat in both groups using reward/eating regions, but fasted predictions in schizophrenia involved limbic and sensorimotor networks while fed predictions involved visual, default-mode and executive-control networks",
                    "yes - EVIDENCE + TEMPORAL_CONTEXT (fasted/fed) + PARTIAL + food-cue bridge"])
        w.writerow(["39914619", "RAT awake male and female resting-state fMRI after GLP-1 or amylin 2025 (Neuropharmacology)",
                    "GLP-1 and amylin produced sex-divergent brain-activity and functional-connectivity patterns, and correlations with subsequent food intake implicated different brain regions in males and females",
                    "yes - ANIMAL + EVIDENCE + PARTIAL (counter-direction, sex divergence) + appetite/hypothalamus bridges"])
        w.writerow(["39873400", "HUMAN 18 obesity patients before and 12 months after sleeve gastrectomy, seed-based RSFC 2025 (Obesity)",
                    "right medial orbitofrontal RSFC increased and bilateral grey-matter volume decreased after surgery, with weight loss related to RSFC and triglycerides, but no significant improvement in general cognition",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no cognitive improvement) + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA331")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA331-kanonik-v256.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA330-matris-v266.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 164: resting-state fMRI 33 -> 36 sources; adiposity connectivity patterns shift with diagnosis and fasting state, GLP-1 and amylin engage sex-divergent awake-rat networks, and sleeve gastrectomy raises medial orbitofrontal RSFC without improving general cognition — VA331")
    with (C / "VA331-matris-v267.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA331-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 164)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "39914619 GLP-1 and amylin connectivity effects diverge by sex with different regions driving intake reduction"])
        w.writerow(["null_result", "39873400 no significant general cognitive improvement after sleeve gastrectomy despite increased mOFC RSFC; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42322676 -> food-cue; 39914619 -> appetite/hypothalamus; 39873400 -> appetite"])
        w.writerow(["already_in_graph", "43030110, 43012903, 42230985, 41906407, 41128009, 40893427, 42058712, 40878593 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human cortical networks and awake-rat rsfMRI; no hypothalamic RS-fMRI + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"RS_fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
