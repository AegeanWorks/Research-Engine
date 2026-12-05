"""VA271 — 7. KURAL 104. UYGULAMA: mek:DNL (33 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda DNL (son hedef VA263/VA253).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    40334788 2025 (J Nutr) — FARE: fruktoz DNL'yi artirdi AMA mitokondriyal
             oksidasyon/TCA da artti ve HF vs HF/HFr steatoz benzerdi
             -> EVIDENCE + MEASUREMENT_ABSENT (steatoz farki yok).
    28559436 2017 (Am J Physiol Endocrinol Metab) — SIÇAN HFFD 12 hafta:
             disilerde steatoz/lipogenez, erkeklerde iltihap/hasar; hepatik
             FGF21 sadece erkeklerde artti, estrogen koruyucu
             -> ANIMAL + PARTIAL + FGF21/iltihap koprusti.
    42172899 2026 (BBRC) — FARE/hepatosit Bckdha KO: fruktoz BCAA
             katabolizmasini bastirdi, DNL genleri (Srebf1/Acaca/Fasn/
             Scd1/Elovl6) artti -> ANIMAL + PARTIAL (yeni katman).

  -> farkli kaynak 23 -> 26; 9 kenar. K13 on-kayit: scratch/k13-va271.md.
  NOT: K5 aleyhte arama 40334788 (steatoz farki yok) ve 28559436'yi getirdi;
       42094865/42641959/40267913 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+DNL+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v207. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40334788", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40334788", "mek:DNL", "MEASUREMENT_ABSENT"),
    ("PMID:40334788", "mek:DNL", "PARTIAL_MEASUREMENT"),
    ("PMID:28559436", "mek:DNL", "ANIMAL_MECHANISM"),
    ("PMID:28559436", "mek:DNL", "PARTIAL_MEASUREMENT"),
    ("PMID:28559436", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:28559436", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42172899", "mek:DNL", "ANIMAL_MECHANISM"),
    ("PMID:42172899", "mek:DNL", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA270-kanonik-v195.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:DNL")

    with (C / "VA271-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40334788", "MOUSE HF/HFr 24 wk + fructose water 14 d 2025 (J Nutr)",
                    "fructose raised hepatic DNL together with mitochondrial oxygen consumption, ROS and TCA flux; steatosis similar between HF and HF/HFr groups",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no steatosis difference) + PARTIAL"])
        w.writerow(["28559436", "RAT male/female/OVX HFFD 12 wk 2017 (Am J Physiol Endocrinol Metab)",
                    "females developed more steatosis with lipogenic proteins while males showed liver injury, inflammation and oxidative stress; hepatic FGF21 rose only in males; ovariectomy lowered FGF21 and worsened fat, estrogen restored it",
                    "yes - ANIMAL + PARTIAL (sex-specific) + FGF21/inflammation bridges"])
        w.writerow(["42172899", "MOUSE hepatocyte Bckdha KO 2026 (BBRC)",
                    "fructose suppressed hepatic BCAA catabolism; Bckdha deficiency aggravated fructose-induced lipid accumulation and induced DNL genes Srebf1, Acaca, Fasn, Scd1 and Elovl6",
                    "yes - ANIMAL + PARTIAL (BCAA-catabolism layer)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA271")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:DNL")
    genuinely_new = after - before

    with (C / "VA271-kanonik-v196.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA270-matris-v206.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 104: DNL 23 -> 26 sources; fructose raises DNL together with mitochondrial oxidation without extra steatosis, HFFD sex dimorphism is FGF21-mediated, and impaired BCAA catabolism amplifies the lipogenic program — VA271")
    with (C / "VA271-matris-v207.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA271-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 104)"])
        w.writerow(["target", "mek:DNL"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "40334788 HF and HF/HFr steatosis similar despite higher DNL; MEASUREMENT_ABSENT"])
        w.writerow(["partial", "28559436 sex-specific FGF21/lipogenesis vs inflammation; 42172899 hepatocyte Bckdha model"])
        w.writerow(["bridges", "28559436 -> FGF21 and inflammation"])
        w.writerow(["already_in_graph", "42094865, 42641959, 40267913 present; not re-counted"])
        w.writerow(["human_triad", "all animal; no human hypothalamic DNL + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"DNL sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
