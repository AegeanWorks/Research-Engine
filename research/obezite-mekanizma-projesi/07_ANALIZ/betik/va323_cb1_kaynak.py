"""VA323 — 7. KURAL 156. UYGULAMA: mek:CB1 (54 kenar, 32 kaynak).
  Denetim SIFIRDAN; 32-kaynak katmaninda CB1 (alfabetik ilk; son hedef
  VA304'te 29→32 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41038215 2025 (Lancet Diabetes Endocrinol) — Monlunabant CB1R
             invers agonist fase 2a RCT: 16 haftada plaseboya gore
             -6.4/-6.9/-8.0 kg KAYIP AMA doza bagli GI/psikiyatrik
             yan etki ve çekilme -> EVIDENCE + PARTIAL (tolerabilite).
    40446956 2025 (Metabolism) — Karaciger hCB1R sinyali ZAYIF farede
             Gi/oα ile lipoliz/AMPK-FAO, OBEZ farede Gsα ile lipogenez;
             blokaj obezde steatozu geri çevirdi -> ANIMAL + PARTIAL +
             KARŞI-YÖN + AMPK/DNL koprusti.
    40911185 2025 (Pharmacol Res Perspect) — Erkek sıçan: oral
             kannabinoid (CP55940) hyperfaji yemek SAYISINI artirdi;
             LHA orexin nöronlarinda c-Fos artti, OX1 antagonisti
             hyperfajiyi ENGELLEDI -> ANIMAL + PARTIAL + iştah/hipotalamus.

  -> farkli kaynak 32 -> 35; 12 kenar. K13 on-kayit: scratch/k13-va323.md.
  NOT: K5 aleyhte arama 40446956 (yagli karacigerde ters G proteini
       kuplemesi), 41038215 (kilo kaybi ama doza bagli yan etkiler) ve
       40911185'i (OX1 antagonisti etkiyi bloke etti) getirdi; 42662580/
       42004545/40777046/41096816/42196303/42414306/42965085/42559446/
       41867680/42513202 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       insan RCT kilo/yan etki, fare karaciger, sıçan LHA orexin;
       fruktoz ve leptin ayni protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v259. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41038215", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:41038215", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:40446956", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:40446956", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:40446956", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:40446956", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:40446956", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40911185", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:40911185", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:40911185", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:40911185", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40911185", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA322-kanonik-v247.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA323-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41038215", "HUMAN 243 adults with obesity/metabolic syndrome, 16-week CB1R inverse-agonist phase 2a RCT 2025 (Lancet Diabetes Endocrinol)",
                    "monlunabant produced dose-dependent weight loss versus placebo (-6.4, -6.9 and -8.0 kg) but gastrointestinal and psychiatric adverse events and withdrawals rose with dose (anxiety, irritability, sleep disorder, nausea)",
                    "yes - EVIDENCE + PARTIAL (tolerability limits); experimental drug, not a recommendation"])
        w.writerow(["40446956", "MOUSE hepatocyte-specific CB1R knockout, lean versus obese liver 2025 (Metabolism)",
                    "hepatic CB1R signalling suppressed CD36 and activated AMPK-mediated fatty-acid oxidation in lean mice but tonically inhibited it in obese mice via a GPR3/Gsalpha switch; blockade reversed steatosis only in the obese state",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction, state-dependent) + AMPK/DNL bridges"])
        w.writerow(["40911185", "RAT oral cannabinoid edible and orexin-1 antagonist, metabolic cages 2025 (Pharmacol Res Perspect)",
                    "CP55940 produced acute hyperphagia by increasing meal number and c-Fos in lateral-hypothalamic orexin neurons; the orexin-1 antagonist SB334867 blocked hyperphagia and the locomotor rise, while both compounds reduced energy expenditure hours later",
                    "yes - ANIMAL_MECHANISM + PARTIAL + appetite/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA323")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA323-kanonik-v248.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA322-matris-v258.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 156: CB1 32 -> 35 sources; a human CB1R inverse agonist trial shows weight loss limited by dose-dependent adverse effects, hepatic CB1R couples to opposite G proteins in lean versus obese liver, and cannabinoid hyperphagia requires lateral-hypothalamic orexin-1 signalling — VA323")
    with (C / "VA323-matris-v259.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA323-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 156)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40446956 hepatic CB1R promotes AMPK-FAO in lean mice but inhibits it and drives lipogenesis in obese mice; 41038215 weight loss accompanied by dose-dependent adverse events"])
        w.writerow(["bridges", "40446956 -> AMPK/DNL; 40911185 -> appetite/hypothalamus"])
        w.writerow(["already_in_graph", "42662580, 42004545, 40777046, 41096816, 42196303, 42414306, 42965085, 42559446, 41867680, 42513202 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human obesity RCT plus mouse/rat mechanistic studies; no hypothalamic CB1 + fructose + appetite/leptin measurement in one protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
