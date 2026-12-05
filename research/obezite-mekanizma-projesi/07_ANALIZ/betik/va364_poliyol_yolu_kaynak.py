"""VA364 — 7. KURAL 197. UYGULAMA: mek:poliyol_yolu (38 kaynak).
  Denetim SIFIRDAN; 38-kaynak katmaninda yalnizca poliyol_yolu kaldi
  (son hedef VA346'da 35→38 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42477477 2026 (Int J Obes) — POUNDS Lost, 802 overweight/obez:
             plazma eritrinol azalisi HOMA-IR/A1c iyileşmesiyle
             ILIŞKILI (korelasyon, nedensellik değil) -> EVIDENCE +
             PARTIAL.
    41897339 2026 (Biomolecules) — AKR1B1 (aldose redüktaz) hedefli
             rosmarinik asit ApoE-/- fare ve HUVEC'te endotel
             enerji dengesini düzeltti -> ANIMAL + EVIDENCE + PARTIAL
             (ateroskleroz kapsami).
    42538062 2026 (Open Heart) — ARISE-HF faz III, 625 diyabetik
             kardiyomiyopati, AT-001 ARI: peak VO2 değişimi anlamlı
             DEĞİL; ırk/gruplar arası farklar gözlendi ->
             EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 38 -> 41; 8 kenar. K13 on-kayit: scratch/k13-va364.md.
  NOT: K5 aleyhte arama 42538062 (ARI anlamlı değil), 42477477
       (korelasyon), 41897339 (rossarinik asit fare/HUVEC) sonuçlarini
       getirdi; 42286318 (FDG/FDS PET yöntemsel), 41089670, 42511318,
       42940272, 43043510 zaten grafikte/derleme, elendi.
  NOT: insan+hipotalamus+poliyol_yolu+fruktoz+iştah/leptin beslisi
       acik; insan kohort/RCT ve fare damar; merkezi ölçüm yok (K12e).
  Dedup uygulanir. Matris v300. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42477477", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42477477", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:41897339", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41897339", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:41897339", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:42538062", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:42538062", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:42538062", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA363-kanonik-v288.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA364-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42477477", "HUMAN 802 adults with overweight/obesity in the POUNDS Lost weight-loss trial 2026 (International Journal of Obesity)",
                    "baseline plasma erythritol tracked HOMA-IR, fasting insulin and glycaemic markers; greater 6-month declines in erythritol were associated with greater reductions in HOMA-IR and improvements in glycaemic markers at 6 months and 2 years, while mannitol/sorbitol and arabitol/xylitol were also measured as polyols",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (observational association, not causal)"])
        w.writerow(["41897339", "MOUSE ApoE-/- atherosclerosis model plus Ox-LDL-treated HUVECs, rosmarinic acid targeting AKR1B1 (aldose reductase) 2026 (Biomolecules)",
                    "rosmarinic acid reduced aortic plaques, improved serum NO/endothelin and directly downregulated AKR1B1, activating SIRT3/PFKFB3 and restoring endothelial energy metabolism; rescue experiments confirmed AKR1B1 dependence",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL_MEASUREMENT (vascular/atherosclerosis scope)"])
        w.writerow(["42538062", "HUMAN 625 patients with diabetic cardiomyopathy in the phase III ARISE-HF randomised trial of the aldose-reductase inhibitor AT-001 2026 (Open Heart)",
                    "black and Hispanic placebo participants had greater peak-VO2 declines than white participants; AT-001 showed only a non-significant trend toward slower decline overall and in those groups, so the primary efficacy effect was not statistically significant",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no significant treatment effect) + PARTIAL_MEASUREMENT (racial differences in progression)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA364")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA364-kanonik-v289.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA363-matris-v299.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 197: polyol pathway 38 -> 41 sources; plasma erythritol declines track improved insulin sensitivity in a weight-loss trial, aldose-reductase inhibition restores vascular endothelial energy metabolism, and a phase III aldose-reductase inhibitor trial shows no significant benefit — VA364")
    with (C / "VA364-matris-v300.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA364-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 197)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42538062 phase III aldose-reductase inhibitor AT-001 produced no statistically significant change in peak VO2; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42477477 erythritol falls with weight loss and improved insulin sensitivity (association, opposite to a harmful-marker reading); 41897339 aldose-reductase targeting improves endothelial energetics"])
        w.writerow(["bridges", "none this turn: plasma erythritol, vascular endothelium and cardiomyopathy compartments; no hypothalamic measurement"])
        w.writerow(["already_in_graph", "42286318, 41089670, 42511318, 42940272, 43043510 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human weight-loss cohort and phase III trial plus mouse vascular model; no hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
