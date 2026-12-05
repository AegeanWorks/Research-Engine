"""VA397 — 7. KURAL 230. UYGULAMA: mek:CB1 (44 kaynak).
  Denetim SIFIRDAN; kaynaklar CB1 alt-ajani raporundan
  (ses_dd85fa79fffeU7TxFX2lfgshXp), EPMC core EXT_ID ile dogrulandi:
    41775653 2026 (Br J Nutr) — KK-Ay fare, bağırsak 2-AG/CB1,
             CB1 blokajı yemeği azalttı -> iştah/bağırsak-beyin.
    41092478 2025 (Eur J Endocrinol) — DAGL/NAPE-PLD inhibitörleri
             kiloyu GEÇİCİ azalttı -> KARŞI-YÖN/null.
    41869774 2026 (Am J Physiol Endocrinol Metab, RCT) — CB1 antagonisti
             insülin duyarlılığını DOZ BAĞIMLI AZALTTI; iştah/AMPK/DNL
             ölçülmedi -> MEASUREMENT_ABSENT.

  -> farkli kaynak 44 -> 47; 12 kenar. K13: scratch/k13-va397.md.
  NOT: 42826789/42559446 derleme; 38575140 metabolik fenotip yok;
       32885412 CB1-bağımsız; 40912963 düzeltme; 42197032 ölçüm yok.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       fare/insan; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v333. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:41775653", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:41775653", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:41775653", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:41775653", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41775653", "mek:bagirsak_beyin_ekseni", "EVIDENCE_LINK"),
    ("PMID:41092478", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:41092478", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:41092478", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:41092478", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:41869774", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:41869774", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:41869774", "mek:CB1", "PARTIAL_MEASUREMENT"),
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
    with ((C / "VA396-kanonik-v321.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA397-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["41775653", "MOUSE obese diabetic KK-Ay strain with peripheral CB1 blockade, DAGL and NAPE-PLD inhibition 2026 (British Journal of Nutrition)",
                    "gut endocannabinoid 2-AG and eicosanoids were elevated and hyperphagia reflected higher meal frequency; peripheral CB1 blockade and DAGL inhibition reduced food intake while NAPE-PLD inhibition did not, implicating intestinal 2-AG to CB1 signalling",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + appetite/gut-brain bridges"])
        w.writerow(["41092478", "MOUSE high-fat-fed C57BL/6J with NAPE-PLD inhibitor LEI-401 or DAGL inhibitor DH-376 2025 (European Journal of Endocrinology)",
                    "both inhibitors lowered blood and brain endocannabinoids with about 25% and 21% lower day-1 intake and modest weight loss, but body weight no longer differed after one week; DH-376 lowered insulin within two hours and reduced insulin-stimulated glucose uptake while increasing BAT weight",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (counter-direction: effects waned during continued high-fat feeding) + appetite bridge"])
        w.writerow(["41869774", "HUMAN 21 healthy men in randomised blinded clamps with nabilone, CB1 antagonist CP-945,598 or placebo 2026 (American Journal of Physiology-Endocrinology and Metabolism)",
                    "glucose-induced insulin secretion was unchanged by all compounds, insulin sensitivity rose with nabilone but fell dose-dependently with the CB1 antagonist, and insulin suppressed NEFAs and several N-acylethanolamines but not 2-AG; appetite, hypothalamic, AMPK and DNL outcomes were not measured",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (appetite/hypothalamus/AMPK/DNL unmeasured) + PARTIAL (counter-direction: antagonist lowered insulin sensitivity)"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA397")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA397-kanonik-v322.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA396-matris-v332.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 230: CB1 44 -> 47 sources; intestinal 2-AG drives hyperphagia through CB1, endocannabinoid-synthesis inhibition loses its weight effect during continued high-fat feeding, and a CB1 antagonist lowers insulin sensitivity in healthy men — VA397 (subagent research re-verified in main session)")
    with (C / "VA397-matris-v333.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA397-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 230)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41092478 weight-lowering effect waned after one week; 41869774 CB1 antagonist reduced insulin sensitivity dose-dependently"])
        w.writerow(["null_result", "41869774 no appetite, hypothalamic, AMPK or DNL measurement; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "41775653 -> appetite/gut-brain; 41092478 -> appetite"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd85fa79fffeU7TxFX2lfgshXp; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42826789 and 42559446 reviews, 38575140 no metabolic phenotype, 32885412 CB1-independent, 40912963 retraction, 42197032 no measurement"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "mouse obesity models and a human clamp RCT; no hypothalamic CB1 + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"CB1 sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
