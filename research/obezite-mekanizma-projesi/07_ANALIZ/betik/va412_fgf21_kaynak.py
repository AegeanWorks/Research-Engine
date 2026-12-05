"""VA412 — 7. KURAL 245. UYGULAMA: mek:FGF21 (47 kaynak).
  Denetim SIFIRDAN; dalga-6 FGF21 raporu
  (ses_dd82e1881ffeDBDwz9LzWTX90i) EPMC core EXT_ID ile dogrulandi:
    40440069 2025 (PNAS) — etanol G3P + ChREBP ve histon asetilasyonu
             ile Fgf21'i indükledi -> ChREBP/DNL.
    40604130 2025 (npj Metab Health Dis) — FGF21 KO GAN farede
             transaminaz/TG artırdı AMA büyük çoğu sonuç NULL ->
             MEASUREMENT_ABSENT + KARŞI-YÖN.
    40367940 2025 (Cell Metab) — FGF21 CNS + hepatosit yollarıyla
             MASH'i geri çevirdi, CNS sempatik DNL'yi baskıladı ->
             DNL + CNS kapsamı.

  -> farkli kaynak 47 -> 50; 13 kenar. K13: scratch/k13-va412.md.
  NOT: 41238906/41931110/42709008/41204286 vb. zaten grafikte;
       42883860/42570698/42957849 derleme; 41214144 FGF21 ölçmedi;
       MR ve yedek kohortlar elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       fare/sıçan karaciğer-CNS; merkezi fruktoz ölçümü yok (K12e).
  Dedup uygulanir. Matris v348. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:40440069", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:40440069", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:40440069", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:40440069", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:40440069", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40604130", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:40604130", "mek:FGF21", "MEASUREMENT_ABSENT"),
    ("PMID:40604130", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:40604130", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:40367940", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:40367940", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:40367940", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:40367940", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA411-kanonik-v336.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA412-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["40440069", "MOUSE ethanol-driven hepatic Fgf21 induction with glycerol-3-phosphate and histone-acetylation probing 2025 (PNAS)",
                    "ethanol transcriptionally induced hepatic Fgf21 through two metabolites, glycerol-3-phosphate bound a conserved domain and activated ChREBP at the Fgf21 promoter, while acetyl-CoA and histone acetylation were also required and a p300/CBP inhibitor blocked recruitment and activation, with induced FGF21 then acting on brain",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (brain action not localised) + ChREBP/DNL bridges"])
        w.writerow(["40604130", "RAT first FGF21-knockout line on chow or obesogenic GAN diet 2025 (npj Metabolic Health and Disease)",
                    "loss of endogenous FGF21 raised plasma transaminases, liver weight and total hepatic triglycerides in GAN-fed knockout rats, but had no impact on body weight, glycaemic traits, steatosis, NAFLD activity score, lobular inflammation, ballooning, fibrosis, liver transcriptome or drinking behaviour",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (null on most endpoints) + PARTIAL (counter-direction: transaminases and triglycerides worsened) + DNL bridge"])
        w.writerow(["40367940", "MOUSE FGF21 analogue with CNS-restricted and hepatocyte-restricted signalling 2025 (Cell Metabolism)",
                    "FGF21 reversed MASH through two independent routes: signalling to central glutamatergic neurons lowered hepatic triglycerides and reversed fibrosis by increasing sympathetic activity to liver and suppressing hepatic de-novo lipogenesis, while direct hepatocyte signalling was necessary and sufficient to lower hepatic cholesterol",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (CNS route not hypothalamic-specific) + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA412")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA412-kanonik-v337.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA411-matris-v347.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 245: FGF21 47 -> 50 sources; ethanol induces hepatic FGF21 through ChREBP and histone acetylation, FGF21 knockout worsens transaminases and triglycerides while leaving most MASH endpoints unchanged, and FGF21 reverses MASH through separate CNS-sympathetic and hepatocyte routes — VA412 (subagent research re-verified in main session)")
    with (C / "VA412-matris-v348.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA412-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 245)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "40604130 FGF21 loss worsened transaminases and hepatic triglycerides despite nulls elsewhere"])
        w.writerow(["null_result", "40604130 no effect on body weight, glycaemia, steatosis, inflammation, ballooning, fibrosis, transcriptome or drinking; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "40440069 -> ChREBP/DNL; 40604130 and 40367940 -> DNL"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd82e1881ffeDBDwz9LzWTX90i; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "41238906, 41931110, 42709008, 41204286, 40917105, 42045447, 42923530, 43024104, 39929809, 42100018, 41638650, 41090371, 42588053, 42645205 present; reviews/MR excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse and rat liver/CNS models; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"FGF21 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
