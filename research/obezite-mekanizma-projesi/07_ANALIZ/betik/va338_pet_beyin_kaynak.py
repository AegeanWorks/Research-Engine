"""VA338 — 7. KURAL 171. UYGULAMA: mek:PET_beyin_metabolizma (52 kenar, 34 kaynak).
  Denetim SIFIRDAN; 34-kaynak katmaninda PET_beyin_metabolizma (alfabetik ilk).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42945313 2026 (PLoS One) — a2 nAChR KO/HS fare [18F]FDG PET:
             beyin alimi siralama HS-erkek > CN-erkek > KO-erkek >
             disiler; nikotin TÜM farelerde alimi AZALTTI; KO'da IBAT
             yüksek -> ANIMAL + PARTIAL + KARŞI-YÖN.
    42981159 2026 (Aging) — ADcontinuum FDG-PET + QAlb: A+T-N+ alt
             grupta posterior hipometabolizma QAlb ile NEGATIF, tau
             yerine BBB disfonksiyonuyla iliskili -> EVIDENCE +
             PARTIAL + BBB koprusu (KARŞI-YÖN).
    42395251 2026 (Cureus) — Tirzepatid ile hizli kilo kaybi sonrasi
             Korsakoff: ilk MRI NORMAL, FDG PET mamiller cisim/hiper
             hipometabolizma, timamin karsiligina karsi BILIŞ KALDI
             -> EVIDENCE + MEASUREMENT_ABSENT + TEMPORAL + KARŞI-YÖN.

  -> farkli kaynak 34 -> 37; 10 kenar. K13 on-kayit: scratch/k13-va338.md.
  NOT: K5 aleyhte arama 42945313 (nikotin beyin FDG'yi azaltti),
       42981159 (hipometabolizma tau degil BBB ile iliskili), 42395251
       (hizli kilo kaybi nörolojik hasar) ve 42757935'i (LVAD'da
       hipometabolizma) getirdi; 43041367/42978998/41908279/
       43019186/42762879 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+PET_beyin_metabolizma+fruktoz+iştah/leptin
       beslisi acik; fare FDG, insan AD kohortu ve tek vaka; fruktoz
       veya leptin aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v274. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42945313", "mek:PET_beyin_metabolizma", "ANIMAL_MECHANISM"),
    ("PMID:42945313", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42945313", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42981159", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42981159", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42981159", "mek:BBB", "EVIDENCE_LINK"),
    ("PMID:42395251", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:42395251", "mek:PET_beyin_metabolizma", "PARTIAL_MEASUREMENT"),
    ("PMID:42395251", "mek:PET_beyin_metabolizma", "MEASUREMENT_ABSENT"),
    ("PMID:42395251", "mek:PET_beyin_metabolizma", "TEMPORAL_CONTEXT"),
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
    with ((C / "VA337-kanonik-v262.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:PET_beyin_metabolizma")

    with (C / "VA338-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42945313", "MOUSE alpha2 nAChR knockout/hypersensitive, FDG PET/CT 2026 (PLoS One)",
                    "brain FDG uptake ranked hypersensitive males above controls above knockout males with females lower throughout; nicotine challenge reduced brain FDG in all groups, and knockout mice showed higher baseline brown-adipose uptake with a reversed nicotine response",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: nicotine lowers uptake, sex-dependent)"])
        w.writerow(["42981159", "HUMAN Alzheimer continuum, FDG-PET and CSF/serum albumin quotient 2026 (Aging)",
                    "both amyloid/tau subgroups showed temporoparietal default-mode hypometabolism, but in the amyloid-positive/tau-negative subgroup posterior hypometabolism was negatively associated with the BBB albumin quotient and positively with Abeta42, implicating barrier dysfunction rather than tau",
                    "yes - EVIDENCE + PARTIAL (counter-direction, not tau-driven) + BBB bridge"])
        w.writerow(["42395251", "HUMAN single case, tirzepatide-associated rapid weight loss and Korsakoff syndrome 2026 (Cureus)",
                    "initial MRI was unremarkable while FDG-PET showed mammillary-body hypometabolism progressing to thalamus and brainstem; cognitive deficits persisted despite intravenous thiamine after rapid weight loss and reduced intake",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (normal structural MRI) + TEMPORAL_CONTEXT (longitudinal) + counter-direction"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA338")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:PET_beyin_metabolizma")
    genuinely_new = after - before

    with (C / "VA338-kanonik-v263.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA337-matris-v273.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 171: PET brain metabolism 34 -> 37 sources; alpha2-nicotinic-receptor genotype and nicotine shift FDG uptake sex-dependently, amyloid-positive/tau-negative hypometabolism tracks BBB permeability, and rapid tirzepatide weight loss precedes mammillary-body hypometabolism with persistent cognitive deficits — VA338")
    with (C / "VA338-matris-v274.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA338-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 171)"])
        w.writerow(["target", "mek:PET_beyin_metabolizma"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42395251 initial structural MRI was unremarkable despite FDG-PET hypometabolism; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42945313 nicotine lowered brain FDG in all genotypes; 42981159 hypometabolism tracked BBB dysfunction rather than tau; 42395251 rapid weight loss preceded persistent cognitive deficits"])
        w.writerow(["bridges", "42981159 -> BBB; longitudinal case encoded as TEMPORAL_CONTEXT"])
        w.writerow(["already_in_graph", "43041367, 42978998, 41908279, 43019186, 42762879 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse FDG and human PET cohorts/case; no hypothalamic PET + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"PET_beyin_metabolizma sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
