"""VA305 — 7. KURAL 138. UYGULAMA: mek:ürik_asit (42 kenar, 28 kaynak).
  Denetim SIFIRDAN; 28-kaynak katmaninin SON düğümü ürik_asit
  (son hedef VA292'de 26→29 olmustu). Bu turdan sonra 28 katmani biter.

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42743064 2026 (Diabetes Care) — n=102 RCT, 3 kalori kisitli diyet:
             hepsi ~%9.3 kilo kaybetti AMA 12 haftalık serum urat
             dususleri diyetler arasinda FARK ETMEDI (P=0.48); hafta 1
             urat yukselmesi/gut atagi
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42232530 2026 (J Endocr Soc) — n=49 cift kör RCT: allopurinol urati
             %43 DUSURDU AMA CKD-MBD biyobelirteçlerinin HICBIRI
             degismedi -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42740985 2026 (Front Endocrinol) — n=2906 eslestirilmis kohort:
             urat dusurucu tedavi KARDİYOMETABOLİK RİSKI ARTIRDI
             (HR 1.18) ve ölümü (HR 1.52) -> KARSI-YON; uratin erken
             metabolik durumda bağlama bağlı fizyolojik rolü.

  -> farkli kaynak 28 -> 31; 8 kenar. K13 on-kayit: scratch/k13-va305.md.
  NOT: K5 aleyhte arama 42743064 (diyetler arası urat farkı yok),
       42232530 (urat düştü ama CKD-MBD değişmedi) ve 42740985'i
       (tedavi riski artırdı) getirdi; 43016920/42688589/42930531/
       42834140 zaten grafikte, derlemeler elendi.
       Baskı ÖNCESI/PMID'siz kayitlar elendi.
  NOT: insan+hipotalamus+ürik asit+fruktoz+iştah/leptin beslisi acik;
       böbrek/kardiyovasküler/diyet kompartmanlari, merkez yok (K12e).
  Dedup uygulanir. Matris v241. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42743064", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42743064", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42743064", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42232530", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42232530", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42232530", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42740985", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42740985", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA304-kanonik-v229.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA305-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42743064", "HUMAN n=102 men with overweight/obesity and hyperuricemia, diet RCT 2026 (Diabetes Care)",
                    "three calorie-restricted diets produced ~9.3% weight loss with no between-group difference in 12-week serum urate reduction; a transient week-1 urate rise coincided with the peak of gout flares",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no diet-specific urate effect) + PARTIAL"])
        w.writerow(["42232530", "HUMAN n=49 CKD stage 3-5, allopurinol double-blind RCT 2026 (J Endocr Soc)",
                    "allopurinol lowered uric acid by 43%, but none of the CKD-mineral-and-bone-disorder biomarkers (calcium, phosphate, PTH, FGF23, Klotho, bone alkaline phosphatase) changed meaningfully",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (urate lowered, downstream biomarkers unchanged) + PARTIAL"])
        w.writerow(["42740985", "HUMAN 2,906 propensity-matched pairs, urate-lowering therapy cohort 2026 (Front Endocrinol)",
                    "urate-lowering therapy initiation was associated with increased composite cardiometabolic risk (HR 1.18) and all-cause mortality (HR 1.52), including among those reaching target serum urate",
                    "yes - EVIDENCE + PARTIAL (counter-direction; context-dependent urate physiology)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA305")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA305-kanonik-v230.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA304-matris-v240.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 138: uric acid 28 -> 31 sources; calorie-restricted diets lower weight without diet-specific urate effects, allopurinol lowers urate without changing CKD-MBD biomarkers, and urate-lowering therapy associates with higher cardiometabolic risk — VA305")
    with (C / "VA305-matris-v241.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA305-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 138)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_results", "42743064 no between-diet urate difference; 42232530 urate fell 43% with no CKD-MBD biomarker change; both MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42740985 urate-lowering therapy associated with increased cardiometabolic risk (HR 1.18) and mortality (HR 1.52)"])
        w.writerow(["bridges", "none added: renal/cardiometabolic/diet compartments without hypothalamic or fructose measures"])
        w.writerow(["already_in_graph", "43016920, 42688589, 42930531, 42834140 present; reviews and preprints excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "three human studies; no hypothalamic uric acid + fructose + appetite/leptin measurement"])
        w.writerow(["tier_cleared", "no 28-source mek nodes remain after VA305"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"uric-acid sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
