"""VA351 — 7. KURAL 184. UYGULAMA: mek:bagirsak_beyin_ekseni (54 kenar, 36 kaynak).
  Denetim SIFIRDAN; 36-kaynak katmaninda bagirsak_beyin_ekseni (alfabetik ilk;
  son hedef VA333'te 33→36 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    41844830 2026 (Commun Biol) — Butirat/FFAR2 insan L hücresi ve
             fare organoid: PYY-yanli profil, Gαi (dynamin internalizasyonu
             GEREKLI DEGIL), Notch/NeuroD1/Pax6; AZ-1729 artirdi
             -> EVIDENCE + ANIMAL + PARTIAL + iştah koprusu.
    42836611 2026 (Microbiol Spectr) — E. coli 3-metilindol TEK BAŞINA
             iltihap YAPMADI AMA LPS ile sinerjiyle mikroglial NLRP3'ü
             artirdi -> MEASUREMENT_ABSENT + KARŞI-YÖN + iltihap/mikroglia.
    43034459 2026 (Food Sci Nutr) — ORPH CUMS depresyonunu düzeltti;
             mikrobiyom tüketimi veya TPH/SphK blokaji etkiyi
             ZAYIFLATTI -> ANIMAL + PARTIAL + iltihap koprusu.

  -> farkli kaynak 36 -> 39; 14 kenar. K13 on-kayit: scratch/k13-va351.md.
  NOT: K5 aleyhte arama 42836611 (3MI tek başina etkisiz), 43034459
       (mikrobiyom tüketimi etkiyi azaltti), 41844830 (internalizasyon
       gerekli değil) ve 40548916'yı (tcVNS OUD) getirdi; 42942979/
       42883860/40837338/42195997/42662784 zaten grafikte, derlemeler
       birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+bagirsak_beyin_ekseni+fruktoz+iştah/leptin
       beslisi acik; L hücresi/fare modelleri, fruktoz aynı protokolde
       yok (K12e korundu).
  Dedup uygulanir. Matris v287. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41844830", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:41844830", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:41844830", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:41844830", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42836611", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:42836611", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42836611", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42836611", "mek:bagirsak_beyin_ekseni", "MEASUREMENT_ABSENT"),
    ("PMID:42836611", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42836611", "mek:mikroglia", "EVIDENCE_LINK"),
    ("PMID:43034459", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:43034459", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:43034459", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:43034459", "mek:inflamasyon", "EVIDENCE_LINK"),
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
    with ((C / "VA350-kanonik-v275.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:bagirsak_beyin_ekseni")

    with (C / "VA351-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41844830", "HUMAN L-cell model and mouse enteroendocrine organoids 2026 (Communications Biology)",
                    "butyrate acting through FFAR2 produced a PYY-biased secretory profile via a Galpha-i axis without dynamin-dependent receptor internalisation, modulated Notch/Hes1 signalling and raised NeuroD1 and Pax6, with the biased agonist AZ-1729 amplifying Pyy/Pax6",
                    "yes - EVIDENCE + ANIMAL_MECHANISM + PARTIAL + appetite bridge"])
        w.writerow(["42836611", "MOUSE sepsis-associated encephalopathy with faecal transplantation and 16S sequencing 2026 (Microbiology Spectrum)",
                    "sepsis expanded gut Enterobacteriaceae/E. coli and its metabolite 3-methylindole; 3-methylindole alone did not induce neuroinflammation but synergised with lipopolysaccharide to reduce NLRP3 ubiquitination and activate microglial inflammasomes",
                    "yes - ANIMAL_MECHANISM + MEASUREMENT_ABSENT (3MI alone inert) + PARTIAL + inflammation/microglia bridges"])
        w.writerow(["43034459", "MOUSE chronic unpredictable mild stress with ORPH and microbiota depletion 2026 (Food Science & Nutrition)",
                    "ORPH improved depressive-like behaviour and lowered inflammatory cytokines, ACTH/CRH/CORT while raising serotonin/norepinephrine; the effect was weakened by microbiota depletion and by tryptophan-hydroxylase or sphingosine-kinase inhibition",
                    "yes - ANIMAL_MECHANISM + PARTIAL (counter-direction via depletion) + inflammation bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA351")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    genuinely_new = after - before

    with (C / "VA351-kanonik-v276.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA350-matris-v286.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 184: gut-brain axis 36 -> 39 sources; butyrate-FFAR2 signalling biases enteroendocrine L-cells toward PYY, gut-derived 3-methylindole needs lipopolysaccharide to amplify microglial NLRP3, and a microbial-metabolite intervention loses efficacy after microbiota depletion — VA351")
    with (C / "VA351-matris-v287.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA351-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 184)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42836611 3-methylindole alone did not induce neuroinflammation; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "43034459 microbiota depletion and TPH/SphK blockade weakened the behavioural benefit; 41844830 signalling did not require dynamin-dependent internalisation"])
        w.writerow(["bridges", "41844830 -> appetite; 42836611 and 43034459 -> inflammation/microglia"])
        w.writerow(["already_in_graph", "42942979, 42883860, 40837338, 42195997, 42662784 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human L-cell model and mouse gut-brain models; no hypothalamic GBA + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"bagirsak_beyin_ekseni sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
