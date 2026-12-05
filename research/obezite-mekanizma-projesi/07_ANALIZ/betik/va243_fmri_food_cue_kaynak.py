"""VA243 — 7. KURAL 76. UYGULAMA: mek:fMRI_food_cue (22 kenar, 19 kaynak).
  Denetim SIFIRDAN; 19 kaynakli en dusuk mek grubunda fMRI_food_cue (son hedef VA216).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    34245869 2021 (NeuroImage) — INSAN n=109, uc merkez: ac/tok durumda
             ghrelin/leptin ile food-cue reaktivitesi iliskisi; tok durumda
             ILISKI YOK -> EVIDENCE + PARTIAL + leptin koprusu.
    33868172 2021 (Front Endocrinol) — INSAN n=72: obezite+eklenmiş şeker
             etkileşimi postglukoz GLP-1'i azaltti; striatal cue yaniti ve
             buffet yemesi ölçüldü -> EVIDENCE + istah koprusu + PARTIAL
             (eklenmiş şeker, fruktoz-a özgü değil).
    40101866 2025 (NeuroImage) — INSAN cocuk n=53: düsük insülin duyarliligi
             insula baglantisini degistirdi AMA ORTALAMA food-cue yanitinda
             FARK YOK -> EVIDENCE + MEASUREMENT_ABSENT.

  -> farkli kaynak 19 -> 22; 8 kenar. K13 on-kayit: scratch/k13-va243.md.
  NOT: K5 aleyhte arama 40101866 (no differences) ve 40730315 (mixed results)
       sonuclarini getirdi; fruktoz+ağı+food-cue+istah dortlüsü açık.
  NOT: 25941364/23280226 zaten grafikte, tekrar sayilmadi.
  Dedup uygulanir. Matris v179. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:34245869", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:34245869", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:34245869", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:33868172", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:33868172", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:33868172", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40101866", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40101866", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA242-kanonik-v167.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA243-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["34245869", "HUMAN n=109, 3 European centers 2021 (NeuroImage)",
                    "fasting ghrelin associated with occipital food-cue reactivity; leptin associated with medial PFC high-calorie cue reactivity; NO ghrelin/leptin associations in the sated state and no association of meal-induced ghrelin change; modest effects",
                    "yes - EVIDENCE + PARTIAL (fasted-specific) + leptin bridge"])
        w.writerow(["33868172", "HUMAN n=72 2021 (Front Endocrinol)",
                    "BMI x added-sugar interaction reduced post-glucose GLP-1; lower GLP-1 correlated with higher dorsal striatal reactivity to low-calorie cues; higher striatal response to low-calorie cues negatively correlated with sugar eaten at ad-libitum buffet",
                    "yes - EVIDENCE + PARTIAL (added sugar, glucose drink) + appetite bridge"])
        w.writerow(["40101866", "HUMAN children n=53 2025 (NeuroImage)",
                    "lower peripheral insulin sensitivity showed higher anterior-insula/caudate and lower posterior-insula/mid-temporal food-cue connectivity, with sex differences by prandial state; NO differences in mean brain responses to food cues",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT at the activation level"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA243")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA243-kanonik-v168.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA242-matris-v178.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 76: fMRI food-cue 19 -> 22 sources; ghrelin/leptin cue associations limited to fasted state, added-sugar x obesity reduces GLP-1 and tracks buffet intake, and insulin sensitivity changes connectivity but not mean cue response — VA243")
    with (C / "VA243-matris-v179.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA243-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 76)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40101866 - insulin sensitivity changed food-cue connectivity but NOT mean food-cue brain responses; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "34245869 associations only in fasted state; 33868172 added sugar and glucose drink, not fructose-specific"])
        w.writerow(["bridges", "34245869 -> leptin; 33868172 -> appetite (ad-libitum buffet intake measured)"])
        w.writerow(["human_triad", "all three human but none measures hypothalamic fructose + food-cue fMRI + appetite/leptin together"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI food-cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
