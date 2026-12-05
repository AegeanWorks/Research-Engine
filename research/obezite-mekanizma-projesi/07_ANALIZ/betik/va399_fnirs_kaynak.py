"""VA399 — 7. KURAL 232. UYGULAMA: mek:fNIRS (44 kaynak).
  Denetim SIFIRDAN; kaynaklar fNIRS alt-ajani raporundan
  (ses_dd85396a5ffexYUiJCD45xWPmp), EPMC core ile dogrulandi:
    31601073 2019 (J Integr Neurosci) — obez gençlerde Stroop PFC
             aktivasyonu YAŞLA ARTMADI -> KARŞI-YÖN/null + iştah.
    36150475 2022 (Physiol Behav) — PFC oksijenasyonu egzersiz
             performansıyla ilişkili, inhibisyon aracılık etti.
    42253460 2026 (Transl Sports Med) — HOMA-IR ile PFC oksijenasyonu
             İLİŞKİSİZ -> MEASUREMENT_ABSENT + PET kontrastı.

  -> farkli kaynak 44 -> 47; 12 kenar. K13: scratch/k13-va399.md.
  NOT: 42435898 protokol, 42068457 derleme, 41209402 ultrason,
       41156548 sporcu örneklem; zaten grafikteki fNIRS kayıtları elendi.
  NOT: insan+hipotalamus+fNIRS+fruktoz+iştah/leptin beslisi acik;
       fNIRS yüzeyel PFC ölçer, hipotalamik iddia yok (K12e korundu).
  Dedup uygulanir. Matris v335. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:31601073", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:31601073", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:31601073", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:31601073", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:36150475", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:36150475", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:36150475", "mek:istah_davranis", "EVIDENCE_LINK"),
    ("PMID:36150475", "mek:CBF", "EVIDENCE_LINK"),
    ("PMID:42253460", "mek:fNIRS", "EVIDENCE_LINK"),
    ("PMID:42253460", "mek:fNIRS", "MEASUREMENT_ABSENT"),
    ("PMID:42253460", "mek:fNIRS", "PARTIAL_MEASUREMENT"),
    ("PMID:42253460", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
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
    with ((C / "VA398-kanonik-v323.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:fNIRS")

    with (C / "VA399-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["31601073", "HUMAN young obese subjects, Stroop task with functional near-infrared spectroscopy 2019 (Journal of Integrative Neuroscience)",
                    "inhibitory control normally continues developing after adolescence, but Stroop-interference-evoked prefrontal activation did not increase with age in obese subjects, suggesting a blunted maturational rise in top-down control",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT (cortical HbO only) + MEASUREMENT_ABSENT (no age-related activation increase) + counter-direction + appetite bridge"])
        w.writerow(["36150475", "HUMAN 34 low-fitness adults with overweight or obesity, Stroop and incremental cycling with prefrontal fNIRS 2022 (Physiology & Behavior)",
                    "exercise performance varied with prefrontal oxygenation and inhibitory control mediated the oxygenation-to-performance relationship, supporting a link between cortical oxygen delivery, inhibition of automated behaviour and exercise tolerance",
                    "yes - EVIDENCE + PARTIAL_MEASUREMENT + appetite/CBF bridges"])
        w.writerow(["42253460", "HUMAN 48 premenopausal women, cardiopulmonary exercise testing with NIRS prefrontal oxygenation and HOMA-IR 2026 (Translational Sports Medicine)",
                    "perceived exertion and prefrontal oxygenation responses did not differ by insulin-resistance group, NIRS did not correlate with HOMA-IR or exertion slope, and only higher BMI and weaker lung function predicted exertion",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no insulin-resistance association) + PARTIAL + brain-metabolic-imaging contrast"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA399")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:fNIRS")
    genuinely_new = after - before

    with (C / "VA399-kanonik-v324.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA398-matris-v334.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 232: fNIRS 44 -> 47 sources; obese adolescents lack the normal age-related rise in prefrontal inhibition activation, prefrontal oxygenation tracks exercise performance through inhibitory control, and insulin resistance is uncoupled from cortical oxygenation in women — VA399 (subagent research re-verified in main session)")
    with (C / "VA399-matris-v335.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA399-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 232)"])
        w.writerow(["target", "mek:fNIRS"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "31601073 absent maturational increase in prefrontal activation; 42253460 insulin resistance uncoupled from cerebral oxygenation"])
        w.writerow(["null_result", "31601073 no age-related PFC activation increase; 42253460 no HOMA-IR association; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "31601073 and 36150475 -> appetite; 36150475 -> CBF; 42253460 -> brain-metabolic-imaging contrast"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd85396a5ffexYUiJCD45xWPmp; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42435898 protocol, 42068457 review, 41209402 ultrasound, 41156548 athlete sample; in-graph fNIRS records excluded"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "human prefrontal fNIRS cohorts only; no hypothalamic fNIRS + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"fNIRS sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
