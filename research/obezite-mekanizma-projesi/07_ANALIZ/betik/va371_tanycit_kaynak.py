"""VA371 — 7. KURAL 204. UYGULAMA: mek:tanycit (79 kenar, 39 kaynak).
  Denetim SIFIRDAN; 39-kaynak katmaninda yalnizca tanycit kaldi
  (son hedef VA353'te 36→39 olmustu). 39-kaynak katmani bu turle
  tamamlanir.

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    36271117 2022 (Sci Rep) — GFAP+ tanycit GLUT2 inaktivasyonu:
             BAZAL yeme NORMAL, AMA açlık sonrası yeme azaldi,
             yemek başlatma gecikti, Pomc düzensizleşti ->
             MEASUREMENT_ABSENT + KARŞI-YÖN + iştah/POMC/hipotalamus.
    35563871 2022 (Cells) — Tany-Seq tanycit transkriptom kaynağı,
             yöntemsel -> EVIDENCE + PARTIAL + CVO/hipotalamus.
    39272160 2024 (Cell Biosci) — APP/PS1 AD fare, cinsiyete özgü
             hipotalamik patoloji; TANYCIT ALANI ve ZO-1 STABİL,
             glukoz değişimine c-Fos yanıtı sınırlı ->
             MEASUREMENT_ABSENT + mikroglia/hipotalamus.

  -> farkli kaynak 39 -> 42; 17 kenar. K13 on-kayit: scratch/k13-va371.md.
  NOT: K5 aleyhte arama 36271117 (bazal yeme normal), 39272160
       (tanycit alanı/ZO-1 değişmedi), Annexin A1 ve tanycit
       sinap budama ön baskıları (PMID yok) elendi; 42441404/
       41945430/41807678/40316705/42259293/40507093 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+tanycit+fruktoz+iştah/leptin beslisi acik;
       fare tanycit KO/transkriptom/AD modelleri (K12e korundu).
  Dedup uygulanir. Matris v307. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:36271117", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:36271117", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:36271117", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:36271117", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:36271117", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:36271117", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:36271117", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:35563871", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:35563871", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:35563871", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:35563871", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:39272160", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:39272160", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:39272160", "mek:tanycit", "MEASUREMENT_ABSENT"),
    ("PMID:39272160", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:39272160", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:39272160", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA370-kanonik-v295.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA371-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["36271117", "MOUSE GFAP-positive tanycyte-specific Glut2 inactivation with fasting/refeeding 2022 (Scientific Reports)",
                    "basal food intake and meal patterns were normal in Glut2-inactivated mice, but a preceding fast decreased total refeeding intake and delayed meal initiation, with increased fasting c-Fos in the ventromedial nucleus and deregulated Pomc expression during the fast-to-refeed transition",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (basal intake normal) + PARTIAL (fasting-specific) + appetite/POMC/hypothalamus bridges"])
        w.writerow(["35563871", "MOUSE integrated single-cell transcriptome resource focused on hypothalamic tanycytes (Tany-Seq) 2022 (Cells)",
                    "existing hypothalamic single-cell RNA-sequencing data were integrated to characterise tanycytic subtypes and putative functions at the brain-periphery interface, presented explicitly as a community resource rather than a physiological experiment",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (resource/methodological) + circumventricular-organ/hypothalamus bridges"])
        w.writerow(["39272160", "MOUSE APP/PS1 Alzheimers model of both sexes with hypothalamic neuropathology and glucose metabolism 2024 (Cell & Bioscience)",
                    "aged females carried more hypothalamic amyloid than males with sex-dependent microgliosis, yet tanycytic territory and ZO-1 tight-junction expression stayed stable and hypothalamic c-Fos responses to blood-glucose fluctuations were limited",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (tanycytic territory and ZO-1 stable) + PARTIAL (sex-dependent) + microglia/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA371")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA371-kanonik-v296.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA370-matris-v306.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 204: tanycyte node 39 -> 42 sources; tanycyte GLUT2 loss spares basal feeding but blocks fasting-driven refeeding, a tanycyte transcriptome resource maps the third-ventricle interface, and amyloidosis mice show sex-specific hypothalamic pathology with stable tanycytic territory — VA371")
    with (C / "VA371-matris-v307.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA371-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 204)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "36271117 GLUT2 loss impairs fasting refeeding rather than basal feeding; 39272160 amyloid pathology coexists with stable tanycytic territory"])
        w.writerow(["null_result", "36271117 basal food intake and meal patterns unchanged; 39272160 tanycytic territory and ZO-1 unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "36271117 -> appetite/POMC/hypothalamus; 35563871 -> circumventricular organ/hypothalamus; 39272160 -> microglia/hypothalamus"])
        w.writerow(["already_in_graph", "42441404, 41945430, 41807678, 40316705, 42259293, 40507093 present; preprints without PMID excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse knockout/transcriptome/Alzheimers models; no human tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
