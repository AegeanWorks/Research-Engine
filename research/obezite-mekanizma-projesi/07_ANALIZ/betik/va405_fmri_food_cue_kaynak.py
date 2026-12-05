"""VA405 — 7. KURAL 236. UYGULAMA: mek:fMRI_food_cue (45 kaynak).
  Denetim SIFIRDAN; dalga-4 raporları geliş sırasıyla işleniyor.
  Adaylar alt-ajan (ses_dd8442506ffe3yISW9w0Ma6eo1), EPMC core
  EXT_ID ile ana oturumda yeniden dogrulandi:
    35715625 2022 (Int J Obes, RCT) — intranazal insulin açlığı
             AZALTTI AMA düşük kalorili ipuçlarına isteği ARTIRDI
             -> KARŞI-YÖN + iştah.
    39088267 2024 (JCI Insight) — FTO AT taşıyıcıları bariatrik
             cerrahide daha az kilo kaybetti, ipucu BOLD'u yüksek;
             ghrelin ile negatif ilişki -> KARŞI-YÖN + iştah.
    40071542 2025 (Hum Brain Mapp) — cihazla ölçülen aktivite/
             sedanter zaman, hipokampus/dorsal striatum ipucu yanıtı
             -> hipokampus + iştah.

  -> farkli kaynak 45 -> 48; 13 kenar. K13: scratch/k13-va405.md.
  NOT: 42562858 VEP/EEG, 40734944 resting-state, 41683308/
       39896204/37145965 zayıf, 39964683 metabolik değil; derlemeler.
  NOT: insan+hipotalamus+fMRI_food_cue+fruktoz+iştah/leptin beslisi
       acik; insan kortikal/limbik; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v339. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:35715625", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:35715625", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:35715625", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:35715625", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:39088267", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:39088267", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:39088267", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:39088267", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40071542", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40071542", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:40071542", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:40071542", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:40071542", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA402-kanonik-v327.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA405-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["35715625", "HUMAN 60 normal-weight and overweight adults, randomised intranasal insulin versus placebo with food-cue fMRI 2022 (International Journal of Obesity)",
                    "insulin increased amygdala food-cue reactivity with higher insulin-evoked responsivity in overweight women and normal-weight men, insular insulin action tracked peripheral sensitivity and DLPFC responses diverged by sex; insulin reduced hunger yet increased desire-to-eat for low-caloric cues, while leptin was not measured",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT (leptin unmeasured) + counter-direction (hunger down, desire up) + appetite bridge"])
        w.writerow(["39088267", "HUMAN 42 bariatric-surgery patients genotyped for FTO rs9939609 with cue-reactivity and resting-state fMRI plus ghrelin 2024 (JCI Insight)",
                    "A-allele carriers lost less BMI at 12 to 60 months and showed greater food-cue BOLD in dorsolateral and dorsomedial prefrontal cortex and insula, and within carriers weight loss correlated negatively with ghrelin and with that activation; leptin was not measured",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT (leptin unmeasured) + counter-direction (weight loss inversely related to ghrelin and cue activation) + appetite bridge"])
        w.writerow(["40071542", "HUMAN 51 adults with food-cue fMRI and seven-day accelerometry 2025 (Human Brain Mapping)",
                    "moderate-to-vigorous physical activity was negatively associated with low-energy versus non-food cue reactivity in precentral gyrus, hippocampus, posterior insula and amygdala but positively in dorsal striatum, while sedentary time related positively to high-energy cue reactivity in dorsal posterior cingulate; fructose and leptin were not measured",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + MEASUREMENT_ABSENT (fructose/leptin) + hippocampus/appetite bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA405")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA405-kanonik-v328.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA402-matris-v338.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 236: food-cue fMRI 45 -> 48 sources; insulin lowers hunger while raising desire for low-calorie cues, FTO risk carriers lose less weight with stronger cue activation after bariatric surgery, and device-measured activity and sedentary time relate differently to hippocampal and striatal cue responses — VA405 (subagent research re-verified in main session)")
    with (C / "VA405-matris-v339.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA405-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 236)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "35715625 insulin reduced hunger but increased desire for low-caloric cues; 39088267 weight loss inversely related to ghrelin and cue activation"])
        w.writerow(["null_result", "35715625 and 39088267 leptin unmeasured; 40071542 fructose and leptin unmeasured; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "35715625 and 39088267 -> appetite; 40071542 -> hippocampus/appetite"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8442506ffe3yISW9w0Ma6eo1; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42562858 VEP/EEG, 40734944 resting-state, 41683308/39896204/37145965 weaker alternates, reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human food-cue fMRI cohorts; no hypothalamic food-cue fMRI + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI_food_cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
