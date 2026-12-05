"""VA298 — 7. KURAL 131. UYGULAMA: mek:CBF (47 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninda CBF (son hedef VA282'de 25→28).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    37442357 2023 (Physiol Behav) — n=54, tatlı tercihi ile GLUKOZ sonrasi
             HIPOTALAMIK kan akimi yaniti ve 6-12 aylik BMI artisi ILISKILI
             -> EVIDENCE + PARTIAL + hipotalamus/istah koprusti (insan,
             fruktoz degil glukoz).
    24130356 2013 (Diabetes Care) — Tip 1 diyabet RCT: insulin detemir
             kilo KAYBETTIRDI, iştah bölgelerinde CBF YUKSEK AMA CMRglu
             FARKI YOK -> EVIDENCE + MEASUREMENT_ABSENT + istah koprusu.
    32729160 2020 (NMR Biomed) — Obez gençlerde global GM CBF DUSUK;
             tek PLD/SNR siniri nedeniyle yöntem kısıtı
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 28 -> 31; 10 kenar. K13 on-kayit: scratch/k13-va298.md.
  NOT: K5 aleyhte arama 24130356 (CMRglu farki yok), 32729160 (yöntem
       siniri) ve 37442357'yi (glukoz hipotalamik yanit) getirdi;
       41895344/42642765/42755846/40886675/41017546/40540874 zaten
       grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+CBF+fruktoz+iştah/leptin beslisi acik; 37442357
       hipotalamus+CBF+iştah ölçtü AMA fruktoz/glukoz, leptin yok (K12e).
  Dedup uygulanir. Matris v234. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:37442357", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:37442357", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:37442357", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:37442357", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:24130356", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:24130356", "mek:CBF", "MEASUREMENT_ABSENT"),
    ("PMID:24130356", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:32729160", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:32729160", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:32729160", "mek:CBF", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA297-kanonik-v222.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA298-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["37442357", "HUMAN n=54 young adults, sweet-taste preference and ASL 2023 (Physiol Behav)",
                    "sweet-taste preference was positively associated with glucose-linked hypothalamic blood flow and with 6-12 month BMI change, adjusting for age, sex and baseline BMI",
                    "yes - EVIDENCE + PARTIAL (glucose not fructose) + hypothalamus/appetite bridges"])
        w.writerow(["24130356", "HUMAN n=28 type-1 diabetes, insulin detemir vs NPH crossover RCT 2013 (Diabetes Care)",
                    "insulin detemir produced weight loss while NPH produced gain; detemir was associated with higher CBF in appetite-regulation regions, but cerebral glucose metabolism (CMRglu) did not differ",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no CMRglu difference) + appetite bridge"])
        w.writerow(["32729160", "HUMAN n=21 obese vs n=21 lean young adults, ASL MRI 2020 (NMR Biomed)",
                    "obesity showed lower global grey-matter CBF and lower CBF in thalamic pulvinar and visual association areas, with acknowledged single-PLD and SNR limitations",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (method limitation)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA298")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA298-kanonik-v223.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA297-matris-v233.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 131: cerebral blood flow 28 -> 31 sources; sweet-taste preference couples glucose-linked hypothalamic perfusion to BMI gain, insulin detemir raises appetite-region CBF without changing glucose metabolism, and obesity lowers global perfusion with methodological caveats — VA298")
    with (C / "VA298-matris-v234.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA298-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 131)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "24130356 CBF rose in appetite regions but CMRglu did not differ; 32729160 method limitation recorded; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "37442357 -> hypothalamus and appetite (direct hypothalamic ASL); 24130356 -> appetite"])
        w.writerow(["already_in_graph", "41895344, 42642765, 42755846, 40886675, 41017546, 40540874 present; reviews excluded"])
        w.writerow(["human_triad", "human ASL/PET; hypothalamic CBF + glucose + appetite measured but not fructose or leptin"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
