"""VA396 — 7. KURAL 229. UYGULAMA: mek:FGF21 (44 kaynak).
  Denetim SIFIRDAN; FGF21 hedefi alt-ajan raporundan (sıra dışı: CB1
  raporu bekleniyor, mevcut rapor işleniyor).

  Adaylar explore alt-ajani (ses_dd85f0e89ffenedReRcSHi8p1C),
  EPMC core EXT_ID ile ana oturumda yeniden dogrulandi:
    42709008 2026 (FASEB J) — fenofibrat FGF21 artırdı, olanzapin
             hiperglisemisini önledi AMA akut gavage aynı FGF21 ile
             etkisiz; FGF21 KO korumayı zayıflattı -> KARŞI-YÖN.
    41931110 2026 (J Physiol) — dişi Fgf21 KO DIO'yu şiddetlendirdi,
             glukagon bozulması arttı -> KARŞI-YÖN.
    41204286 2025 (J Transl Med) — 2 haftalık ketojenik diyet, obez
             yetişkin: kilo düştü AMA FGF21 %51.9 AZALDI ->
             KARŞI-YÖN.

  -> farkli kaynak 44 -> 47; 10 kenar. K13: scratch/k13-va396.md.
  NOT: 42512119/41978191 FGF21 ölçmedi; 41214144 FGF21 yok;
       42372355 üç hedefli ilaç; derlemeler elendi.
  NOT: insan+hipotalamus+FGF21+fruktoz+iştah/leptin beslisi acik;
       fare/insan klinik; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v332. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42709008", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:42709008", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:42709008", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:42709008", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41931110", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:41931110", "mek:FGF21", "ANIMAL_MECHANISM"),
    ("PMID:41931110", "mek:FGF21", "PARTIAL_MEASUREMENT"),
    ("PMID:41931110", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41204286", "mek:FGF21", "EVIDENCE_LINK"),
    ("PMID:41204286", "mek:FGF21", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA395-kanonik-v320.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:FGF21")

    with (C / "VA396-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42709008", "MOUSE fenofibrate with olanzapine challenge, pair-feeding, acute gavage and FGF21 knockout 2026 (FASEB Journal)",
                    "fenofibrate raised circulating FGF21, reduced food intake and weight, and protected against olanzapine-induced glucagon and glucose rises; pair-feeding reproduced protection while acute gavage reaching similar FGF21 did not, and protection and fatty-acid-oxidation effects were attenuated in FGF21-null mice",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: FGF21 elevation alone insufficient; knockout attenuates) + appetite bridge"])
        w.writerow(["41931110", "MOUSE diet-induced obese male and female mice with long-acting glucagon analogue, semaglutide and female Fgf21 knockout 2026 (Journal of Physiology)",
                    "long-acting glucagon caused less weight loss and more severely impaired glucose tolerance in females, while semaglutide was sex-neutral; female Fgf21 knockout exacerbated diet-induced obesity and glucagon-induced glucose intolerance despite similar weight loss, and FGF21 deficiency mattered under diet-induced obesity but not chow, fasting or exercise",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: FGF21 loss aggravates obesity) + appetite bridge"])
        w.writerow(["41204286", "HUMAN 30 adults with obesity, self-controlled two-week modified ketogenic diet 2025 (Journal of Translational Medicine)",
                    "the diet reduced body weight by about 4.8% and visceral adiposity while fasting serum FGF21 fell by 51.91% and GDF15 rose by 5.76%, showing ketosis-associated weight loss with lower rather than higher FGF21",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (counter-direction to FGF21-raising expectation)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA396")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:FGF21")
    genuinely_new = after - before

    with (C / "VA396-kanonik-v321.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA395-matris-v331.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 229: FGF21 44 -> 47 sources; fenofibrate protection requires FGF21 but acute FGF21 elevation is insufficient, female FGF21 loss aggravates diet-induced obesity, and a ketogenic diet lowers FGF21 despite weight loss — VA396 (subagent research re-verified in main session)")
    with (C / "VA396-matris-v332.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA396-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 229)"])
        w.writerow(["target", "mek:FGF21"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "42709008 FGF21 elevation alone did not protect while knockout attenuated protection; 41931110 FGF21 loss aggravated obesity; 41204286 ketogenic weight loss lowered FGF21"])
        w.writerow(["bridges", "42709008 and 41931110 -> appetite via feeding and weight endpoints"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd85f0e89ffenedReRcSHi8p1C; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42512119, 41978191, 41214144 lacked FGF21 measurement; 42372355 multi-target drug; reviews excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse knockout models and a human ketogenic-diet trial; no hypothalamic FGF21 + fructose + appetite/leptin measurement"])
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
