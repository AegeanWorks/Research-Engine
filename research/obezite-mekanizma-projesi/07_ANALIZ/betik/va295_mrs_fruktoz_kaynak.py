"""VA295 — 7. KURAL 128. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (37 kenar, 27 kaynak).
  Denetim SIFIRDAN; 27-kaynak katmaninda MRS_BRAIN_FRUCTOZ
  (son hedef VA278'de 24→27 olmustu).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41638639 2026 (Am J Physiol Endocrinol Metab) — Obez genç yetişkinlerde
             akut hiperglisemi sırasında 13C-MRS ile beyin glukozu DÜŞÜK;
             plazma aromatik amino asit/glukagon ile negatif korelasyon
             -> EVIDENCE + PARTIAL (ikincil analiz).
    38764181 2024 (Obesity) — Obezlıkta 13C-MRS+klamp: beyin glukoz
             tasima Tmax/CMRglc ~%20 DUSUK AMA TCA akisi (Vtca) AYNI
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    41470820 2025 (Nutrients) — n=30, burun içi C vit. RCT, 31P-MRS:
             obez grupta PCr düsuşu azaldi, insulin yaniti iyilesti AMA
             gida alimi DEGISMEDI -> EVIDENCE + MEASUREMENT_ABSENT
             + PARTIAL + istah koprusu.

  -> farkli kaynak 27 -> 30; 9 kenar. K13 on-kayit: scratch/k13-va295.md.
  NOT: K5 aleyhte arama 38764181 (TCA akisi ayni), 41470820 (gida alimi
       degismedi) ve 42128812'yi (tekrarlayan hipoglisemi tasimayi
       artirmadi) getirdi; 41762352/42480881/42216701/38472611/
       41185142 zaten grafikte, tekrar sayilmadi.
       42128812 3-kaynak siniri nedeniyle eklenmedi, kayit olarak tutuldu.
  NOT: insan+hipotalamus+MRS+fruktoz+iştah/leptin beslisi acik;
       glukoz/aminoasit/MRS ölçüldü, fruktoz yok (K12e korundu).
  Dedup uygulanir. Matris v231. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41638639", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41638639", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:38764181", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:38764181", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:38764181", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41470820", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41470820", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:41470820", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:41470820", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA294-kanonik-v219.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA295-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41638639", "HUMAN young adults with vs without obesity, 13C-MRS hyperglycaemia 2026 (Am J Physiol)",
                    "obesity showed lower brain glucose by 13C-MRS during acute hyperglycaemia; higher plasma aromatic amino acids and glucagon correlated negatively with the brain-glucose change",
                    "yes - EVIDENCE + PARTIAL (secondary analysis, glucose not fructose)"])
        w.writerow(["38764181", "HUMAN n=11 lean vs n=7 obesity, 13C-MRS with hyperglycaemic clamp 2024 (Obesity)",
                    "obesity showed ~20% lower brain glucose transport ratio (Tmax/CMRglc) but cerebral TCA-cycle flux was similar between groups; NEFA correlated negatively with transport",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (TCA flux unchanged) + PARTIAL"])
        w.writerow(["41470820", "HUMAN n=30 normal-weight vs obese men, intranasal vitamin C RCT, 31P-MRS 2025 (Nutrients)",
                    "8-day intranasal vitamin C raised serum vitamin C, improved the acute insulin response and attenuated the phosphocreatine decline in obese men, but did not change spontaneous food intake",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (food intake unchanged) + PARTIAL + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA295")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA295-kanonik-v220.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA294-matris-v230.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 128: brain MRS 27 -> 30 sources; obesity lowers MRS brain glucose alongside aromatic amino acids, lowers glucose transport capacity while TCA flux stays constant, and intranasal vitamin C improves neuroenergetics without changing food intake — VA295")
    with (C / "VA295-matris-v231.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA295-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 128)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "38764181 cerebral TCA-cycle flux unchanged despite lower transport; 41470820 food intake unchanged; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41470820 -> appetite (standardised buffet food intake measured)"])
        w.writerow(["already_in_graph", "41762352, 42480881, 42216701, 38472611, 41185142 present; 42128812 null recorded but excluded by 3-source cap"])
        w.writerow(["human_triad", "human 13C/31P MRS; glucose/amino acids measured, not fructose; no hypothalamic MRS"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS-brain sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
