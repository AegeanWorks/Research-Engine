""""VAVA429 — 7. KURAL 262. UYGULAMA: mek:ChREBP (50 kaynak).
  Denetim SIFIRDAN; dalga-9 ChREBP raporu (ses_dd80539d3ffejq6JYqk9ihZ6Qu) EPMC core ile dogrulandi. 35152269 BAT ChREBP KO DNL'i azaltti AMA termogenezi degistirmedi; 40055186 FBP1 eksikliginde ChREBP steatoz ama hepato-koruyucu; 39091296 tavuk kasta ChREBP DNL ve %10 fruktoz.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [["PMID:35152269","mek:ChREBP","EVIDENCE_LINK"],["PMID:35152269","mek:ChREBP","MEASUREMENT_ABSENT"],["PMID:35152269","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:35152269","mek:DNL","EVIDENCE_LINK"],["PMID:40055186","mek:ChREBP","EVIDENCE_LINK"],["PMID:40055186","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:40055186","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:40055186","mek:DNL","EVIDENCE_LINK"],["PMID:39091296","mek:ChREBP","EVIDENCE_LINK"],["PMID:39091296","mek:ChREBP","ANIMAL_MECHANISM"],["PMID:39091296","mek:ChREBP","PARTIAL_MEASUREMENT"],["PMID:39091296","mek:DNL","EVIDENCE_LINK"],["PMID:39091296","mek:fruktoz","EVIDENCE_LINK"]]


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
    with ((C / "VA428-kanonik-v353.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:ChREBP")

    with (C / "VA429-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["35152269","MOUSE brown-adipocyte-specific ChREBP knockout with cold and thermoneutral challenges 2022 (International Journal of Obesity)","BAT ChREBP deletion reduced lipogenic gene expression and DNL and lowered UCP1 at thermoneutrality or acute cold but not after chronic acclimation, yet body and BAT temperature and morphology were unchanged and deletion mildly aggravated high-fat-diet glucose intolerance","yes - EVIDENCE + MEASUREMENT_ABSENT (thermogenesis unchanged) + PARTIAL + counter-direction + DNL bridge"])
        w.writerow(["40055186","MOUSE inducible liver-specific Fbp1 deletion with ChREBP disruption 2025 (American Journal of Physiology Cell Physiology)","FBP1 loss caused hepatomegaly, steatosis, increased DNL and persistent ChREBP activation even fasting, while ChREBP disruption restored DNL and triglycerides but worsened injury through energy deficit, reduced mTOR, oxidative stress and ceramides","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + counter-direction (steatogenic yet hepatoprotective) + DNL bridge"])
        w.writerow(["39091296","CHICKEN viral ChREBP overexpression in tibialis anterior with a 10 percent fructose feeding trial 2024 (Animal Nutrition)","skeletal ChREBP overexpression altered intramuscular-fat lipid composition, ChREBP messenger RNA correlated positively with intramuscular fat across chicken, pig and mouse, and the fructose-rich diet linked fructose intake to ChREBP-mediated fat deposition","yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + fructose/DNL bridges"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for src, tgt, et in CANDIDATE_EDGES:
        if (src, tgt, et) not in existing:
            canon.append(dict(source=src, target=tgt, edge_type=et, origin="VAVA429")); added += 1
            existing.add((src, tgt, et))
    after = sources_of(canon, "mek:ChREBP")
    genuinely_new = after - before

    with (C / "VA429-kanonik-v354.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA428-matris-v364.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = "TRIAD_EVIDENCE; rule 7 application 262: ChREBP 50 -> 53 sources; brown-adipocyte ChREBP drives DNL but is dispensable for thermogenesis, hepatic ChREBP is steatogenic yet protects FBP1-deficient liver from injury, and skeletal ChREBP links a fructose-rich diet to intramuscular fat — VA429 (subagent research re-verified in main session)"
    with (C / "VA429-matris-v365.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA429-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 262)"])
        w.writerow(["target", "mek:ChREBP"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction","35152269 DNL fell without any thermogenic or temperature change; 40055186 ChREBP removal lowered steatosis but worsened liver injury"])
        w.writerow(["null_result","35152269 no effect on body or BAT temperature or morphology; MEASUREMENT_ABSENT for thermogenesis"])
        w.writerow(["bridges","all three -> DNL; 39091296 -> fructose"])
        w.writerow(["subagent_workflow","candidate discovery by explore subagent ses_dd80539d3ffejq6JYqk9ihZ6Qu; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph","36447485 alternate held; 41408829, 43027706, 42509861 present; in-silico and reviews excluded"])
        w.writerow(["human_triad","mouse, chicken and cross-species correlative data; no hypothalamic fructose plus leptin/appetite measurement"])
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
