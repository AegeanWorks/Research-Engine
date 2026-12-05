"""VA263 — 7. KURAL 96. UYGULAMA: mek:KHK (30 kenar, 22 kaynak).
  Denetim SIFIRDAN; 22 kaynakli mek grubunda KHK (son hedef VA249).

  EPMC core HTTPS GET (EXT_ID tek kayit dogrulamasi):
    35590219 2021 (Med) — INSAN n=53 faz 2a RCT: KHK inhibitoru
             PF-06835919 300 mg WLF'yi %18.7 azaltti (p=0.04), 75 mg
             etkisiz -> EVIDENCE + PARTIAL (doz esigi, karaciger).
    37230214 2023 (Metabolism) — FARE/insan: KHK-C ER stresini lipogenezden
             BAGIMSIZ artiriyor; insan karaciger Khk erken NAFLD'de yuksek,
             gec donemde degil -> ANIMAL + PARTIAL + TEMPORAL.
    29604362 2018 (Metabolism) — FARE KHK-A KO diyabetik bobrek hasarini
             ARTIRDI; KHK-A/C KO korudu; poliyol yolu metabolitleri olculdu
             -> ANIMAL + PARTIAL (izoform zitligi) + poliyol koprusu.

  -> farkli kaynak 22 -> 25; 8 kenar. K13 on-kayit: scratch/k13-va263.md.
  NOT: K5 aleyhte arama 29604362 (KHK-A koruyucu) ve 35590219'i getirdi;
       42910225/42844400/43094694 zaten grafikte, tekrar sayilmadi.
  NOT: insan+hipotalamus+KHK+fruktoz+istah/leptin beslisi acik.
  Dedup uygulanir. Matris v199. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:35590219", "mek:KHK", "EVIDENCE_LINK"),
    ("PMID:35590219", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:37230214", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:37230214", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:37230214", "mek:KHK", "TEMPORAL_CONTEXT"),
    ("PMID:29604362", "mek:KHK", "ANIMAL_MECHANISM"),
    ("PMID:29604362", "mek:KHK", "PARTIAL_MEASUREMENT"),
    ("PMID:29604362", "mek:poliyol_yolu", "EVIDENCE_LINK"),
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
    with ((C / "VA262-kanonik-v187.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:KHK")

    with (C / "VA263-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["35590219", "HUMAN n=53 phase 2a RCT 2021 (Med)",
                    "PF-06835919 300 mg reduced whole-liver fat by -18.73% vs placebo (p=0.04) while 75 mg did not; inflammatory markers improved; NAFLD liver only, no CNS outcomes",
                    "yes - EVIDENCE + PARTIAL (dose threshold, peripheral)"])
        w.writerow(["37230214", "MOUSE strains + 241 human subjects 2023 (Metabolism)",
                    "KHK-C caused unresolved ER stress independent of lipogenesis; liver-specific KHK knockdown improved NAFLD activity; across >100 mouse strains hepatic Khk correlated with adiposity/insulin resistance; in humans hepatic Khk upregulated in early but not late NAFLD",
                    "yes - ANIMAL + PARTIAL (ER-stress route) + TEMPORAL (stage-specific)"])
        w.writerow(["29604362", "MOUSE STZ diabetes 2018 (Metabolism)",
                    "KHK-A knockout exacerbated renal injury with higher intrarenal fructose, DHAP and TCA intermediates; KHK-A/C double knockout prevented injury; polyol-pathway and NAD metabolites measured",
                    "yes - ANIMAL + PARTIAL (isoform opposition) + polyol bridge"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA263")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:KHK")
    genuinely_new = after - before

    with (C / "VA263-kanonik-v188.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA262-matris-v198.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 96: KHK 22 -> 25 sources; a human phase-2 inhibitor trial shows a 300-mg but not 75-mg liver-fat effect, KHK-C drives ER stress independent of lipogenesis and is stage-specific in human NAFLD, and KHK-A rather than KHK-C protects diabetic kidney — VA263")
    with (C / "VA263-matris-v199.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA263-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 96)"])
        w.writerow(["target", "mek:KHK"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["human_evidence", "35590219 randomized phase 2a; 37230214 human hepatic Khk stage pattern"])
        w.writerow(["null_result", "35590219 75 mg dose no significant WLF effect; only 300 mg worked"])
        w.writerow(["reverse_direction", "29604362 KHK-A loss worsens renal injury while KHK-A/C loss protects"])
        w.writerow(["bridges", "29604362 -> polyol pathway (metabolites measured)"])
        w.writerow(["already_in_graph", "42910225, 42844400, 43094694 present; not re-counted"])
        w.writerow(["human_triad", "no human hypothalamic KHK + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"KHK sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
