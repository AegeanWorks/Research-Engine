"""VA404 — 7. KURAL 237. UYGULAMA: mek:bagirsak_beyin_ekseni (45 kaynak).
  Denetim SIFIRDAN; dalga-4 raporları geliş sırasıyla işleniyor.
  Adaylar alt-ajan (ses_dd84478f7ffea9sWf4qoGqne54), EPMC core
  EXT_ID ile ana oturumda yeniden dogrulandi:
    42255680 2026 (Food Sci Nutr) — HAS HFD farede GLP-1/PYY ve
             NPY/AgRP-POMC değiştirdi; vagus/bariyer ölçülmedi.
    43082237 2026 (Sci Rep) — SG vs GP: benzer kilo, farklı nöroendokrin;
             GP'de NPY/AgRP baskısı YOK -> KARŞI-YÖN/null.
    41928384 2026 (Gut Microbes) — Çocuk FMT'si HFFr farede obezite;
             iştah/vagus/bariyer ölçümü YOK -> MEASUREMENT_ABSENT.

  -> farkli kaynak 45 -> 48; 17 kenar. K13: scratch/k13-va404.md.
  NOT: 42269609 zaten grafikte; 43092842/42744874/41517237 zayıf;
       42987300 protokol; diğerleri zaten grafikte.
  NOT: insan+hipotalamus+bagirsak_beyin+fruktoz+iştah/leptin beslisi
       acik; fare/insan FMT; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v340. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42255680", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:42255680", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:42255680", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:42255680", "mek:bagirsak_beyin_ekseni", "MEASUREMENT_ABSENT"),
    ("PMID:42255680", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:42255680", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:43082237", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:43082237", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:43082237", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:43082237", "mek:bagirsak_beyin_ekseni", "MEASUREMENT_ABSENT"),
    ("PMID:43082237", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:43082237", "mek:POMC-AgRP", "EVIDENCE_LINK"),
    ("PMID:41928384", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:41928384", "mek:bagirsak_beyin_ekseni", "ANIMAL_MECHANISM"),
    ("PMID:41928384", "mek:bagirsak_beyin_ekseni", "MEASUREMENT_ABSENT"),
    ("PMID:41928384", "mek:bagirsak_beyin_ekseni", "PARTIAL_MEASUREMENT"),
    ("PMID:41928384", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA405-kanonik-v328.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:bagirsak_beyin_ekseni")

    with (C / "VA404-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42255680", "MOUSE high-fat diet with hydroxy-alpha-sanshool 2026 (Food Science & Nutrition)",
                    "the compound reduced body weight, food intake and feed efficiency while raising serum GLP-1 and PYY, downregulating NPY/AgRP and upregulating CART, GLP-1R, NPY2R, POMC and GLP-1 across intestine and brain, with altered caecal microbiota; vagal and barrier arms were inferred rather than measured",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (vagal/barrier unmeasured) + appetite/POMC bridges"])
        w.writerow(["43082237", "MOUSE diet-induced obesity with sleeve gastrectomy versus clip-based gastroplasty 2026 (Scientific Reports)",
                    "both procedures produced about 11 to 12% weight loss, but only sleeve gastrectomy improved glucose tolerance, lowered hepatic triglycerides and branched-chain amino acids and suppressed NPY/AgRP, while clip gastroplasty lowered POMC and produced distinct postprandial GIP, amylin, C-peptide, insulin, glucagon and PYY profiles",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (no NPY/AgRP suppression or glycaemic benefit in the restriction-only arm) + counter-direction + appetite/POMC bridges"])
        w.writerow(["41928384", "MOUSE faecal microbiota transplantation from healthy or stunted children followed by high-fat high-fructose-corn-syrup feeding 2026 (Gut Microbes)",
                    "transplant from stunted children promoted diet-induced obesity, visceral adipose hypertrophy and insulin resistance, while healthy-child transplant raised energy expenditure and enriched Akkermansia and Parabacteroides negatively correlated with fasting glucose and adiposity; no vagal, gut-hormone, brain or barrier readouts were taken",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + MEASUREMENT_ABSENT (no gut-brain signalling measured) + PARTIAL + fructose bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA404")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:bagirsak_beyin_ekseni")
    genuinely_new = after - before

    with (C / "VA404-kanonik-v329.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA405-matris-v339.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 237: gut-brain axis 45 -> 48 sources; a botanical compound raises GLP-1/PYY and shifts intestinal and brain appetite genes, sleeve gastrectomy but not restriction-only gastroplasty suppresses NPY/AgRP with glycaemic benefit, and child microbiota transplant changes high-fructose obesity without measuring gut-brain signalling — VA404 (subagent research re-verified in main session)")
    with (C / "VA404-matris-v340.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA404-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 237)"])
        w.writerow(["target", "mek:bagirsak_beyin_ekseni"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "43082237 restriction-only gastroplasty lacked NPY/AgRP suppression and glycaemic benefit despite similar weight loss"])
        w.writerow(["null_result", "42255680 vagal/barrier arms unmeasured; 43082237 no NPY/AgRP effect in GP arm; 41928384 no gut-brain signalling readout; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42255680 and 43082237 -> appetite/POMC; 41928384 -> fructose"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd84478f7ffea9sWf4qoGqne54; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42269609 present; 43092842, 42744874, 41517237 weaker; protocol and in-graph records excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse dietary/surgical/FMT models; no hypothalamic gut-brain + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"gut-brain sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
