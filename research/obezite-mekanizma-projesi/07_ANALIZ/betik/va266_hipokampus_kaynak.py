"""VA266 — 7. KURAL 99. UYGULAMA: mek:hipokampus (35 kenar, 22 kaynak).
  Denetim SIFIRDAN; 22 kaynakli mek grubunda hipokampus (son hedef VA253).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    25892667 2015 (Sci Rep) — FARE izokalorik fruktoz vs glukoz: fruktoz
             vucut yagi/aktiviteyi degistirdi AMA hipokampal nörogenez
             ve bilis DEGISMEDI -> EVIDENCE + MEASUREMENT_ABSENT.
    40926735 2025 (Diabetes Obes Metab) — INSAN 12 MZ ikiz cifti:
             obezite BGU/istirahat aktivitesini artirdi AMA TSPO
             nöroiltihap ARTIRMADI; egzersiz BGU/TSPO'yu degistirmedi
             -> EVIDENCE + MEASUREMENT_ABSENT + PET koprusu.
    39049753 2024 (Food Funct) — FARE aralikli oruc: hipokampal
             nörogenez DISILERDE daha fazla, F-1-P azaldi, mikrobiyota
             degisti -> ANIMAL + PARTIAL + gut-brain koprusu.

  -> farkli kaynak 22 -> 25; 8 kenar. K13 on-kayit: scratch/k13-va266.md.
  NOT: K5 aleyhte arama 25892667 (nörogenez null) ve 40926735'i getirdi;
       40722643/33269659/42082725 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+hipokampus+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v202. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:25892667", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:25892667", "mek:hipokampus", "MEASUREMENT_ABSENT"),
    ("PMID:40926735", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:40926735", "mek:hipokampus", "MEASUREMENT_ABSENT"),
    ("PMID:40926735", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:39049753", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:39049753", "mek:hipokampus", "PARTIAL_MEASUREMENT"),
    ("PMID:39049753", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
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
    with ((C / "VA265-kanonik-v190.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipokampus")

    with (C / "VA266-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["25892667", "MOUSE isocaloric fructose vs glucose 2015 (Sci Rep)",
                    "fructose at 18% energy raised body/liver/fat mass and reduced physical activity with equal calorie intake, but NO differences in hippocampal neurogenesis or object-recognition, fear-conditioning and rotorod performance",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (hippocampal null)"])
        w.writerow(["40926735", "HUMAN 12 MZ twin pairs 2025 (Diabetes Obes Metab)",
                    "obesity associated with higher insulin-stimulated brain glucose uptake and resting-state activity but NOT higher TSPO availability; 6-month exercise changed VO2peak, insulin sensitivity and cognition but not BGU or TSPO",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (neuroinflammation) + PET bridge"])
        w.writerow(["39049753", "RAT intermittent fasting 2024 (Food Funct)",
                    "IF favoured hippocampal neurogenesis in females more than males, altered gut microbiota diversity and decreased fructose-1-phosphate synthesis",
                    "yes - ANIMAL + PARTIAL (sex-specific, IF) + gut-brain bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA266")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipokampus")
    genuinely_new = after - before

    with (C / "VA266-kanonik-v191.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA265-matris-v201.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 99: hippocampus 22 -> 25 sources; isocaloric fructose raises fat without changing neurogenesis, obesity raises brain glucose uptake without TSPO neuroinflammation, and intermittent fasting affects female neurogenesis via gut microbiota — VA266")
    with (C / "VA266-matris-v202.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA266-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 99)"])
        w.writerow(["target", "mek:hipokampus"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "25892667 no hippocampal neurogenesis/cognition change despite fructose effects; 40926735 obesity without TSPO increase; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "39049753 intermittent fasting, female-biased neurogenesis, no direct fructose exposure"])
        w.writerow(["bridges", "40926735 -> PET; 39049753 -> gut-brain axis"])
        w.writerow(["already_in_graph", "40722643, 33269659, 42082725 present; not re-counted"])
        w.writerow(["human_triad", "human twin data but no hypothalamic fructose + appetite/leptin outcome"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hippocampus sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
