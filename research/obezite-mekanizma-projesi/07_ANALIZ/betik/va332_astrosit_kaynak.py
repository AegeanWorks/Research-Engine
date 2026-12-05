"""VA332 — 7. KURAL 165. UYGULAMA: mek:astrosit (43 kenar, 33 kaynak).
  Denetim SIFIRDAN; 33-kaynak katmaninda astrosit (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40708167 2025 (Glia) — Hipotalamik astrositler kortikale gore DAHA
             glikolitik: PKM2/MCT4 yüksek, AMPK bagli laktat üretimi;
             glutamata GLIKOLIZ ARTISI YOK (kortikalde var) -> EVIDENCE
             (insan hücre) + ANIMAL + MEASUREMENT_ABSENT + hipotalamus/
             AMPK koprusti.
    41305664 2025 (Nutrients) — Dişi sıçan CAF vs FFD: CAF agir
             metabolik sendrom, FFD orta ama her IKISI de nöroiltihap
             ve sosyal eksiklik -> ANIMAL + PARTIAL (KARŞI-YÖN) +
             iltihap koprusu.
    41615759 2026 (PNAS) — Astrosit özgül REV-ERBa/-b KO spontan
             astrosit reaktivitesi (STAT3) yaratti AMA alfa-synüklein
             yayilmasini AZALTTI -> ANIMAL + PARTIAL (KORUYUCU).

  -> farkli kaynak 33 -> 36; 14 kenar. K13 on-kayit: scratch/k13-va332.md.
  NOT: K5 aleyhte arama 40708167 (hipotalamik astrosit glutamate yaniti
       yok), 41305664 (daha hafif metabolik fenotipte de iltihap) ve
       41615759'u (reaktivite hastaligi hafifletti) getirdi; 42722379/
       42453293/42985128/42811021/41082168/42441404/42392258/
       41594774 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+astrosit+fruktoz+iştah/leptin beslisi acik;
       fare/insan astrosit kültürü ve sıçan diyetleri; fruktoz veya
       leptin aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v268. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40708167", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:40708167", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:40708167", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:40708167", "mek:astrosit", "MEASUREMENT_ABSENT"),
    ("PMID:40708167", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:40708167", "mek:AMPK", "EVIDENCE_LINK"),
    ("PMID:41305664", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:41305664", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41305664", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:41305664", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:41615759", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:41615759", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41615759", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:41615759", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA331-kanonik-v256.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")

    with (C / "VA332-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40708167", "MOUSE and HUMAN hypothalamic versus cortical astrocytes in vitro 2025 (Glia)",
                    "hypothalamic astrocytes showed a stronger basal glycolytic phenotype with higher PKM2 and MCT4 expression and AMPK-dependent lactate release tuned to glucose concentration, whereas unlike cortical astrocytes they did not increase glycolysis in response to glutamate",
                    "yes - EVIDENCE (human cells) + ANIMAL + MEASUREMENT_ABSENT (no glutamate glycolytic response) + hypothalamus/AMPK bridges"])
        w.writerow(["41305664", "RAT female cafeteria versus fast-food diet, 12 months 2025 (Nutrients)",
                    "cafeteria-fed rats developed severe metabolic-syndrome pathology while fast-food-fed rats had moderate obesity with preserved insulin sensitivity, yet both diets produced neuroinflammation and social deficits linked to gut-microbiota metabolites",
                    "yes - ANIMAL + PARTIAL (counter-direction, neuroinflammation independent of metabolic severity) + inflammation bridge"])
        w.writerow(["41615759", "MOUSE global and astrocyte-specific Rev-erb alpha/beta knockout 2026 (PNAS)",
                    "astrocyte-specific deletion caused cell-autonomous spontaneous reactivity through STAT3 de-repression, enhanced astrocytic alpha-synuclein uptake and degradation in vitro, and mitigated alpha-synuclein spreading pathology in vivo",
                    "yes - ANIMAL + PARTIAL (counter-direction, protective reactivity) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA332")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before

    with (C / "VA332-kanonik-v257.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA331-matris-v267.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 165: astrocytes 33 -> 36 sources; hypothalamic astrocytes are glycolytically specialised for AMPK-dependent glucose sensing, obesogenic diets produce neuroinflammation independent of metabolic severity, and astrocytic Rev-erb loss drives STAT3 reactivity that limits alpha-synuclein spread — VA332")
    with (C / "VA332-matris-v268.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA332-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 165)"])
        w.writerow(["target", "mek:astrosit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40708167 hypothalamic astrocytes did not increase glycolysis in response to glutamate unlike cortical astrocytes; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "41305664 neuroinflammation appeared despite milder metabolic phenotype on fast-food diet; 41615759 astrocyte reactivity reduced alpha-synuclein spreading"])
        w.writerow(["bridges", "40708167 -> hypothalamus/AMPK; 41305664 and 41615759 -> inflammation"])
        w.writerow(["already_in_graph", "42722379, 42453293, 42985128, 42811021, 41082168, 42441404, 42392258, 41594774 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human/mouse astrocyte cultures and rat diet models; no hypothalamic astrocyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"astrosit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
