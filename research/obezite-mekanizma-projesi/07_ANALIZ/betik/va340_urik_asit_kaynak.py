"""VA340 — 7. KURAL 173. UYGULAMA: mek:ürik_asit (56 kenar, 34 kaynak).
  Denetim SIFIRDAN; 34-kaynak katmaninda yalnizca ürik_asit kaldi
  (ü, U+00FC; son hedef VA322'de 31→34 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43092846 2026 (Nutrients) — SUB12 probiyotik HUA farede serum UA,
             karaciger XOD ve böbrek iltihabini azaltti; süksinat
             takviyesi SUCNR1/HIF-1a üzerinden XOD'yi ARTIRDI
             -> ANIMAL + EVIDENCE + PARTIAL + KARŞI-YÖN + iltihap.
    42499222 2026 (J Clin Lab Anal) — 5719 kişi, 8.2 yil: SUA her
             mg/dL için T2D riskini artirdi AMA modele EKLEMEK
             öngörüyü İYİLESTIRMEDI -> EVIDENCE + MEASUREMENT_ABSENT.
    42736555 2026 (BMC Endocr Disord) — CHARLS: UA-T2D ilişkisi
             büyük ölçüde BMI aracili; yüksek-UA/düşük-NHHR grubunun
             insidansi Referans ile aynı -> EVIDENCE + PARTIAL (KARŞI).

  -> farkli kaynak 34 -> 37; 9 kenar. K13 on-kayit: scratch/k13-va340.md.
  NOT: K5 aleyhte arama 42499222 (SUA anlamli ama öngörüye katki yok),
       42736555 (yüksek-UA/düşük-NHHR referansla aynı risk), 43092846
       (süksinat XOD'yi artirdi) ve 42332868'i (MR'de irk uyusmazligi
       uyarisi) getirdi; 43016920/42336330/42717509/41973151/
       42991583/42190810 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+ürik_asit+fruktoz+iştah/leptin beslisi acik;
       fare HUA ve insan kohortlari; merkezi hipotalamik ölçüm yok
       (K12e korundu).
  Dedup uygulanir. Matris v276. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43092846", "mek:ürik_asit", "ANIMAL_MECHANISM"),
    ("PMID:43092846", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:43092846", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:43092846", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42499222", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42499222", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42499222", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42736555", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42736555", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA339-kanonik-v264.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA340-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43092846", "MOUSE potassium-oxonate/adenine hyperuricaemia with L. paracasei SUB12 2026 (Nutrients)",
                    "oral SUB12 lowered serum urate, hepatic xanthine-oxidase activity and renal inflammation and altered urate transporters; the strain consumed succinate and reduced succinate-producing bacteria, while succinate supplementation increased XOD activity through SUCNR1/HIF-1alpha",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction via succinate) + inflammation bridge"])
        w.writerow(["42499222", "HUMAN 5719 participants, Tehran Lipid and Glucose Study 2026 (J Clin Lab Anal)",
                    "over 8.2 years each 1 mg/dL higher serum uric acid predicted incident type-2 diabetes (HR 1.18) with a rising quartile trend, but adding uric acid to established prediction models did not improve the C-index or discrimination",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no incremental predictive value)"])
        w.writerow(["42736555", "HUMAN CHARLS cohort 8150 adults, uric acid versus NHHR 2026 (BMC Endocr Disord)",
                    "the uric-acid association with incident diabetes was largely mediated through BMI, the high-uric-acid/low-NHHR group had an incidence comparable with the reference group, and NHHR was the more prominent independent risk marker",
                    "yes - EVIDENCE + PARTIAL (counter-direction: BMI-mediated and no excess in high-UA/low-NHHR)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA340")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA340-kanonik-v265.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA339-matris-v275.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 173: uric acid 34 -> 37 sources; a probiotic lowers urate through succinate-SUCNR1-HIF1alpha-XOD signalling, serum urate predicts incident diabetes without improving risk prediction, and its diabetes association is largely BMI-mediated with no excess in high-urate/low-NHHR — VA340")
    with (C / "VA340-matris-v276.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA340-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 173)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42499222 serum urate did not improve C-index/discrimination when added to established diabetes prediction models; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "43092846 succinate supplementation raised XOD activity; 42736555 high-urate/low-NHHR incidence matched the reference group and urate risk was largely BMI-mediated"])
        w.writerow(["bridges", "43092846 -> inflammation via renal inflammation"])
        w.writerow(["already_in_graph", "43016920, 42336330, 42717509, 41973151, 42991583, 42190810 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse hyperuricaemia and human cohorts; no hypothalamic uric-acid + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ürik_asit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
