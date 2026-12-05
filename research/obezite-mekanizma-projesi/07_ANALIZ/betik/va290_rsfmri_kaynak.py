"""VA290 — 7. KURAL 123. UYGULAMA: mek:RS_fMRI (35 kenar, 26 kaynak).
  Denetim SIFIRDAN; 26-kaynak katmaninda RS_fMRI (son hedef VA273).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42058712 2026 (Front Nutr) — n=776 saglikli yetiskin, dinamik FC:
             BMI ile FC durumlarinin fraksiyonel pencere/ortalama bekleme
             suresi ILISKILI ama etkiler MÜTEVAZI
             -> EVIDENCE + PARTIAL (modest etki).
    41213081 2025 (Aging Dis) — n=89: MERKEZI obezite ag network
             ayrismasini azaltti AMA GENEL obezite etkilemedi; insulin
             direnci aracilik etti; kesitsel
             -> EVIDENCE + MEASUREMENT_ABSENT (genel obezite null)
             + PARTIAL.
    40510501 2025 (Front Nutr) — HCP n=198 obez vs n=291 kontrol:
             rDLPFC/insula ICC ve fALFF anormal, FC degisikleri BMI-
             yürütücü islev iliskisini kismen araciladi; noradrenalin
             tasayici/dopamin reseptör dagilimiyla iliski
             -> EVIDENCE + PARTIAL.

  -> farkli kaynak 26 -> 29; 7 kenar. K13 on-kayit: scratch/k13-va290.md.
  NOT: K5 aleyhte arama 41213081 (genel obezite ile iliski YOK), 42058712
       (mutevazi etki) ve 40510501'i getirdi; 42780438/42129352/41443331/
       41128009/39877891/40510501 zaten grafikte. 42415272 guvenilirlik
       siniri VA273'te islendi, tekrar sayilmadi.
  NOT: insan+hipotalamus+rs-fMRI+fruktoz+iştah/leptin beslisi acik;
       kortikal/ag ölçümleri, hipotalamus/fruktoz yok (K12e).
  Dedup uygulanir. Matris v226. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42058712", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:42058712", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:41213081", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:41213081", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
    ("PMID:41213081", "mek:RS_fMRI", "MEASUREMENT_ABSENT"),
    ("PMID:40510501", "mek:RS_fMRI", "EVIDENCE_LINK"),
    ("PMID:40510501", "mek:RS_fMRI", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA289-kanonik-v214.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:RS_fMRI")

    with (C / "VA290-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42058712", "HUMAN n=776 healthy young adults, dynamic FC 2026 (Front Nutr)",
                    "BMI correlated with fractional window and mean dwell time of a visual-network-dominant connectivity state and with reduced temporal variability of nodal/local efficiency, but associations were modest",
                    "yes - EVIDENCE + PARTIAL (modest effects, large cohort)"])
        w.writerow(["41213081", "HUMAN n=89 cognitively healthy older adults, central vs overall obesity 2025 (Aging Dis)",
                    "central but not overall obesity was associated with reduced network segregation; insulin resistance mediated links to intracortical myelin, cortical glucose metabolism and Abeta; cross-sectional",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (overall obesity not associated) + PARTIAL"])
        w.writerow(["40510501", "HUMAN HCP n=198 obese vs n=291 healthy weight 2025 (Front Nutr)",
                    "obesity showed aberrant ICC and fALFF in right DLPFC and left insula with altered FC; FC partially mediated BMI-to-executive-function relation and tracked noradrenaline transporter/dopamine receptor distributions",
                    "yes - EVIDENCE + PARTIAL (cross-modal receptor correlation)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA290")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:RS_fMRI")
    genuinely_new = after - before

    with (C / "VA290-kanonik-v215.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA289-matris-v225.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 123: resting-state fMRI 26 -> 29 sources; BMI shows modest dynamic-connectivity associations, central but not overall obesity reduces network segregation via insulin resistance, and obesity-related DLPFC/insula alterations partly mediate BMI-to-executive-function links — VA290")
    with (C / "VA290-matris-v226.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA290-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 123)"])
        w.writerow(["target", "mek:RS_fMRI"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "41213081 central obesity reduced network segregation but overall obesity did not; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "42058712 modest BMI associations in n=776; 40510501 cross-sectional HCP cohort with receptor-distribution correlations"])
        w.writerow(["bridges", "none added: all three are cortical/network-level human rs-fMRI measurements without hypothalamic or fructose measures"])
        w.writerow(["already_in_graph", "42780438, 42129352, 41443331, 41128009, 39877891 present; 42415272 reliability limit handled at VA273"])
        w.writerow(["human_triad", "human cortical/network rs-fMRI; no hypothalamic fructose + appetite/leptin measurement"])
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
