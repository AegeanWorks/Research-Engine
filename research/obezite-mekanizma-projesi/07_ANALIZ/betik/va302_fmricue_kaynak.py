"""VA302 — 7. KURAL 135. UYGULAMA: mek:fMRI_food_cue (39 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda fMRI_food_cue
  (son hedef VA285'te 26→29 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43051149 2026 (Cell Metab) — n=160 RCT, 3 hafta sekerli icesecek:
             IPOTEK apertif yaklasma hizi ARTTI, ventral striatum cue
             yaniti degisti AMA acik degerlendirme, vucut agirligi ve
             diyet DEGISMEDI -> EVIDENCE + MEASUREMENT_ABSENT (null)
             + istah koprusu.
    42912392 2026 (JAMA Netw Open) — Cocuk kohort: UPF alimi dorsal
             striatum food-cue BOLD'u artirdi, VENTRAL striatumda
             anlamli DEGIL; dorsal yanit 1 yillik BMI/yag artisiyla
             iliskili -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL
             + istah koprusu.
    42477311 2026 (Transl Psychiatry) — NAcc trial-by-trial degiskenligi
             BMI ve disinhibe yemeyle ILISKILI; BED grubunda sadece
             marjinal -> EVIDENCE + PARTIAL + istah koprusu.

  -> farkli kaynak 28 -> 31; 11 kenar. K13 on-kayit: scratch/k13-va302.md.
  NOT: K5 aleyhte arama 43051149 (degerlendirme/kilo/diyet degismedi),
       42949946 (dinamik-statik format farki anlamsiz) ve 42477311'i
       (BED marjinal) getirdi; 43030110/42762879/41495379/
       42776350/42834140 zaten grafikte, derlemeler elendi.
       42938517 taramada görüldü, 3-kaynak siniri nedeniyle eklenmedi.
  NOT: insan+hipotalamus+food-cue fMRI+fruktoz+iştah/leptin beslisi
       acik; kortikal/striatal olcumler, hipotalamus/fruktoz yok (K12e).
  Dedup uygulanir. Matris v238. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43051149", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:43051149", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:43051149", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:43051149", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42912392", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42912392", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:42912392", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42912392", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42477311", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42477311", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42477311", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA301-kanonik-v226.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA302-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43051149", "HUMAN n=160 sugar-exposure RCT, fMRI 2026 (Cell Metab)",
                    "3 weeks of sucrose-sweetened beverage increased approach speed toward the cue and altered ventral-striatal cue response, with no detectable change in explicit beverage valuation, body mass or diet",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (valuation/weight/diet null) + PARTIAL + appetite bridge"])
        w.writerow(["42912392", "HUMAN children cohort, UPF intake and striatal food-cue fMRI 2026 (JAMA Netw Open)",
                    "higher habitual ultraprocessed-food intake was associated with greater dorsal-striatal but not ventral-striatal food-cue BOLD; dorsal responsivity tracked 1-year BMI and body-fat increases and attenuated UPF-adiposity associations by 31-44%",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (ventral striatum null) + PARTIAL + appetite bridge"])
        w.writerow(["42477311", "HUMAN BED/subsyndromal/control, effort-allocation fMRI 2026 (Transl Psychiatry)",
                    "trial-by-trial nucleus-accumbens cue-response variability tracked BMI and disinhibited eating across groups, while BED patients showed only marginal elevation; subjective wanting variability was higher in BED but effort exertion was not",
                    "yes - EVIDENCE + PARTIAL (marginal clinical effect) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA302")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA302-kanonik-v227.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA301-matris-v237.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 135: food-cue fMRI 28 -> 31 sources; repeated sugar raises cue-potentiated motivation without changing valuation, ultraprocessed food couples dorsal-striatal cue response to adiposity gain, and nucleus-accumbens variability tracks BMI and disinhibited eating — VA302")
    with (C / "VA302-matris-v238.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA302-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 135)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "43051149 valuation, body mass and diet unchanged; 42912392 ventral striatum not significant; 42477311 BED effect only marginal; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "all three -> appetite (approach behaviour, adiposity gain and disinhibited eating)"])
        w.writerow(["already_in_graph", "43030110, 42762879, 41495379, 42776350, 42834140 present; 42938517 excluded by 3-source cap; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human cortical/striatal fMRI; no hypothalamic fructose + appetite/leptin measurement"])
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
