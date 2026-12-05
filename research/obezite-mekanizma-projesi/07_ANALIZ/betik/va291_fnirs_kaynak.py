"""VA291 — 7. KURAL 124. UYGULAMA: mek:fNIRS (40 kenar, 26 kaynak).
  Denetim SIFIRDAN; 26-kaynak katmaninda fNIRS (son hedef VA275).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39418669 2025 (Appl Physiol Nutr Metab) — n=40 HW/OW RCT: keton
             monoester BHB'yi artirdi, glukozu/dikkat girisimini azaltti;
             fNIRS nedensel yogunlugu aracilar; etki KİLO DURUMUNDAN
             BAGIMSIZ -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    37964437 2024 (Psychol Med) — BED'de n=72 rtfNIRS-NF/EEG-NF RCT:
             tikinti sikligi iyilesti AMA bekleme listesine ÜSTÜNLÜK
             YOK; beyin aktivite degisimleri SIFIRA YAKIN; etkiler kucuk
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL + istah koprusu.
    43033711 2026 (Food Chem) — n=36 koku kaynakli tuzluluk artisi:
             karmisik koku prefrontal/temporal bolgeleri aktive etti,
             tek kokudan farkli baglanticilik -> EVIDENCE + PARTIAL.

  -> farkli kaynak 26 -> 29; 9 kenar. K13 on-kayit: scratch/k13-va291.md.
  NOT: K5 aleyhte arama 37964437 (üstünlük yok, beyin degisimi ~0),
       39418669 (kilo durumundan bağımsız) ve 43033711'i getirdi;
       42545988/41498449/40770924/41407205/41386336/43020207/42189484/
       41495620 zaten grafikte; 42068457 derleme, 42435898 protokol elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       PFC/kortikal ölçümler, hipotalamus/fruktoz yok (K12e).
  Dedup uygulanir. Matris v227. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39418669", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:39418669", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:39418669", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:37964437", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:37964437", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:37964437", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:37964437", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:43033711", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43033711", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA290-kanonik-v215.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA291-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39418669", "HUMAN n=40 healthy-weight vs overweight/obesity, ketone RCT 2025 (Appl Physiol Nutr Metab)",
                    "ketone monoester raised blood beta-hydroxybutyrate and fNIRS prefrontal causal density while lowering glucose and Stroop interference; mediation linked BHB to cognition via glucose and causal density; effects were independent of weight status",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no weight-status moderation) + PARTIAL"])
        w.writerow(["37964437", "HUMAN binge-eating disorder n=72, rtfNIRS-NF vs EEG-NF vs waitlist 2024 (Psychol Med)",
                    "food-specific real-time fNIRS neurofeedback was feasible and binge-eating frequency improved at post-assessment, but there was no superiority over waitlist; brain activity changes were near zero and most effects small",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no superiority, near-zero neural change) + PARTIAL + appetite bridge"])
        w.writerow(["43033711", "HUMAN n=36 odor-induced saltiness enhancement, fNIRS 2026 (Food Chem)",
                    "single and mixed odorants enhanced saltiness perception with distinct cortical responses; the mixture activated prefrontal, temporal and language-related regions and showed different functional connectivity versus single odorants",
                    "yes - EVIDENCE + PARTIAL (food-perception cortical response)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA291")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA291-kanonik-v216.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA290-matris-v226.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 124: fNIRS 26 -> 29 sources; ketone monoester improves cognition via glucose and prefrontal causal density regardless of weight, real-time fNIRS neurofeedback for binge eating shows no superiority over waitlist with near-zero neural change, and odor-induced saltiness engages distinct prefrontal patterns — VA291")
    with (C / "VA291-matris-v227.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA291-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 124)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "37964437 no superiority of fNIRS neurofeedback over waitlist and near-zero brain-activity change; 39418669 effects independent of weight status; both MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "37964437 -> appetite (binge-eating frequency and food craving measured)"])
        w.writerow(["already_in_graph", "42545988, 41498449, 40770924, 41407205, 41386336, 43020207, 42189484, 41495620 present; 42068457 review and 42435898 protocol excluded"])
        w.writerow(["human_triad", "human cortical fNIRS; no hypothalamic fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
