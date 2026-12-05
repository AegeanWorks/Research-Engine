"""VA382 — 7. KURAL 215. UYGULAMA: mek:poliyol_yolu (79 kenar, 41 kaynak).
  Denetim SIFIRDAN; 41-kaynak katmaninda yalnizca poliyol_yolu kaldı
  (son doğrudan hedef VA364'te 40→43 olmuştu). 41-kaynak katmanı
  bu turle tamamlanır.

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41212880 2025 (PLoS One) — ZDF sıçan, AR inhibitörü cemtirestat:
             kemik parametrelerinin çoğunda ETKİ YOK ->
             MEASUREMENT_ABSENT.
    41394924 2025 (Front Physiol) — Diyabetik nefropati, üçlü
             tedavi: poliyol yolu aktivasyonu AZALDI, inflamasyon/
             apoptoz düştü -> ANIMAL + PARTIAL (KARŞI-YÖN) + iltihap.
    39764459 2024 (Front Pharmacol) — Ducrosia özü AR/SD'yi inhibe
             etti, RBC sorbitol ve AGE azaldi -> PARTIAL + KARŞI-YÖN
             + fruktoz (in vitro).

  -> farkli kaynak 41 -> 44; 10 kenar. K13 on-kayit: scratch/k13-va382.md.
  NOT: K5 aleyhte arama 41212880 (kemikte etki yok), 39764459
       (enzim inhibisyonu koruyucu), 41394924 (poliyol aktivitesi
       azaldi) ve 41054599'u (AR mitofaji/EMT) getirdi; 42511318/
       42548485/42538062/41089670 zaten grafikte, derlemeler birincil
       olmadigi icin elendi.
  NOT: insan+hipotalamus+POLIYOL_YOLU+fruktoz+iştah/leptin beslisi
       acik; sıçan/sıçan RBC ve in vitro enzim; merkezi ölçüm yok
       (K12e korundu).
  Dedup uygulanir. Matris v318. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41212880", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41212880", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:41212880", "mek:poliyol_yolu", "MEASUREMENT_ABSENT"),
    ("PMID:41394924", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:41394924", "mek:poliyol_yolu", "ANIMAL_MECHANISM"),
    ("PMID:41394924", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:41394924", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:39764459", "mek:poliyol_yolu", "EVIDENCE_LINK"),
    ("PMID:39764459", "mek:poliyol_yolu", "PARTIAL_MEASUREMENT"),
    ("PMID:39764459", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA381-kanonik-v306.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:poliyol_yolu")

    with (C / "VA382-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41212880", "RAT Zucker diabetic fatty obese rats with cemtirestat aldose-reductase inhibitor for two months 2025 (PLoS One)",
                    "diabetic rats had marked plasma and bone abnormalities; cemtirestat raised plasma phosphate at the lower dose and trabecular bone fraction and thickness at the higher dose but had no effect on the remaining macroscopic, micro-CT cortical and mechanical parameters, so skeletal efficacy was not substantiated",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (insufficient skeletal effect)"])
        w.writerow(["41394924", "RAT high-fat-diet plus low-dose streptozotocin diabetes with glibenclamide, exercise, intermittent fasting or triple therapy 2025 (Frontiers in Physiology)",
                    "untreated diabetic rats developed renal impairment, oxidative stress, inflammation and marked polyol-pathway activation; triple therapy improved glycaemia, antioxidant defences and renal histology and reduced TGF-beta, pro-inflammatory and apoptotic markers alongside lower polyol-pathway activity",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: pathway activation reduced) + inflammation bridge"])
        w.writerow(["39764459", "IN VITRO enzyme assays and human red blood cells with Ducrosia anethifolia methanolic extract 2024 (Frontiers in Pharmacology)",
                    "the extract inhibited aldose reductase and sorbitol dehydrogenase with mixed inhibition, reduced sorbitol accumulation and advanced glycation end-product formation in erythrocytes, supporting polyol-pathway inhibition as a retinopathy strategy",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (in vitro/ex vivo, counter-direction) + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA382")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:poliyol_yolu")
    genuinely_new = after - before

    with (C / "VA382-kanonik-v307.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA381-matris-v317.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 215: polyol pathway 41 -> 44 sources; an aldose-reductase inhibitor shows insufficient skeletal benefit, triple therapy lowers diabetic polyol-pathway activation alongside inflammation, and a botanical extract inhibits aldose reductase and sorbitol dehydrogenase ex vivo — VA382")
    with (C / "VA382-matris-v318.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA382-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 215)"])
        w.writerow(["target", "mek:poliyol_yolu"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41394924 triple therapy reduced polyol-pathway activation; 39764459 ALR/SD inhibition lowered erythrocyte sorbitol and AGE"])
        w.writerow(["null_result", "41212880 cemtirestat had no effect on most skeletal parameters in ZDF rats; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41394924 -> inflammation; 39764459 -> fructose context via sorbitol dehydrogenase (in vitro scope noted)"])
        w.writerow(["already_in_graph", "42511318, 42548485, 42538062, 41089670 present; reviews and computational-only studies excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat diabetes models and human erythrocyte ex vivo work; no hypothalamic polyol + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"poliyol_yolu sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
