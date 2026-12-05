"""VA259 — 7. KURAL 92. UYGULAMA: mek:mikroglia (34 kenar, 21 kaynak).
  Denetim SIFIRDAN; 21 kaynakli mek grubunda mikroglia (son hedef VA238).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    42392258 2026 (Metabolism) — FARE mikroglia-ozgu ERalpha KO: erkeklerde
             HFD ile kilo/IR artti, disilerde kilo degismedi; MBH'de
             POMC-nöron/mikroglia etkilesimi artti, POMC sayisi azaldi
             -> ANIMAL + PARTIAL + POMC-AgRP koprusu.
    40522726 2025 (eLife) — FARE anne HFD laktasyon: mikroglia AgRP
             terminallerini yutuyor; mikroglia delesyonu PVH AgRP azalmasini
             ve sütten kesimde kilo artisini engelledi -> ANIMAL + TEMPORAL
             + POMC-AgRP koprusu.
    40085644 2025 (Cell Reports) — FARE: mikroglia fagositozu dogum sonrasi
             artip sütten kesimde geriliyor; P6-16 delesyonu eriskin glukoz
             intoleransi yapti, P21-31 yapmadi -> TEMPORAL + hipotalamus
             koprusu.

  -> farkli kaynak 21 -> 24; 9 kenar. K13 on-kayit: scratch/k13-va259.md.
  NOT: K5 aleyhte arama 42392258 (disilerde kilo yok) ve 40085644'u getirdi;
       41013506/39535032/40120978 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+mikroglia+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v195. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42392258", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:42392258", "mek:mikroglia", "PARTIAL_MEASUREMENT"),
    ("PMID:42392258", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:40522726", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:40522726", "mek:mikroglia", "TEMPORAL_CONTEXT"),
    ("PMID:40522726", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:40085644", "mek:mikroglia", "ANIMAL_MECHANISM"),
    ("PMID:40085644", "mek:mikroglia", "TEMPORAL_CONTEXT"),
    ("PMID:40085644", "mek:hipotalamus", "EVIDENCE_LINK"),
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
    with ((C / "VA258-kanonik-v183.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:mikroglia")

    with (C / "VA259-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42392258", "MOUSE microglia-specific ERalpha KO 2026 (Metabolism)",
                    "male KO mice gained more weight and became insulin resistant on HFD with reduced energy expenditure; females showed mild insulin resistance but no weight change; MBH microglia adopted activated morphology in males with more POMC-neuron interactions and fewer POMC neurons",
                    "yes - ANIMAL + PARTIAL (sex-specific) + POMC bridge"])
        w.writerow(["40522726", "MOUSE maternal HFD during lactation 2025 (eLife)",
                    "microglia engulf AgRP terminals in the PVH during a temporally restricted postnatal window; microglial depletion prevented the reduction in PVH AgRP innervation and the increased weaning body weight",
                    "yes - ANIMAL + TEMPORAL + POMC bridge"])
        w.writerow(["40085644", "MOUSE early-life microglia depletion 2025 (Cell Reports)",
                    "MBH microglial phagocytosis rose after birth and regressed at weaning, exacerbated by maternal HFD; depletion at P6-16 but NOT P21-31 caused adult glucose intolerance with perineuronal-net overabundance",
                    "yes - ANIMAL + TEMPORAL (window specificity) + hypothalamus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA259")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:mikroglia")
    genuinely_new = after - before

    with (C / "VA259-kanonik-v184.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA258-matris-v194.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 92: microglia 21 -> 24 sources; sex-specific ERalpha protection, developmental AgRP-terminal engulfment, and a P6-16 but not P21-31 glucose-programming window — VA259")
    with (C / "VA259-matris-v195.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA259-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 92)"])
        w.writerow(["target", "mek:mikroglia"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["temporal", "40522726 postnatal AgRP innervation window; 40085644 P6-16 but not P21-31 depletion causes adult glucose intolerance"])
        w.writerow(["partial", "42392258 ERalpha KO effects differ by sex (males obese, females only mild insulin resistance)"])
        w.writerow(["bridges", "42392258 and 40522726 -> POMC-AgRP; 40085644 -> hypothalamus"])
        w.writerow(["already_in_graph", "41013506, 39535032, 40120978 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic microglia + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"microglia sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
