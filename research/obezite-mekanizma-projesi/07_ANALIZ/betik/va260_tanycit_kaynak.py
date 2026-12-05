"""VA260 — 7. KURAL 93. UYGULAMA: mek:tanycit (30 kenar, 21 kaynak).
  Denetim SIFIRDAN; 21 kaynakli kalan mek grubunda tanycit (son hedef VA235).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    32173924 2020 (Glia) — FARE tanycit ablasyonu: BOS-hipotalamus bariyeri
             gecirgenlestti AMA kan-hipotalamus bariyeri ve leptın-pSTAT3
             DEGISMEDI; erkeklerde visseral yag/insulin direnci artti, kilo
             ve yem alimi degismedi -> ANIMAL + MEASUREMENT_ABSENT + PARTIAL.
    39047908 2024 (Mol Metab) — FARE tanycit transsitozisin engeli: leptın
             tasimasi blokaj, normal kiloda santral obezite, yem alimi/kinson
             yagi artti, glukoz intoleransi; spatial bellek bozuldu
             -> ANIMAL + PARTIAL + istah koprusu.
    41945430 2026 (PNAS) — FARE: tanycit laktati astrosit HCAR1'i aktive
             edip glutamat salimini ve POMC nöron uyarilabilirligini artirdi
             -> glial röle, POMC-AgRP ve astrosit koprusti.

  -> farkli kaynak 21 -> 24; 10 kenar. K13 on-kayit: scratch/k13-va260.md.
  NOT: K5 aleyhte arama 32173924 (leptın pSTAT3 null) ve 41945430'u getirdi;
       35807744/27036089 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+tanycit+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v196. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:32173924", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:32173924", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:32173924", "mek:leptin", "MEASUREMENT_ABSENT"),
    ("PMID:32173924", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:39047908", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:39047908", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:39047908", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41945430", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:41945430", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:41945430", "mek:astrosit", "EVIDENCE_LINK"),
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
    with ((C / "VA259-kanonik-v184.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA260-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["32173924", "MOUSE adult tanycyte ablation 2020 (Glia)",
                    "CSF-hypothalamic barrier became more permeable but blood-hypothalamic barrier and leptin-induced pSTAT3 in parenchyma were UNAFFECTED; males gained visceral fat and insulin insensitivity without changes in body weight or food intake",
                    "yes - ANIMAL + PARTIAL + MEASUREMENT_ABSENT (leptin) + hypothalamus bridge"])
        w.writerow(["39047908", "MOUSE tanycyte transcytosis block 2024 (Mol Metab)",
                    "BoNT/B blocked leptin transport into MBH, producing normal-weight central obesity with increased food intake and abdominal fat, glucose intolerance and insulin resistance despite compensatory insulin secretion; spatial memory impaired",
                    "yes - ANIMAL + PARTIAL (male) + appetite bridge"])
        w.writerow(["41945430", "MOUSE hypothalamic slices/cultures 2026 (PNAS)",
                    "tanycyte-derived lactate activated astrocytic HCAR1, evoked astrocytic Ca2+ and glutamate release via connexin hemichannels, and enhanced NMDA-dependent slow inward currents and excitability in POMC neurons",
                    "yes - ANIMAL_MECHANISM + POMC and astrocyte bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA260")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA260-kanonik-v185.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA259-matris-v195.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 93: tanycyte 21 -> 24 sources; ablation leaves leptin pSTAT3 unchanged while transcytosis block raises intake, and tanycyte lactate relays through astrocytic HCAR1 to POMC neurons — VA260")
    with (C / "VA260-matris-v196.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA260-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 93)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "32173924 tanycyte ablation did not change blood-hypothalamic barrier or leptin-induced pSTAT3; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "32173924 -> hypothalamus; 39047908 -> appetite; 41945430 -> POMC-AgRP and astrocyte"])
        w.writerow(["partial", "32173924 male-specific visceral fat without weight/food change; 39047908 male-only transcytosis block"])
        w.writerow(["already_in_graph", "35807744, 27036089 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"tanycyte sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
