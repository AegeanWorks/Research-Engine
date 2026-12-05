"""VA319 — 7. KURAL 152. UYGULAMA: mek:GLUT5 (50 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda GLUT5 (son hedef VA300'de 28→31).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42675041 2026 (Cell Death Dis) — ccRCC'de GLUT5 ARTMIŞ, KHK/ALDOB/
             TKFC AZALMIŞ; glukoz+fruktoz birlikte proliferasyonu BASKILADI
             (F1P birikimi/ATP tükenmesi/PERK ER stresi); 4-PBA/nükleozit
             geri çevirdi -> EVIDENCE + PARTIAL + KARŞI-YÖN + fruktoz.
    41783576 2026 (Drug Des Devel Ther) — Olanzapin NAFLD: GLUT5/AMPK/
             mTOR bağırsak-karaciğer ekseni hasarı; dapagliflozin geri çevirdi
             -> ANIMAL + PARTIAL + fruktoz/AMPK koprusti.
    41276507 2025 (Nat Commun) — Fruktoz pTh17 diferansiyasyonunu artirdi
             (ROS→EGFR→STAT3/Rorc); homeostatik Th17 ETKİLENMEDİ; NAC
             kolit/EAE'yi hafifletti -> EVIDENCE + PARTIAL + iltihap.

  -> farkli kaynak 31 -> 34; 10 kenar. K13 on-kayit: scratch/k13-va319.md.
  NOT: K5 aleyhte arama 42675041 (fruktoz tümör baskılayıcı), 41276507
       (seçici pTh17 etkisi) ve 41783576'yı (GLUT5/AMPK/mTOR) getirdi;
       42360090/42519336/41224716/41408829/41205649/41843684/40089786/
       42178306 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       tümör/karaciğer/iltihap kompartmanlari, merkez yok (K12e).
  Dedup uygulanir. Matris v255. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42675041", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:42675041", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:42675041", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41783576", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:41783576", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:41783576", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41783576", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:41276507", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:41276507", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:41276507", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA318-kanonik-v243.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA319-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42675041", "HUMAN ccRCC cells/organoids and mouse xenografts 2026 (Cell Death Dis)",
                    "GLUT5 was upregulated while KHK, aldolase B and triokinase were downregulated; glucose-plus-fructose suppressed proliferation via F1P accumulation, ATP depletion and PERK-ATF4-CHOP ER stress, reversed by 4-PBA or nucleosides",
                    "yes - EVIDENCE + PARTIAL (counter-direction) + fructose bridge"])
        w.writerow(["41783576", "RAT olanzapine-induced NAFLD and dapagliflozin 2026 (Drug Des Devel Ther)",
                    "GLUT5 was highly expressed in intestine and liver with a GLUT5/AMPK/mTOR gut-liver axis injury that dapagliflozin reversed",
                    "yes - ANIMAL + PARTIAL + fructose/AMPK bridges"])
        w.writerow(["41276507", "MOUSE and human cells, fructose and Th17 2025 (Nat Commun)",
                    "fructose selectively enhanced pathogenic Th17 differentiation via glycolysis-ROS-EGFR-STAT3/Rorc while homeostatic Th17 cells were unaffected; NAC mitigated colitis and EAE",
                    "yes - EVIDENCE + PARTIAL (selective effect) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA319")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA319-kanonik-v244.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA318-matris-v254.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 152: GLUT5 31 -> 34 sources; high GLUT5 with low catabolic enzymes marks a fructose-sensitive tumour vulnerability, GLUT5/AMPK/mTOR mediates drug-induced gut-liver injury, and fructose selectively drives pathogenic Th17 cells — VA319")
    with (C / "VA319-matris-v255.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA319-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 152)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42675041 fructose suppresses tumour proliferation instead of supporting survival; 41276507 homeostatic Th17 unaffected"])
        w.writerow(["bridges", "42675041 and 41783576 -> fructose; 41783576 -> AMPK; 41276507 -> inflammation"])
        w.writerow(["already_in_graph", "42360090, 42519336, 41224716, 41408829, 41205649, 41843684, 40089786, 42178306 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human tumour/organoid and rat/mouse models; no hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
