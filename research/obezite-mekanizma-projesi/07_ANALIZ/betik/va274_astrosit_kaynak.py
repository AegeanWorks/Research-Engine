"""VA274 — 7. KURAL 107. UYGULAMA: mek:astrosit (29 kenar, 23 kaynak).
  Denetim SIFIRDAN; 23 kaynakli mek grubunda astrosit (son hedef VA250).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    39780483 2025 (Glia) — ARH astrosit kaybi vucut agirligini ARTIRDI,
             adipose sempatik NE azaldi; sempatik stimulasyon geri cevirdi
             -> ANIMAL + PARTIAL (koruyucu yon).
    40541637 2025 (Physiol Behav) — GFAP vs S100B: GFAP chow farelerde
             az, HFD ile SADECE erkeklerde artti; S100B daha guvenilir
             -> EVIDENCE + MEASUREMENT_ABSENT + PARTIAL (marker siniri).
    39251668 2024 (Sci Rep) — Nöronal EV'ler hipokampal astrositlerde
             Fbp2'yi azaltti, glukoz alimi/laktat salimi degisti
             -> EVIDENCE + PARTIAL + hipokampus koprusu.

  -> farkli kaynak 23 -> 26; 8 kenar. K13 on-kayit: scratch/k13-va274.md.
  NOT: K5 aleyhte arama 39780483 (koruyucu astrosit) ve 40541637'yi getirdi;
       41082168/38199310/42589311 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+astrosit+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v210. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:39780483", "mek:astrosit", "ANIMAL_MECHANISM"),
    ("PMID:39780483", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:40541637", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:40541637", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:40541637", "mek:astrosit", "MEASUREMENT_ABSENT"),
    ("PMID:39251668", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:39251668", "mek:astrosit", "PARTIAL_MEASUREMENT"),
    ("PMID:39251668", "mek:hipokampus", "EVIDENCE_LINK"),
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
    with ((C / "VA273-kanonik-v198.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:astrosit")

    with (C / "VA274-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["39780483", "MOUSE arcuate-nucleus astrocyte ablation 2025 (Glia)",
                    "region-selective astrocyte loss augmented body weight on chow and high-fat diet, reduced adipose-tissue norepinephrine, and chemogenetic sympathetic stimulation reversed the weight gain",
                    "yes - ANIMAL + PARTIAL (protective direction)"])
        w.writerow(["40541637", "MOUSE chow/HFD male and female 2025 (Physiol Behav)",
                    "GFAP labelling was sparse in chow-fed brains and HFD increased it only in males; S100B labelled more cells in every region and was unchanged by diet or sex, making it the more reliable marker",
                    "yes - EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (GFAP marker limit)"])
        w.writerow(["39251668", "RAT hippocampal astrocytes 2024 (Sci Rep)",
                    "neuronal extracellular-vesicle cargo reduced Fbp2 mRNA, promoted Fbp2 degradation and shifted oligomeric state, accompanied by increased glucose uptake and lactate release in astrocytes",
                    "yes - EVIDENCE + PARTIAL + hippocampus bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA274")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:astrosit")
    genuinely_new = after - before

    with (C / "VA274-kanonik-v199.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA273-matris-v209.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 107: astrocyte 23 -> 26 sources; ARC astrocyte loss promotes obesity via reduced sympathetic outflow, GFAP labeling is sex-dependent and less reliable than S100B, and neuronal EVs reshape hippocampal astrocyte Fbp2 metabolism — VA274")
    with (C / "VA274-matris-v210.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA274-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 107)"])
        w.writerow(["target", "mek:astrosit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["protective_direction", "39780483 astrocyte loss increases body weight; astrocytes restrain energy surfeit"])
        w.writerow(["method_limit", "40541637 GFAP sparse in chow-fed brain and male-only HFD response; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "39251668 -> hippocampus (same astrocyte preparation measured)"])
        w.writerow(["already_in_graph", "41082168, 38199310, 42589311 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic astrocyte + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"astrocyte sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
