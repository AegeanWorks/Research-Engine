"""VA411 — 7. KURAL 244. UYGULAMA: mek:CB1 (47 kaynak).
  Denetim SIFIRDAN; dalga-6 CB1 raporu
  (ses_dd82e5076ffecSvvxiEO8wiq1D) EPMC core EXT_ID ile dogrulandi:
    33138155 2020 (Medicina) — fruktoz/tuz MetS sıçan: periferik
             ve merkezi CB1 antagonistleri IR'yi azalttı -> fruktoz.
    38401691 2024 (J Nutr Biochem, RCT) — düşük besin kalitesi ER
             DAGL-α'yı artırdı, AEA/2-AG değişmedi; CB1 ölçülmedi
             -> MEASUREMENT_ABSENT + KARŞI-YÖN.
    18407342 2008 (Pharmacol Biochem Behav) — AM251 fruktoz
             koşullu tercihin İFADE etkisini azalttı, ÖĞRENMEyi
             etkilemedi -> iştah + null.

  -> farkli kaynak 47 -> 50; 13 kenar. K13: scratch/k13-va411.md.
  NOT: 40998023 çift ligand, 33562080 renal, 39110194 CB2,
       28386998 mesane, 40685103 spekülatif; elendi.
  NOT: insan+hipotalamus+CB1+fruktoz+iştah/leptin beslisi acik;
       sıçan/insan RCT; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v347. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:33138155", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:33138155", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:33138155", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:33138155", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:33138155", "mek:inflamasyon", "EVIDENCE_LINK"),
    ("PMID:38401691", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:38401691", "mek:CB1", "MEASUREMENT_ABSENT"),
    ("PMID:38401691", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:18407342", "mek:CB1", "EVIDENCE_LINK"),
    ("PMID:18407342", "mek:CB1", "ANIMAL_MECHANISM"),
    ("PMID:18407342", "mek:CB1", "PARTIAL_MEASUREMENT"),
    ("PMID:18407342", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:18407342", "mek:fruktoz", "EVIDENCE_LINK"),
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
    with ((C / "VA410-kanonik-v335.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:CB1")

    with (C / "VA411-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["33138155", "RAT high-fructose high-salt metabolic syndrome with peripheral AM6545 and central AM4113 CB1 antagonists 2020 (Medicina)",
                    "twelve weeks of high-fructose and high-salt feeding induced insulin resistance, and both neutral CB1 antagonists given in the final four weeks reduced insulin resistance, body weight, cholesterol, triglycerides and uric acid while restoring adiponectin and lowering hepatic TNFalpha, with compartment-dependent correlation differences",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/inflammation bridges"])
        w.writerow(["38401691", "HUMAN 12-week randomised controlled trial in abdominal obesity comparing low- and high-nutrient-quality energy restriction 2024 (Journal of Nutritional Biochemistry)",
                    "low nutrient quality restriction high in saturated fat and fructose lowered plasma DHEA versus high-quality restriction while anandamide and 2-arachidonoylglycerol stayed unchanged and adipose DAGL-alpha messenger RNA increased; CB1/CNR1 itself was not reported",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (CB1 unmeasured) + PARTIAL (counter-direction: tissue DAGL up, circulating ligands unchanged)"])
        w.writerow(["18407342", "RAT fructose-conditioned flavour preference with systemic AM251 2008 (Pharmacology Biochemistry and Behavior)",
                    "AM251 reduced expression of an already learned fructose-conditioned flavour preference and intake, but rats trained under the drug acquired a normal preference when tested drug-free, dissociating expression from acquisition",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (null for acquisition) + appetite/fructose bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA411")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:CB1")
    genuinely_new = after - before

    with (C / "VA411-kanonik-v336.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA410-matris-v346.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 244: CB1 47 -> 50 sources; peripheral and central CB1 antagonism improves high-fructose metabolic syndrome, dietary nutrient quality changes adipose DAGL-alpha without changing circulating endocannabinoids or CB1, and CB1 blockade affects expression but not acquisition of fructose-conditioned preference — VA411 (subagent research re-verified in main session)")
    with (C / "VA411-matris-v347.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA411-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 244)"])
        w.writerow(["target", "mek:CB1"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "38401691 tissue DAGL-alpha rose while circulating ligands stayed unchanged; 18407342 drug affected expression but not acquisition"])
        w.writerow(["null_result", "38401691 CB1/CNR1 not reported; 18407342 normal preference acquired under drug; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "33138155 -> fructose/inflammation; 18407342 -> appetite/fructose"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd82e5076ffecSvvxiEO8wiq1D; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "40998023 dual ligand confound, 33562080 renal, 39110194 CB2, 28386998 bladder, 40685103 speculative; excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat fructose models and a human obesity RCT; no hypothalamic CB1 + fructose + appetite/leptin measurement"])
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
