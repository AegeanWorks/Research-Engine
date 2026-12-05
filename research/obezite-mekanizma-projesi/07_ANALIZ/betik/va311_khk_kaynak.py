"""VA311 — 7. KURAL 144. UYGULAMA: mek:KHK (45 kenar, 30 kaynak).
  Denetim SIFIRDAN; 30-kaynak katmaninda KHK (son hedef VA294'te 27→30).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42520955 2026 (Regul Toxicol Pharmacol) — PF-06835919 KHK inhibitörü
            nonclinical güvenlik: sıçan bulgulari köpeklerde YOK, türlere
             ÖZGÜ; terapötik düzeylerde PPAR aktivasyonu YOK
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42664326 2026 (Sci Adv) — Bağırsak KHK katalizmasını baskılama
             BEKLENMEDEN obezite/insulin direncini AZALTTI; ileal
             lenfler kisaldi, mikrobiyotadan gelen azalan makrofajlar
             -> KARŞI-YÖN + fruktoz/iltihap/bağırsak-beyin koprusti.
    42302737 2026 (Am J Physiol Regul Integr Comp Physiol) — n=12
             insan krossover RCT: yüksek fruktozlu spor içeceği AKI
             riskini ARTIRMADI (P=0.677) -> EVIDENCE +
             MEASUREMENT_ABSENT + PARTIAL + fruktoz koprusu.

  -> farkli kaynak 30 -> 33; 11 kenar. K13 on-kayit: scratch/k13-va311.md.
  NOT: K5 aleyhte arama 42520955 (türe özgü, PPAR yok), 42664326
       (baskılama obeziteyi azaltti) ve 42302737'yi (AKI null) getirdi;
       42910225/40358849/43016920/42336330/41555787/41214144/
       39418102/41998215 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       bağırsak/böbrek/güvenlik kompartmanlari, merkez yok (K12e).
  Dedup uygulanir. Matris v247. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42520955", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:42520955", "mek:KHK", "MEASUREMENT_ABSENT"),
    ("PMID:42520955", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:42664326", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:42664326", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:42664326", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42664326", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42664326", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42302737", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:42302737", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:42302737", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA310-kanonik-v235.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA311-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42520955", "RAT/DOG nonclinical safety, KHK inhibitor PF-06835919 2026 (Regul Toxicol Pharmacol)",
                    "repeat-dose rat findings reflected species-specific hepatic enzyme induction and were absent in dogs; the compound showed little PPAR alpha/beta/gamma activation at therapeutic concentrations",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no PPAR activation, species-dependent) + PARTIAL"])
        w.writerow(["42664326", "MOUSE intestinal fructose catabolism inhibition 2026 (Sci Adv)",
                    "blocking fructose catabolism specifically in the small intestine unexpectedly mitigated fructose-induced obesity and insulin resistance via shortened ileal lacteals and microbiome-dependent reductions in ileal macrophages",
                    "yes - ANIMAL + PARTIAL (counter-direction) + fructose/inflammation/gut-brain bridges"])
        w.writerow(["42302737", "HUMAN n=12 double-blind crossover, higher-fructose sport drink 2026 (Am J Physiol)",
                    "a higher-fructose sport drink did not increase AKI biomarkers versus an isoenergetic sucrose drink during simulated work-related heat stress (P=0.677)",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no AKI-risk difference) + PARTIAL + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA311")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA311-kanonik-v236.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA310-matris-v246.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 144: KHK 30 -> 33 sources; KHK-inhibitor safety findings are species-specific without PPAR activation, intestinal KHK blockade unexpectedly mitigates obesity via lacteal remodelling, and a higher-fructose sport drink does not worsen kidney-stress biomarkers — VA311")
    with (C / "VA311-matris-v247.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA311-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 144)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42520955 no PPAR activation and rat-only safety findings; 42302737 no AKI-risk difference between drinks; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42664326 intestinal KHK blockade mitigated rather than worsened obesity and insulin resistance"])
        w.writerow(["bridges", "42664326 -> fructose/inflammation/gut-brain; 42302737 -> fructose"])
        w.writerow(["already_in_graph", "42910225, 40358849, 43016920, 42336330, 41555787, 41214144, 39418102, 41998215 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human crossover and rat/dog studies; no hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
