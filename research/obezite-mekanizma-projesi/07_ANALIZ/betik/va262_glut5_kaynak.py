"""VA262 — 7. KURAL 95. UYGULAMA: mek:GLUT5 (30 kenar, 22 kaynak).
  Denetim SIFIRDAN; 22 kaynakli mek grubunda GLUT5 (son hedef VA242).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41205649 2026 (Metabolism) — FARE mikroglia-ozgu Slc2a5 delesyonu
             iskemik beyin hasarini azaltti, noroprotektif mikroglia
             altpopulasyonlari artti (PKM2) -> ANIMAL + PARTIAL (inme)
             + mikroglia koprusu.
    38192641 2024 (Anim Cells Syst) — Caco-2BBE + fare: ChREBP,
             deksametazon kaynakli GLUT5 ekspresyonu icin gerekli;
             glukokortikoid ChREBP'i cekirdege tasidi -> ANIMAL + TEMPORAL
             + ChREBP koprusu.
    39953803 2025 (Endocrinology) — FARE Glut5 KO: testis fruktozu dustu,
             yavrular %30 az, sperm motilitesi bozuldu, ANDROJEN 3 kat
             artti -> ANIMAL + PARTIAL (koruyucu yonun tersi; ureme).

  -> farkli kaynak 22 -> 25; 8 kenar. K13 on-kayit: scratch/k13-va262.md.
  NOT: K5 aleyhte arama 41205649 (koruyucu delesyon) ve 39953803'u getirdi;
       41408829/41224716/42509861/40500435 zaten grafikte, sayilmadi.
  NOT: insan+hipotalamus+GLUT5+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v198. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41205649", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:41205649", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
    ("PMID:41205649", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:38192641", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:38192641", "mek:GLUT5", "TEMPORAL_CONTEXT"),
    ("PMID:38192641", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:39953803", "mek:GLUT5", "ANIMAL_MECHANISM"),
    ("PMID:39953803", "mek:GLUT5", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA261-kanonik-v186.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:GLUT5")

    with (C / "VA262-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41205649", "MOUSE microglia-specific Slc2a5 deletion 2026 (Metabolism)",
                    "conditional deletion in microglia alleviated ischemic brain injury, promoted stroke-associated neuroprotective microglial subpopulations via PKM2; stroke model, not obesity",
                    "yes - ANIMAL + PARTIAL (protective direction) + microglia bridge"])
        w.writerow(["38192641", "HUMAN Caco-2BBE + mouse 2024 (Anim Cells Syst)",
                    "ChREBP required for dexamethasone-induced GLUT5 mRNA; glucocorticoid translocated ChREBP to nucleus and increased GLUT5 promoter activity; 14-day-old pups, wild-type but not ChREBP-KO responded",
                    "yes - ANIMAL + TEMPORAL (developmental) + ChREBP bridge"])
        w.writerow(["39953803", "MOUSE Glut5 knockout 2025 (Endocrinology)",
                    "reduced intratesticular fructose and pyruvate, 30% smaller litters, reduced sperm motility/acrosome reaction, and unexpectedly 3-fold higher androgen production with unchanged LH",
                    "yes - ANIMAL + PARTIAL (reproductive counter-direction)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA262")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:GLUT5")
    genuinely_new = after - before

    with (C / "VA262-kanonik-v187.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA261-matris-v197.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 95: GLUT5 22 -> 25 sources; microglial Slc2a5 deletion is protective in stroke, ChREBP gates developmental GLUT5 induction, and whole-body knockout causes hyperandrogenism with reduced fertility — VA262")
    with (C / "VA262-matris-v198.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA262-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 95)"])
        w.writerow(["target", "mek:GLUT5"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "41205649 microglial Slc2a5 deletion reduces ischemic injury; 39953803 whole-body KO impairs fertility with hyperandrogenism"])
        w.writerow(["temporal", "38192641 developmental glucocorticoid-ChREBP induction of GLUT5"])
        w.writerow(["bridges", "41205649 -> microglia; 38192641 -> ChREBP"])
        w.writerow(["already_in_graph", "41408829, 41224716, 42509861, 40500435 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic GLUT5 + fructose + appetite/leptin measurement"])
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
