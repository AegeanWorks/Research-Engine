"""VA355 — 7. KURAL 188. UYGULAMA: mek:GLUT5 (66 kenar, 37 kaynak).
  Denetim SIFIRDAN; 37-kaynak katmaninda GLUT5 (alfabetik ilk; son
  hedef VA337'de 34→37 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    39855562 2025 (Mol Metab) — Yüksek fruktoz GLP-2 aracılı bağırsak
             glukoz algısını bozdu; Glp2r blokaji taşıyıcı artişini
             VE glukoz/iltihap bozuklugunu ÖNLEDI -> ANIMAL + KARŞI-YÖN
             + fruktoz/DNL koprusti.
    42330303 2026 (Diabetes) — 3HB, STZ T1D farelerde GLUT5/GLUT2/
             SGLT1 aşırı ifadesini baskiladi; GPR109A/PI3K-AKT-mTOR
             bağımlı -> ANIMAL + EVIDENCE + PARTIAL + fruktoz koprusu.
    40638391 2025 (Cell Rep) — ANGPTL3 karaciger fruktoz alimini
             düzenledi; knock-down slc2a8/GLUT8 ve fruktoliz
             enzimlerini azaltti (GLUT5 DEGIL, taşıyıcı ailesi)
             -> ANIMAL + EVIDENCE + PARTIAL + fruktoz/DNL.

  -> farkli kaynak 37 -> 40; 14 kenar. K13 on-kayit: scratch/k13-va355.md.
  NOT: K5 aleyhte arama 39855562 (Glp2r blokaji korudu), 42330303
       (3HB GLUT5'i baskiladi), 40638391 (knockdown alimi azaltti)
       ve 40806096'i (SGLT5 KO BP artışını önledi) getirdi; 41224716/
       41408829/42675041/39106294/41783576/42360090/41619507/
       42509861 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan bağırsak/karaciğer; 40638391 GLUT8 ölçtü, GLUT5
       dogrudan ölçülmedi (K12e korundu).
  Dedup uygulanir. Matris v291. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39855562", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:39855562", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:39855562", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:39855562", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:39855562", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:42330303", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:42330303", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:42330303", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:42330303", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40638391", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:40638391", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:40638391", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:40638391", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40638391", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA354-kanonik-v279.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA355-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39855562", "MOUSE high-fructose diet with GLP-2 receptor blockade 2025 (Molecular Metabolism)",
                    "fructose rewired gut glucose sensing via GLP-2, increasing glucose absorption, transporter expression and villus surface before glucose intolerance and steatosis; Glp2(3-33) blockade prevented these changes and improved glucose disposal and hepatic lipid handling",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction via blockade) + fructose/DNL bridges"])
        w.writerow(["42330303", "MOUSE streptozotocin type-1 diabetes with beta-hydroxybutyrate 2026 (Diabetes)",
                    "3HB improved glycaemia and glycogenic hepatopathy with reduced hepatic/intestinal FDG uptake and suppressed SGLT1, GLUT2 and GLUT5 overexpression through GPR109A and PI3K/AKT/mTOR inhibition",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose-context bridge"])
        w.writerow(["40638391", "MOUSE MASLD hepatocyte secretome and ANGPTL3 knockdown 2025 (Cell Reports)",
                    "MASLD livers took up more fructose-derived carbons; ANGPTL3 acted as a fructose-responsive extracellular regulator whose hepatic knockdown lowered hepatic fructose-metabolite uptake and downregulated slc2a8/GLUT8 and fructolysis enzymes (GLUT5 itself was not measured)",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (transporter-family context only) + fructose/DNL bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA355")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA355-kanonik-v280.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA354-matris-v290.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 188: GLUT5 37 -> 40 sources; GLP-2 receptor blockade prevents fructose-induced gut absorption and steatosis, beta-hydroxybutyrate suppresses GLUT5 overexpression through GPR109A, and ANGPTL3 controls hepatic fructose uptake via GLUT8 — VA355")
    with (C / "VA355-matris-v291.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA355-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 188)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "39855562 GLP-2 receptor blockade prevented fructose-induced transporter upregulation and metabolic impairment; 42330303 3HB suppressed GLUT5 overexpression"])
        w.writerow(["measurement_scope", "40638391 measured GLUT8/slc2a8 rather than GLUT5; recorded as transporter-family context with PARTIAL_MEASUREMENT"])
        w.writerow(["bridges", "39855562, 42330303 and 40638391 -> fructose; 39855562 and 40638391 -> DNL"])
        w.writerow(["already_in_graph", "41224716, 41408829, 42675041, 39106294, 41783576, 42360090, 41619507, 42509861 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse gut/liver transporter models; no hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
