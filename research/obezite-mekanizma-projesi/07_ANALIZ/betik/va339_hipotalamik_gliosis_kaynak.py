"""VA339 — 7. KURAL 172. UYGULAMA: mek:hipotalamik_gliosis (63 kenar, 34 kaynak).
  Denetim SIFIRDAN; 34-kaynak katmaninda hipotalamik_gliosis (alfabetik ilk;
  son hedef VA321'de 31→34 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40304241 2025 (Obesity) — CNS-geçen NLRP3 inhibitörü NT-0796,
             semaglutid ile birlikte KİLO KAYBINI artirdi ve geri
             almayi engelledi; hipotalamik GFAP/astrogliosis'ı
             normale döndürdü -> ANIMAL + PARTIAL (KARŞI-YÖN) + iltihap/
             astrosit koprusti.
    41518541 2026 (Inflammation) — DIO farelerde kronik stres + Gln:
             CINSIYETE ÖZGÜ; erkekte GFAP/Mc4r/Bdnf, dişide Iba1/Il6
             ve mikrogliozis -> ANIMAL + PARTIAL + astrosit/mikroglia.
    42767547 2026 (Neuroscience) — 7 gün tuz yüklemesi PVN ve OVLT/
             MPO'da astrogliosis yaratti AMA SFO'da YOK; PVN muscimol
             MAP/SSNA'yı SL'de daha çok düşürdü -> MEASUREMENT_ABSENT +
             KARŞI-YÖN + iltihap/astrosit.

  -> farkli kaynak 34 -> 37; 15 kenar. K13 on-kayit: scratch/k13-va339.md.
  NOT: K5 aleyhte arama 40304241 (NLRP3 inhibisyonu kilo kaybini
       artirdi), 41518541 (cinsiyete göre zit glial yanit), 42767547
       (SFO'da gliosis YOK) ve 40741982'yi (TRF gliosis) getirdi;
       42997298/42985128/42722379/41748769/41065953/40240914/
       42794469/43026953 zaten grafikte, derlemeler elendi.
  NOT: insan+hipotalamus+hipotalamik_gliosis+fruktoz+iştah/leptin
       beslisi acik; fare/sican hipotalamus kompartmanlari; fruktoz
       veya leptin aynı protokolde yok (K12e korundu).
  Dedup uygulanir. Matris v275. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40304241", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:40304241", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:40304241", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:40304241", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:40304241", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41518541", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:41518541", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:41518541", "mek:hipotalamik_gliosis", "PARTIAL_MEASUREMENT"),
    ("PMID:41518541", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:41518541", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:42767547", "mek:hipotalamik_gliosis", "ANIMAL_MECHANISM"),
    ("PMID:42767547", "mek:hipotalamik_gliosis", "EVIDENCE_LINK"),
    ("PMID:42767547", "mek:hipotalamik_gliosis", "MEASUREMENT_ABSENT"),
    ("PMID:42767547", "mek:astrosit", "EVIDENCE_LINK"),
    ("PMID:42767547", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA338-kanonik-v263.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipotalamik_gliosis")

    with (C / "VA339-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40304241", "MOUSE diet-induced obesity, NLRP3 inhibitor plus semaglutide 2025 (Obesity)",
                    "the CNS-penetrant NLRP3 inhibitor NT-0796 added to low-dose semaglutide produced greater weight loss than either alone, sharply limited weight regain after semaglutide cessation, and normalised peripheral inflammation and hypothalamic GFAP/astrogliosis more than semaglutide or calorie restriction",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction: anti-inflammatory aids weight loss) + inflammation/astrocyte bridges"])
        w.writerow(["41518541", "MOUSE diet-induced obesity, chronic restraint stress and glutamine 2026 (Inflammation)",
                    "hypothalamic responses were sex-dependent: stress vulnerability differed by sex, with glutamine raising Mc4r/Bdnf and GFAP in males while stressed females showed increased Iba1, Il6 and microgliosis",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction, sex-specific glia) + astrocyte/microglia bridges"])
        w.writerow(["42767547", "RAT 7-day salt loading with PVN muscimol injections 2026 (Neuroscience)",
                    "salt loading raised blood pressure and induced GFAP-positive astrogliosis in the paraventricular nucleus and OVLT/medial preoptic area but not in the subfornical organ; PVN muscimol lowered mean arterial pressure and splanchnic sympathetic nerve activity more in salt-loaded rats",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (no SFO astrogliosis) + counter-direction + inflammation/astrocyte bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA339")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipotalamik_gliosis")
    genuinely_new = after - before

    with (C / "VA339-kanonik-v264.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA338-matris-v274.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 172: hypothalamic gliosis 34 -> 37 sources; NLRP3 inhibition augments and sustains GLP-1R agonist weight loss while normalising hypothalamic GFAP, stress and glutamine drive sex-specific astroglial versus microglial responses, and salt loading produces PVN/OVLT astrogliosis but sparing the subfornical organ — VA339")
    with (C / "VA339-matris-v275.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA339-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 172)"])
        w.writerow(["target", "mek:hipotalamik_gliosis"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42767547 salt loading induced astrogliosis in PVN and OVLT/MPO but not in the subfornical organ; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "40304241 NLRP3 inhibition augmented weight loss and normalised gliosis; 41518541 male versus female glial responses diverged; 42767547 PVN inhibition lowered pressure more under salt load"])
        w.writerow(["bridges", "40304241 and 42767547 -> inflammation/astrocyte; 41518541 -> astrocyte/microglia"])
        w.writerow(["already_in_graph", "42997298, 42985128, 42722379, 41748769, 41065953, 40240914, 42794469, 43026953 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse/rat hypothalamic gliosis models; no human hypothalamic gliosis + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipotalamik_gliosis sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
