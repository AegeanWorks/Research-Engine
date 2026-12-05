"""VA388 — 7. KURAL 221. UYGULAMA: mek:fMRI_food_cue (67 kenar, 42 kaynak).
  Denetim SIFIRDAN; 42-kaynak katmaninda fMRI_food_cue (alfabetik ilk;
  son hedef VA370'te 39→42 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40845935 2025 (Physiol Behav) — 47 yetişkin, gıda Pavlovyen +
             naturalistik fMRI: sign-tracking WHR ile ilişkili AMA BMI
             ile DEĞİL -> MEASUREMENT_ABSENT + iştah.
    40681585 2025 (Sci Rep) — Ergen, food fussiness: F&V isteme/işlem
             ve yeme farklı, öncü kanıt -> PARTIAL + iştah.
    39198584 2024 (Int J Obes) — 90 çocuk, GDM maruziyeti: hipokampal
             FC ödül bölgelerine arttı -> PARTIAL + hipokampus/iştah.

  -> farkli kaynak 42 -> 45; 11 kenar. K13 on-kayit: scratch/k13-va388.md.
  NOT: K5 aleyhte arama 40845935 (BMI ilişkisi yok), 40681585 (öncü
       kanıt), 39198584 (kesitsel GDM) ve 41951626'yu (BNST/stress)
       getirdi; 42657320/43051149/42949946/42477311/42834140/
       42938517 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+fMRI_food_cue+fruktoz+iştah/leptin beslisi
       acik; insan reward/hipokampal sinyal; merkezi fruktoz ölçümü
       yok (K12e korundu).
  Dedup uygulanir. Matris v324. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40845935", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40845935", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:40845935", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:40845935", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40681585", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:40681585", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:40681585", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:39198584", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:39198584", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:39198584", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:39198584", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA387-kanonik-v312.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA388-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40845935", "HUMAN 47 adults, food-adapted Pavlovian conditioning with eye tracking and naturalistic food-cue fMRI 2025 (Physiology & Behavior)",
                    "sign-tracking behaviour was associated with greater waist-to-hip ratio but not BMI, and a fusiform/occipital/prefrontal/posterior-cingulate network predicted higher sign-tracking during sweet-food video viewing",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no BMI association) + PARTIAL + appetite bridge"])
        w.writerow(["40681585", "HUMAN adolescents grouped by food fussiness, fMRI food-cue task with ad-libitum meal and eating-in-the-absence-of-hunger test 2025 (Scientific Reports)",
                    "high food fussiness was linked to lower wanting and intake of fruits and vegetables, greater share of calories from added sugar, and differential activation toward fruit/vegetable versus high-energy-density cues, presented as preliminary evidence",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (preliminary) + appetite bridge"])
        w.writerow(["39198584", "HUMAN 90 children aged 7-11 with and without in-utero gestational-diabetes exposure, fasted visual food-cue fMRI 2024 (International Journal of Obesity)",
                    "exposed children showed higher hippocampal connectivity to insula and striatal reward regions for high-caloric versus non-food cues, with lower hippocampal-to-somatosensory connectivity at higher BMI, in a cross-sectional design",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (cross-sectional) + hippocampus/appetite bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA388")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA388-kanonik-v313.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA387-matris-v323.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 221: food-cue fMRI 42 -> 45 sources; sign-tracking tracks central adiposity but not BMI, food fussiness shifts cue responses in adolescents, and gestational-diabetes exposure raises food-cue hippocampal-reward connectivity in children — VA388")
    with (C / "VA388-matris-v324.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA388-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 221)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40845935 sign-tracking associated with waist-to-hip ratio but not BMI; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "40845935 central adiposity without BMI difference; 39198584 higher hippocampal-reward coupling after gestational-diabetes exposure"])
        w.writerow(["bridges", "all three -> appetite; 39198584 -> hippocampus"])
        w.writerow(["already_in_graph", "42657320, 43051149, 42949946, 42477311, 42834140, 42938517 present; reviews/preprints excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human food-cue fMRI cohorts; no hypothalamic food-cue fMRI + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI_food_cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
