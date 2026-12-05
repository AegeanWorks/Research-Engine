"""VA287 — 7. KURAL 120. UYGULAMA: mek:AMPK (37 kenar, 26 kaynak).
  Denetim SIFIRDAN; 23/24/25 katmanlari temizlendi, 26-kaynak katmaninda
  AMPK (son hedef VA257).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39186956 2024 (J Nutr Biochem) — Sican HFD: leptIN, vagal JAK2-STAT3/
             AMPK yoluyla karaciger lipit/iltihabini azaltti; p-AMPK ->
             ACC1 -> DNL azaldi; gida alimi ESIT tutuldu
             -> EVIDENCE + PARTIAL + leptin/iltihap/DNL koprusti.
    33572687 2021 (IJMS) — p-Kumarik asit: PERIFERIK AMPK'yi AKTIF etti
             AMA HIPOTALAMIK AMPK'yi BASKILADI; hipotalamik leptIN
             duyarliligi artti, POMC↑/AgRP↓, gida alimi azaldi
             -> EVIDENCE + PARTIAL + KARSI-YON (doku zitligi)
             + hipotalamus/leptin/POMC-AgRP/istah koprusti.
    33103452 2020 (Am J Physiol Endocrinol Metab) — ARC NPY nöronlarinda
             leptIN'in kalsiyum kanal inhibisyonu AMPK aracili; Compound C
             ve AICAR ile degisti -> ANIMAL + PARTIAL + hipotalamus/
             leptin/POMC-AgRP koprusti.

  -> farkli kaynak 26 -> 29; 16 kenar. K13 on-kayit: scratch/k13-va287.md.
  NOT: K5 aleyhte arama 33572687 (periferik/merkezi AMPK ZIT yon),
       33103452 (AMPK olmadan leptIN etkisi degisti) ve 39186956'yı
       (gida alimi esitken etki) getirdi; 36096244/42066046 zaten grafikte,
       digerleri dogal urun/derleme -> elendi.
  NOT: insan+hipotalamus+AMPK+fruktoz+iştah/leptin beslisi acik;
       üçü de sican/fare, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v223. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39186956", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:39186956", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:39186956", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:39186956", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:39186956", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:33572687", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:33572687", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:33572687", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:33572687", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:33572687", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:33572687", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:33103452", "mek:AMPK", "ANIMAL_MECHANISM"),
    ("PMID:33103452", "mek:AMPK", "PARTIAL_MEASUREMENT"),
    ("PMID:33103452", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:33103452", "mek:leptin", "EVIDENCE_LINK"),
    ("PMID:33103452", "mek:POMC-AgRP", "EVIDENCE_LINK"),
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
    with ((C / "VA286-kanonik-v211.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:AMPK")

    with (C / "VA287-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39186956", "RAT HFD obesity, leptin +/- lidocaine, intake-matched 2024 (J Nutr Biochem)",
                    "leptin reduced HFD hepatic lipid accumulation and inflammation independent of intake reduction via vagal JAK2-STAT3/AMPK; hepatic p-AMPK and ACC1 phosphorylation rose and de novo lipogenesis fell; lidocaine abrogated the effect",
                    "yes - EVIDENCE + PARTIAL (intake-matched) + leptin/inflammation/DNL bridges"])
        w.writerow(["33572687", "MOUSE p-coumaric acid, peripheral vs hypothalamic AMPK 2021 (IJMS)",
                    "p-coumaric acid activated hepatic AMPK but inhibited hypothalamic AMPK (opposite directions); enhanced hypothalamic leptin sensitivity with increased POMC, decreased AgRP and reduced daily food intake; improved glucose control",
                    "yes - EVIDENCE + PARTIAL (counter-direction across compartments) + hypothalamus/leptin/POMC-AgRP/appetite bridges"])
        w.writerow(["33103452", "RAT arcuate-nucleus NPY neurons, patch clamp 2020 (Am J Physiol)",
                    "leptin inhibition of L-type calcium current in orexigenic NPY neurons was prevented by AMPK inhibitor Compound C and modulated by AICAR, showing AMPK mediates leptin fine-tuning of calcium channels",
                    "yes - ANIMAL + PARTIAL (ex-vivo neurons) + hypothalamus/leptin/POMC-AgRP bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA287")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:AMPK")
    genuinely_new = after - before

    with (C / "VA287-kanonik-v212.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA286-matris-v222.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 120: AMPK 26 -> 29 sources; leptin limits hepatic DNL and inflammation via vagal JAK2-STAT3/AMPK independent of intake, p-coumaric acid activates peripheral but inhibits hypothalamic AMPK while improving leptin sensitivity, and AMPK mediates leptin's calcium-channel modulation in arcuate NPY neurons — VA287")
    with (C / "VA287-matris-v223.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA287-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 120)"])
        w.writerow(["target", "mek:AMPK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "33572687 peripheral AMPK activated but hypothalamic AMPK inhibited; opposing compartment directions"])
        w.writerow(["bridges", "39186956 -> leptin/inflammation/DNL; 33572687 -> hypothalamus/leptin/POMC-AgRP/appetite; 33103452 -> hypothalamus/leptin/POMC-AgRP"])
        w.writerow(["already_in_graph", "36096244, 42066046 present; natural-product and review records excluded"])
        w.writerow(["human_triad", "rat/mouse; no fructose; no human hypothalamic AMPK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"AMPK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
