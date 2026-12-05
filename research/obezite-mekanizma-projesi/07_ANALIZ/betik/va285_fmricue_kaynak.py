"""VA285 — 7. KURAL 118. UYGULAMA: mek:fMRI_food_cue (33 kenar, 25 kaynak).
  Denetim SIFIRDAN; 25-kaynak katmaninda fMRI_food_cue (son hedef VA262).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39385774 2024 (Front Nutr) — Çocuk n=151: FTO rs9939609 risk aleli
             sag LATERAL HIPOTALAMUS'ta food-cue yanitini artirdi; MC4R
             ve PRS iliskili DEGILDI -> EVIDENCE + MEASUREMENT_ABSENT
             + hipotalamus koprusu (gercek hipotalamik olcum).
    36875231 2023 (Front Hum Neurosci) — Obez/az kilolu n=49: BOLD sinyali
             amigdal/NAc/DLPFC'de aliskti (HABITUASYON); SENSITIZASYON
             BULUNAMADI -> EVIDENCE + MEASUREMENT_ABSENT + istah koprusu.
    25060944 2015 (Addiction Biol) — n=18 nikotin/placebo crossover: nikotin
             OGTT sonrasi leptIN/grelin'in food-cue modulasyonunu vmPFC/
             amigdalada artirdi, iştah 'appetizer' etkisini dolayli degistirdi
             -> EVIDENCE + PARTIAL + leptin/istah koprusti.

  -> farkli kaynak 25 -> 28; 10 kenar. K13 on-kayit: scratch/k13-va285.md.
  NOT: K5 aleyhte arama 39385774 (MC4R/PRS null), 36875231 (sensitizasyon
       yok) ve 25060944'ü getirdi; 40730315/38237270/37236384 derleme,
       40806034/40877587/40101866 zaten grafikte, tekrar sayilmadi.
  NOT: 39385774 gerçek hipotalamik food-cue fMRI ÖLÇTÜ ama fruktoz/leptin
       yok; 25060944 leptin ölçtü ama hipotalamus yok. Beşli yine BIRLEŞMEDI.
  Dedup uygulanir. Matris v221. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39385774", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:39385774", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:39385774", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:36875231", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:36875231", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:36875231", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:25060944", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:25060944", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:25060944", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:25060944", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA284-kanonik-v209.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA285-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39385774", "HUMAN children n=151, food-commercial fMRI 2024 (Front Nutr)",
                    "each FTO rs9939609 obesity-risk allele related to higher food-cue response in right lateral hypothalamus independent of BMI; MC4R and obesity PRS were not related in any region",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (MC4R/PRS null) + hypothalamus bridge (genuine hypothalamic measurement)"])
        w.writerow(["36875231", "HUMAN overweight/obese adults n=49, food-cue fMRI 2023 (Front Hum Neurosci)",
                    "BOLD signal habituated over the task in left medial/lateral amygdala, nucleus accumbens and DLPFC; no brain region showed sensitization to food cues over time",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no sensitization) + appetite bridge"])
        w.writerow(["25060944", "HUMAN n=18 never-smokers, nicotine/placebo crossover, fasting/OGTT 2015 (Addiction Biol)",
                    "nicotine decreased fasting ghrelin correlations and increased leptin correlations in mesocorticolimbic areas; after OGTT it amplified ghrelin/leptin modulation of food-cue reactivity in vmPFC and amygdala and indirectly changed cue-induced appetite",
                    "yes - EVIDENCE + PARTIAL (nicotine challenge) + leptin and appetite bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA285")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA285-kanonik-v210.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA284-matris-v220.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 118: food-cue fMRI 25 -> 28 sources; FTO risk allele raises lateral-hypothalamic cue reactivity while MC4R/PRS are null, reward and control regions habituate rather than sensitize, and nicotine amplifies leptin/ghrelin modulation of vmPFC cue reactivity — VA285")
    with (C / "VA285-matris-v221.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA285-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 118)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "39385774 MC4R and PRS not related to cue reward responsivity; 36875231 no sensitization, only habituation; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "39385774 -> hypothalamus (genuine lateral-hypothalamic measurement); 36875231 -> appetite; 25060944 -> leptin and appetite"])
        w.writerow(["rejected", "40730315, 38237270, 37236384 reviews excluded; 40806034, 40877587, 40101866 already in graph"])
        w.writerow(["human_triad", "39385774 has human hypothalamus but no leptin/fructose; 25060944 has leptin but no hypothalamus; five-element triad still not in one record"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"food-cue fMRI sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
