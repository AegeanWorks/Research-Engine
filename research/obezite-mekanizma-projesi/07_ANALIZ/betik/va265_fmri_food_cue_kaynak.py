"""VA265 — 7. KURAL 98. UYGULAMA: mek:fMRI_food_cue (28 kenar, 22 kaynak).
  Denetim SIFIRDAN; 22 kaynakli mek grubunda fMRI_food_cue (son hedef VA256).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    40806034 2025 (Nutrients) — INSAN n=58, dogal gida-cue videosu,
             anlik iştah derecelendirmesi + HMM sinir durumlari; durumlar
             BMI/iştah istegi ile iliskili ve 6 aylik BMI yorusungesini
             ongoruyor -> EVIDENCE + TEMPORAL + istah koprusu.
    34687826 2022 (Appetite) — INSAN n=40: kontrolsuz yeme ve yemek
             tuketiminin food-cue reaktivitesi UZERINDE ETKISI YOK
             -> EVIDENCE + MEASUREMENT_ABSENT.
    40877587 2025 (Commun Med) — INSAN n=49 PET+fMRI: bariatrik cerrahi
             sonrasi striatal D2/3R ve food-cue BOLD iliskisi; obezitede
             dopaminerjik disfonksiyon -> PET koprusu.

  -> farkli kaynak 22 -> 25; 7 kenar. K13 on-kayit: scratch/k13-va265.md.
  NOT: K5 aleyhte arama 34687826 (cue reaktivitesi null) ve 42949946'i
       getirdi; 40101866/41495379/40770924 zaten grafikte, sayilmadi.
  NOT: insan+hipotalamus+food-cue+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v201. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40806034", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40806034", "mek:fMRI_food_cue", "TEMPORAL_CONTEXT"),
    ("PMID:40806034", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:34687826", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:34687826", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:40877587", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40877587", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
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
    with ((C / "VA264-kanonik-v189.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA265-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40806034", "HUMAN n=58 food-cue video fMRI 2025 (Nutrients)",
                    "hidden-Markov neural states of default-mode/frontoparietal activation tracked moment-to-moment appetite, correlated with BMI and post-viewing cravings, mediated BMI-craving link and predicted 6-month BMI trajectory",
                    "yes - EVIDENCE + TEMPORAL + appetite bridge"])
        w.writerow(["34687826", "HUMAN n=40 women 2022 (Appetite)",
                    "no effects of uncontrolled-eating level, food consumption or their interaction on food-cue reactivity; go/no-go behaviour also unaffected; only an occipital-parietal interaction during non-food inhibition",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (cue reactivity null)"])
        w.writerow(["40877587", "HUMAN n=49 PET/fMRI bariatric surgery 2025 (Commun Med)",
                    "striatal D2/3R binding differed between obesity and controls and correlated with food-cue incentive salience; BOLD food>baseline in striatum correlated with ventral-striatal D2/3R; surgery responders resembled controls",
                    "yes - EVIDENCE + PET bridge (same subjects)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA265")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA265-kanonik-v190.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA264-matris-v200.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 98: food-cue fMRI 22 -> 25 sources; dynamic appetite neural states predict 6-month BMI, uncontrolled eating shows no cue-reactivity effect, and PET/fMRI links striatal dopamine to food-cue salience — VA265")
    with (C / "VA265-matris-v201.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA265-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 98)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "34687826 no effect of uncontrolled eating or food consumption on food-cue reactivity; MEASUREMENT_ABSENT"])
        w.writerow(["temporal", "40806034 appetite neural states predicted 6-month BMI trajectory"])
        w.writerow(["bridges", "40806034 -> appetite; 40877587 -> PET (same subjects measured with both modalities)"])
        w.writerow(["already_in_graph", "40101866, 41495379, 40770924 present; not re-counted"])
        w.writerow(["human_triad", "all human but no hypothalamic fructose + appetite/leptin measurement"])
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
