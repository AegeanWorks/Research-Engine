"""VA383 — 7. KURAL 216. UYGULAMA: mek:CVO (74 kenar, 42 kaynak).
  Denetim SIFIRDAN; 42-kaynak katmaninda CVO (alfabetik ilk; son
  hedef VA353'te 39→42 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42260119 2026 (Nat Metab) — DVC atlas, area postrema Calcr/Ramp3
             nöronlarının aktivasYONU uzun süreli yeme/kilo ETKİLEMEDİ;
             DVC Prlh knockdown sadece kagrilintid etkisini bozdu ->
             MEASUREMENT_ABSENT + PARTIAL + iştah.
    41679433 2026 (Mol Metab) — GIPR agonism PYY halsizliğini azalttı,
             antagonism hipofajiyi artırdı; AP c-Fos azaldi ->
             ANIMAL + PARTIAL (KARŞI-YÖN) + iştah.
    40681104 2025 (Mol Metab) — Tirzepatide girişi CVO'larla sınırlı,
             DVC GLP1R/GIPR ve Nts CeA gerekli -> ANIMAL + PARTIAL
             + iştah.

  -> farkli kaynak 42 -> 45; 13 kenar. K13 on-kayit: scratch/k13-va383.md.
  NOT: K5 aleyhte arama 42260119 (AP nöron aktivasyonu etkisiz),
       41679433 (GIPR iki yönlü etki), 40681104 (CVO erişim sınırı)
       ve 40107268/40222363'i (SFO susuzluk/basınç) getirdi;
       41638399/42568179/42472974/42498824/41443331/41920739 zaten
       grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+CVO+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan/makak DVC-AP; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v319. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42260119", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:42260119", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:42260119", "mek:CVO", "MEASUREMENT_ABSENT"),
    ("PMID:42260119", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:42260119", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41679433", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:41679433", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:41679433", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:41679433", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:40681104", "mek:CVO", "EVIDENCE_LINK"),
    ("PMID:40681104", "mek:CVO", "ANIMAL_MECHANISM"),
    ("PMID:40681104", "mek:CVO", "PARTIAL_MEASUREMENT"),
    ("PMID:40681104", "mek:istah_davranis", "EVIDENCE_LINK"),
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
    with ((C / "VA382-kanonik-v307.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CVO")

    with (C / "VA383-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42260119", "RAT/MOUSE/MACAQUE cross-species dorsal-vagal-complex atlas with cagrilintide 2026 (Nature Metabolism)",
                    "a 530,000-cell atlas mapped 80 neuronal populations; acute cagrilintide altered gene expression in area-postrema Calcr/Ramp3 neurons, but chemogenetic activation of these neurons failed to change long-term food intake or body weight, whereas knockdown of DVC prolactin-releasing hormone abrogated cagrilintide but not semaglutide effects",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (AP activation ineffective) + PARTIAL (Prlh-specific mediation) + appetite bridge"])
        w.writerow(["41679433", "RAT GIPR agonist or antagonist combined with peptide YY 2026 (Molecular Metabolism)",
                    "systemic GIPR agonism attenuated PYY-induced malaise while preserving anorexia and weight loss, whereas GIPR antagonism enhanced PYY hypophagia and weight loss without worsening tolerability; GIPR inhibition reduced PYY-induced c-Fos in the area postrema where NPY2R and GIPR colocalise",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: both agonism and antagonism beneficial on different endpoints) + appetite bridge"])
        w.writerow(["40681104", "MOUSE neuroanatomical study of tirzepatide and GLP1R/GIPR agonism 2025 (Molecular Metabolism)",
                    "fluorescent tirzepatide penetration was limited mainly to circumventricular organs; GLP1R and GIPR in the dorsal vagal complex were required for systemic agonist action, GIPRA directly activated area-postrema GABA neurons, and central-amygdala neurotensin neurons were required for the full synergistic body-weight effect",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (access-limited mechanism) + appetite bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA383")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CVO")
    genuinely_new = after - before

    with (C / "VA383-kanonik-v308.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA382-matris-v318.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 216: circumventricular organs 42 -> 45 sources; area-postrema Calcr neurons change transcription without driving intake, GIPR manipulation on both sides of PYY changes hypophagia and malaise via area-postrema c-Fos, and tirzepatide access is limited mainly to circumventricular organs — VA383")
    with (C / "VA383-matris-v319.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA383-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 216)"])
        w.writerow(["target", "mek:CVO"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41679433 both GIPR agonism and antagonism improved different PYY endpoints; 42260119 Prlh knockdown blocked cagrilintide but not semaglutide"])
        w.writerow(["null_result", "42260119 chemogenetic activation of area-postrema Calcr/Ramp3 neurons did not change long-term food intake or body weight; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "all three -> appetite via CVO/DVC feeding and satiety circuits"])
        w.writerow(["already_in_graph", "41638399, 42568179, 42472974, 42498824, 41443331, 41920739 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat/mouse/macaque CVO-DVC models; no hypothalamic CVO + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CVO sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
