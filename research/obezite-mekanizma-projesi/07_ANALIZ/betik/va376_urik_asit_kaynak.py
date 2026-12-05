"""VA376 — 7. KURAL 209. UYGULAMA: mek:ürik_asit (71 kenar, 40 kaynak).
  Denetim SIFIRDAN; 40-kaynak katmaninda yalnizca ürik_asit kaldi
  (son hedef VA358'de 37→40 olmustu). 40-kaynak katmani bu turle
  tamamlanir.

  EPMC core REST (fetch zaman asimi nedeniyle curl.exe --max-time ile
  ayni REST uç noktalarindan core abstract'ler alindi):
    42639183 2026 (Food Sci Nutr) — 5773 İranlı, Planetary Health Diet
             yüksek uyum: hiperurisemi riskinde %25 azalma, HOMA-IR
             aracılık %91 (geniş CI), DOĞRUDAN ETKİ ANLAMSIZ ->
             EVIDENCE + MEASUREMENT_ABSENT + PARTIAL.
    42960139 2026 (Front Nutr) — 16.572 kişi, UHR ve karotis
             ateroskleroz: HR 1.06, erkeklerde anlamlı KADINLARDA
             DEĞİL, ayrım iyileşmesi yok (ΔC=0.0003) ->
             MEASUREMENT_ABSENT + PARTIAL.
    43040401 2026 (Genomics Inform) — 8884 Koreli, SLC2A9/ABCG2
             varyantları hiperurisemiyle ilişkili AMA BMI/obezite
             ETKİLEŞİMİ YOK -> MEASUREMENT_ABSENT + PARTIAL.

  -> farkli kaynak 40 -> 43; 9 kenar. K13 on-kayit: scratch/k13-va376.md.
  NOT: K5 aleyhte arama 42639183 (doğrudan etki anlamsız), 42960139
       (kadın null'u, ayrım iyileşmesi yok), 43040401 (BMI etkileşimi
       yok) ve K5 inverse/U-şekilli sonuçları getirdi; 42574488/
       43058476/42736555/42499222/42513352/42991583/43083157/
       42302737 zaten grafikte, derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+ürik_asit+fruktoz+iştah/leptin beslisi
       acik; insan kohortlari; merkezi ölçüm yok (K12e korundu).
  Dedup uygulanir. Matris v312. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42639183", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42639183", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42639183", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:42960139", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:42960139", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:42960139", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
    ("PMID:43040401", "mek:ürik_asit", "EVIDENCE_LINK"),
    ("PMID:43040401", "mek:ürik_asit", "MEASUREMENT_ABSENT"),
    ("PMID:43040401", "mek:ürik_asit", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA375-kanonik-v300.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ürik_asit")

    with (C / "VA376-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42639183", "HUMAN 5773 Iranian adults free of hyperuricemia, prospective Planetary Health Diet Index cohort 2026 (Food Science & Nutrition)",
                    "highest versus lowest diet-index quartile was associated with 25% lower odds of incident hyperuricemia over about five years; mediation attributed 91% of the association to HOMA-IR with a wide confidence interval, and the direct effect was non-significant",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (non-significant direct effect) + PARTIAL (wide mediation interval)"])
        w.writerow(["42960139", "HUMAN 16572 adults in a Chinese health-examination retrospective cohort, uric-acid-to-HDL ratio and carotid atherosclerosis 2026 (Frontiers in Nutrition)",
                    "each 1-SD higher ratio was associated with a 6% higher hazard of incident carotid lesions, significant in men but not women without a significant interaction test, and the ratio did not improve discrimination (delta C 0.0003) or net benefit",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no female association and no risk-stratification gain) + PARTIAL"])
        w.writerow(["43040401", "HUMAN 8884 participants from two Korean population cohorts, SLC2A9 and ABCG2 variants and hyperuricaemia 2026 (Genomics & Informatics)",
                    "SLC2A9 rs4529048 associated with hyperuricaemia in both cohorts and ABCG2 loci reached genome-wide significance in one, but there were no significant interactions with BMI category or obesity status",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no BMI/obesity interaction) + PARTIAL"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA376")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ürik_asit")
    genuinely_new = after - before

    with (C / "VA376-kanonik-v301.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA375-matris-v311.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 209: uric acid 40 -> 43 sources; a planetary-health diet lowers incident hyperuricemia only indirectly through insulin resistance, a urate-HDL ratio predicts carotid lesions without improving discrimination and not in women, and urate loci show no BMI interaction — VA376")
    with (C / "VA376-matris-v312.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA376-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 209)"])
        w.writerow(["target", "mek:ürik_asit"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["null_result", "42639183 no significant direct diet effect after mediation; 42960139 no female association and no discrimination gain; 43040401 no BMI/obesity interaction; MEASUREMENT_ABSENT"])
        w.writerow(["counter_direction", "42639183 higher diet-index adherence associated with lower hyperuricemia odds through insulin sensitivity rather than a direct urate effect"])
        w.writerow(["bridges", "none this turn: cohort biomarker and genetic compartments; no hypothalamic measurement"])
        w.writerow(["already_in_graph", "42574488, 43058476, 42736555, 42499222, 42513352, 42991583, 43083157, 42302737 present; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human prospective/retrospective cohorts and GWAS; no hypothalamic uric-acid + fructose + appetite/leptin measurement"])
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
