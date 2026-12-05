"""VA415 — 7. KURAL 250. UYGULAMA: mek:hipokampus (47 kaynak).
  Denetim SIFIRDAN; dalga-7 hipokampus raporu
  (ses_dd826497affeEuxxv2ov62c6cJ) EPMC core EXT_ID ile dogrulandi:
    42676805 2026 (Iran J Basic Med Sci) — fruktoz MS farede hipokampal
             glikoliz/TCA/solunum baskılandı; fasudil geri döndürdü
             -> EVIDENCE + ANIMAL + brain-metabolism.
    41315901 2025 (BMC Neurosci) — yaslı sıçan, 11% HFCS 16 hafta:
             kilo arttı AMA Y-maze/hipokampus hacmi DEĞİŞMEDİ
             -> MEASUREMENT_ABSENT + KARŞI-YÖN + fruktoz.
    41130433 2026 (Physiol Behav) — HFD fare: erkeklerde DG
             nörojenezi/bellek azaldı, dişiler korundu -> null.

  -> farkli kaynak 47 -> 50; 12 kenar. K13: scratch/k13-va415.md.
  NOT: 41920373 derleme, önbaskı/PMIDsiz, 42212852 LPS modeli,
       43005539 D-gal, 41805916 yedek, 42457861/42228217 zaten grafikte.
  NOT: insan+hipotalamus+hipokampus+fruktoz+iştah/leptin beslisi
       acik; sıçan/fare; merkezi fruktoz ölçümü yok (K12e korundu).
  Dedup uygulanir. Matris v353. Ledger'a YAZMAZ.
"""
import csv
import re
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
C = ROOT / "07_ANALIZ/cikti"
SRC_RE = re.compile(r"^(PMID|DOI|PPR|PMC):")

