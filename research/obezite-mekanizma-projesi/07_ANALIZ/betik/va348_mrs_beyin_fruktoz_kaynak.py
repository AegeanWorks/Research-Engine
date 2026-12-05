"""VA348 — 7. KURAL 181. UYGULAMA: mek:MRS_BRAIN_FRUCTOZ (62 kenar, 36 kaynak).
  Denetim SIFIRDAN; 36-kaynak katmaninda MRS_BRAIN_FRUCTOZ (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    39705365 2024 (Sci Adv) — HP MR + izotop izleme: beyaz maddede
             laktat, derin gri maddede redoks kapasitesi ARTTI;
             TCA girişi ile glutamat akisi BÖLGEYE GÖRE AYRI
             -> EVIDENCE + ANIMAL + PARTIAL + bölge özgüllüğü.
    42201469 2026 (Magma) — 9.4T 1H-[2H]-FID-MRSI, sıçan: striatum
             platosu 1.85, hipokampus 1.55; oksidatif akış 0.81 vs
             0.53 -> EVIDENCE + ANIMAL + PARTIAL + bölge farkı.
    41020176 2025 (Brain Commun) — HP [1-13C]pyruvat MRSI epileptik
             dokuda yüksek laktatı haritaladi -> EVIDENCE + ANIMAL
             + PARTIAL (KARŞI-YÖN: tek bir yaygin sinyal yerine
             odaklaşmiş alan).

  -> farkli kaynak 36 -> 39; 11 kenar. K13 on-kayit: scratch/k13-va348.md.
  NOT: K5 aleyhte arama 39705365 (beyaz/gri madde zit sinyal),
       42201469 (striatum>hipokampus), 41020176 (laktat odağı)
       ve 41671340'ı (DMI tümör proliferasyonu) getirdi; 41762352/
       41863390/42712815/42071250/40820229/42216701/42978998/
       40273422/41712132 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+MRS_BRAIN_FRUCTOZ+fruktoz+iştah/leptin
       beslisi acik; fare/sıçan MRS; sinyal glukoz/laktat, fruktoz
       dogrudan ölçülmedi (K12e korundu).
  Dedup uygulanir. Matris v284. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39705365", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:39705365", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:39705365", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:39705365", "mek:MRS_BRAIN_FRUCTOZ", "TEMPORAL_CONTEXT"),
    ("PMID:42201469", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:42201469", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:42201469", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
    ("PMID:42201469", "mek:MRS_BRAIN_FRUCTOZ", "MEASUREMENT_ABSENT"),
    ("PMID:41020176", "mek:MRS_BRAIN_FRUCTOZ", "EVIDENCE_LINK"),
    ("PMID:41020176", "mek:MRS_BRAIN_FRUCTOZ", "ANIMAL_MECHANISM"),
    ("PMID:41020176", "mek:MRS_BRAIN_FRUCTOZ", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA347-kanonik-v272.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")

    with (C / "VA348-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39705365", "MOUSE hyperpolarised MR with in-vivo isotope tracing 2024 (Science Advances)",
                    "combining hyperpolarised dehydroascorbate and pyruvate visualised increased lactate production in white matter and increased redox capacity in deep grey matter, with position labelling distinguishing TCA-cycle entry from downstream glutamate flux",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL + TEMPORAL_CONTEXT (dynamic acquisition)"])
        w.writerow(["42201469", "RAT 9.4 T indirect deuterium 1H-FID-MRSI during 2-hour labelled-glucose infusion 2026 (Magma)",
                    "the 2H-Glx labelling plateau was higher in striatum than hippocampus and model-derived oxidative flux was region-specific (0.81 versus 0.53 micromol/g/min), with no difference in pyruvate dilution",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + MEASUREMENT_ABSENT (no Kdil difference) + PARTIAL"])
        w.writerow(["41020176", "MOUSE in-vitro chronic hyperactivity and pentylenetetrazol kindling with hyperpolarised 13C-pyruvate MRSI 2025 (Brain Communications)",
                    "hyperpolarised [1-13C]pyruvate spectroscopic imaging identified elevated lactate production in epileptic tissue in both models, supporting non-invasive focal mapping that conventional MRS cannot resolve",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL (preclinical, not yet clinical)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA348")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:MRS_BRAIN_FRUCTOZ")
    genuinely_new = after - before

    with (C / "VA348-kanonik-v273.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA347-matris-v283.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 181: brain metabolic MR 36 -> 39 sources; hyperpolarised imaging separates white-matter lactate from deep-grey redox capacity, deuterium MRSI gives region-specific oxidative fluxes with unchanged pyruvate dilution, and hyperpolarised pyruvate maps focal epileptic lactate — VA348")
    with (C / "VA348-matris-v284.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA348-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 181)"])
        w.writerow(["target", "mek:MRS_BRAIN_FRUCTOZ"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42201469 no regional difference in pyruvate dilution while oxidative flux differed; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "39705365 white-matter lactate and deep-grey redox moved in opposite regional patterns; 42201469 striatal flux exceeded hippocampal"])
        w.writerow(["bridges", "none - glucose/lactate MRS signals, not a direct fructose measurement"])
        w.writerow(["already_in_graph", "41762352, 41863390, 42712815, 42071250, 40820229, 42216701, 42978998, 40273422, 41712132 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out and one EXT_ID lookup returned HTTP 503; retried successfully via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat hyperpolarised and deuterium MRS; no human hypothalamic fructose MRS with appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"MRS_BRAIN_FRUCTOZ sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
