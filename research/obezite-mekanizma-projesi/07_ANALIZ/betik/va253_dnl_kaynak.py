"""VA253 — 7. KURAL 86. UYGULAMA: mek:DNL (26 kenar, 20 kaynak).
  Denetim SIFIRDAN; 20 kaynakli kalan mek grubunda DNL (son hedef VA214).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42641959 2026 (Am J Clin Nutr) — INSAN n=24 randomize crossover:
             laktoz hepatik DNL'yi fruktoz iceren sukrozla AYNI degisirmede
             uyardti -> fruktoz-a ozgulluk varsayimi sinirlandi
             -> EVIDENCE + PARTIAL.
    39796558 2024 (Nutrients) — FARE: fruktozun etkisi bazal diyete,
             sureye ve cinsiyete bagli; BCD'de erkekler etkilenirken LXD'de
             etkilenmedi, disiler insulin duyarli kaldi -> ANIMAL + PARTIAL.
    40267913 2025 (Cell Metab) — FARE/insan metabolomik: dolasimdaki
             gliserat, ince bagirsak fruktoz temizlenmesini ve daha zayif
             hepatik DNL/steatozu ongoruyor -> EVIDENCE + PARTIAL (koruyucu).

  -> farkli kaynak 20 -> 23; 6 kenar. K13 on-kayit: scratch/k13-va253.md.
  NOT: K5 aleyhte arama 42641959 (seker ozgullugu yok) ve 39796558'i getirdi;
       42094865/41408829/40429553 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+DNL+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v189. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42641959", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42641959", "mek:DNL", "PARTIAL_MEASUREMENT"),
    ("PMID:39796558", "mek:DNL", "ANIMAL_MECHANISM"),
    ("PMID:39796558", "mek:DNL", "PARTIAL_MEASUREMENT"),
    ("PMID:40267913", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40267913", "mek:DNL", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA252-kanonik-v177.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:DNL")

    with (C / "VA253-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42641959", "HUMAN n=24 randomized crossover 2026 (Am J Clin Nutr)",
                    "2H2O-measured peak hepatic DNL after lactose was not significantly different from sucrose (~23% vs 23%); lactose also raised plasma TG iAUC; challenges view that galactose sugars behave like glucose",
                    "yes - EVIDENCE + PARTIAL (sugar-specificity limit)"])
        w.writerow(["39796558", "MOUSE 30% fructose, baseline diets and both sexes 2024 (Nutrients)",
                    "fructose caused weight gain, glucose intolerance and steatosis in males on Boston chow but not on Lexington chow or low-fat diet; females stayed insulin sensitive despite steatosis; outcomes tracked baseline KHK/DNL suppression",
                    "yes - ANIMAL + PARTIAL (diet/sex/exposure dependence)"])
        w.writerow(["40267913", "MOUSE strains + isotope tracing 2025 (Cell Metab)",
                    "circulating glycerate after an oral fructose load reflected small-intestinal fructose catabolism and predicted weaker chronic hepatic DNL and steatosis across strains and both sexes",
                    "yes - EVIDENCE + PARTIAL (resilience marker, peripheral)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA253")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:DNL")
    genuinely_new = after - before

    with (C / "VA253-kanonik-v178.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA252-matris-v188.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 86: DNL 20 -> 23 sources; human lactose and sucrose stimulate DNL equally, mouse fructose effects depend on baseline diet/sex/exposure, and circulating glycerate marks intestinal clearance with weaker hepatic DNL — VA253")
    with (C / "VA253-matris-v189.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA253-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 86)"])
        w.writerow(["target", "mek:DNL"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["sugar_specificity", "42641959 lactose DNL not significantly different from sucrose in humans"])
        w.writerow(["context_dependence", "39796558 fructose effects depend on baseline diet, exposure length and sex"])
        w.writerow(["protective_direction", "40267913 high intestinal fructose clearance predicts weaker hepatic DNL"])
        w.writerow(["already_in_graph", "42094865, 41408829, 40429553 present; not re-counted"])
        w.writerow(["human_triad", "human DNL but no hypothalamic measurement or appetite/leptin outcome"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"DNL sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
