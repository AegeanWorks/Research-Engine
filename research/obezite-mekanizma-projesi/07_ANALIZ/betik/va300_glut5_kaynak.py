"""VA300 — 7. KURAL 133. UYGULAMA: mek:GLUT5 (42 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda GLUT5 (son hedef VA284'te 25→28).

  EPMC core REST (bu turda fetch zaman asimi/500 verdi; curl.exe --max-time
  ile EXT_ID ve kisa sozdizimi kullanilarak ayni REST uç noktalarindan
  core abstract'ler alindi — kanit boslugu YOK):
    41606929 2025 (Food Res Int) — Caco-2: kurkumin glukoz emilimini %72
             azaltti AMA NBD-fruktoz emilimini %170 ARTIRDI ve GLUT5
             ifadesi DEGISMEDI (paraselüler yol)
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL + fruktoz koprusu.
    40947002 2025 (Mol Cell Endocrinol) — Leydig hucresinde GLUT5
             inhibisyonu hucre cogalmasini azaltti, androjenleri ARTIRDI;
             mitokondriyal aktivite DEGISMEDI
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL (karsi-yon).
    42604929 2026 (Signal Transduct Target Ther) — Fruktoz, METABOLIZMADAN
             BAGIMSIZ olarak TOM22'ye baglanip TOM kompleksini remodelle
             etti, oksidatif fosforilasyonu bozdu; baglanma bozulunca
             duzeldi -> EVIDENCE + PARTIAL + KORUYUCU + fruktoz koprusu.

  -> farkli kaynak 28 -> 31; 10 kenar. K13 on-kayit: scratch/k13-va300.md.
  NOT: K5 aleyhte arama 41606929 (GLUT5 degismeden fruktoz emilimi artti),
       40947002 (inhibisyon androjeni artirdi) ve 42604929'u (metabolizma
       bagimsiz) getirdi; 43093680 derleme, 41224716/42509861/41408829/
       41205649/42360090/40500435 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       Caco-2/Leydig/podosit, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v236. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41606929", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:41606929", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:41606929", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:41606929", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:40947002", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:40947002", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:40947002", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:42604929", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:42604929", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:42604929", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA299-kanonik-v224.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA300-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41606929", "HUMAN Caco-2 intestinal cells, curcuminoids 2025 (Food Res Int)",
                    "curcumin and bisdemethoxycurcumin reduced glucose absorption by 72%/37% but increased basolateral NBD-fructose by 170%/105% without changing GLUT5 expression; paracellular permeability rose with reduced MLCK1",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (GLUT5 unchanged) + PARTIAL + fructose bridge"])
        w.writerow(["40947002", "MOUSE mLTC-1 Leydig cells, GLUT5 inhibitor MSNBA 2025 (Mol Cell Endocrinol)",
                    "GLUT5 inhibition lowered intracellular fructose and proliferation while increasing progesterone, androstenedione and testosterone with upregulated StAR/Hsd3b; mitochondrial activity was unchanged",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (mitochondrial activity unchanged) + PARTIAL (counter-direction)"])
        w.writerow(["42604929", "MOUSE/rat podocytes, fructose-TOM22 binding 2026 (Signal Transduct Target Ther)",
                    "intact fructose non-covalently bound TOM22 and remodelled the TOM complex independently of fructose catabolism, blocking mitochondrial protein import and oxidative phosphorylation; disrupting the binding restored function and reduced glomerular lesions",
                    "yes - EVIDENCE + PARTIAL (metabolism-independent mechanism) + KORUYUCU + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA300")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA300-kanonik-v225.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA299-matris-v235.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 133: GLUT5 28 -> 31 sources; curcuminoids enhance fructose absorption without changing GLUT5 expression, GLUT5 inhibition raises androgen output without altering mitochondrial activity, and intact fructose directly remodels TOM22 independently of catabolism — VA300")
    with (C / "VA300-matris-v236.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA300-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 133)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "41606929 fructose absorption rose 170% without GLUT5 expression change; 40947002 mitochondrial activity unchanged; both MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "curcuminoids inhibit glucose but enhance fructose absorption; GLUT5 inhibition raises androgens; fructose harms mitochondria independently of its metabolism"])
        w.writerow(["bridges", "41606929 and 42604929 -> fructose (absorption and direct TOM22 binding)"])
        w.writerow(["already_in_graph", "41224716, 42509861, 41408829, 41205649, 42360090, 40500435 present; 43093680 review excluded"])
        w.writerow(["retries", "EPMC fetch timed out and one multi-ID query returned HTTP 500; core abstracts retrieved via curl.exe against the same REST endpoint with EXT_ID and shorter queries"])
        w.writerow(["human_triad", "Caco-2/Leydig/podocyte compartments; no human hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
