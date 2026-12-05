"""VA356 — 7. KURAL 189. UYGULAMA: mek:PET_beyin_metabolizma (61 kenar, 37 kaynak).
  Denetim SIFIRDAN; 37-kaynak katmaninda PET_beyin_metabolizma (alfabetik ilk;
  son hedef VA338'de 34→37 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42667923 2026 (EBioMedicine) — Tau YAYILIMI, tau yükünden daha iyi
             FDG hipometabolizmasini öngördü -> EVIDENCE + PARTIAL
             + KARŞI-YÖN.
    42757935 2026 (JAHA) — LVAD ile kronik HF arasinda biliş/biyomarker
             FARK YOK; hipometabolizma yalniz DÜZELTILMEMIŞ eşikte
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42209120 2026 (J Nucl Med) — PHAROS ilk insan görüntüleri: yüksek
             çözünürlüklü FDG/amiloid/DA PET; yöntem çalışmasi
             -> EVIDENCE + PARTIAL (METODIK SINIR).

  -> farkli kaynak 37 -> 40; 7 kenar. K13 on-kayit: scratch/k13-va356.md.
  NOT: K5 aleyhte arama 42667923 (yayilim>yük), 42757935 (grup farkı yok),
       42209120 (yöntem görüntüleri) ve 42458948'i (meta-analiz) getirdi;
       43041367/42945313/42978998/42395251/42981159/43019186/
       41908279 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+PET_beyin_metabolizma+fruktoz+iştah/leptin
       beslisi acik; insan FDG-PET kohortlari; fruktoz ölçülmedi (K12e).
  Dedup uygulanir. Matris v292. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42667923", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42667923", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42757935", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42757935", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42757935", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:42209120", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42209120", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA355-kanonik-v280.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA356-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42667923", "HUMAN ADNI and McGill cohorts, tau-PET plus FDG-PET 2026 (EBioMedicine)",
                    "spatial extent of tauopathy predicted FDG hypometabolism in the AD meta-ROI better than regional tau load and classified AD-like hypometabolism more accurately, with cortical extent also most predictive of cognition",
                    "yes - EVIDENCE + PARTIAL (counter-direction: extent exceeds load)"])
        w.writerow(["42757935", "HUMAN 19 LVAD and 13 chronic-heart-failure patients with FDG-PET 2026 (JAHA)",
                    "cognitive performance and neuronal-injury biomarkers did not differ between groups; frontotemporal hypometabolism appeared only at uncorrected thresholds, with more hypometabolic volumes in LVAD subjects in single-subject analyses",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no group differences, uncorrected findings) + PARTIAL"])
        w.writerow(["42209120", "HUMAN first-in-human PHAROS TOF/DOI PET scanner 2026 (J Nucl Med)",
                    "high-resolution FDG brain imaging with clear grey-white contrast plus amyloid and dopamine-transporter PET in patients; a system-performance report rather than a metabolic-disease finding",
                    "yes - EVIDENCE + PARTIAL (methodological scope)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA356")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA356-kanonik-v281.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA355-matris-v291.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 189: PET brain metabolism 37 -> 40 sources; tau spatial extent outperforms tau load in predicting FDG hypometabolism, LVAD and heart-failure groups show no cognitive or biomarker differences, and a first-in-human PET scanner demonstrates method-level scope — VA356")
    with (C / "VA356-matris-v292.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA356-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 189)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42757935 no differences in cognition or neuronal-injury biomarkers; metabolic findings only at uncorrected thresholds"])
        w.writerow(["counter_direction", "42667923 tau spatial extent predicted FDG hypometabolism better than tau load"])
        w.writerow(["scope_note", "42209120 is a first-in-human scanner performance report, not a metabolic finding; recorded as methodological evidence"])
        w.writerow(["bridges", "none - human FDG-PET without hypothalamic fructose or appetite/leptin measurement"])
        w.writerow(["already_in_graph", "43041367, 42945313, 42978998, 42395251, 42981159, 43019186, 41908279 present; meta-analysis excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human FDG-PET cohorts; no hypothalamic PET + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PET_beyin_metabolizma sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
