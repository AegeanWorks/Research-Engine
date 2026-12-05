"""VA392 — 7. KURAL 225. UYGULAMA: mek:GLUT5 (43 kaynak).
  Denetim SIFIRDAN; 43-kaynak katmaninda GLUT5 (alfabetik ilk; son
  hedef VA374'te 42→45 olmustu).

  Adaylar explore alt-ajani (ses_dd8874bdbffeXB04AiYhgPkYcN),
  PMID'ler EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    27056716 2016 (Schizophr Bull) — clozapin kilo kazanımı GLUT5-null
             farede yok; intestinal GLUT5 ifadesi DEĞİŞMEDİ ->
             MEASUREMENT_ABSENT + KARŞI-YÖN + fruktoz/KHK.
    34133236 2021 (Am J Physiol GI) — Glut5 KO fruktozlu koliti
             KÖTÜLEŞTİRDİ (karşı-yön) -> fruktoz.
    34687200 2022 (J Nutr) — NTS Glut5 knockdown fruktoz hipertansiyonunu
             azalttı -> ANIMAL + fruktoz.

  -> farkli kaynak 43 -> 46; 15 kenar. K13: scratch/k13-va392.md.
  NOT: 35806073 zaten grafikte; 43093680 derleme; 42277625 GLUT1;
       29017895 GLUT5 manipüle edilmedi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan bağırsak/kolon/NTS; merkezi fruktoz ölçümü yok.
  Dedup uygulanir. Matris v328. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:27056716", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:27056716", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:27056716", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:27056716", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:27056716", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:27056716", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:34133236", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:34133236", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:34133236", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:34133236", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:34687200", "mek:GLUT5", "EVIDENCE_LINK"),
    ("PMID:34687200", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:34687200", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:34687200", "mek:GLUT5", "MEASUREMENT_ABSENT"),
    ("PMID:34687200", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA391-kanonik-v316.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA392-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["27056716", "MOUSE wild-type and GLUT5-null, clozapine with graded dietary fructose 2016 (Schizophrenia Bulletin)",
                    "clozapine raised body weight in wild-type mice but not GLUT5-null mice, with gain scaling with dietary fructose; clozapine increased intestinal fructose uptake without changing intestinal GLUT5 expression while raising fructokinase and gluconeogenic/lipogenic genes",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no GLUT5 expression change) + counter-direction (knockout protection) + fructose/KHK bridges"])
        w.writerow(["34133236", "MOUSE Glut5-null and wild-type DSS colitis with 15 kcal% fructose, antibiotic manipulation plus human ileal Crohn samples 2021 (American Journal of Physiology-Gastrointestinal and Liver Physiology)",
                    "fructose worsened colitis in Glut5-null more than wild-type mice with elevated colonic fructose and altered microbiota, while antibiotics abolished the worsening; human ileal Crohn samples showed reduced GLUT5 negatively correlated with proinflammatory mediators",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (human correlation) + counter-direction (transporter loss aggravated disease) + fructose bridge"])
        w.writerow(["34687200", "RAT lentiviral Glut5 shRNA in nucleus tractus solitarii during 10% fructose feeding 2022 (Journal of Nutrition)",
                    "NTS Glut5 knockdown reduced sympathetic hyperactivity and blood pressure versus scrambled control in fructose-fed rats, with a proposed GLUT5/RAGE-ROS mechanism impairing AKT-nNOS-NO signalling; systemic and intestinal GLUT5 flux were not assessed",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no systemic flux) + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA392")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA392-kanonik-v317.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA391-matris-v327.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 225: GLUT5 43 -> 46 sources; clozapine weight gain requires GLUT5 without changing its intestinal expression, transporter loss worsens fructose-driven colitis, and NTS Glut5 knockdown lowers fructose hypertension — VA392 (subagent research re-verified in main session)")
    with (C / "VA392-matris-v328.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA392-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 225)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "27056716 GLUT5-null mice resisted clozapine weight gain; 34133236 Glut5 loss worsened fructose colitis; 34687200 NTS knockdown lowered blood pressure"])
        w.writerow(["null_result", "27056716 intestinal GLUT5 expression unchanged despite increased fructose uptake; 34687200 no systemic/intestinal GLUT5 flux; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "all three -> fructose; 27056716 -> KHK"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd8874bdbffeXB04AiYhgPkYcN; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "35806073 present; 43093680 review, 42277625 GLUT1-focused, 29017895 unmanipulated"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat models plus human Crohn tissue; no hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
