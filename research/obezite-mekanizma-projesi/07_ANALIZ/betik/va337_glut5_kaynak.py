"""VA337 — 7. KURAL 170. UYGULAMA: mek:GLUT5 (56 kenar, 34 kaynak).
  Denetim SIFIRDAN; 34-kaynak katmaninda GLUT5 (alfabetik ilk; son hedef
  VA319'de 31→34 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    43085589 2026 (BBA Mol Cell Res) — GLUT5/fruktoz ROS/PTEN/PI3K/AKT
             RCC büyümesi; SLC2A5 KO ve 2,5-AM inhibitörü tümörü
             azaltti -> ANIMAL + EVIDENCE + PARTIAL (KARŞI-YÖN) + fruktoz.
    39106294 2024 (Endocrinology) — Bağırsak NCOR1/SMRT KO GLUT5/SGLT1/
             GLUT2'yi azaltti, hizli kilo kaybi/hipoglisemi AMA YEME
             DEGISMEDI -> ANIMAL + MEASUREMENT_ABSENT + PARTIAL + fruktoz.
    42787161 2026 (Drug Des Devel Ther) — Olanzapin GLUT5/AMPK/mTOR
             bağırsak-tesis fibrozu; dapagliflozin GLUT5'i downregule
             edip geri çevirdi -> ANIMAL + PARTIAL + AMPK/fruktoz.

  -> farkli kaynak 34 -> 37; 14 kenar. K13 on-kayit: scratch/k13-va337.md.
  NOT: K5 aleyhte arama 43085589 (GLUT5 inhibisyonu tümörü azaltti),
       39106294 (yeme değişmeden kilo kaybi), 42787161 (dapagliflozin
       etkiyi geri çevirdi) ve 39855562'yi (GLP2r bloke etkisi önledi)
       getirdi; 41224716/41408829/42675041/40089786/40500435/
       41783576/42360090/41619507 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       RCC hücre/fare, bağırsak KO ve sıçan tesis modeli; merkezi
       hipotalamik ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v273. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:43085589", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:43085589", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:43085589", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:43085589", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:39106294", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:39106294", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:39106294", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:39106294", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:39106294", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42787161", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:42787161", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:42787161", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:42787161", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:42787161", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA336-kanonik-v261.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA337-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["43085589", "HUMAN RCC cell lines and mouse xenografts with conditional SLC2A5 deletion 2026 (BBA Mol Cell Res)",
                    "GLUT5-mediated fructose utilisation drove PI3K/AKT proliferation and ROS-dependent PTEN/PI3K/AKT signalling in renal cell carcinoma; conditional SLC2A5 deletion and the GLUT5 inhibitor 2,5-anhydro-D-mannitol reduced tumour growth",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL (counter-direction: inhibition/suppression reduces growth) + fructose bridge"])
        w.writerow(["39106294", "MOUSE intestinal-epithelial NCOR1/SMRT knockout 2024 (Endocrinology)",
                    "postnatal intestinal deletion caused rapid weight loss, hypoglycaemia and reduced survival with lower body fat but no change in food intake, accompanied by reduced intestinal carbohydrate transporters including GLUT5, SGLT1 and GLUT2",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (food intake unchanged) + PARTIAL + fructose bridge"])
        w.writerow(["42787161", "RAT olanzapine-induced gut-testis fibrosis with dapagliflozin 2026 (Drug Des Dev Ther)",
                    "olanzapine activated a GLUT5/AMPK/mTOR pathway that disrupted intestinal tight junctions and drove testicular fibrosis via CD28/PI3K/AKT/mTOR; dapagliflozin reversed the effects by downregulating GLUT5",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction via reversal) + AMPK/fructose bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA337")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA337-kanonik-v262.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA336-matris-v272.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 170: GLUT5 34 -> 37 sources; GLUT5-driven fructose metabolism sustains renal-tumour growth, intestinal transporter loss causes weight loss without changed food intake, and GLUT5/AMPK/mTOR mediates olanzapine gut-testis fibrosis reversed by dapagliflozin — VA337")
    with (C / "VA337-matris-v273.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA337-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 170)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "39106294 body-mass loss occurred without altered food intake; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "43085589 GLUT5 deletion or inhibition reduced renal tumour growth; 42787161 dapagliflozin reversed fibrosis by downregulating GLUT5"])
        w.writerow(["bridges", "43085589, 39106294 and 42787161 -> fructose; 42787161 -> AMPK"])
        w.writerow(["already_in_graph", "41224716, 41408829, 42675041, 40089786, 40500435, 41783576, 42360090, 41619507 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human RCC cells/mouse xenografts and rodent intestine/testis; no hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"GLUT5 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
