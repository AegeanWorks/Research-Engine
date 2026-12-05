"""VA320 — 7. KURAL 153. UYGULAMA: mek:fMRI_food_cue (47 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda fMRI_food_cue (son hedef VA301'de 28→31).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42949946 2026 (PLoS One) — Dinamik vs statik yemek ipucu pilot fMRI
             (n=17): format ODUL/IŞTAH bölgelerinde ANLAMLI DEGISIM
             YARATMADI; yalnizca oksipital fusiform aktivasyonu ->
             EVIDENCE + MEASUREMENT_ABSENT + PARTIAL (kucuk orneklem).
    42657320 2026 (Front Psychiatry) — GHADD: eski sigara icicileri OB
             grubuna gore yuksek kalorili yemek ipucuna DAHA GÜÇLÜ
             BOLD yaniti verdi (ceki temelde esit) -> EVIDENCE + PARTIAL
             (KARŞI-YÖN grup farki) + istah davranis koprusu (VAS/ad libitum).
    42431322 2026 (J Affect Disord) — MDD iştah fenotipleri: HypoMDD
             yemek ipucuna YÜKSEK, parasal ipucuna DÜŞÜK baglanti;
             HyperMDD tersi -> EVIDENCE + TEMPORAL_CONTEXT (beklenme/sonuç
             asamalari) + PARTIAL + istah davranis koprusu.

  -> farkli kaynak 31 -> 34; 10 kenar. K13 on-kayit: scratch/k13-va320.md.
  NOT: K5 aleyhte arama 42949946 (format etkisi yok), 42657320 (es-sigara
       icicilerinde yemek yaniti obeziteden yüksek) ve 42431322'yi
       (zit devre profilleri) getirdi; 43051149/43030110/42762879/
       42912392/42477311/42723978/42258747/42776350 zaten grafikte,
       derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+fMRI_food_cue+fruktoz+iştah/leptin beslisi acik;
       fMRI odul/striatum/OFC bolgeleri, hipotalamus veya fruktoz veya
       leptin ayni protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v256. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42949946", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42949946", "mek:fMRI_food_cue", "MEASUREMENT_ABSENT"),
    ("PMID:42949946", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42657320", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42657320", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42657320", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42431322", "mek:fMRI_food_cue", "EVIDENCE_LINK"),
    ("PMID:42431322", "mek:fMRI_food_cue", "TEMPORAL_CONTEXT"),
    ("PMID:42431322", "mek:fMRI_food_cue", "PARTIAL_MEASUREMENT"),
    ("PMID:42431322", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA319-kanonik-v244.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fMRI_food_cue")

    with (C / "VA320-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42949946", "HUMAN 17 healthy adults (8 healthy weight, 9 overweight), dynamic vs static food-cue fMRI 2026 (PLoS One)",
                    "stimulus format (video vs image) did not significantly modulate food-versus-object activation in a priori reward/appetite regions for high- or low-calorie foods; only the right occipital fusiform gyrus showed a dynamic-high-calorie effect, with small exploratory striatal/SN-VTA differences by weight status",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no significant reward-region modulation) + PARTIAL (pilot n=17)"])
        w.writerow(["42657320", "HUMAN GHADD study, ex-smokers vs abstinent AUD vs dietting obesity, fMRI cue reactivity 2026 (Front Psychiatry)",
                    "ex-smokers showed greater BOLD responses to high-energy food pictures in reward regions than the obesity and abstinent-alcohol groups despite equal appeal ratings; no group difference in alcohol-cue reactivity; the alcohol group rated sweet taste more pleasant and ate more sweet calories",
                    "yes - EVIDENCE + PARTIAL (counter-direction group difference) + appetite-behaviour bridge (VAS, ad libitum meal)"])
        w.writerow(["42431322", "HUMAN 14 HyperMDD, 20 HypoMDD, 36 controls, food vs monetary incentive-delay fMRI 2026 (J Affect Disord)",
                    "HypoMDD showed heightened fronto-striatal/salience connectivity to food cues and negative connectivity to monetary cues during anticipation, while HyperMDD showed the opposite pattern; outcome-phase connectivity also dissociated by appetitive phenotype",
                    "yes - EVIDENCE + TEMPORAL_CONTEXT (anticipation vs outcome phases) + PARTIAL + appetite-phenotype bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA320")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fMRI_food_cue")
    genuinely_new = after - before

    with (C / "VA320-kanonik-v245.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA319-matris-v255.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 153: fMRI food-cue 31 -> 34 sources; stimulus format did not significantly change reward-region activation in a pilot study, ex-smokers showed stronger food-cue responses than dietting obesity, and appetitive MDD phenotypes showed opposing food-versus-money connectivity — VA320")
    with (C / "VA320-matris-v256.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA320-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 153)"])
        w.writerow(["target", "mek:fMRI_food_cue"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42949946 video vs image food cues did not significantly modulate reward/appetite-region activation; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42657320 ex-smokers showed greater food-cue BOLD than the obesity group; 42431322 HypoMDD and HyperMDD showed opposing food-vs-money connectivity"])
        w.writerow(["bridges", "42657320 and 42431322 -> appetite behaviour; anticipation/outcome phases encoded as TEMPORAL_CONTEXT"])
        w.writerow(["already_in_graph", "43051149, 43030110, 42762879, 42912392, 42477311, 42723978, 42258747, 42776350 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "all three human fMRI; reward/striatal/OFC regions only, no hypothalamic + fructose + leptin measurement in one protocol"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fMRI_food_cue sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
