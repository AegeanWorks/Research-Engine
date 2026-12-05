"""VA270 — 7. KURAL 103. UYGULAMA: mek:CVO (31 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda CVO (son hedef VA262).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    20106992 2010 (Am J Physiol Regul Integr Comp Physiol) — FARE AP/SFO
             lezyonlari Ex-4'in c-fos aktivasyonunu degistirdi AMA
             anorektik etkisini ENGELLEMEDI -> EVIDENCE + MEASUREMENT_ABSENT
             + istah/hipotalamus koprusti.
    27338632 2017 (Brain Pathol) — INSAN 3 hasta: SFO/OVLT otoantikorlari
             hipotalamik lezyon OLMADAN adipsik hipernatremiye yol acti;
             serum Ig farelerde ayni fenotipi uretti -> EVIDENCE + PARTIAL
             + BBB koprusu.
    39647283 2025 (Int Immunopharmacol) — FARE HF: SFO endotel SGLT2'si
             cGAS ubikuitinasyonunu azaltip nöroiltihabi artirdi, sempato-
             eksitasyonu korudi -> ANIMAL + PARTIAL + iltihap koprusu.

  -> farkli kaynak 23 -> 26; 10 kenar. K13 on-kayit: scratch/k13-va270.md.
  NOT: K5 aleyhte arama 20106992 (CVO lezyonu anoreksiyi engellemedi) ve
       39647283'u getirdi; CVO+fructose 0 hit. 42740470/41638399 zaten
       grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+CVO+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v206. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:20106992", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:20106992", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:20106992", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:20106992", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:27338632", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:27338632", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:27338632", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:39647283", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:39647283", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:39647283", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA269-kanonik-v194.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA270-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["20106992", "RAT AP/SFO electrolytic lesions 2010 (Am J Physiol Regul)",
                    "AP, SFO or combined lesions altered exendin-4-induced c-fos in limbic, hypothalamic and hindbrain structures but did NOT acutely prevent its anorectic effect",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT + appetite/hypothalamus bridges"])
        w.writerow(["27338632", "HUMAN 3 patients 2017 (Brain Pathol)",
                    "autoantibodies against SFO (and OVLT in one case) caused adipsic hypernatremia without MRI-detectable hypothalamic lesions; patient Ig transferred the water/salt and vasopressin phenotype to mice with SFO microgliosis",
                    "yes - EVIDENCE + PARTIAL (rare disease) + BBB bridge"])
        w.writerow(["39647283", "MOUSE AngII hypertensive heart failure 2025 (Int Immunopharmacol)",
                    "SFO endothelial SGLT2 rose, prevented cGAS ubiquitination/degradation and amplified neuroinflammation and sympathoexcitation; SGLT2 knockdown or empagliflozin preserved mitochondrial function",
                    "yes - ANIMAL + PARTIAL (cardiovascular) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA270")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA270-kanonik-v195.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA269-matris-v205.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 103: CVO 23 -> 26 sources; AP/SFO lesions change brain activation but not GLP-1 hypophagia, human SFO autoantibodies cause adipsic hypernatremia, and SFO endothelial SGLT2 drives cGAS neuroinflammation — VA270")
    with (C / "VA270-matris-v206.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA270-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 103)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "20106992 CVO lesions did not prevent exendin-4 hypophagia despite altering c-fos; MEASUREMENT_ABSENT"])
        w.writerow(["human_evidence", "27338632 human SFO autoantibodies with Ig transfer to mice"])
        w.writerow(["bridges", "20106992 -> appetite and hypothalamus; 27338632 -> BBB; 39647283 -> inflammation"])
        w.writerow(["already_in_graph", "42740470, 41638399 present; not re-counted"])
        w.writerow(["human_triad", "CVO+fructose search returned 0 hits; no human hypothalamic fructose + appetite/leptin measurement"])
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
