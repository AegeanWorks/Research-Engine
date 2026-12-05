"""VA374 — 7. KURAL 207. UYGULAMA: mek:GLUT5 (75 kenar, 40 kaynak).
  Denetim SIFIRDAN; 40-kaynak katmaninda GLUT5 (alfabetik ilk; son
  hedef VA356'da 37→40 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    34130330 2021 (Z Gastroenterol) — 223 FM hastası + 42 kontrol +
             29 çölyak: duodenal GLUT5 deseni FM'de FARKLI DEĞİL,
             H2 üretimiyle İLİŞKİSİZ; çölyakta farklı ->
             EVIDENCE + MEASUREMENT_ABSENT + fruktoz.
    41194024 2025 (BMC Cancer) — RCC'de circ_001024/miR-145-3p
             GLUT5'i düzenledi; GLUT5 WHO/ISUP grade ile ilişkili
             AMA yaş/cinsiyet/tümör çapı/TNM ile ilişkili DEĞİL
             -> EVIDENCE + PARTIAL.
    39970850 2025 (J Neuroimmunol) — 5XFAD fare, dekstroz vs
             fruktoz diyeti: Slc2a5 azaldı, mikroglia yanıtı değişti
             AMA AMİLOİD YÜKÜ AYNI -> MEASUREMENT_ABSENT +
             PARTIAL + mikroglia/fruktoz.

  -> farkli kaynak 40 -> 43; 13 kenar. K13 on-kayit: scratch/k13-va374.md.
  NOT: K5 aleyhte arama 34130330 (GLUT5-FM ilişkisi yok), 39970850
       (plak yükü aynı), 42074334 (butirat hücre hattına özgü
       değişken GLUT5 yanıtı) ve 42003899'i (GLUT8, GLUT5 değil)
       getirdi; 41224716/42360090/41843684/41205649/42675041/
       39953803/42787161 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       insan duodenal biyopsi, RCC hücreleri ve fare AD modeli;
       merkezi fruktoz+iştah ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v310. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:34130330", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:34130330", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:34130330", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:34130330", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41194024", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:41194024", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:41194024", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:39970850", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:39970850", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:39970850", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:39970850", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:39970850", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:39970850", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA373-kanonik-v298.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA374-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["34130330", "HUMAN 223 fructose-malabsorption patients, 42 healthy controls and 29 coeliac patients, duodenal GLUT5 immunohistochemistry 2021 (Zeitschrift fur Gastroenterologie)",
                    "duodenal GLUT5 expression pattern did not differ between fructose-malabsorption patients and healthy controls, did not correlate with breath hydrogen, and did not differ between diet responders and non-responders; only coeliac patients differed significantly",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no GLUT5-FM association) + PARTIAL (secondary malabsorption) + fructose bridge"])
        w.writerow(["41194024", "HUMAN renal-cell-carcinoma cell lines and clinical samples, circ_001024/miR-145-3p/GLUT5 axis 2025 (BMC Cancer)",
                    "circ_001024 was elevated in RCC and promoted proliferation, migration and invasion by competitively inhibiting miR-145-3p, which targets GLUT5; GLUT5 expression tracked WHO/ISUP grade but not age, sex, tumour diameter or TNM stage",
                    "yes - EVIDENCE + ANIMAL_MECHANISM (cell-line work) + PARTIAL (grade-only association)"])
        w.writerow(["39970850", "MOUSE 5XFAD Alzheimers model on equicaloric dextrose or fructose diets plus N9 microglia cultures 2025 (Journal of Neuroimmunology)",
                    "expression data showed increased Slc2a1 and decreased Slc2a5 in AD microglia; sugar source changed microglial reactivity in culture and in vivo, but amyloid plaque burden and overall microglial response were similar regardless of diet, sex or genotype",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (plaque burden unchanged) + PARTIAL (reactivity shifted) + microglia/fructose bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA374")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA374-kanonik-v299.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA373-matris-v309.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 207: GLUT5 40 -> 43 sources; duodenal GLUT5 does not explain fructose malabsorption, a renal-cancer circRNA regulates GLUT5 with grade-only clinical association, and AD microglia lower Slc2a5 with sugar-source-dependent reactivity but unchanged plaque burden — VA374")
    with (C / "VA374-matris-v310.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA374-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 207)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "34130330 no GLUT5 difference in fructose malabsorption and no breath-hydrogen correlation; 39970850 amyloid plaque burden unchanged by sugar source; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "39970850 Slc2a5 decreased in AD microglia while glucose transporter Slc2a1 increased; 41194024 GLUT5 tracked tumour grade but not other clinical features"])
        w.writerow(["bridges", "34130330 and 39970850 -> fructose; 39970850 -> microglia"])
        w.writerow(["already_in_graph", "41224716, 42360090, 41843684, 41205649, 42675041, 39953803, 42787161 present; reviews and GLUT8-focused tobacco study excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human duodenal biopsies and RCC samples plus mouse AD model; no hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
