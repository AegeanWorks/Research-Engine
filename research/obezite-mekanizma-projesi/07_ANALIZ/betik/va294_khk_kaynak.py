"""VA294 — 7. KURAL 127. UYGULAMA: mek:KHK (39 kenar, 27 kaynak).
  Denetim SIFIRDAN; 27-kaynak katmaninda KHK (son hedef VA254).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41792046 2026 (Acta Physiol) — Fare Pax8-rtTA/LC1 ile böbrek tübül
             KHK-A/C silinmesi fruktoz metabolizmasini tamamen bloke edip
             metabolik sendromu onledi; glukoz/insulin, steatoz, adipose
             remodeling düzeldi; etki ÜRİK ASİT üretimi azalmasina bagli
             -> ANIMAL + PARTIAL + fruktoz/ürik_asit koprusti.
    36822479 2023 (J Hepatol) — KHK-C artisi global protein asetilasyonu
             ve SIRT2 azalmasıyla CPT1a'yı azaltti, yag oksidasyonunu
             dusurup lipogenezi artirdi -> ANIMAL + PARTIAL + DNL koprusu.
    31996963 2020 (Calcified Tissue Int) — KHK-KO farelerde 40 kat plazma
             fruktozuna karsin OBEZİTE/insulin degisimi YOK; trabeküler
             kemik yoğunluğu ARTTI -> EVIDENCE + MEASUREMENT_ABSENT
             + fruktoz koprusu (KHK-bagimsiz etki).

  -> farkli kaynak 27 -> 30; 10 kenar. K13 on-kayit: scratch/k13-va294.md.
  NOT: K5 aleyhte arama 31996963 (KHK KO'da obezite yok), 41792046
       (böbrek KHK silinmesi koruyucu) ve 36822479'ü (FAO azaldi)
       getirdi; 43094694/42910225/42844400/42336330/39418102/
       41555787/41619507/41214144/41019116 zaten grafikte.
       Baski ÖNCESI/viewpoint kayitlar elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       fare/böbrek/karaciger/kemik, merkeze aktarim yok (K12e).
  Dedup uygulanir. Matris v230. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41792046", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:41792046", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:41792046", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41792046", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:36822479", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:36822479", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:36822479", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:31996963", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:31996963", "mek:KHK", "MEASUREMENT_ABSENT"),
    ("PMID:31996963", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA293-kanonik-v218.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA294-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41792046", "MOUSE inducible renal-tubule KHK-A/C deletion 2026 (Acta Physiol)",
                    "Pax8-rtTA/LC1-driven deletion of both KHK isoforms in renal tubules blocked fructose metabolism and prevented fructose-induced metabolic syndrome: improved glucose/insulin resistance, alleviated hepatic steatosis and injury, mitigated adipose remodelling and strengthened colonic barrier; protection linked to reduced uric-acid generation",
                    "yes - ANIMAL + PARTIAL (protective) + fructose/uric-acid bridges"])
        w.writerow(["36822479", "MOUSE KHK-C overexpression and CPT1alpha knockdown 2023 (J Hepatol)",
                    "elevated KHK-C increased global protein acetylation and reduced SIRT2, lowering CPT1alpha and fatty-acid oxidation while increasing lipogenic proteins and triglyceride accumulation",
                    "yes - ANIMAL + PARTIAL (acetylation mechanism) + DNL bridge"])
        w.writerow(["31996963", "MOUSE KHK knockout, 20% fructose 8 wk 2020 (Calcified Tissue Int)",
                    "KHK-KO mice had ~40-fold higher plasma fructose but no obesity, epididymal-fat or insulin changes; fructose feeding nevertheless increased trabecular bone volume and sclerostin, suggesting KHK-independent fructose effects",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no obesity/insulin change) + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA294")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA294-kanonik-v219.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA293-matris-v229.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 127: KHK 27 -> 30 sources; renal KHK deletion prevents fructose metabolic syndrome via reduced uric-acid generation, KHK-C acetylation suppresses CPT1a fatty-acid oxidation, and KHK knockout mice show KHK-independent bone fructose effects without obesity — VA294")
    with (C / "VA294-matris-v230.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA294-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 127)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "41792046 renal KHK deletion prevents metabolic syndrome via reduced uric-acid generation"])
        w.writerow(["null_result", "31996963 KHK knockout with 40-fold plasma fructose showed no obesity or insulin change; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41792046 -> fructose and uric acid; 36822479 -> DNL; 31996963 -> fructose"])
        w.writerow(["already_in_graph", "43094694, 42910225, 42844400, 42336330, 39418102, 41555787, 41619507, 41214144, 41019116 present; not re-counted"])
        w.writerow(["human_triad", "mouse kidney/liver/bone; no human hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
