"""VA316 — 7. KURAL 149. UYGULAMA: mek:AMPK (46 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda AMPK (son hedef VA287'de 30→31).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41922933 2026 (J Cachexia Sarcopenia Muscle) — Kallistatin AdipoR1-
             AMPK'i antagonize ederek miyosteatoz/yorgunluk yaratti;
             KAL knockout diyet kaynakli kas lipitini azaltti (HFD ve
             YUKSEK FRUKTOZ modelleri) -> ANIMAL + PARTIAL + fruktoz.
    42954343 2026 (Toxicol Sci) — Hepatosit LKB1 (AMPK upstream) KO
             APAP hepatotoksisitesine KARSI KORUDU; erkeklerde
             mitokondriyal CYP2E1, dişilerde PPP/G6PD ile CINSIYETE
             ÖZGÜ mekanizmalar -> EVIDENCE + PARTIAL (KARŞI-YÖN).
    42730893 2026 (Metab Brain Dis) — Aldometanib AMPK/ACC'yi aktive
             etti, mTOR'u baskiladi, otofajiyi artirdi; hipokampus/
             kortekste nöron/astrosit etkisi, biliş iyilesti
             -> ANIMAL + PARTIAL + hipokampus/astrosit koprusti.

  -> farkli kaynak 31 -> 34; 9 kenar. K13 on-kayit: scratch/k13-va316.md.
  NOT: K5 aleyhte arama 42954343 (LKB1 kaybi koruyucu, cinsiyete özgü),
       41922933 (KAL KO iyilestirdi) ve 42730893'ü getirdi; 43103266/
       42934234/42883860/43024104/42797459 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+AMPK+fruktoz+iştah/leptin beslisi acik;
       fare/sican kas/karaciger/beyin, merkezi fruktoz yok (K12e).
  Dedup uygulanir. Matris v252. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41922933", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:41922933", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:41922933", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42954343", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42954343", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42730893", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:42730893", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:42730893", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42730893", "mek:astrosit", "EVIDENCE_LINK"),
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
    with ((C / "VA315-kanonik-v240.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA316-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41922933", "RAT/MOUSE high-fat and high-fructose myosteatosis, kallistatin 2026 (J Cachexia Sarcopenia Muscle)",
                    "elevated kallistatin antagonised AdipoR1-AMPK signalling to drive myosteatosis and exercise intolerance; genetic KAL ablation ameliorated diet-induced muscle lipid deposition",
                    "yes - ANIMAL + PARTIAL (protective via ablation) + fructose bridge"])
        w.writerow(["42954343", "MOUSE hepatocyte LKB1 knockout, APAP hepatotoxicity 2026 (Toxicol Sci)",
                    "LKB1 (upstream AMPK kinase) loss protected against acetaminophen liver injury through sex-specific mechanisms: lower mitochondrial CYP2E1 in males and enhanced pentose-phosphate-pathway/G6PD antioxidant defence in females",
                    "yes - EVIDENCE + PARTIAL (counter-direction, sex-specific)"])
        w.writerow(["42730893", "MOUSE D-galactose ageing, Aldometanib 2026 (Metab Brain Dis)",
                    "Aldometanib activated AMPK/ACC in neurons and astrocytes, suppressed mTOR and enhanced autophagy in hippocampus and cortex, improving cognition and reducing senescence markers",
                    "yes - ANIMAL + PARTIAL (protective) + hippocampus/astrocyte bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA316")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA316-kanonik-v241.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA315-matris-v251.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 149: AMPK 31 -> 34 sources; kallistatin antagonises AdipoR1-AMPK in high-fructose myosteatosis, upstream LKB1 loss protects against liver injury through sex-specific mechanisms, and Aldometanib activates AMPK in hippocampal neurons and astrocytes — VA316")
    with (C / "VA316-matris-v252.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA316-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 149)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42954343 upstream LKB1 loss protects rather than harms, via sex-specific CYP2E1 and PPP mechanisms"])
        w.writerow(["bridges", "41922933 -> fructose; 42730893 -> hippocampus and astrocyte"])
        w.writerow(["already_in_graph", "43103266, 42934234, 42883860, 43024104, 42797459 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat/mouse muscle, liver and brain; no human hypothalamic AMPK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
