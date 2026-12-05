"""VA391 — 7. KURAL 224. UYGULAMA: mek:ChREBP (43 kaynak).
  Denetim SIFIRDAN; 43-kaynak katmaninda ChREBP (alfabetik ilk; son
  hedef VA373'te 40→43 olmustu).

  Adaylar, explore alt-ajani raporu (ses_dd88797e7ffesVlELgtxJuzqoz)
  uzerine EPMC core EXT_ID ile ANA OTURUMDA yeniden dogrulandi:
    22546860 2012 (J Clin Invest) — ChREBP steatozu IR'den AYIRDI;
             yüksek yağda daha fazla steatoz AMA daha iyi insulin
             sinyali/glukoz toleransı -> KARŞI-YÖN + DNL.
    23443556 2013 (Nat Commun) — insan WAT/liver DNL dokusal olarak
             zıt; bariatrik kilo kaybı WAT DNL'yi geri döndürdü ->
             EVIDENCE + PARTIAL + DNL.
    29153407 2018 (Cell Metab) — soğuk, BAT AKT2-ChREBPβ DNL'yi
             artırdı; insan DNL Ucp1 ile ilişkili -> ANIMAL + DNL.

  -> farkli kaynak 43 -> 46; 11 kenar. K13 on-kayit: scratch/k13-va391.md.
  NOT: 32214246 (ChREBP ölçülmedi), 30605676 (ChREBP yok), 29335275
       (zaten grafikte) elendi; derlemeler birincil olmadigi icin elendi.
  NOT: insan+hipotalamus+ChREBP+fruktoz+iştah/leptin beslisi acik;
       fare karaciğer/BAT ve insan biyopsi; merkezi ölçüm yok (K12e).
  Dedup uygulanir. Matris v327. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:22546860", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:22546860", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:22546860", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:22546860", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:23443556", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:23443556", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:23443556", "mek:DNL", "EVIDENCE_LINK"),
    ("PMID:29153407", "mek:ChREBP", "EVIDENCE_LINK"),
    ("PMID:29153407", "mek:ChREBP", "ANIMAL_MECHANISM"),
    ("PMID:29153407", "mek:ChREBP", "PARTIAL_MEASUREMENT"),
    ("PMID:29153407", "mek:DNL", "EVIDENCE_LINK"),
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
    with ((C / "VA390-kanonik-v315.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA391-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["22546860", "MOUSE ChREBP overexpression plus human NASH liver biopsies 2012 (Journal of Clinical Investigation)",
                    "ChREBP-overexpressing mice stayed insulin sensitive on a standard diet despite lipogenic-gene induction and steatosis; on a high-fat diet they had greater steatosis but normal insulin levels and improved insulin signalling and glucose tolerance, with Scd1-mediated MUFA accumulation rescuing SFA-impaired Akt phosphorylation; human NASH biopsies showed ChREBP up with steatosis over 50% but down in severe insulin resistance",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: steatosis dissociated from insulin resistance) + DNL bridge"])
        w.writerow(["23443556", "HUMAN obese insulin-resistant and non-obese adults, white adipose tissue and liver, before and after bariatric weight loss 2013 (Nature Communications)",
                    "lipogenic enzymes and GLUT4 were reduced in white adipose tissue of insulin-resistant obese people but hepatic lipogenic enzymes were upregulated; bariatric weight loss restored adipose DNL and GLUT4, and lipogenic expression in both tissues tracked ChREBP-beta and metabolic risk markers",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (human tissue correlation) + DNL bridge"])
        w.writerow(["29153407", "MOUSE thermoneutral versus mild-cold brown adipose tissue with human Ucp1-DNL correlation 2018 (Cell Metabolism)",
                    "mild cold upregulated anabolic DNL genes ACLY, ACSS2, ACC and FASN in BAT, and evidence suggested AKT2 drives adipocyte DNL by stimulating ChREBP-beta transcriptional activity to optimise fuel storage and thermogenesis; in humans DNL correlated with Ucp1 expression",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + DNL bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA391")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA391-kanonik-v316.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA390-matris-v326.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 224: ChREBP 43 -> 46 sources; hepatic ChREBP dissociates steatosis from insulin resistance, human adipose and liver DNL move in opposite directions with ChREBP-beta, and cold activates AKT2-ChREBP-beta DNL in brown fat — VA391 (candidate research by explore subagent, verified in main session)")
    with (C / "VA391-matris-v327.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA391-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 224)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "22546860 ChREBP overexpression increased steatosis while improving insulin sensitivity and glucose tolerance on high-fat diet"])
        w.writerow(["bridges", "all three -> DNL via lipogenic enzyme and fatty-acid-esterification programmes"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd88797e7ffesVlELgtxJuzqoz; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "29335275 present; 32214246 and 30605676 lacked ChREBP measurement; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse overexpression/cold models and human biopsy cohorts; no hypothalamic ChREBP + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"ChREBP sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