CANDIDATE_EDGES = [
    ("PMID:42676805", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:42676805", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:42676805", "mek:hipokampus", "PARTIAL_MEASUREMENT"),
    ("PMID:42676805", "mek:PET_beyin_metabolizma", "EVIDENCE_LINK"),
    ("PMID:41315901", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:41315901", "mek:hipokampus", "MEASUREMENT_ABSENT"),
    ("PMID:41315901", "mek:hipokampus", "PARTIAL_MEASUREMENT"),
    ("PMID:41315901", "mek:fruktoz", "EVIDENCE_LINK"),
    ("PMID:41130433", "mek:hipokampus", "EVIDENCE_LINK"),
    ("PMID:41130433", "mek:hipokampus", "ANIMAL_MECHANISM"),
    ("PMID:41130433", "mek:hipokampus", "PARTIAL_MEASUREMENT"),
    ("PMID:41130433", "mek:hipokampus", "MEASUREMENT_ABSENT"),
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
    with ((C / "VA417-kanonik-v341.csv")).open(encoding="utf-8") as fh:
        canon = list(csv.DictReader(fh))
    before = sources_of(canon, "mek:hipokampus")

    with (C / "VA415-kayitlar.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "species", "finding", "attached"])
        w.writerow(["42676805", "RAT fructose-induced metabolic syndrome with fasudil ROCK inhibition 2026 (Iranian Journal of Basic Medical Sciences)",
                    "fructose metabolic syndrome disrupted glucose homeostasis and suppressed hippocampal glycolytic, Krebs-cycle and respiratory-chain enzyme activities with reduced PI3K/AKT/mTOR and elevated PTEN, and fasudil restored glucose, enzyme activities and signalling",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL (biochemical, not imaging) + brain-metabolic bridge"])
        w.writerow(["41315901", "RAT 15-month-old males given 11% high-fructose corn syrup for 16 weeks at two chow levels 2025 (BMC Neuroscience)",
                    "high-fructose groups gained weight but showed no significant differences in Y-maze, radial-maze working and reference errors, locomotor activity, or hippocampal and total brain volumes, with only faster 48-hour maze completion in one group",
                    "yes - EVIDENCE + MEASUREMENT_ABSENT (no memory or volume effect) + PARTIAL (counter-direction) + fructose bridge"])
        w.writerow(["41130433", "MOUSE high-fat diet with weight- and sex-specific memory and dorsal dentate-gyrus neurogenesis 2026 (Physiology & Behavior)",
                    "high-fat-fed mice were heavier with weight-proportional long-term memory and problem-solving deficits, while short-term spatial memory and dorsal dentate-gyrus Ki67 and DCX neurogenesis fell only in males and females were preserved",
                    "yes - ANIMAL_MECHANISM + EVIDENCE + PARTIAL + MEASUREMENT_ABSENT (female preservation) + counter-direction"])

    existing = {(e["source"], e["target"], e["edge_type"]) for e in canon}
    added = 0
    for s, t, et in CANDIDATE_EDGES:
        if (s, t, et) not in existing:
            canon.append(dict(source=s, target=t, edge_type=et, origin="VA415")); added += 1
            existing.add((s, t, et))
    after = sources_of(canon, "mek:hipokampus")
    genuinely_new = after - before

    with (C / "VA415-kanonik-v342.csv").open("w", encoding="utf-8", newline="") as f:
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
    with ((C / "VA417-matris-v352.csv")).open(encoding="utf-8") as fh:
        m = list(csv.DictReader(fh))
    m2 = [{c: r.get(c, "") for c in cols} for r in m]
    for r in m2:
        if r["claim"] == "iddia:2091":
            r["supporting_communities"] = (
                "TRIAD_EVIDENCE; rule 7 application 250: hippocampus 47 -> 50 sources; fructose metabolic syndrome suppresses hippocampal energy enzymes reversible by ROCK inhibition, late-life high-fructose corn syrup adds weight without changing memory or hippocampal volume, and high-fat diet reduces dentate-gyrus neurogenesis only in males — VA415 (subagent research re-verified in main session)")
    with (C / "VA415-matris-v353.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(m2)

    with (C / "VA415-yapi.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["metric", "value"])
        w.writerow(["rule", "source concentration (application 250)"])
        w.writerow(["target", "mek:hipokampus"])
        w.writerow(["distinct_sources_before", len(before)])
        w.writerow(["distinct_sources_after", len(after)])
        w.writerow(["genuinely_new_sources", ";".join(sorted(genuinely_new))])
        w.writerow(["predicate_clearable", int(len(genuinely_new) > 0)])
        w.writerow(["verified_records", 3])
        w.writerow(["counter_direction", "41315901 weight gain without memory or volume change; 41130433 females preserved despite high-fat diet"])
        w.writerow(["null_result", "41315901 no significant cognitive or hippocampal structural effect; 41130433 no female neurogenesis deficit; MEASUREMENT_ABSENT"])
        w.writerow(["bridges", "42676805 -> brain metabolic imaging (biochemical scope); 41315901 -> fructose"])
        w.writerow(["subagent_workflow", "candidate discovery by explore subagent ses_dd826497affeEuxxv2ov62c6cJ; all 3 PMIDs re-verified via EPMC core EXT_ID in main session"])
        w.writerow(["already_in_graph", "42457861 and 42228217 present; 41920373 review, preprint, 42212852 LPS, 43005539 D-galactose, 41805916 reserve"])
        w.writerow(["retries", "EPMC fetch timed out; core abstracts retrieved via curl.exe against the same REST endpoints"])
        w.writerow(["human_triad", "rat and mouse hippocampal models; no hypothalamic hippocampal + fructose + appetite/leptin measurement"])
        w.writerow(["components", len(comps)]); w.writerow(["largest", max(comps)])
        w.writerow(["edges_added", added]); w.writerow(["edges", len(canon)])
        w.writerow(["nodes", len(adj)]); w.writerow(["new_human_triads", 0])
        w.writerow(["triad_cell", "FILLED — PMID 25941364 + fulltext 27207544"])
        for i, v in enumerate(rk[:10], 1): w.writerow([f"top_bet_{i}", f"{v}={bet[v]}"])

    print(f"hipokampus sources {len(before)} -> {len(after)} (new {len(genuinely_new)}); edges +{added} -> {len(canon)}")
    print(f"nodes {len(adj)} components={len(comps)} largest={max(comps)}")
    print("top bet:", [(v, bet[v]) for v in rk[:6]])


if __name__ == "__main__":
    main()
