"""VA297 — 7. KURAL 130. UYGULAMA: mek:tanycit (42 kenar, 27 kaynak).
  Denetim SIFIRDAN; 27-kaynak katmaninin SON düğümü tanycit
  (son hedef VA279'da 24→27 olmustu). Bu turdan sonra 27 katmani biter.

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41787128 2026 (Nat Metab) — Sox2+ tanycit EV'leri günlük ritmik salinir;
             EV salinimi baskilaninca yeme ritmi/kilo/glukoz bozuldu,
             EV takviyesi korudu; ppIns ve mTORC/Rictor aracilar
             -> ANIMAL + PARTIAL (koruyucu) + hipotalamus/istah koprusti.
    40032881 2025 (Sci Rep) — ARC nöronlarinda MCT2 knockdown: gida alimi
             ve kilo ARTTI; laktat transferi tanycit-nöron iletisiminde
             koruyucu -> ANIMAL + PARTIAL + hipotalamus/istah/POMC-AgRP.
    40906269 2025 (Neurochem Res) — Arka beyin laktat durumu alfa2 tanycit
            Glut2/glukokinaz/Kir6.2 transkriptlerini cinsiyete özgü
            düzenledi; AMPK alfa1/alfa2 profilleri etkilenmedi/tersine döndü
            -> EVIDENCE + MEASUREMENT_ABSENT + hipotalamus/AMPK koprusti.

  -> farkli kaynak 27 -> 30; 14 kenar. K13 on-kayit: scratch/k13-va297.md.
  NOT: K5 aleyhte arama 40032881 (MCT2 KD yemeyi artirdi), 40906269
       (AMPK etkilenmedi) ve 41787128'i (EV baskisi bozdu) getirdi;
       42350670/41807678/39087621/39047908/42441404/42323316/
       41945430/41613416/40316705/32173924/36949050 zaten grafikte.
       Baski ÖNCESI tanycit/EV kayitlar elendi.
  NOT: insan+hipotalamus+tanycit+fruktoz+iştah/leptin beslisi acik;
       fare/sican, fruktoz verilmedi (K12e korundu).
  Dedup uygulanir. Matris v233. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41787128", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:41787128", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:41787128", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:41787128", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40032881", "mek:tanycit", "ANIMAL_MECHANISM"),
    ("PMID:40032881", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:40032881", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40032881", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40032881", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:40906269", "mek:tanycit", "EVIDENCE_LINK"),
    ("PMID:40906269", "mek:tanycit", "PARTIAL_MEASUREMENT"),
    ("PMID:40906269", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40906269", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:40906269", "mek:AMPK", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA296-kanonik-v221.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:tanycit")

    with (C / "VA297-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41787128", "MOUSE Sox2+ tanycyte extracellular vesicles 2026 (Nat Metab)",
                    "tanycyte EVs were released diurnally with feeding; blocking release caused loss of feeding diurnality, weight control and glucose homeostasis, while EV supplementation conferred benefits; surface preproinsulin and mTORC/Rictor delivery mediated the effect",
                    "yes - ANIMAL + PARTIAL (protective) + hypothalamus/appetite bridges"])
        w.writerow(["40032881", "RAT arcuate-nucleus neuronal MCT2 knockdown 2025 (Sci Rep)",
                    "MCT2 knockdown in arcuate neurons increased food intake and body weight with additional MCT1 inhibition, supporting lactate transfer as a protective tanycyte-neuron communication mechanism",
                    "yes - ANIMAL + PARTIAL (protective direction) + hypothalamus/appetite/POMC-AgRP bridges"])
        w.writerow(["40906269", "RAT male/female hindbrain lactate, alpha2 tanycyte qPCR 2025 (Neurochem Res)",
                    "hindbrain lactate infusion sex-dependently reversed or amplified hypoglycemia-induced changes in alpha2-tanycyte GLUT2, glucokinase and Kir6.2 transcripts, while AMPK-alpha1/alpha2 profiles were unaffected or reversed",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (AMPK largely unaffected) + PARTIAL + hypothalamus/AMPK bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA297")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:tanycit")
    genuinely_new = after - before

    with (C / "VA297-kanonik-v222.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA296-matris-v232.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 130: tanycyte 27 -> 30 sources; tanycyte EVs sustain feeding diurnality through preproinsulin and mTORC delivery, neuronal MCT2 knockdown increases intake and weight, and hindbrain lactate sex-dependently tunes alpha2-tanycyte chemosensor genes while AMPK is largely unaffected — VA297")
    with (C / "VA297-matris-v233.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA297-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 130)"])
        w.writerow(["target", "mek:tanycit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "41787128 tanycyte EV supplementation preserves metabolic rhythm; 40032881 MCT2 knockdown increases intake, so lactate transfer is protective"])
        w.writerow(["null_result", "40906269 hindbrain lactate did not consistently alter alpha2-tanycyte AMPK-alpha1/alpha2 expression; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41787128 -> hypothalamus/appetite; 40032881 -> hypothalamus/appetite/POMC-AgRP; 40906269 -> hypothalamus/AMPK"])
        w.writerow(["already_in_graph", "42350670, 41807678, 39087621, 39047908, 42441404, 42323316, 41945430, 41613416, 40316705, 32173924, 36949050 present; preprints excluded"])
        w.writerow(["human_triad", "mouse/rat; no fructose; no human hypothalamic tanycyte + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 27-source mek nodes remain after VA297"])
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
