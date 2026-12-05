"""VA381 — 7. KURAL 214. UYGULAMA: mek:fNIRS (77 kenar, 41 kaynak).
  Denetim SIFIRDAN; 41-kaynak katmaninda fNIRS (alfabetik ilk; son
  hedef VA363'te 38→41 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42869198 2026 (NeuroImage) — eşzamanlı fNIRS/fMRI: HbO/HbR BOLD,
             CBF, CMRO2 ile uyumlu; HbR ilişkisi yüksek akış-metabolizma
             eşleşmesinde güçlendi -> EVIDENCE + PARTIAL (yöntemsel)
             + CBF/PET köprü.
    42939307 2026 (Brain Sci) — HIIE/MICE, prefrontal Oxy-Hb, BDNF,
             laktat: yürütme iyileşti AMA küçük örnek/çoklu analiz
             nedeniyle kesin sonuç YOK -> PARTIAL.
    43090839 2026 (J Clin Med) — COPD, asetazolamid NIRS CVR: hasta
             ve kontrollerde CVR/CRC FARKI YOK -> MEASUREMENT_ABSENT
             + CBF.

  -> farkli kaynak 41 -> 44; 11 kenar. K13 on-kayit: scratch/k13-va381.md.
  NOT: K5 aleyhte arama 43090839 (CVR farkı yok), 42939307 (kesin
             mediatif sonuç yok), 42869198 (yöntem karşılaştırması)
             ve 42544332'yi (yaşlanma, RNE) getirdi; 42545988/
             39277924/38779512/42189484/37982958 zaten grafikte,
             derlemeler/protokoller birincil sonuç olmadigi icin elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       insan kortikal yüzey ölçümü; merkezi fruktoz ölçümü yok
       (K12e korundu).
  Dedup uygulanir. Matris v317. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42869198", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:42869198", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:42869198", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42869198", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42939307", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:42939307", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:43090839", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:43090839", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:43090839", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:43090839", "mek:CBF", "EVIDENCE_LINK"),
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
    with ((C / "VA380-kanonik-v305.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA381-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42869198", "HUMAN 10 healthy adults, concurrent continuous-wave fNIRS and calibrated BOLD/ASL fMRI during visual stimulation 2026 (NeuroImage)",
                    "HbO and HbR closely mirrored fMRI BOLD, CBF and CMRO2 time courses; HbR cross-modal relationships strengthened at higher flow-metabolism coupling, supporting fNIRS as a surrogate for specific haemodynamic and metabolic parameters",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (methodological validation) + CBF/brain-metabolic-imaging bridges"])
        w.writerow(["42939307", "HUMAN 15 sedentary young adults in a randomised crossover of high-intensity interval and moderate continuous exercise 2026 (Brain Sciences)",
                    "both exercise modes improved executive-function reaction times and raised prefrontal Oxy-Hb, BDNF and lactate, but the small sample, multiple analyses and possible systemic contributions to fNIRS signals precluded firm conclusions about exercise-mode superiority or mediation",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (explicit inferential caution)"])
        w.writerow(["43090839", "HUMAN 35 COPD patients across GOLD grades 2-4 and 10 controls, acetazolamide cerebrovascular reactivity by near-infrared spectroscopy 2026 (Journal of Clinical Medicine)",
                    "acetazolamide changed blood gases and cerebral oxygen saturation, but cerebrovascular reactivity and reserve capacity did not differ between COPD patients and controls and were independent of spirometric severity",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no group difference) + PARTIAL + CBF bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA381")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA381-kanonik-v306.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA380-matris-v316.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 214: fNIRS 41 -> 44 sources; fNIRS chromophores track calibrated fMRI flow and metabolism, exercise raises prefrontal oxygenation with BDNF and lactate but mediation remains uncertain, and acetazolamide cerebrovascular reactivity is unchanged in COPD — VA381")
    with (C / "VA381-matris-v317.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA381-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 214)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "43090839 no difference in acetazolamide cerebrovascular reactivity or reserve between COPD and controls; 42939307 no firm exercise-mode or mediation conclusion; MEASUREMENT_ABSENT/PARTIAL"])
        w.writerow(["counter_direction", "42869198 HbR-fMRI coupling strengthened at higher flow-metabolism coupling rather than staying constant"])
        w.writerow(["bridges", "42869198 and 43090839 -> CBF; 42869198 -> brain metabolic imaging"])
        w.writerow(["already_in_graph", "42545988, 39277924, 38779512, 42189484, 37982958, 42449279 present; reviews/protocols excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human cortical spectroscopy studies; no hypothalamic fNIRS + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
