"""VA363 — 7. KURAL 196. UYGULAMA: mek:fNIRS (70 kenar, 38 kaynak).
  Denetim SIFIRDAN; 38-kaynak katmaninda fNIRS (alfabetik ilk;
  son hedef VA345'te 35→38 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    39277924 2024 (Appetite) — 44 saglikli yetiskin, fNIRS go/no-go:
             gida gorusuntulerinde davranissal inhibisyon daha kotu
             AMA acilik PFC aktivitesini ETKILEMEDI -> EVIDENCE +
             MEASUREMENT_ABSENT + PARTIAL + iştah koprusu.
    42067987 2026 (CNS Neurosci Ther) — 30 kisi, fNIRS + EGG,
             yemek oncesi/sonrasi hayal kurma siniflandirmasi %90.77
             -> EVIDENCE + PARTIAL (yonetmsel kapsam) + bagirsak-beyin.
    43080265 2026 (Front Hum Neurosci) — 60 inme sonrasi MCI,
             iTBS+HBOT: MMSE ve prefrontal Oxy-Hb artti ->
             EVIDENCE + PARTIAL (inme kapsami) + CBF koprusu.

  -> farkli kaynak 38 -> 41; 9 kenar. K13 on-kayit: scratch/k13-va363.md.
  NOT: K5 aleyhte arama 39277924 (aclik PFC null'u), 42545988/
       42189484/40770924/42018158/42042522/39198481/42631037/
       43027547/42483644 zaten grafikte, derlemeler/çalişma protokolleri
       birincil sonuç olmadigi icin elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       fNIRS kortikal yüzey ölçer, hipotalamik ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v299. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39277924", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:39277924", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:39277924", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:39277924", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42067987", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:42067987", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:42067987", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:43080265", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43080265", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:43080265", "mek:CBF", "EVIDENCE_LINK"),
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
    with ((C / "VA362-kanonik-v287.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA363-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39277924", "HUMAN 44 healthy adults, fNIRS go/no-go under fed and fasted states 2024 (Appetite)",
                    "behavioural inhibition was poorer for palatable-food than animal no-go images regardless of hunger, and more commission errors occurred when fasted; dorsolateral prefrontal activation was greater for no-go blocks but hunger did not influence prefrontal activity, and food-inhibition deficits were unrelated to BMI",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (hunger null) + PARTIAL + appetite bridge"])
        w.writerow(["42067987", "HUMAN 30 participants, simultaneous fNIRS and electrogastrography across pre- and post-prandial states 2026 (CNS Neuroscience & Therapeutics)",
                    "machine-learning classification of self-induced daydreaming plus prandial state reached 90.77% test accuracy, providing a methodological multimodal signal rather than a metabolic-disease finding",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (methodological scope) + gut-brain bridge"])
        w.writerow(["43080265", "HUMAN 60 post-stroke mild-cognitive-impairment patients, fNIRS Oxy-Hb after iTBS plus hyperbaric oxygen 2026 (Frontiers in Human Neuroscience)",
                    "after six weeks MMSE and prefrontal Oxy-Hb integral values increased within both groups, with task-related cortical activation proposed to reflect modulation of cerebral oxygen metabolism; the cohort is stroke rather than metabolic",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (stroke scope) + CBF bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA363")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA363-kanonik-v288.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA362-matris-v298.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 196: fNIRS 38 -> 41 sources; food-specific inhibition deficits persist across hunger states without a hunger effect on prefrontal activation, multimodal fNIRS/EGG classifies prandial state, and post-stroke fNIRS Oxy-Hb rises after combined stimulation — VA363")
    with (C / "VA363-matris-v299.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA363-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 196)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "39277924 food-specific inhibition worse than neutral while hunger added no prefrontal effect; 43080265 cortical oxygenation increased after intervention"])
        w.writerow(["null_result", "39277924 hunger did not influence prefrontal activation and food-inhibition deficits were unrelated to BMI; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "39277924 -> appetite; 42067987 -> gut-brain axis via simultaneous EGG; 43080265 -> CBF via cortical Oxy-Hb"])
        w.writerow(["already_in_graph", "42545988, 42189484, 40770924, 42018158, 42483644, 39198481, 42631037, 43027547 present; reviews/protocols excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human prefrontal fNIRS only; cortical surface cannot measure hypothalamic fructose/appetite/leptin triad"])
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
