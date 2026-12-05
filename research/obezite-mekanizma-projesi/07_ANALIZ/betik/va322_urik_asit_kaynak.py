"""VA322 — 7. KURAL 155. UYGULAMA: mek:ürik_asit (50 kenar, 31 kaynak).
  Denetim SIFIRDAN; 31-kaynak katmaninda yalnizca ürik_asit kaldi
  (ü, U+00FC; son dogrudan hedef VA303'te 28→31 olmustu).

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    40681749 2025 (Sci Rep) — Insan karaciger hücrelerine CRISPR ile
             atasal urikaz eklendi; hücre içi ürat DÜŞTÜ ve fruktoz
             alımindaki TG artisi ÖNLENDI -> EVIDENCE + PARTIAL +
             fruktoz koprusti (mevcut hipotezi destekler, insan hücre).
    42717509 2026 (Adv Sci) — Genetically defined coklu vuruslu fare
             hiperurisemi modeli: cözünür ürik asit NLRP3'ü aktive etti,
             GPX3 baskilandı, VCAM1+ Profib PT hücreleri artti;
             VCAM1 antikoru/selenyum fibrozu azaltti -> ANIMAL + PARTIAL
             + iltihap koprusu.
    42991583 2026 (Int J Hypertens) — Cift yönlü MR: SUA→HTN OR=1.215
             AMA HTN→SUA de OR=1.018 (BMI %27.3 aracilik) -> EVIDENCE
             + PARTIAL (KARŞI-YÖN/ters nedensellik).

  -> farkli kaynak 31 -> 34; 8 kenar. K13 on-kayit: scratch/k13-va322.md.
  NOT: K5 aleyhte arama 42991583 (etki iki yönlü, HTN→SUA ters yön),
       43092846 (süksinat takviyesi XOD/ürik asidi ARTIRDI) ve 40681749
       (ürikaz varligi fruktoz TG artisini engelledi) getirdi; 43016920/
       42336330/41555787/41973151/41525196/42190810/41998215 zaten
       grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+ürik_asit+fruktoz+iştah/leptin beslisi acik;
       insan karaciger hücre kültürü, fare böbrek ve MR kohortlari,
       merkezi hipotalamik ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v258. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40681749", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:40681749", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:40681749", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:42717509", "mek:ürik_asit", "ANIMAL_MECHANISM"),
    ("PMID:42717509", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42717509", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:42991583", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42991583", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA321-kanonik-v246.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA322-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40681749", "HUMAN liver cell CRISPR knock-in of ancestral uricase 2025 (Sci Rep)",
                    "CRISPR insertion of functional ancestral uricase into human hepatocyte monolayers and spheroids lowered intracellular urate and prevented the rise in triglyceride production after cellular fructose uptake",
                    "yes - EVIDENCE + PARTIAL (in-vitro human cells) + fructose bridge"])
        w.writerow(["42717509", "MOUSE genetically defined multi-hit hyperuricaemia model 2026 (Adv Sci)",
                    "soluble uric acid activated the renal NLRP3 inflammasome; snRNA-seq identified a VCAM1-high pro-fibrotic proximal-tubule population conserved in human kidney disease; VCAM1 neutralisation and dietary selenium restored GPX3 and attenuated fibrosis",
                    "yes - ANIMAL_MECHANISM + PARTIAL + inflammation bridge"])
        w.writerow(["42991583", "HUMAN bidirectional two-sample Mendelian randomisation, European GWAS 2026 (Int J Hypertens)",
                    "genetically predicted higher serum uric acid raised hypertension risk (OR 1.215) but hypertension also raised serum uric acid (OR 1.018) with BMI mediating 27.3 percent of the reverse effect",
                    "yes - EVIDENCE + PARTIAL (counter-direction/reverse causation)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA322")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA322-kanonik-v247.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA321-matris-v257.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 155: uric acid 31 -> 34 sources; CRISPR-restored ancestral uricase prevents fructose-driven triglyceride gain in human liver cells, soluble urate drives NLRP3/GPX3-VCAM1 fibrotic tubule fate in mice, and Mendelian randomisation shows a bidirectional urate-hypertension effect with BMI mediation — VA322")
    with (C / "VA322-matris-v258.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA322-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 155)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42991583 bidirectional MR: hypertension also raises serum uric acid (OR 1.018) with BMI mediating 27.3 percent; 43092846 succinate supplementation raised XOD activity and urate production"])
        w.writerow(["bridges", "40681749 -> fructose; 42717509 -> inflammation"])
        w.writerow(["already_in_graph", "43016920, 42336330, 41555787, 41973151, 41525196, 42190810, 41998215 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human hepatocyte cells and bidirectional MR cohorts plus mouse kidney; no hypothalamic uric-acid + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ürik_asit sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
