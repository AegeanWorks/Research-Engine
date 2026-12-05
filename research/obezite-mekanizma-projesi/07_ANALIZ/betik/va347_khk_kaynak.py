"""VA347 — 7. KURAL 180. UYGULAMA: mek:KHK (62 kenar, 36 kaynak).
  Denetim SIFIRDAN; 36-kaynak katmaninda KHK (alfabetik ilk; son
  hedef VA329'da 33→36 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    34684643 2021 (Nutrients) — F2 farelerde fruktoz karaciger TG'si
             hypertrigliseridemi/hiperinsülinemiden AYRI transkripsiyon
             yollariyla iliskili -> ANIMAL + PARTIAL (KARŞI-YÖN) +
             fruktoz/DNL koprusti.
    41494643 2026 (Am J Physiol Endocrinol Metab) — Kastrasyon +
             fruktoz sinerjistik TG artirdi; antibiyotik TG'yi azaltti
             AMA Khk-A/Khk-C/Aldob ifadesini BASKILAMADI; barsak
             piruvati aracili -> MEASUREMENT_ABSENT + KARŞI-YÖN.
    41657461 2026 (Transl Pediatr) — Ergenlik fruktozu eriskinde
             kardiyak disfonksiyon; SIRT1 azaldi, histon asetilasyonu
             artti -> ANIMAL + TEMPORAL + PARTIAL + fruktoz.

  -> farkli kaynak 36 -> 39; 16 kenar. K13 on-kayit: scratch/k13-va347.md.
  NOT: K5 aleyhte arama 34684643 (TG ile hyperTG ayrişti), 41494643
       (antibiyotik gen ifadesini düzelmedi), 41657461 (geçici
       maruziyet kalıcı hasar) ve 40186919'u (KHK KO fruktoz tercihini
       etkilemedi) getirdi; 42910225/43016920/41555787/41214144/
       40186919/41408829/42178306/42675041 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+KHK+fruktoz+iştah/leptin beslisi acik;
       fare karaciger/kalp modelleri; merkezi hipotalamik ölçüm yok
       (K12e korundu).
  Dedup uygulanir. Matris v283. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:34684643", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:34684643", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:34684643", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:34684643", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:34684643", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41494643", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:41494643", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41494643", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:41494643", "mek:KHK", "MEASUREMENT_ABSENT"),
    ("PMID:41494643", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41494643", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:41657461", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:41657461", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:41657461", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:41657461", "mek:KHK", "TEMPORAL_CONTEXT"),
    ("PMID:41657461", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA346-kanonik-v271.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA347-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["34684643", "MOUSE F2 cohort from fructose-sensitive and -resistant strains 2021 (Nutrients)",
                    "hepatic transcriptional pathways associated with fructose-induced hypertriglyceridaemia and hyperinsulinaemia were distinct from those linked to body-weight change and liver triglyceride, dissociating individual features of fructose-induced metabolic disease",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: phenotype dissociation) + fructose/DNL bridges"])
        w.writerow(["41494643", "MOUSE castration plus fructose with antibiotics 2026 (Am J Physiol Endocrinol Metab)",
                    "testosterone deficiency synergised with fructose to raise hepatic triglyceride through gut-derived pyruvate; antibiotics lowered triglyceride and caecal pyruvate but did not suppress the induction of Aldob, Khk-A and Khk-C",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (gene induction not suppressed) + PARTIAL + fructose/DNL bridges"])
        w.writerow(["41657461", "MOUSE adolescent high-fructose drinking followed into adulthood 2026 (Transl Pediatr)",
                    "adolescent fructose exposure produced adult ventricular dilation, impaired function, hypertrophy and fibrosis with raised Bnp/beta-MHC, reduced Cpt1b, lower SIRT1 and increased histone acetylation",
                    "yes - ANIMAL_MECHANISM + TEMPORAL_CONTEXT (adolescence to adulthood) + PARTIAL + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA347")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA347-kanonik-v272.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA346-matris-v282.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 180: KHK 36 -> 39 sources; fructose-driven liver triglyceride dissociates from hypertriglyceridaemia and hyperinsulinaemia, testosterone deficiency synergises through gut pyruvate without normalising Khk expression, and adolescent fructose exposure produces adult cardiac dysfunction — VA347")
    with (C / "VA347-matris-v283.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA347-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 180)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "34684643 liver triglyceride dissociated from hypertriglyceridaemia/hyperinsulinaemia; 41494643 antibiotics lowered triglyceride but not Khk/Aldob induction"])
        w.writerow(["null_result", "41494643 antibiotic treatment did not suppress fructose-metabolism gene induction; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "34684643 and 41494643 -> fructose/DNL; 41657461 -> fructose with TEMPORAL_CONTEXT"])
        w.writerow(["already_in_graph", "42910225, 43016920, 41555787, 41214144, 40186919, 41408829, 42178306, 42675041 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse fructose cohorts; no human hypothalamic KHK + fructose + appetite/leptin measurement"])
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
