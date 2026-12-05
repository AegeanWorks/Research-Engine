"""VA293 — 7. KURAL 126. UYGULAMA: mek:CVO (38 kenar, 27 kaynak).
  Denetim SIFIRDAN; 27-kaynak katmaninda CVO (son hedef VA271).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    29284375 2019 (Nutr Neurosci) — Sican 1 hafta fcHFHS: median eminence
             BBB gecirgenligi, ZO-1/claudin-5/okludin VE GLUT-1
             DEGISMEDI; açlikta da fark YOK
             -> EVIDENCE + MEASUREMENT_ABSENT (null) + hipotalamus/BBB.
    42498824 2026 (Nat Metab) — Gipr KO AP'de iştah baskisini azaltti;
             hipotalamusta KO liraglutide sinerjisini ortadan kaldirdi
             -> BOLGEYE GORE ZIT ROL -> EVIDENCE + PARTIAL
             + hipotalamus/istah koprusti.
    30355499 2018 (Cell Rep) — CVO median eminence/perivasküler makrofajlar;
             HFD ARC makrofajlarini genisletti, iNOS inhibisyonu iltihap,
             astrogliosis, BBB gecirgenligi ve lipit birikimini durdurdu;
             glukozu düzeltti ama adipoziteyi etkilemedi
             -> ANIMAL + PARTIAL + iltihap/BBB/hipotalamus koprusti.

  -> farkli kaynak 27 -> 30; 13 kenar. K13 on-kayit: scratch/k13-va293.md.
  NOT: K5 aleyhte arama 29284375 (BBB degismedi), 42498824 (bolgesel
       zitlik) ve 30355499'u (iNOS inhibisyonu koruyucu) getirdi;
       39112471/39456189/39822067 zaten grafikte, tekrar sayilmadi.
       Amilin/GIPR derlemeleri birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+CVO+fruktoz+iştah/leptin beslisi acik;
       sican/fare, fruktoz doğrudan verilmedi (K12e korundu).
  Dedup uygulanir. Matris v229. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:29284375", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:29284375", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:29284375", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:29284375", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42498824", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42498824", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:42498824", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:42498824", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:30355499", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:30355499", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:30355499", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:30355499", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:30355499", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA292-kanonik-v217.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA293-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["29284375", "RAT 1-week free-choice high-fat high-sugar diet 2019 (Nutr Neurosci)",
                    "median eminence Evans-blue permeability, tight-junction proteins ZO-1/claudin-5/occludin and GLUT-1 were unchanged by the diet in both fed and overnight-fasted rats despite higher caloric intake",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no BBB change) + hypothalamus/BBB bridges"])
        w.writerow(["42498824", "MOUSE Gipr knockout in area postrema vs hypothalamus 2026 (Nat Metab)",
                    "area-postrema Gipr knockout reduced acyl-GIP appetite suppression but spared liraglutide synergy; hypothalamic Gipr knockout preserved acyl-GIP anorexia yet abolished GIPR-antagonist synergy with liraglutide and sensitised to cagrilintide",
                    "yes - EVIDENCE + PARTIAL (region-dependent opposite roles) + hypothalamus/appetite bridges"])
        w.writerow(["30355499", "MOUSE HFD obesity, hypothalamic macrophage iNOS 2018 (Cell Rep)",
                    "hypothalamic macrophages reside in perivascular median eminence; HFD expanded ARC monocyte-derived macrophages with iNOS activation; iNOS inhibition abrogated macrophage accumulation, cytokines, reactive astrogliosis, BBB permeability and lipid accumulation and improved glucose without changing adiposity",
                    "yes - ANIMAL + PARTIAL (protective) + inflammation/BBB/hypothalamus bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA293")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA293-kanonik-v218.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA292-matris-v228.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 126: circumventricular organs 27 -> 30 sources; short-term diet does not alter median-eminence BBB permeability, GIPR roles split between area postrema and hypothalamus, and macrophage iNOS drives median-eminence inflammation and barrier leak — VA293")
    with (C / "VA293-matris-v229.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA293-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 126)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "29284375 one-week high-fat high-sugar diet did not change median-eminence BBB permeability, tight junctions or GLUT-1; MEASUREMENT_ABSENT"])
        w.writerow(["region_dependence", "42498824 area postrema versus hypothalamic Gipr knockout produced opposite effects on appetite and GLP-1 synergy"])
        w.writerow(["protective_direction", "30355499 macrophage iNOS inhibition abrogated median-eminence inflammation and barrier permeability without changing adiposity"])
        w.writerow(["already_in_graph", "39112471, 39456189, 39822067 present; amylin/GIPR reviews excluded"])
        w.writerow(["human_triad", "rat/mouse CVO studies; no human hypothalamic CVO + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
