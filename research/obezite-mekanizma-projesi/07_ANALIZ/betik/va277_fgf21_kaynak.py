"""VA277 — 7. KURAL 110. UYGULAMA: mek:FGF21 (34 kenar, 24 kaynak).
  Denetim SIFIRDAN; 23-kaynak katmani VA276'da temizlendi. Yeni en dusuk
  katman 24: FGF21, MRS_BRAIN_FRUCTOZ, tanycit, kisa zincirli yag asidi.
  Hedef FGF21 (son koprü VA271'den; bu tur dogrudan hedef).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41287584 2025 (Endocrinology) — Tam beyin haritalama: normal diyette
             FGF21 hipotalamik metabolik bolgeleri aktive etti; uzun HFD
             sonrasi periventriküler hipotalamik çekirdegi uyaramadi
             -> EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (secici merkezi
             direnç) + hipotalamus koprusu.
    40917105 2025 (J Endocr Soc) — Cinsiyet farki: erkekler KD'de kilo/enerji
             harcamasi artirdi, disiler yag/agirlik KAZANDI; FGF21 sadece
             erkeklerde artti; ooferektomi/orşidektomi yonu cevirdi
             -> ANIMAL + PARTIAL + gonadal hormon bagimliligi.
    39929809 2025 (Nutr Diabetes) — Karaciger-spesifik FGF21 null farelerde
             kurkumin/resveratrolun HFHF diyetindeki metabolik faydasi
             kayboldu/zayifladi -> ANIMAL + PARTIAL + fruktoz koprusu.

  -> farkli kaynak 24 -> 27; 9 kenar. K13 on-kayit: scratch/k13-va277.md.
  NOT: K5 aleyhte arama 41287584 (merkezi direnç), 28580290 (beta-klotho
       downregulasyonu SORUMLU DEGIL) ve 37424900'u getirdi; ikincisi insan
       ama hipotalamus yok. 29983922 derleme -> elendi.
       41920739/41638650/40445899 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+FGF21+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v213. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41287584", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:41287584", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:41287584", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:41287584", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40917105", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:40917105", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:39929809", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:39929809", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:39929809", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA276-kanonik-v201.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA277-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41287584", "MOUSE whole-brain FGF21 mapping, chow vs HFD 2025 (Endocrinology)",
                    "on chow FGF21 activated hypothalamic metabolic regions and suppressed cortical cognition areas; after prolonged HFD it broadly activated sensory/reward/reproduction regions but failed to stimulate the periventricular hypothalamic nucleus, indicating selective central FGF21 resistance",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (selective central resistance) + hypothalamus bridge"])
        w.writerow(["40917105", "MOUSE male/female C57BL/6J ketogenic diet 2025 (J Endocr Soc)",
                    "males lost fat and lean mass with increased energy expenditure and insulin sensitivity; females gained fat mass and body weight with glucose intolerance; circulating FGF21 rose only in males and tracked brown-adipose FGF21; oophorectomy and orchidectomy reversed the directions",
                    "yes - ANIMAL + PARTIAL (gonadal-hormone interaction, sex-specific)"])
        w.writerow(["39929809", "MOUSE liver-specific Fgf21 null, HFHF diet + curcumin/resveratrol 2025 (Nutr Diabetes)",
                    "in high-fat-high-fructose challenged wild-type mice curcumin reduced fasting triglyceride and improved fat tolerance and resveratrol improved metabolism, but these benefits were absent or attenuated in liver-specific FGF21-null mice",
                    "yes - ANIMAL + PARTIAL (hepatic FGF21 required) + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA277")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA277-kanonik-v202.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA276-matris-v212.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 110: FGF21 24 -> 27 sources; HFD induces selective central FGF21 resistance in hypothalamic metabolic nuclei, ketogenic-diet effects are sex-specific via gonadal hormones and FGF21, and hepatic FGF21 is required for polyphenol benefits under high-fat-high-fructose challenge — VA277")
    with (C / "VA277-matris-v213.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA277-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 110)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "41287584 HFD impaired FGF21 activation of periventricular hypothalamic nucleus; MEASUREMENT_ABSENT (selective central resistance)"])
        w.writerow(["sex", "40917105 males lost weight on ketogenic diet while females gained fat; gonadal hormones gate FGF21 response"])
        w.writerow(["bridges", "41287584 -> hypothalamus; 39929809 -> fructose (HFHF diet challenge)"])
        w.writerow(["rejected", "29983922 review excluded; 28580290/37424900 found in counter-search, 28580290 shows beta-klotho downregulation is NOT the mechanism"])
        w.writerow(["already_in_graph", "41920739, 41638650, 40445899 present; not re-counted"])
        w.writerow(["human_triad", "41287584/40917105/39929809 animal; no human hypothalamic FGF21 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
