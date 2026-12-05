"""VA282 — 7. KURAL 115. UYGULAMA: mek:CBF (40 kenar, 25 kaynak).
  Denetim SIFIRDAN; 25-kaynak katmaninda CBF (son hedef VA269).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    41895344 2026 (Behav Brain Res) — İnsan n=37 obez + n=45 kontrol:
             QSM+ASL ile nükleus akumbens/kırmızı çekirdek demir birikimi
             ve perfüzyon anormallikleri; bilişle iliski
             -> EVIDENCE + PARTIAL (kesitsel MRI).
    38317494 2024 (J Neurochem) — Fare HSL KO: CBF azaldi (korteks/hipokampus)
             AMA HFD bellek bozuklugu veya mikrogliozisi AĞIRLAŞMADI;
             HSL KO HFD obezitesine karsi korumali
             -> ANIMAL + MEASUREMENT_ABSENT + PARTIAL + hipokampus/mikroglia/
             hipotalamus koprusti.
    37842740 2023 (Am J Physiol Regul Integr Comp Physiol) — İnsan n=18,
             OGTT sonrasi toplam CBF ve global perfüzyon DEGISMEDI;
             l-NMMA etkisi yok
             -> EVIDENCE + MEASUREMENT_ABSENT (null; insulin/glukoz yok).

  -> farkli kaynak 25 -> 28; 10 kenar. K13 on-kayit: scratch/k13-va282.md.
  NOT: K5 aleyhte arama 37842740 (OGTT CBF etkilemedi) ve 38317494'ü
       (CBF düsük ama bellek agrismadi) getirdi; 42642765/42755846/
       40886675/41017546/42323164 zaten grafikte, tekrar sayilmadi.
       36973931 (WHtR/BRI + CBF) insan popülasyon kaniti olarak kaydedildi
       ama 3 kaynak siniri icinde eklenmedi.
  NOT: insan+hipotalamus+CBF+fruktoz+iştah/leptin beslisi acik; OGTT
       glukozdur, fruktoz degil; hipotalamik CBF olcumu yok (K12e).
  Dedup uygulanir. Matris v218. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41895344", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:41895344", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:38317494", "mek:CBF", "ANIMAL_MECHANISM"),
    ("PMID:38317494", "mek:CBF", "PARTIAL_MEASUREMENT"),
    ("PMID:38317494", "mek:CBF", "MEASUREMENT_ABSENT"),
    ("PMID:38317494", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:38317494", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:38317494", "mek:hipotalamus", "EVIDENCE_LINK"),
    ("PMID:37842740", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:37842740", "mek:CBF", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA281-kanonik-v206.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CBF")

    with (C / "VA282-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41895344", "HUMAN obesity n=37 vs controls n=45, QSM+ASL MRI 2026 (Behav Brain Res)",
                    "patients showed increased iron in left nucleus accumbens and bilateral red nuclei with perfusion abnormalities; red-nucleus iron related to cognitive impairment",
                    "yes - EVIDENCE + PARTIAL (cross-sectional multimodal MRI)"])
        w.writerow(["38317494", "MOUSE HSL knockout, control vs HFD 8 wk 2024 (J Neurochem)",
                    "HSL deletion reduced CBF in cortex and hippocampus while protecting against HFD obesity and insulin resistance; HFD did not aggravate microgliosis or memory impairment despite lower CBF",
                    "yes - ANIMAL + MEASUREMENT_ABSENT (no aggravation) + PARTIAL + hippocampus/microglia/hypothalamus bridges"])
        w.writerow(["37842740", "HUMAN n=18 young healthy adults, OGTT + 4D-flow/ASL MRI 2023 (Am J Physiol)",
                    "75 g oral glucose challenge raised systemic insulin and glucose but total CBF and global perfusion did not change up to 60 min; no regional changes and l-NMMA had no effect",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (null; glucose not fructose)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA282")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CBF")
    genuinely_new = after - before

    with (C / "VA282-kanonik-v207.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA281-matris-v217.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 115: cerebral blood flow 25 -> 28 sources; obesity couples iron deposition with perfusion abnormalities, HSL deletion lowers perfusion without aggravating diet-induced neuroinflammation, and an oral glucose challenge does not acutely change CBF — VA282")
    with (C / "VA282-matris-v218.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA282-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 115)"])
        w.writerow(["target", "mek:CBF"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "37842740 oral glucose challenge did not change total CBF or global perfusion; 38317494 lower CBF did not aggravate HFD memory/microgliosis; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "38317494 -> hippocampus, microglia and hypothalamus (same animals measured)"])
        w.writerow(["already_in_graph", "42642765, 42755846, 40886675, 41017546, 42323164 present; not re-counted"])
        w.writerow(["not_added", "36973931 human WHtR/BRI-CBF association recorded but excluded by 3-source cap"])
        w.writerow(["human_triad", "no human hypothalamic CBF + fructose + appetite/leptin measurement; OGTT is glucose, not fructose"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CBF sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
